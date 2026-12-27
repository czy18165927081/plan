"""D5 regression tests. Run from the repository root with unittest discover."""
import inspect
import io
import unittest
from unittest import mock
from contextlib import redirect_stdout

import decorator_factory as factory
import generic_timer
import log_decorator
import role_decorator as roles
import wraps_meta


class DecoratorTests(unittest.TestCase):
    def test_timer_forwards_arguments_and_returns_value(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(generic_timer.add(3, b=5), 8)

    def test_zero_skips_body(self):
        self.assertIsNone(factory.repeat(0)(self.fail)())

    def test_repeat_returns_last_result(self):
        calls = []

        @factory.repeat(3)
        def record(value, *, scale):
            calls.append(value * scale)
            return len(calls)

        self.assertEqual(record(2, scale=5), 3)
        self.assertEqual(calls, [10, 10, 10])

    def test_reuse_and_rebinding(self):
        calls = []
        twice = factory.repeat(2)
        first = twice(lambda: calls.append("a"))
        second = twice(lambda: calls.append("b"))
        twice = factory.repeat(5)
        first()
        second()
        twice(lambda: calls.append("c"))()
        self.assertEqual("".join(calls), "aabbccccc")

    def test_wraps_preserves_metadata(self):
        fn = wraps_meta.headline
        original = inspect.unwrap(fn)
        self.assertIsNot(fn, original)
        self.assertEqual(fn.__name__, "headline")
        self.assertEqual(fn.__doc__, original.__doc__)
        self.assertEqual(inspect.signature(fn), inspect.signature(original))
        self.assertEqual(fn("D5"), "[*D5!*]")

    def test_log_preserves_result_and_propagates_errors(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(log_decorator.add(3, b=5), 8)
            with self.assertRaises(ZeroDivisionError):
                log_decorator.divide(1, 0)
        self.assertIn("返回 add -> 8", output.getvalue())
        self.assertIn("调用 divide", output.getvalue())
        self.assertNotIn("返回 divide", output.getvalue())

    def test_rejected_calls_have_no_side_effects(self):
        with mock.patch.object(roles, "current_user", {}), \
                mock.patch.object(roles, "audit_trail", []):
            for role in (None, "unknown", "guest", "member"):
                roles.login_as("test", role)
                with self.assertRaises(PermissionError):
                    roles.delete_account("demo")
            self.assertEqual(roles.audit_trail, [])
            roles.login_as("test", "admin")
            self.assertIn("demo", roles.delete_account("demo"))
            self.assertEqual(roles.audit_trail, [("delete_account", "demo")])

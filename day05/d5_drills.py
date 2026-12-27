# -*- coding: utf-8 -*-
"""D5-5 综合练习与 Debug（6 题，真实运行输出见 d5_drills.out）。

题 01–06 均给出错误版复现与 D5 范围内的修正版。
"""

import functools
import inspect


def case_01_missing_kwargs():
    """题 01：通用 timer 只收 *args、漏收 **kwargs，关键字参数无法进入。"""
    def timer_bad(func):
        def wrapper(*args):  # 漏了 **kwargs
            return func(*args)

        return wrapper

    @timer_bad
    def add(a, b):
        return a + b

    print("题 01 错误版 add(2, 3):", add(2, 3))
    try:
        print("题 01 错误版 add(a=2, b=3):", add(a=2, b=3))
    except TypeError as exc:
        print("题 01 错误版 add(a=2, b=3):", type(exc).__name__, exc)

    def timer_good(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        return wrapper

    @timer_good
    def add_fixed(a, b):
        return a + b

    print("题 01 修正版 add_fixed(2, 3):", add_fixed(2, 3))
    print("题 01 修正版 add_fixed(a=2, b=3):", add_fixed(a=2, b=3))


def case_02_dropped_return_value():
    """题 02：包装器调用原函数后没保存、没 return，返回值变成 None。"""
    def trace_bad(func):
        def wrapper(*args, **kwargs):
            print("  [题 02 错误版] 进入包装器")
            func(*args, **kwargs)  # 调用了，但结果没有交还

        return wrapper

    @trace_bad
    def add(a, b):
        print("  [题 02 错误版] 原函数 add 正在执行")
        return a + b

    result = add(2, 3)
    print("题 02 错误版 add(2, 3) 返回值:", result, "（期望 5）")

    def trace_good(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print("  [题 02 修正版] 进入包装器")
            result = func(*args, **kwargs)
            print("  [题 02 修正版] 拿到返回值:", result)
            return result

        return wrapper

    @trace_good
    def add_fixed(a, b):
        print("  [题 02 修正版] 原函数 add_fixed 正在执行")
        return a + b

    print("题 02 修正版 add_fixed(2, 3) 返回值:", add_fixed(2, 3))


def case_03_not_unpacked():
    """题 03：wrapper 把 args 元组、kwargs 字典整体传入，忘记 * 与 ** 拆包。"""
    def trace_bad(func):
        def wrapper(*args, **kwargs):
            return func(args, kwargs)  # 错：整体传入，变成两个位置实参

        return wrapper

    @trace_bad
    def format_score(name, *, score):
        return f"{name}: {score} 分"

    try:
        print("题 03 错误版 format_score('小明', score=98):", format_score("小明", score=98))
    except TypeError as exc:
        print("题 03 错误版 format_score('小明', score=98):", type(exc).__name__, exc)

    def trace_good(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)  # 对：元组与字典拆回原来的实参形态

        return wrapper

    @trace_good
    def format_score_fixed(name, *, score):
        return f"{name}: {score} 分"

    print("题 03 修正版 format_score_fixed('小明', score=98):", format_score_fixed("小明", score=98))


def case_04_three_layer_missing_return():
    """题 04：装饰器工厂三层结构，中间 decorator 漏写 return wrapper。"""
    def repeat_bad(times):
        def decorator(func):
            def wrapper(*args, **kwargs):
                result = None
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result

            # 漏写 return wrapper

        return decorator

    @repeat_bad(2)
    def announce():
        print("  题 04 错误版 announce 执行一次")
        return "公告完成"

    print("题 04 错误版 @repeat_bad(2) 之后 announce 的绑定值:", announce)
    try:
        announce()
    except TypeError as exc:
        print("题 04 错误版调用 announce():", type(exc).__name__, exc)

    def repeat_good(times):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                result = None
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result

            return wrapper  # 内层 decorator 必须交还 wrapper

        return decorator  # 外层 repeat 必须交还 decorator

    @repeat_good(2)
    def announce_fixed():
        print("  题 04 修正版 announce_fixed 执行一次")
        return "公告完成"

    print("题 04 修正版 announce_fixed():", announce_fixed())


def case_05_missing_wraps():
    """题 05：功能正常但没写 @functools.wraps，原函数元信息与签名丢失。"""
    def pass_through_bad(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        return wrapper

    @pass_through_bad
    def fetch_order(order_id, *, detailed=False):
        """查询订单详情（演示）。"""
        return f"订单 {order_id}（详细={detailed}）"

    print("题 05 错误版 fetch_order(1001, detailed=True):", fetch_order(1001, detailed=True))
    print("题 05 错误版 __name__:", fetch_order.__name__)
    print("题 05 错误版 __doc__:", repr(fetch_order.__doc__))
    print("题 05 错误版 signature:", inspect.signature(fetch_order))

    def pass_through_good(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        return wrapper

    @pass_through_good
    def fetch_order_fixed(order_id, *, detailed=False):
        """查询订单详情（演示）。"""
        return f"订单 {order_id}（详细={detailed}）"

    print("题 05 修正版 fetch_order_fixed(1001, detailed=True):", fetch_order_fixed(1001, detailed=True))
    print("题 05 修正版 __name__:", fetch_order_fixed.__name__)
    print("题 05 修正版 __doc__:", repr(fetch_order_fixed.__doc__))
    print("题 05 修正版 signature:", inspect.signature(fetch_order_fixed))
    print("题 05 修正版 __wrapped__ 存在:", hasattr(fetch_order_fixed, "__wrapped__"))


def case_06_permission_missing_return():
    """题 06：权限装饰器检查通过后忘了 return，原函数已执行但调用方收到 None。"""
    current_user = {"name": "管理员", "role": "admin"}

    def require_admin_bad(func):
        def wrapper(*args, **kwargs):
            if current_user.get("role") != "admin":
                raise PermissionError("需要 admin 角色")
            func(*args, **kwargs)  # 检查通过后漏写 return

        return wrapper

    @require_admin_bad
    def approve_budget(amount):
        print(f"  [题 06 错误版] 审批函数体已执行，金额={amount}")
        return f"已批准 {amount} 元"

    print("题 06 错误版 approve_budget(5000) 返回值:", approve_budget(5000), "（期望 '已批准 5000 元'）")

    def require_admin_good(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_user.get("role") != "admin":
                raise PermissionError("需要 admin 角色")
            return func(*args, **kwargs)  # 对：检查通过后交还返回值

        return wrapper

    @require_admin_good
    def approve_budget_fixed(amount):
        print(f"  [题 06 修正版] 审批函数体已执行，金额={amount}")
        return f"已批准 {amount} 元"

    print("题 06 修正版 approve_budget_fixed(5000) 返回值:", approve_budget_fixed(5000))
    current_user["role"] = "member"
    try:
        approve_budget_fixed(5000)
    except PermissionError as exc:
        print("题 06 修正版非管理员仍被拒绝:", type(exc).__name__, exc)


if __name__ == "__main__":
    case_01_missing_kwargs()
    case_02_dropped_return_value()
    case_03_not_unpacked()
    case_04_three_layer_missing_return()
    case_05_missing_wraps()
    case_06_permission_missing_return()

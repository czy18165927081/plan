# -*- coding: utf-8 -*-
"""D5-3 functools.wraps：保留原函数元信息、签名与自定义属性。

6 个案例的真实运行输出见 wraps_meta.out。
"""

import functools
import inspect
import time


def raw_plain(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


def raw_wrapped(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


def transfer(amount: int, *, note: str = "无") -> bool:
    """转账：amount 为正数时返回 True。"""
    return amount > 0


transfer.retries = 3
plain_transfer = raw_plain(transfer)
wrapped_transfer = raw_wrapped(transfer)


def timed_with_wraps(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  [timed] {func.__name__} 耗时 {elapsed:.4f} 秒")
        return result

    return wrapper


@timed_with_wraps
def multiply(a, b=1):
    """返回 a * b。"""
    return a * b


def add_brackets(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"[{func(*args, **kwargs)}]"

    return wrapper


def add_stars(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"*{func(*args, **kwargs)}*"

    return wrapper


@add_brackets
@add_stars
def headline(text, *, punctuation="!"):
    """给标题加装饰。"""
    return text + punctuation


def record_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"  [record_call] {func.__name__} 返回 {result!r}")
        return result

    return wrapper


class Counter:
    def __init__(self):
        self.value = 0

    @record_call
    def increase(self, step=1):
        """增加 step 并返回新值。"""
        self.value += step
        return self.value


def main():
    print("=== 案例 1：不写 @wraps 与写 @wraps 的元信息对照 ===")
    print("  plain_transfer:", plain_transfer.__name__, "/", repr(plain_transfer.__doc__))
    print("  wrapped_transfer:", wrapped_transfer.__name__, "/", repr(wrapped_transfer.__doc__))
    print("  wrapped_transfer.__wrapped__ is transfer:", wrapped_transfer.__wrapped__ is transfer)
    print("  transfer(10) ->", transfer(10))
    print("  WRAPPER_ASSIGNMENTS =", functools.WRAPPER_ASSIGNMENTS)
    print("  WRAPPER_UPDATES =", functools.WRAPPER_UPDATES)

    print("=== 案例 2：inspect.signature 跟随 __wrapped__ ===")
    print("  plain_transfer 签名:", inspect.signature(plain_transfer))
    print("  wrapped_transfer 签名:", inspect.signature(wrapped_transfer))
    print("  transfer 原签名:", inspect.signature(transfer))

    print("=== 案例 3：注解与自定义属性（__dict__）保留 ===")
    print("  transfer.__annotations__:", transfer.__annotations__)
    print("  wrapped_transfer.__annotations__:", wrapped_transfer.__annotations__)
    print("  wrapped_transfer.retries:", wrapped_transfer.retries)

    print("=== 案例 4：通用计时装饰器 + @wraps，元信息与返回值都在 ===")
    print("  multiply(6, 7) ->", multiply(6, 7))
    print("  multiply.__name__ / __doc__:", multiply.__name__, "/", repr(multiply.__doc__))

    print("=== 案例 5：多个装饰器叠放，各层都使用 @wraps ===")
    print("  headline('D5') ->", headline("D5"))
    print("  headline.__name__ / __doc__:", headline.__name__, "/", repr(headline.__doc__))
    print("  绕过两层直接调用原函数:", headline.__wrapped__.__wrapped__("D5"))

    print("=== 案例 6：装饰实例方法也保留元信息与签名 ===")
    counter = Counter()
    print("  counter.increase(2) ->", counter.increase(2))
    print("  counter.increase(step=3) ->", counter.increase(step=3))
    print("  Counter.increase.__name__ / __doc__:", Counter.increase.__name__, "/", repr(Counter.increase.__doc__))
    print("  inspect.signature(Counter.increase):", inspect.signature(Counter.increase))


if __name__ == "__main__":
    main()

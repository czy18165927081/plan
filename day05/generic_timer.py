# -*- coding: utf-8 -*-
"""D5-1 通用计时装饰器：接收任意参数，并把原函数返回值交还调用方。

6 个案例的真实运行输出见 generic_timer.out。
"""

import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  计时：{func.__name__} 耗时 {elapsed:.4f} 秒")
        return result

    return wrapper


@timer
def warm_up():
    print("  warm_up：开始执行")
    time.sleep(0.02)
    print("  warm_up：执行完毕")


@timer
def add(a, b):
    return a + b


@timer
def describe(name, count, *, mode="timer"):
    return f"{name} 共 {count} 项（模式：{mode}）"


@timer
def make_summary(numbers):
    return {"count": len(numbers), "sum": sum(numbers)}


def multiply(a, b):
    """返回 a * b。"""
    return a * b


def main():
    print("=== 案例 1：无参无返回（D4 的调用方式仍可用） ===")
    warm_up()

    print("=== 案例 2：位置参数 + 获取返回值 ===")
    print("  add(2, 3) ->", add(2, 3))

    print("=== 案例 3：关键字参数 + 返回值 ===")
    print("  add(b=10, a=4) ->", add(b=10, a=4))

    print("=== 案例 4：位置参数与关键字参数混合 ===")
    print("  describe('D5', 6, mode='混合调用') ->", describe("D5", 6, mode="混合调用"))

    print("=== 案例 5：返回容器对象，返回值原样交还 ===")
    print("  make_summary([1, 2, 3, 4]) ->", make_summary([1, 2, 3, 4]))

    print("=== 案例 6：元信息仍丢失（D5-3 用 functools.wraps 修复） ===")
    original = multiply
    timed_multiply = timer(multiply)
    print("  原始函数:", original.__name__, "/", repr(original.__doc__))
    print("  包装之后:", timed_multiply.__name__, "/", timed_multiply.__doc__)
    print("  timed_multiply(3, 4) ->", timed_multiply(3, 4))
    print("  包装后 __name__ 是否仍为 multiply:", timed_multiply.__name__ == "multiply")


if __name__ == "__main__":
    main()

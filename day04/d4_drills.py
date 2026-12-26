# -*- coding: utf-8 -*-
"""D4-5 综合练习与 Debug（6 题，真实运行输出见 d4_drills.out）。

题 01–05 给出错误版复现与 D4 范围内的修正版；题 06 只观察 D5 才处理的限制。
"""

import time


def case_01_missing_return_wrapper():
    """题 01：装饰器函数漏写 return wrapper，函数名被绑定成 None。"""
    def timer_bad(func):
        def wrapper():
            print("  题 01 错误版包装体执行")
            func()
        # 漏写 return wrapper

    def work():
        print("  题 01 原函数执行")

    broken = timer_bad(work)
    print("题 01 错误版装饰后的值:", broken)
    try:
        broken()
    except TypeError as exc:
        print("题 01 错误版调用:", type(exc).__name__, exc)

    def timer_good(func):
        def wrapper():
            print("  题 01 修正版包装体执行")
            func()

        return wrapper

    fixed = timer_good(work)
    print("题 01 修正版调用:")
    fixed()


def case_02_return_wrapper_call():
    """题 02：误写 return wrapper()，装饰阶段就执行包装体，函数名变成 None。"""
    def timer_bad(func):
        def wrapper():
            print("  题 02 错误版包装体执行")
            func()

        return wrapper()

    def work():
        print("  题 02 原函数执行")

    print("题 02 开始装饰（还没有手动调用）")
    broken = timer_bad(work)
    print("题 02 错误版装饰后的值:", broken)
    try:
        broken()
    except TypeError as exc:
        print("题 02 错误版调用:", type(exc).__name__, exc)

    def timer_good(func):
        def wrapper():
            print("  题 02 修正版包装体执行")
            func()

        return wrapper

    fixed = timer_good(work)
    print("题 02 修正版调用:")
    fixed()


def case_03_missing_call_parentheses():
    """题 03：wrapper 里只写了 func，没有加括号调用，原函数不会执行。"""
    def timer_bad(func):
        def wrapper():
            func
            print("  题 03 错误版包装体执行完毕")

        return wrapper

    @timer_bad
    def work_bad():
        print("  题 03 原函数 work_bad 执行")

    print("题 03 错误版调用:")
    work_bad()

    def timer_good(func):
        def wrapper():
            func()
            print("  题 03 修正版：包装体检测到原函数已执行")

        return wrapper

    @timer_good
    def work_fixed():
        print("  题 03 原函数 work_fixed 执行")

    print("题 03 修正版调用:")
    work_fixed()


def case_04_missing_parentheses_on_perf_counter():
    """题 04：start 漏了调用括号，拿到的是内置函数本身，相减抛 TypeError。"""
    def timer_bad(func):
        def wrapper():
            start = time.perf_counter  # 漏了 ()
            end = time.perf_counter()
            func()
            elapsed = end - start
            print("  题 04 错误版耗时:", elapsed)

        return wrapper

    @timer_bad
    def work():
        time.sleep(0.01)
        print("  题 04 原函数执行")

    print("题 04 错误版调用:")
    try:
        work()
    except TypeError as exc:
        print("题 04 错误版异常:", type(exc).__name__, exc)

    def timer_good(func):
        def wrapper():
            start = time.perf_counter()
            func()
            end = time.perf_counter()
            print(f"  题 04 修正版耗时 {end - start:.4f} 秒")

        return wrapper

    @timer_good
    def work_fixed():
        time.sleep(0.01)
        print("  题 04 原函数 work_fixed 执行")

    print("题 04 修正版调用:")
    work_fixed()


def case_05_reversed_subtraction():
    """题 05：起止顺序取反写成 start - end，耗时变成负数。"""
    def timer_bad(func):
        def wrapper():
            start = time.perf_counter()
            func()
            end = time.perf_counter()
            elapsed = start - end
            print(f"  题 05 错误版 elapsed = {elapsed:.6f} 秒")
            print("  题 05 错误版 elapsed 为负数:", elapsed < 0)

        return wrapper

    @timer_bad
    def work_bad():
        time.sleep(0.02)
        print("  题 05 原函数 work_bad 执行")

    print("题 05 错误版调用:")
    work_bad()

    def timer_good(func):
        def wrapper():
            start = time.perf_counter()
            func()
            end = time.perf_counter()
            elapsed = end - start
            print(f"  题 05 修正版 elapsed = {elapsed:.6f} 秒")
            print("  题 05 修正版 elapsed 为正数:", elapsed > 0)

        return wrapper

    @timer_good
    def work_fixed():
        time.sleep(0.02)
        print("  题 05 原函数 work_fixed 执行")

    print("题 05 修正版调用:")
    work_fixed()


def case_06_known_limits_observe_only():
    """题 06（观察）：基础版 wrapper 丢弃原函数返回值，也不能接收参数；D5 处理。"""
    def timer_bad(func):
        def wrapper():
            func()

        return wrapper

    @timer_bad
    def total():
        return 1 + 2

    @timer_bad
    def add(a, b):
        return a + b

    print("题 06 未被包装的 total 应返回 3；被包装后调用 total() 收到:", total())
    try:
        add(1, 2)
    except TypeError as exc:
        print("题 06 被包装后调用 add(1, 2):", type(exc).__name__, exc)
    print("题 06 D4 不修：返回值转发与参数转发均登记为 D5 目标")


if __name__ == "__main__":
    case_01_missing_return_wrapper()
    case_02_return_wrapper_call()
    case_03_missing_call_parentheses()
    case_04_missing_parentheses_on_perf_counter()
    case_05_reversed_subtraction()
    case_06_known_limits_observe_only()

# -*- coding: utf-8 -*-
"""D4-5 基础计时装饰器：无参、无返回值版本（6 例，真实运行输出见 timer_decorator.out）。

耗时数值受机器调度影响会波动；只校验输出结构与各次耗时下限。
"""

import time


def timer(func):
    """基础计时装饰器：接收无参函数 func，返回包装后的新函数。"""
    def wrapper():
        start = time.perf_counter()
        func()
        elapsed = time.perf_counter() - start
        print(f"  计时：{func.__name__} 耗时 {elapsed:.4f} 秒")

    return wrapper


def case_01_bare_timing():
    """案例 1：不用装饰器，先裸写一次 perf_counter 计时。"""
    start = time.perf_counter()
    time.sleep(0.05)
    elapsed = time.perf_counter() - start
    print(f"案例 1 裸计时 sleep(0.05) 耗时: {elapsed:.4f} 秒")
    print("案例 1 耗时不低于 0.04 秒:", elapsed >= 0.04)
    if elapsed < 0.04:
        raise AssertionError("裸计时耗时低于下限")


def case_02_at_timer():
    """案例 2：用 @timer 装饰一个无参函数。"""
    @timer
    def short_task():
        time.sleep(0.03)
        print("  原函数 short_task 执行完毕")

    print("案例 2 调用被 @timer 装饰的函数:")
    short_task()


def case_03_manual_vs_sugar():
    """案例 3：手动 timed_manual = timer(manual_task) 与 @timer 对照。"""
    def manual_task():
        time.sleep(0.01)
        print("  手动版任务执行")

    timed_manual = timer(manual_task)
    print("案例 3 手动包装后与原函数是否同一对象:", timed_manual is manual_task)

    @timer
    def sugar_task():
        time.sleep(0.01)
        print("  语法糖版任务执行")

    print("案例 3 调用手动包装:")
    timed_manual()
    print("案例 3 调用 @timer 版本:")
    sugar_task()


def case_04_two_functions_timed_separately():
    """案例 4：两个函数各自被 @timer 装饰，各自保留原函数并计时。"""
    @timer
    def task_a():
        time.sleep(0.02)
        print("  任务 A 完成")

    @timer
    def task_b():
        time.sleep(0.04)
        print("  任务 B 完成")

    print("案例 4 两个函数各自被装饰:")
    task_a()
    task_b()
    print("案例 4 task_a 包装名:", task_a.__name__,
          "| 闭包中保留的原函数名:", task_a.__closure__[0].cell_contents.__name__)
    print("案例 4 task_b 包装名:", task_b.__name__,
          "| 闭包中保留的原函数名:", task_b.__closure__[0].cell_contents.__name__)


def case_05_return_value_is_lost():
    """案例 5（限制）：基础版 wrapper 没有 return func()，调用方拿不到原函数返回值。"""
    def raw_compute_total():
        return sum(range(1001))

    @timer
    def compute_total():
        return sum(range(1001))

    result = compute_total()
    print("案例 5 未装饰时原函数应返回:", raw_compute_total())
    print("案例 5 被 @timer 包装后调用方收到:", result)
    print("案例 5 收到的类型:", type(result).__name__)


def case_06_arguments_not_forwarded():
    """案例 6（限制）：基础版 wrapper 不接收参数，装饰带参函数后调用会报 TypeError。"""
    @timer
    def add(a, b):
        return a + b

    try:
        add(1, 2)
    except TypeError as exc:
        print("案例 6 调用带参函数失败:", type(exc).__name__, exc)
    print("案例 6 闭包中原函数的参数个数:", add.__closure__[0].cell_contents.__code__.co_argcount)


if __name__ == "__main__":
    case_01_bare_timing()
    case_02_at_timer()
    case_03_manual_vs_sugar()
    case_04_two_functions_timed_separately()
    case_05_return_value_is_lost()
    case_06_arguments_not_forwarded()

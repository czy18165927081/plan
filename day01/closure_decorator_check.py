"""D1-4 闭包与装饰器基础检查（最简诊断版）。

包含：make_multiplier、make_counter、simple_timer 函数写法与 @simple_timer 语法糖。
说明：functools.wraps 属 D5 正式学习内容，今天仅作认知，不在本文件使用。
"""

import time


def make_multiplier(n):
    """返回一个把入参乘以 n 的内层函数（闭包）。"""
    def multiply(x):
        return x * n
    return multiply


def make_counter():
    """返回一个带状态的计数函数（最简诊断版）。"""
    count = 0

    def next_count():
        nonlocal count
        count += 1
        return count

    return next_count


def simple_timer(func):
    """最简计时装饰器：打印执行耗时并返回原函数结果。"""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} 耗时 {elapsed:.6f}s")
        return result
    return wrapper


def slow_add(a, b):
    """被装饰的目标函数。"""
    return a + b


# @simple_timer 等价于：slow_add = simple_timer(slow_add)
# 执行顺序：① 先定义原函数 slow_add ② 定义时立即调用 simple_timer(slow_add)
#          ③ 把返回的 wrapper 重新绑定给 slow_add ④ 之后调用 slow_add 实际执行 wrapper
@simple_timer
def decorated_add(a, b):
    """使用 @ 语法糖装饰的目标函数。"""
    return a + b


if __name__ == "__main__":
    print("== 闭包 ==")
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print("double(5) =", double(5), "triple(5) =", triple(5))

    counter_a = make_counter()
    counter_b = make_counter()
    print("counter_a:", counter_a(), counter_a(), counter_a())
    print("counter_b:", counter_b(), counter_b())

    print("== 装饰器两种写法 ==")
    manual = simple_timer(slow_add)
    print("函数写法结果:", manual(3, 4))
    print("语法糖写法结果:", decorated_add(3, 4))

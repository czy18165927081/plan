# -*- coding: utf-8 -*-
"""D5-4 @log_calls：记录每次调用的参数、返回值，并保留原函数元信息。

6 个案例的真实运行输出见 log_decorator.out。
异常向上冒，由调用方处理；本装饰器不吞异常，异常日志留到 D6。
"""

import functools
import inspect


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[log_calls] 调用 {func.__name__}(args={args!r}, kwargs={kwargs!r})")
        result = func(*args, **kwargs)
        print(f"[log_calls] 返回 {func.__name__} -> {result!r}")
        return result

    return wrapper


@log_calls
def add(a, b):
    return a + b


@log_calls
def register(name, age, *, active=True):
    """登记一个演示用户，返回资料字典。"""
    return {"name": name, "age": age, "active": active}


@log_calls
def notify(message):
    print(f"  通知内容：{message}")


@log_calls
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


def main():
    print("=== 案例 1：位置参数与返回值 ===")
    print("  add(2, 3) ->", add(2, 3))

    print("=== 案例 2：关键字参数（kwargs 字典按传入顺序打印） ===")
    print("  add(b=10, a=4) ->", add(b=10, a=4))

    print("=== 案例 3：位置参数 + 关键字参数 + 字典返回值 ===")
    print("  register('小明', 20, active=False) ->", register("小明", 20, active=False))

    print("=== 案例 4：原函数返回 None 也会如实打印 ===")
    print("  notify('记得交作业') ->", notify("记得交作业"))

    print("=== 案例 5：@wraps 保住名称、文档与签名 ===")
    print("  register.__name__ / __doc__:", register.__name__, "/", repr(register.__doc__))
    print("  inspect.signature(register):", inspect.signature(register))
    print("  register.__wrapped__ 是否存在:", hasattr(register, "__wrapped__"))

    print("=== 案例 6：异常向上冒，不伪装成“返回 None” ===")
    print("  divide(6, 2) ->", divide(6, 2))
    try:
        divide(6, 0)
    except ZeroDivisionError as exc:
        print("  调用方捕获:", type(exc).__name__, str(exc))


if __name__ == "__main__":
    main()

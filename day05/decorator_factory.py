# -*- coding: utf-8 -*-
"""D5-2 装饰器工厂：外围函数先接收配置，再返回真正的装饰器。

6 个案例的真实运行输出见 decorator_factory.out。
"""


def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def say_hi():
    print("  你好")


@repeat(3)
def add(a, b):
    print(f"  执行 add({a}, {b})")
    return a + b


@repeat(2)
def join3(a, b, c="C"):
    print(f"  执行 join3({a!r}, {b!r}, c={c!r})")
    return f"{a}-{b}-{c}"


@repeat(1)
def once():
    print("  执行 once")
    return "被调用 1 次"


@repeat(0)
def never():
    print("  这行不应出现")


def main():
    print("=== 案例 1：无参无返回，重复 3 次 ===")
    print("  返回值:", say_hi())

    print("=== 案例 2：带位置参数与返回值，重复 3 次 ===")
    print("  最终返回:", add(2, 3))

    print("=== 案例 3：默认参数与关键字参数照样转发，重复 2 次 ===")
    print("  最终返回:", join3("D5", "装饰器", c="工厂"))

    print("=== 案例 4：边界 times=1 与 times=0 ===")
    print("  once() ->", once())
    print("  never() ->", never())

    print("=== 案例 5：同一份配置可复用到多个函数 ===")
    twice = repeat(2)

    def task_a():
        print("  task_a 执行")
        return "A"

    def task_b(label):
        print(f"  task_b 执行：{label}")
        return f"B-{label}"

    a2 = twice(task_a)
    b2 = twice(task_b)
    print("  a2() ->", a2())
    print("  b2('复用') ->", b2("复用"))

    print("=== 案例 6：工厂先配置、再装饰；元信息仍待 D5-3 修复 ===")
    print("  repeat(2) 返回的是:", repeat(2).__name__)

    def ping():
        print("  ping 执行")

    ping2 = twice(ping)
    ping2()
    print("  ping2.__name__:", ping2.__name__, "| ping.__name__:", ping.__name__)


if __name__ == "__main__":
    main()

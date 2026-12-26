# -*- coding: utf-8 -*-
"""D4-1 函数对象：函数名是绑定，函数对象是值（6 例，真实运行输出见 functions_as_objects.out）。"""


def case_01_def_binds_name():
    """案例 1：def 把函数名绑定到函数对象上。"""
    def greet():
        print("你好，我是函数对象")

    print("案例 1 类型:", type(greet).__name__)
    print("案例 1 加括号调用:")
    greet()


def case_02_alias_same_object():
    """案例 2：给函数对象再起一个名字，两个名字指向同一对象。"""
    def greet():
        print("你好，我是函数对象")

    alias = greet
    print("案例 2 是否同一对象:", greet is alias)
    print("案例 2 id 是否相同:", id(greet) == id(alias))
    print("案例 2 通过别名调用:")
    alias()


def case_03_name_vs_call():
    """案例 3：不加括号得到函数对象，加括号得到调用结果。"""
    def make_greeting():
        return "你好"

    value = make_greeting()
    print("案例 3 不加括号的类型:", type(make_greeting).__name__)
    print("案例 3 调用结果的类型:", type(value).__name__)
    print("案例 3 调用结果:", value)


def case_04_function_as_argument():
    """案例 4：把函数对象作为实参传给另一个函数（不加括号）。"""
    def greet():
        print("你好，我是函数对象")

    def run(action):
        print("案例 4 收到函数对象:", action.__name__)
        action()

    run(greet)


def case_05_function_in_containers():
    """案例 5：函数对象可以存进列表与字典，取出后再调用。"""
    def add_one(n):
        return n + 1

    def double(n):
        return n * 2

    operations = [add_one, double]
    lookup = {"加一": add_one, "翻倍": double}
    print("案例 5 列表调用:", [op(5) for op in operations])
    print("案例 5 字典调用:", lookup["加一"](10), lookup["翻倍"](10))
    print("案例 5 字典里的对象是函数本身:", lookup["翻倍"] is double)


def case_06_function_as_return_value():
    """案例 6：把已有的函数对象返回出去（下一站将学工厂函数每次产生新函数）。"""
    def add_one(n):
        return n + 1

    def double(n):
        return n * 2

    def choose_operation(name):
        if name == "double":
            return double
        return add_one

    chosen = choose_operation("double")
    print("案例 6 返回的是函数对象:", type(chosen).__name__)
    print("案例 6 调用返回函数:", chosen(7))


if __name__ == "__main__":
    case_01_def_binds_name()
    case_02_alias_same_object()
    case_03_name_vs_call()
    case_04_function_as_argument()
    case_05_function_in_containers()
    case_06_function_as_return_value()

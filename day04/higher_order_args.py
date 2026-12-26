# -*- coding: utf-8 -*-
"""D4-2 函数作为参数：把动作传进函数（6 例，真实运行输出见 higher_order_args.out）。"""


def case_01_sorted_named_key():
    """案例 1：把命名函数交给 sorted 的 key 参数。"""
    def last_char(word):
        return word[-1]

    words = ["banana", "apple", "cherry", "fig"]
    print("案例 1 words:", words)
    print("案例 1 按末字母排序:", sorted(words, key=last_char))
    print("案例 1 last_char 仍可单独调用:", last_char("pear"))


def case_02_sorted_lambda_key():
    """案例 2：把 lambda 交给 sorted 的 key 参数。"""
    words = ["kiwi", "strawberry", "fig", "banana"]
    print("案例 2 lambda 按长度排序:", sorted(words, key=lambda w: len(w)))
    print("案例 2 lambda 降序:", sorted(words, key=lambda w: len(w), reverse=True))


def case_03_apply_twice():
    """案例 3：自定义高阶函数 apply_twice，把函数调用两次。"""
    def apply_twice(func, value):
        return func(func(value))

    def add_three(n):
        return n + 3

    print("案例 3 传命名函数:", apply_twice(add_three, 10))
    print("案例 3 传 lambda:", apply_twice(lambda n: n * 2, 10))


def case_04_for_each_callback():
    """案例 4：for_each 遍历列表，对每个元素回调一次 action。"""
    def for_each(items, action):
        for item in items:
            action(item)

    def report(item):
        print(f"  处理 {item}，平方为 {item * item}")

    print("案例 4 开始处理")
    for_each([1, 2, 3], report)
    print("案例 4 结束处理")


def case_05_name_vs_call_result():
    """案例 5：传函数名与传函数调用结果完全不同。"""
    def shout(text):
        return text.upper() + "!"

    def call_with_d4(callback):
        return callback("d4")

    print("案例 5 传函数名:", call_with_d4(shout))
    print("案例 5 传函数名的类型:", type(shout).__name__)
    print("案例 5 调用结果:", shout("hello"))
    try:
        call_with_d4(shout("hello"))
    except TypeError as exc:
        print("案例 5 误传调用结果:", type(exc).__name__, exc)


def case_06_function_from_dict_as_arg():
    """案例 6：从字典取出函数对象，再把它作为实参传出去。"""
    def plus_one(n):
        return n + 1

    def square(n):
        return n * n

    def apply_twice(func, value):
        return func(func(value))

    strategies = {"加一": plus_one, "平方": square}
    chosen = strategies["平方"]
    print("案例 6 取出的对象是函数本身:", chosen is square)
    print("案例 6 再作为实参传给 apply_twice:", apply_twice(chosen, 3))


if __name__ == "__main__":
    case_01_sorted_named_key()
    case_02_sorted_lambda_key()
    case_03_apply_twice()
    case_04_for_each_callback()
    case_05_name_vs_call_result()
    case_06_function_from_dict_as_arg()

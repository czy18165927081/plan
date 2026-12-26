# -*- coding: utf-8 -*-
"""D4-3 函数作为返回值：工厂函数与闭包（6 例，真实运行输出见 higher_order_return.out）。"""


def make_multiplier(n):
    """返回一个“每次乘以 n”的函数。n 被内层函数捕获为闭包变量。"""
    def multiply(x):
        return x * n

    return multiply


def case_01_make_greeter():
    """案例 1：工厂函数接收配置，返回定制好的函数对象。"""
    def make_greeter(prefix):
        def greet(name):
            return f"{prefix}，{name}！"

        return greet

    hello = make_greeter("你好")
    print("案例 1 调用工厂返回的类型:", type(hello).__name__)
    print("案例 1 调用返回的函数:", hello("同学"))


def case_02_return_inner_vs_call_it():
    """案例 2：return inner 交回函数对象；return inner() 交回调用结果。"""
    def outer_return_function():
        def inner():
            return "我是内层函数的返回值"

        return inner

    def outer_return_result():
        def inner():
            return "我是内层函数的返回值"

        return inner()

    print("案例 2 return inner 得到:", type(outer_return_function()).__name__)
    print("案例 2 return inner() 得到:", type(outer_return_result()).__name__)
    print("案例 2 return inner() 的内容:", outer_return_result())
    print("案例 2 再调用一次 return inner 的结果:", outer_return_function()())


def case_03_make_multiplier():
    """案例 3：带配置的工厂函数 make_multiplier。"""
    times3 = make_multiplier(3)
    times10 = make_multiplier(10)
    print("案例 3 乘以 3:", times3(7))
    print("案例 3 乘以 10:", times10(7))


def case_04_factory_calls_are_independent():
    """案例 4：每次调用工厂都创建新的函数对象与新的闭包单元。"""
    times2_a = make_multiplier(2)
    times2_b = make_multiplier(2)
    print("案例 4 两次工厂结果是否同一对象:", times2_a is times2_b)
    print("案例 4 各自调用:", times2_a(5), times2_b(8))
    cells_a = tuple(cell.cell_contents for cell in times2_a.__closure__)
    cells_b = tuple(cell.cell_contents for cell in times2_b.__closure__)
    print("案例 4 各自捕获的配置:", cells_a, cells_b)


def case_05_lambda_factory():
    """案例 5：lambda 工厂返回一个 lambda 函数对象。"""
    def make_adder(n):
        return lambda x: x + n

    add5 = make_adder(5)
    add20 = make_adder(20)
    print("案例 5 lambda 工厂返回的类型:", type(add5).__name__)
    print("案例 5 两个加法器:", add5(3), add20(3))


def case_06_store_factory_results():
    """案例 6：工厂返回的函数被保存进列表，稍后再调用时仍带着各自的配置。"""
    def make_tagged_formatter(tag):
        def format_text(text):
            return f"[{tag}] {text}"

        return format_text

    formatters = [make_tagged_formatter("提示"), make_tagged_formatter("警告")]
    formatters.append(make_tagged_formatter("完成"))
    print("案例 6 保存后再调用:", [fmt("任务已处理") for fmt in formatters])


if __name__ == "__main__":
    case_01_make_greeter()
    case_02_return_inner_vs_call_it()
    case_03_make_multiplier()
    case_04_factory_calls_are_independent()
    case_05_lambda_factory()
    case_06_store_factory_results()

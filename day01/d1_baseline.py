"""D1-1 能力诊断基线脚本（代码题部分）。

用法：先不看资料、不用 AI，对每道题手写预测输出，再运行本脚本核对；
错因分类：概念不懂 / 写不出 / 能写但解释不清。

边界：本文件由 AI 代做，仅提供可运行题面与真实运行输出；
个人自评表、错因归类与独立初测结论须由本人填写，AI 不代判。
"""

GLOBAL_VALUE = 100
counter = 0


def q01_return_vs_print():
    """题 1：return 与 print 的区别。"""
    def f():
        print("A")
        return "B"

    result = f()
    print("q01:", result)


def q02_positional_keyword_default():
    """题 2：位置参数、关键字参数、默认值参数。"""
    def f(a, b=10):
        return a + b

    print("q02:", f(1, 2), f(1), f(b=3, a=4))


def q03_default_eval_time():
    """题 3：默认值参数何时求值（定义时 vs 调用时）。"""
    x = 1

    def f(v=x):
        return v

    x = 2
    print("q03:", f(), x)


def q04_mutable_default_trap():
    """题 4：可变默认参数陷阱。"""
    def append_item(item, bucket=[]):
        bucket.append(item)
        return bucket

    first = append_item(1)
    second = append_item(2)
    print("q04:", first, second, first is second)


def q05_args():
    """题 5：*args 接收什么。"""
    def sum_all(*args):
        return sum(args), type(args).__name__

    print("q05:", sum_all(1, 2, 3))


def q06_kwargs():
    """题 6：**kwargs 接收什么。"""
    def show_info(**kwargs):
        return kwargs, type(kwargs).__name__

    print("q06:", show_info(name="蔡", age=20))


def q07_unpack_call():
    """题 7：调用侧 *列表 / **字典 解包。"""
    def f(a, b, c=0):
        return a, b, c

    args = [1, 2]
    kwargs = {"c": 3}
    print("q07:", f(*args, **kwargs))


def q08_read_global():
    """题 8：函数内只读全局变量。"""
    def read_it():
        return GLOBAL_VALUE

    print("q08:", read_it())


def q09_assign_local():
    """题 9：函数内赋值创建局部变量。"""
    value = "global"

    def shadow():
        value = "local"
        return value

    print("q09:", shadow(), value)


def q10_global_keyword():
    """题 10：用 global 修改全局变量。"""
    def bump():
        global counter
        counter += 1
        return counter

    print("q10:", bump(), bump(), counter)


def q11_unbound_local():
    """题 11：函数内先使用后赋值触发 UnboundLocalError。"""
    value = "global"

    def bad():
        print("before assign:", value)
        value = "local"
        return value

    try:
        bad()
    except UnboundLocalError as exc:
        print("q11:", type(exc).__name__, exc)


def q12_closure_and_decorator():
    """题 12：闭包与最简装饰器认知（12a 闭包 / 12b 装饰器）。"""
    def make_multiplier(n):
        def multiply(x):
            return x * n
        return multiply

    double = make_multiplier(2)
    print("q12a:", double(5), double(7))

    def simple_timer(func):
        def wrapper(*args, **kwargs):
            print("timer: before")
            result = func(*args, **kwargs)
            print("timer: after")
            return result
        return wrapper

    @simple_timer
    def add(a, b):
        return a + b

    print("q12b:", add(3, 4))


if __name__ == "__main__":
    for question in (
        q01_return_vs_print,
        q02_positional_keyword_default,
        q03_default_eval_time,
        q04_mutable_default_trap,
        q05_args,
        q06_kwargs,
        q07_unpack_call,
        q08_read_global,
        q09_assign_local,
        q10_global_keyword,
        q11_unbound_local,
        q12_closure_and_decorator,
    ):
        question()

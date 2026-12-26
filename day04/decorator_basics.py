# -*- coding: utf-8 -*-
"""D4-4 装饰器本质与 @ 语法（6 例，真实运行输出见 decorator_basics.out）。"""


def case_01_manual_wrapping():
    """案例 1：手动调用 with_banner(work)，得到包装后的新函数。"""
    def with_banner(func):
        def wrapper():
            print("  === 开始 ===")
            func()
            print("  === 结束 ===")

        return wrapper

    def work():
        print("  执行任务")

    wrapped = with_banner(work)
    print("案例 1 手动包装后调用:")
    wrapped()


def case_02_at_syntax_sugar():
    """案例 2：@with_banner 是 func = with_banner(func) 的语法糖。"""
    def with_banner(func):
        def wrapper():
            print("  === 开始 ===")
            func()
            print("  === 结束 ===")

        return wrapper

    @with_banner
    def report():
        print("  生成周报")

    print("案例 2 @语法糖调用:")
    report()


def case_03_name_rebound_not_original_changed():
    """案例 3：原函数对象没有被修改，只是函数名被重新绑定到包装函数。"""
    def with_banner(func):
        def wrapper():
            print("  === 开始 ===")
            func()
            print("  === 结束 ===")

        return wrapper

    def say_hello():
        print("  你好")

    original = say_hello
    say_hello = with_banner(say_hello)
    print("案例 3 装饰后名字是否仍指向原函数对象:", say_hello is original)
    print("案例 3 原函数对象仍可独立调用:")
    original()
    print("案例 3 包装后的名字调用:")
    say_hello()


def case_04_decoration_time_vs_call_time():
    """案例 4：装饰阶段在 def 执行时发生一次；包装体在每次调用时运行。"""
    def register(func):
        print(f"案例 4 装饰阶段：收到函数 {func.__name__}")

        def wrapper():
            print("案例 4 调用阶段：进入 wrapper")
            func()
            print("案例 4 调用阶段：离开 wrapper")

        return wrapper

    print("案例 4 定义被装饰函数之前")

    @register
    def task():
        print("案例 4 原函数 task 正在执行")

    print("案例 4 定义被装饰函数之后，尚未调用")
    task()
    task()


def case_05_closure_keeps_original_function():
    """案例 5：wrapper 通过闭包保留原函数对象；__name__ 变成了 wrapper。"""
    def with_finish(func):
        def wrapper():
            func()
            print("  [完成]")

        return wrapper

    def save_file():
        print("  保存文件")

    original = save_file
    save_file = with_finish(save_file)
    print("案例 5 co_freevars:", save_file.__code__.co_freevars)
    cell = save_file.__closure__[0]
    print("案例 5 闭包中保存的是原函数对象:", cell.cell_contents is original)
    print("案例 5 包装函数的名字:", save_file.__name__)
    print("案例 5 原函数的名字:", original.__name__)
    print("案例 5 调用包装函数:")
    save_file()


def case_06_wrapper_runs_every_call():
    """案例 6：每调用一次被装饰后的函数名，wrapper 与原函数都各执行一次。"""
    entered = []

    def with_log(func):
        def wrapper():
            entered.append("wrapper")
            print("  进入包装函数")
            func()

        return wrapper

    @with_log
    def ping():
        print("  原函数 ping 执行")

    print("案例 6 第一次调用:")
    ping()
    print("案例 6 第二次调用:")
    ping()
    print("案例 6 wrapper 进入次数:", len(entered))


if __name__ == "__main__":
    case_01_manual_wrapping()
    case_02_at_syntax_sugar()
    case_03_name_rebound_not_original_changed()
    case_04_decoration_time_vs_call_time()
    case_05_closure_keeps_original_function()
    case_06_wrapper_runs_every_call()

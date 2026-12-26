# -*- coding: utf-8 -*-
"""D3-2 闭包三要素与自由变量（6 例，真实运行输出见 closure_basics.out）。"""

NAME = "Global"


def case_01_closure_basics():
    """案例 1：闭包三要素——嵌套函数 + 引用外层变量 + 外层返回内层。"""
    def outer(x):
        def inner(y):
            return x + y
        return inner

    add10 = outer(10)
    print("案例 1 闭包三要素:", add10(5))
    print("案例 1 是否有闭包单元:", add10.__closure__ is not None)


def case_02_not_a_closure():
    """案例 2：只返回函数、不引用外层变量，不是闭包。"""
    def outer():
        temp = 100
        def inner(y):
            return y + 1
        return inner

    f = outer()
    print("案例 2 返回值:", f(5))
    print("案例 2 是否有闭包单元:", f.__closure__ is not None)


def case_03_free_variable_vs_global():
    """案例 3：自由变量来自外层局部，不读模块全局同名名。"""
    def outer():
        NAME = "Enclosing"
        def inner():
            return NAME
        return inner

    f = outer()
    print("案例 3 内层返回:", f())
    print("案例 3 模块全局:", NAME)
    print("案例 3 自由变量名:", f.__code__.co_freevars)


def case_04_binding_survives_return():
    """案例 4：外层函数返回后，被引用的外层绑定仍然保留。"""
    def outer():
        count = 0
        def inner():
            nonlocal count
            count += 1
            return count
        return inner

    counter = outer()
    print("案例 4 连续调用:", counter(), counter(), counter())


def case_05_closure_cell_inspection():
    """案例 5：用 __closure__ 与 cell_contents 取证闭包变量。"""
    def outer(message):
        def inner():
            return message
        return inner

    f = outer("hello")
    print("案例 5 co_freevars:", f.__code__.co_freevars)
    print("案例 5 cell_contents:", tuple(cell.cell_contents for cell in f.__closure__))


def case_06_assign_needs_nonlocal():
    """案例 6：内层只赋值不声明 nonlocal 时，编译期判为局部名。"""
    def outer():
        value = 1
        def inner():
            value = 2
            return value
        return inner()

    try:
        print("案例 6 结果:", outer())
    except Exception as exc:
        print("案例 6 异常:", type(exc).__name__, exc)


if __name__ == "__main__":
    case_01_closure_basics()
    case_02_not_a_closure()
    case_03_free_variable_vs_global()
    case_04_binding_survives_return()
    case_05_closure_cell_inspection()
    case_06_assign_needs_nonlocal()

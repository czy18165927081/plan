# -*- coding: utf-8 -*-
"""D3-5 闭包综合练习与 Debug（8 题，真实运行输出见 closure_drills.out）。"""


def q01():
    """题 1：闭包读取外层变量。"""
    def outer(a):
        def inner(b):
            return a * b
        return inner
    f = outer(3)
    return f(4)


def q02():
    """题 2：循环里延后调用的函数共享同一绑定。"""
    fs = []
    for i in range(4):
        fs.append(lambda: i)
    return [f() for f in fs]


def q03():
    """题 3：默认参数绑定修复循环捕获。"""
    fs = []
    for i in range(4):
        fs.append(lambda i=i: i)
    return [f() for f in fs]


def q04():
    """题 4：两个计数器实例状态独立。"""
    def make():
        n = 0
        def inc():
            nonlocal n
            n += 1
            return n
        return inc
    a, b = make(), make()
    return a(), a(), b(), a()


def q05():
    """题 5：内层重绑定外层变量但漏写 nonlocal。"""
    def outer():
        n = 1
        def inner():
            n = n + 1
            return n
        return inner()
    try:
        return outer()
    except Exception as exc:
        return f"{type(exc).__name__}: {exc}"


def q06():
    """题 6：闭包捕获绑定而非数值快照。"""
    def outer():
        x = 1
        def read():
            return x
        def set_x(v):
            nonlocal x
            x = v
        return read, set_x
    read, set_x = outer()
    first = read()
    set_x(99)
    return first, read()


def q07():
    """题 7：可变默认参数在多次调用间共享。"""
    def collect(v, box=[]):
        box.append(v)
        return box
    return collect("a"), collect("b")


def q08():
    """题 8：工厂函数 + 状态保存，返回当前状态与调用次数。"""
    def make_toggle(label):
        state = False
        calls = 0
        def flip():
            nonlocal state, calls
            state = not state
            calls += 1
            return f"{label}:{state}"
        def stats():
            return calls, state
        return flip, stats
    flip, stats = make_toggle("L")
    return flip(), flip(), flip(), stats()


if __name__ == "__main__":
    for num, fn in enumerate(
        (q01, q02, q03, q04, q05, q06, q07, q08), start=1
    ):
        print(f"题 {num:02d}: {fn()}")

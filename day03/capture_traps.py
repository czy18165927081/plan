# -*- coding: utf-8 -*-
"""D3-3 变量捕获与循环陷阱（6 例，真实运行输出见 capture_traps.out）。"""


def case_01_loop_late_binding():
    """案例 1：循环中创建的函数迟绑定同一个循环变量。"""
    funcs = []
    for i in range(3):
        funcs.append(lambda: i)
    print("案例 1 循环捕获:", [f() for f in funcs])


def case_02_default_arg_binding():
    """案例 2：用默认参数在定义时把当前值绑定进函数。"""
    funcs = []
    for i in range(3):
        funcs.append(lambda i=i: i)
    print("案例 2 默认参数修复:", [f() for f in funcs])


def case_03_factory_function():
    """案例 3：用工厂函数为每次循环创建独立的外层绑定。"""
    def make_getter(value):
        def getter():
            return value
        return getter

    funcs = [make_getter(i) for i in range(3)]
    print("案例 3 工厂函数修复:", [f() for f in funcs])


def case_04_default_arg_eval_time():
    """案例 4：默认参数在定义时求值一次，可变默认参数会跨调用共享。"""
    def bad(item, bucket=[]):
        bucket.append(item)
        return bucket

    def good(item, bucket=None):
        if bucket is None:
            bucket = []
        bucket.append(item)
        return bucket

    print("案例 4 可变默认参数:", bad(1), bad(2))
    print("案例 4 None 修法:", good(1), good(2))


def case_05_capture_binding_not_snapshot():
    """案例 5：闭包捕获的是绑定本身，不是定义时的数值快照。"""
    def outer():
        value = 10
        def read():
            return value
        def bump():
            nonlocal value
            value += 1
        return read, bump

    read, bump = outer()
    print("案例 5 修改前:", read())
    bump()
    print("案例 5 修改后:", read())


def case_06_immediate_vs_deferred_call():
    """案例 6：立即调用能读到当前值，延后调用只读最终的绑定。"""
    immediate = []
    deferred = []
    for i in range(3):
        immediate.append((lambda v: v)(i))
        deferred.append(lambda: i)
    print("案例 6 立即调用:", immediate)
    print("案例 6 延后调用:", [f() for f in deferred])


if __name__ == "__main__":
    case_01_loop_late_binding()
    case_02_default_arg_binding()
    case_03_factory_function()
    case_04_default_arg_eval_time()
    case_05_capture_binding_not_snapshot()
    case_06_immediate_vs_deferred_call()

# -*- coding: utf-8 -*-
"""D2-4 嵌套函数与 nonlocal 语句练习（AI 代做执行版）。

运行：PYTHONIOENCODING=utf-8 python day02/nested_nonlocal.py
重点：Enclosing 层只读、nonlocal 改写最近外层绑定、nonlocal 与 global 的差别。
"""

g = "Global-g"


def case_enclosing_read():
    """Enclosing 层：内层只读外层名字。"""
    a = "Enclosing-a"

    def inner():
        return a

    return inner()


def case_nonlocal_counter():
    """nonlocal 改写外层绑定；返回内层函数以预告 D3 闭包。"""
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    first = inner()
    second = inner()
    return f"第 1 次={first}, 第 2 次={second}, 外层 count={count}"


def case_three_levels():
    """三层嵌套：nonlocal 可指向最近一层已存在的绑定。"""
    x = "L1-x"

    def level2():
        y = "L2-y"

        def level3():
            nonlocal x
            x = "L1-x 被 L3 修改"
            return y + " / " + x

        return level3()

    result = level2()
    return f"{result}；外层 x={x}"


def case_nonlocal_missing():
    """外层无绑定时，nonlocal 在编译期直接报 SyntaxError。"""
    code = "def f():\n    nonlocal missing\n"
    try:
        compile(code, "<demo>", "exec")
    except SyntaxError as exc:
        return f"SyntaxError: {exc.msg}"
    return "未报错（不符合预期）"


def case_global_from_nested():
    """global 跳过所有外层函数，直接改模块级 g。"""
    g = "Local-g"

    def inner():
        global g
        g = "Global-g 已被嵌套函数修改"
        return g

    inner_return = inner()
    return f"内层写后返回={inner_return}, 外层局部 g={g}"


def main():
    cases = [
        ("1 Enclosing 只读", case_enclosing_read),
        ("2 nonlocal 计数器", case_nonlocal_counter),
        ("3 三层嵌套 nonlocal", case_three_levels),
        ("4 nonlocal 外层无绑定", case_nonlocal_missing),
    ]
    for label, func in cases:
        try:
            result = str(func())
        except Exception as exc:
            result = f"{type(exc).__name__}: {exc}"
        print(f"[{label}] {result}")
    print()
    print("=== 下面执行 global 案例（会修改模块级 g） ===")
    print(f"[执行前] 模块级 g={g}")
    print(f"[5 嵌套内用 global] {case_global_from_nested()}")
    print(f"[执行后] 模块级 g={g}")


if __name__ == "__main__":
    main()

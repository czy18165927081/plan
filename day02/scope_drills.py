# -*- coding: utf-8 -*-
"""D2-5 作用域综合练习（AI 代做执行版，8 题）。

运行：PYTHONIOENCODING=utf-8 python day02/scope_drills.py
边界：predictions 为 AI 参考预测；本人预测与错题根因见 d2_corrections.md。
"""

TOP = 10
BOX = [1]


def drill_1():
    """局部遮蔽全局。"""
    x = 99
    return x


def drill_2():
    """先读后写，触发 UnboundLocalError。"""
    print(TOP)
    TOP = 20


def drill_3():
    """global 重绑定模块级 TOP。"""
    global TOP
    TOP += 1
    return TOP


def drill_4():
    """原地修改全局列表，无需 global。"""
    BOX.append(2)
    return BOX


def drill_5():
    """对全局列表重新绑定，无 global 触发异常。"""
    BOX = BOX + [3]
    return BOX


def drill_6():
    """嵌套函数读取 Enclosing 层。"""
    outer = "E"

    def inner():
        return outer

    return inner()


def drill_7():
    """nonlocal 改写最近外层绑定。"""
    n = 0

    def inner():
        nonlocal n
        n += 5

    inner()
    return n


def drill_8():
    """global 与 nonlocal 作用域不同。"""
    n = 1

    def outer():
        n = 2

        def inner():
            global TOP
            TOP += 10
            return n

        return inner()

    return f"inner 读到={outer()}, 外层 n={n}, 模块 TOP={TOP}"


def main():
    drills = [
        ("1 局部遮蔽全局", drill_1, "99"),
        ("2 先读后写", drill_2, "UnboundLocalError"),
        ("3 global 重绑定", drill_3, "11"),
        ("4 列表原地 append", drill_4, "[1, 2]"),
        ("5 列表重新绑定", drill_5, "UnboundLocalError"),
        ("6 读取 Enclosing", drill_6, "E"),
        ("7 nonlocal 改写", drill_7, "5"),
        ("8 global 与 Enclosing 并存", drill_8, "inner 读到=2, 外层 n=1, 模块 TOP=21"),
    ]
    print("编号 | AI 参考预测 | 实际结果 | 是否一致")
    print("-" * 72)
    for label, func, predict in drills:
        try:
            actual = str(func())
        except Exception as exc:
            actual = f"{type(exc).__name__}: {exc}"
        match = "一致" if actual.startswith(predict) or actual == predict else "不一致（需复核）"
        print(f"{label} | {predict} | {actual} | {match}")
    print()
    print(f"最终全局状态：TOP={TOP}, BOX={BOX}")


if __name__ == "__main__":
    main()

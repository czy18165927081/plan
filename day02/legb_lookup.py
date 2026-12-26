# -*- coding: utf-8 -*-
"""D2-2 LEGB 名字解析练习（AI 代做执行版）。

运行：PYTHONIOENCODING=utf-8 python day02/legb_lookup.py
边界：PREDICTIONS 是 AI 参考预测，不替代本人预测；本人预测与判定见 legb_notes.md。
"""

import builtins

NAME = "Global"


def run_case(label, func, ai_prediction):
    """统一执行一个案例，打印 AI 参考预测与真实结果。"""
    try:
        actual = str(func())
    except Exception as exc:
        actual = f"{type(exc).__name__}: {exc}"
    print(f"[{label}] AI 参考预测: {ai_prediction}")
    print(f"[{label}] 实际结果    : {actual}")
    print()


def case_local_shadow():
    """L 层：局部名遮蔽全局同名名。"""
    name = "Local"
    return name


def case_compile_time_local():
    """编译期静态判定：函数体内赋值使 name 成为局部名。"""
    print(name)
    name = "Local after print"


def case_enclosing():
    """E 层：内层函数读取外层函数作用域的名字。"""
    name = "Enclosing"

    def inner():
        return name

    return inner()


def case_global():
    """G 层：函数内未定义名字，直接读模块级全局。"""
    return NAME


def case_builtin():
    """B 层：四层都未定义时读内置函数 len。"""
    return len([1, 2, 3])


def case_shadow_builtin():
    """局部层遮蔽内置层：len 被局部整数覆盖。"""
    builtin_len = builtins.len  # 先取内置函数，避免编译期把 len 判为局部后提前读失败
    len = 10  # noqa: A001 - 故意演示遮蔽内置名
    try:
        return len([1, 2])  # noqa: A001
    except TypeError as exc:
        return f"TypeError: {exc}"
    finally:
        del len  # noqa: A001 - 恢复局部名，避免影响其他案例


def main():
    print("LEGB 查找顺序：Local -> Enclosing -> Global -> Builtins")
    print()
    run_case("1 L 局部遮蔽全局", case_local_shadow, "Local")
    run_case("2 编译期局部判定", case_compile_time_local, "UnboundLocalError")
    run_case("3 E 外层作用域", case_enclosing, "Enclosing")
    run_case("4 G 模块全局", case_global, "Global")
    run_case("5 B 内置函数", case_builtin, "3")
    run_case("6 局部遮蔽内置", case_shadow_builtin, "TypeError: 'int' object is not callable")


if __name__ == "__main__":
    main()

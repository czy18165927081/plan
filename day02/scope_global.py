# -*- coding: utf-8 -*-
"""D2-3 局部/全局作用域与 global 语句练习（AI 代做执行版）。

运行：PYTHONIOENCODING=utf-8 python day02/scope_global.py
重点：重绑定（需要 global）与原地修改（不需要 global）的区别。
"""

count = 0
items = ["init"]


def run_case(label, func):
    """统一执行案例并打印执行前后全局状态。"""
    before = f"count={count}, items={items}"
    try:
        result = str(func())
    except Exception as exc:
        result = f"{type(exc).__name__}: {exc}"
    after = f"count={count}, items={items}"
    print(f"[{label}]")
    print(f"  全局前: {before}")
    print(f"  函数结果/异常: {result}")
    print(f"  全局后: {after}")
    print()


def case_rebind_without_global():
    """只读取并重写全局 count，没有 global 声明。"""
    count += 1
    return count


def case_rebind_with_global():
    """用 global 声明后重绑定模块级 count。"""
    global count
    count += 1
    return count


def case_inplace_append():
    """拿到全局列表后调用 append，未对名字重新赋值。"""
    items.append("appended")
    return items


def case_rebind_list_without_global():
    """用 + 生成新列表并重新绑定名字，没有 global。"""
    items = items + ["rebound"]
    return items


def case_rebind_list_with_global():
    """用 global 声明后重绑定模块级 items。"""
    global items
    items = items + ["rebound_with_global"]
    return items


def main():
    print("=== 重绑定 vs 原地修改 ===")
    print()
    run_case("1 重绑定 count，无 global", case_rebind_without_global)
    run_case("2 重绑定 count，有 global", case_rebind_with_global)
    run_case("3 原地 append，无 global", case_inplace_append)
    run_case("4 重绑定列表，无 global", case_rebind_list_without_global)
    run_case("5 重绑定列表，有 global", case_rebind_list_with_global)


if __name__ == "__main__":
    main()

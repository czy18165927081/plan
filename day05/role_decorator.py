# -*- coding: utf-8 -*-
"""D5-5 @require_role：三层权限装饰器，先查角色，再决定是否调用原函数。

6 个案例的真实运行输出见 role_decorator.out。
演示专用：角色来自进程内字典 current_user，没有真实认证、会话或加密，不能直接用于生产。
"""

import functools
import inspect

ROLE_RANK = {"guest": 0, "member": 1, "admin": 2}
current_user = {}
audit_trail = []


def login_as(name, role=None):
    current_user.clear()
    current_user["name"] = name
    if role is not None:
        current_user["role"] = role


def require_role(min_role):
    if min_role not in ROLE_RANK:
        raise ValueError(f"未知角色等级：{min_role!r}")

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            role = current_user.get("role")
            if ROLE_RANK.get(role, -1) < ROLE_RANK[min_role]:
                raise PermissionError(
                    f"权限不足：{func.__name__} 需要至少 {min_role} 角色，当前角色为 {role!r}"
                )
            return func(*args, **kwargs)

        return wrapper

    return decorator


@require_role("member")
def view_profile(username):
    """查看指定用户的资料。"""
    audit_trail.append(("view_profile", username))
    return f"查看 {username} 的个人资料"


@require_role("admin")
def delete_account(username):
    """删除指定账号（演示）。"""
    audit_trail.append(("delete_account", username))
    return f"已删除账号：{username}（演示）"


def try_call(label, func, *args, **kwargs):
    try:
        print(f"  {label} ->", func(*args, **kwargs))
    except PermissionError as exc:
        print(f"  {label} 被拒绝 -> {type(exc).__name__}: {exc}")


def main():
    print("=== 案例 1：访客访问 member 接口被拒绝 ===")
    login_as("访客", "guest")
    try_call("view_profile('阿杰')", view_profile, "阿杰")

    print("=== 案例 2：member 访问 member 接口成功 ===")
    login_as("小林", "member")
    try_call("view_profile('阿杰')", view_profile, "阿杰")

    print("=== 案例 3：member 访问 admin 接口被拒绝 ===")
    try_call("delete_account('temp_user')", delete_account, "temp_user")

    print("=== 案例 4：admin 访问 admin 接口成功（并可按等级访问 member 接口） ===")
    login_as("管理员", "admin")
    try_call("delete_account('temp_user')", delete_account, "temp_user")
    try_call("view_profile('阿杰')", view_profile, "阿杰")

    print("=== 案例 5：current_user 缺少 role 时默认拒绝 ===")
    login_as("未知用户")
    try_call("view_profile('阿杰')", view_profile, "阿杰")

    print("=== 案例 6：只有通过的调用才进入函数体；@wraps 保留元信息 ===")
    print("  audit_trail:", audit_trail)
    print("  view_profile.__name__ / __doc__:", view_profile.__name__, "/", repr(view_profile.__doc__))
    print("  inspect.signature(view_profile):", inspect.signature(view_profile))
    print("  __wrapped__ 存在:", hasattr(view_profile, "__wrapped__"))


if __name__ == "__main__":
    main()

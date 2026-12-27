# D5 当日验收与复盘

2026-12-27 按委托完成工程交付（AI 代做）。以下口头题仅供复习，个人能力按真实回答评估。

## 1. 交付物复核

| 编号 | 材料 | 验证证据 | 交付状态 |
| --- | --- | --- | --- |
| D5-1 | `d5_recall.md`、`generic_timer.py` + `.out`、`generic_timer_notes.md` | 回忆模板已生成（答题栏留空）；脚本真实运行 exit 0，输出 22 行，6 个案例与代码预期一致 | 已交付 |
| D5-2 | `decorator_factory.py` + `.out`、`decorator_factory_notes.md` | 脚本真实运行 exit 0，输出 30 行；案例含带参、默认参、times=0/1、多函数复用、元信息遗留 | 已交付 |
| D5-3 | `wraps_meta.py` + `.out`、`wraps_meta_notes.md` | 脚本真实运行 exit 0，输出 30 行；名称/文档/注解/`__dict__`/`__wrapped__`/签名恢复；初版注解为空已修正并重跑 | 已交付 |
| D5-4 | `log_decorator.py` + `.out`、`log_decorator_notes.md` | 脚本真实运行 exit 0，输出 27 行；入口/出口日志、`None` 返回值、异常只留入口日志并由调用方捕获 | 已交付 |
| D5-5 | `role_decorator.py` + `.out`、`role_decorator_notes.md`、`d5_drills.py` + `.out`、`d5_corrections.md` | 脚本真实运行 exit 0；`role_decorator.out` 16 行；`d5_drills.out` 32 行；6 题错误版现象可复现、修正版按预期 | 已交付 |
| D5-6 | `d5_acceptance.md`（本文件）、`commands.md`、`delegated_delivery.md` | 验收/复盘模板与命令记录已生成；个人部分留空 | 已交付 |

> 核对说明：`.out` 为真实运行输出。`generic_timer`、`wraps_meta` 含 `time.perf_counter()` 耗时，数值随机器状态波动，已二次运行并归一化比对结构一致；其余输出已逐字二次比对一致。详见 `commands.md`。计时输出中如 `0.0000 秒` 是极短操作四舍五入的结果，不代表没有计时。

## 2. 合上资料口头 3 题（本人作答）

1. `@require_role("admin")` 为什么比 `@log_calls` 多一层？请说出 `require_role("admin")`、`decorator`、`wrapper` 各收到什么、返回什么；并口述 `@require_role("admin") def delete_account(username): ...` 等价的手工赋值语句。
2. `functools.wraps` 修复了哪些元信息？它是如何让 `inspect.signature` 显示原函数签名的？它**不会**替 `wrapper` 自动做哪两件事（分别与参数转发、返回值交还有关）？请结合 `d5_drills.py` 题 02 或题 06 说明。
3. 权限不够时为什么 `audit_trail` 不新增记录？`role_decorator.py` 案例 6 的 `audit_trail` 只有 3 条，分别是哪三次调用？如果把 `ROLE_RANK.get(role, -1)` 改成 `ROLE_RANK.get(role, 0)`，你觉得安全吗，为什么？

**本人作答：留空由本人完成。**（不代答；正式验收时按本人真实回答记录）

<details>
<summary>AI 参考要点（供本人作答后核对，不是本人答案）</summary>

1. `@require_role("admin")` 是带参数的装饰器工厂：要比普通装饰器 `@log_calls` 多做「接收配置」这一拍。外层 `require_role("admin")` 收到配置 `min_role="admin"`，返回 `decorator` 函数；`decorator(delete_account)` 收到原函数 `func`，返回 `wrapper`，闭包记住 `min_role` 与 `func`；每次调用 `delete_account("temp_user")` 时进入 `wrapper(*args, **kwargs)`，先检查当前角色，再决定抛 `PermissionError` 或调用 `func` 并返回结果（`wrapper` 收到本次实参）。等价写法是 `delete_account = require_role("admin")(delete_account)`。若忘记括号，`@require_role` 会把业务函数当作 `min_role` 传入；本脚本在装饰阶段就用 `min_role not in ROLE_RANK` 校验并抛出 `ValueError: 未知角色等级：<function ...>`，根本得不到可调用的业务包装器（实测如此）。
2. `wraps` 复制 `WRAPPER_ASSIGNMENTS` 中列出的元信息（3.14 实测为 `__module__`、`__name__`、`__qualname__`、`__doc__`、`__annotate__`、`__type_params__`），把原函数的 `__dict__` 更新到包装器（因此 `retries` 这类自定义属性也保留，访问 `__annotations__` 得到的注解与 `__annotate__` 一致），并自动设置 `wrapper.__wrapped__ = func`；`inspect.signature` 默认沿 `__wrapped__` 查找原函数，所以签名从 `(*args, **kwargs)` 恢复为原函数的参数列表（本机实测包含注解的 `(amount: int, *, note: str = '无') -> bool`）。它不会自动转发参数，也不会自动交还返回值：`wrapper` 仍必须写 `func(*args, **kwargs)` 与 `return result`。题 06 中错误版执行了审批函数却没 `return`，调用方得 `None`；补 `return func(*args, **kwargs)` 后得到 `'已批准 5000 元'`，而 `@wraps` 只负责保住名称、文档与签名，不能把 `None` 变成 5000。
3. 因为 `audit_trail.append(...)` 写在业务函数 `view_profile` 与 `delete_account` 的函数体内（`role_decorator.py:45` 与 `:52`），不在 `wrapper` 里；权限检查在 `wrapper` 中、调用原函数之前，不足时先抛 `PermissionError`，调用根本进不了业务函数体，自然不会走到追加语句。案例 6 的三条分别是：案例 2 的 `('view_profile', '阿杰')`、案例 4 的 `('delete_account', 'temp_user')` 与再次 `('view_profile', '阿杰')`（管理员也能访问 member 接口）；案例 1、3、5 被拒绝的三次不记录。若把默认值改成 `ROLE_RANK.get(role, 0)`，无 role 的用户会得到 0，若门槛是 `guest` 就会被放行，未知角色也可能被当成最低等级而进入；这是「默认放行」，违背最小权限/默认拒绝，不安全。本脚本用 `-1` 让缺失与未知角色低于所有合法角色。

</details>

## 3. 复盘与后续

- 新增 `test_day05.py`，7 项测试通过。六个练习脚本各复跑两次，忽略计时差异后均匹配原输出。
- 复习时先区分装饰、调用和循环三个时机。仅使用 wraps 不会自动转发参数或保留返回值。
- D6 再审查计时、日志与异常记录的组合行为，完成 W01 周验收。

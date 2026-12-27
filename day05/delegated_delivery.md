# D5 装饰器与调用行为

计划日 2026-12-30，实际交付 2026-12-27。按委托完成 D5-1 至 D5-6，来源为 AI 代做。个人能力按实际答题另记。

## 如何复查

在仓库根目录执行 `python -B -X utf8 -m unittest discover -s day05 -v`。
七项测试覆盖参数与返回值、零次循环、重复调用的最后一次结果、闭包复用与重新赋值、元信息、日志异常和权限拒绝。全部通过。

[验收与复盘](d5_acceptance.md) · [运行记录](commands.md) · [六个错误案例](d5_corrections.md)

## 执行证据

在仓库根执行 `PYTHONIOENCODING=utf-8 python day05/<脚本>.py > day05/<脚本>.out`；下表为保存的 `.out` 与代码核对结果。

| 脚本 | 对应任务 | 真实退出码 | `.out` 行数 | 核对要点（详见各 notes 与 `.out`） |
| --- | --- | --- | --- | --- |
| `day05/generic_timer.py` | D5-1 通用 `@timer` | 0 | 22 | 无参无返回仍可用；`add(2,3)->5`、`add(b=10,a=4)->14`、`describe('D5',6,mode='混合调用')->D5 共 6 项（模式：混合调用）`、`make_summary([1,2,3,4])->{'count':4,'sum':10}`；D4 元信息遗留仍复现：包装后 `wrapper/None`，`__name__` 仍为 multiply 为 `False`。耗时数值正常波动。 |
| `day05/decorator_factory.py` | D5-2 装饰器工厂 `repeat(n)` | 0 | 30 | 无参/带参/默认关键字参数均可重复；`join3('D5','装饰器',c='工厂')->D5-装饰器-工厂`；`times=1` 返回 `被调用 1 次`，`times=0` 返回 `None`；同一 `twice=repeat(2)` 复用 task_a/task_b；`repeat(2).__name__ == 'decorator'`，`ping2.__name__ == 'wrapper'`。 |
| `day05/wraps_meta.py` | D5-3 `functools.wraps` | 0 | 30 | 不写 wraps：`wrapper/None`、签名 `(*args, **kwargs)`；写 wraps：`transfer` + 原 doc、`__wrapped__ is transfer` 为 True、签名 `(amount: int, *, note: str = '无') -> bool`；`transfer` 与 `wrapped_transfer` 的 `__annotations__` 相同（`amount: int`、`note: str`、`return: bool`），`wrapped_transfer.retries=3`；叠放 `headline('D5')->[*D5!*]`，绕过两层原函数 `D5!`；实例方法签名 `(self, step=1)`、`increase(step=3)->5`。 |
| `day05/log_decorator.py` | D5-4 `@log_calls` | 0 | 27 | 位置/关键字/混合参数进入日志；`register('小明',20,active=False)` 返回字典；`notify('记得交作业')` 打印 `返回 notify -> None` 并向调用方返回 None；`register.__name__/doc`、签名 `(name, age, *, active=True)`、`__wrapped__` 存在；`divide(6,0)` 只有入口日志，无返回日志，调用方捕获 `ZeroDivisionError 除数不能为 0`。 |
| `day05/role_decorator.py` | D5-5 带参权限装饰器 | 0 | 16 | guest 被拒；member 可 `view_profile`、不可 `delete_account`；admin 两者都可；无 role 时 `当前角色为 None` 被拒；`audit_trail` 仅 3 条成功调用：`[('view_profile', '阿杰'), ('delete_account', 'temp_user'), ('view_profile', '阿杰')]`；`view_profile` 元信息 `(username)`、`__wrapped__` 存在。 |
| `day05/d5_drills.py` | D5-5 综合题与 Debug 06 | 0 | 32 | 题 01–05 与 D4 遗留 06 的错误版均复现预期异常/`None`/元信息丢失；修正版全部按预期。题 06：错误版执行函数体但返回 None；修正版 admin 得 `已批准 5000 元`，member 得到 `PermissionError 需要 admin 角色`，且输出中没有新增的「审批函数体已执行」行，说明未进入函数体。 |

产物完整清单（`day05/` 共 23 个文件，含回归测试 `test_day05.py`）：

- 脚本 6 个：`generic_timer.py`、`decorator_factory.py`、`wraps_meta.py`、`log_decorator.py`、`role_decorator.py`、`d5_drills.py`。
- 真实输出 6 个：同名 `.out`。
- 分站笔记 5 篇：`generic_timer_notes.md`、`decorator_factory_notes.md`、`wraps_meta_notes.md`、`log_decorator_notes.md`、`role_decorator_notes.md`。
- 练习/订正/验收 3 篇：`d5_recall.md`（D4 回忆题模板，留空）、`d5_corrections.md`（6 题订正 + D4 遗留 06）、`d5_acceptance.md`（交付验收与可选复习）。
- 执行记录 2 篇：`commands.md`（命令与复跑对比）、本文件 `delegated_delivery.md`。

## 交接

权限演示采用进程内角色，日志展示模拟参数。真实服务需要按请求隔离身份并对敏感字段脱敏。D6 再组合计时、日志与异常记录，核对装饰顺序及失败路径。

# D5-4 @log_calls：记录参数与返回值的日志装饰器

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 运行命令：`PYTHONIOENCODING=utf-8 python day05/log_decorator.py`
> 真实输出：`day05/log_decorator.out`（27 行，exit code 0）；脚本：`day05/log_decorator.py`。

## 1. 今天只要会 3 条

1. **进门先记**：在原函数执行前打印函数名与本次收到的 `args`（元组）、`kwargs`（字典），让日志能还原调用方到底传了什么。
2. **出门记返回**：`result = func(*args, **kwargs)` 之后打印返回值，再 `return result`；即使原函数返回 `None`，也要如实记 `-> None` 并返回 `None`。
3. **不吞异常**：本装饰器不写 `try/except`；原函数抛异常时，异常会越过 `wrapper` 传给调用方，本次调用只留下入口日志，没有「返回」日志。异常日志与计时收尾留到 D6。

## 2. 新内容先说明（是什么、干什么）

### 2.1 `@log_calls` 的结构

普通装饰器（不是工厂）：接收原函数 `func`，返回 `wrapper`。`wrapper` 里四步：

```python
def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[log_calls] 调用 {func.__name__}(args={args!r}, kwargs={kwargs!r})")
        result = func(*args, **kwargs)
        print(f"[log_calls] 返回 {func.__name__} -> {result!r}")
        return result

    return wrapper
```

1. 入口日志：调用 `func` 之前打印函数名、`args` 与 `kwargs`；
2. 调用原函数并保存返回值 `result`；
3. 出口日志：打印 `result`；
4. `return result`：把返回值原样交还调用方，日志打印不影响结果。

### 2.2 `repr` 格式化与字典顺序

- f-string 中的 `!r` 调用 `repr()`：字符串显示为 `'小明'`，元组显示为 `('小明', 20)`，字典显示为 `{'active': False}`，`None` 显示为 `None`。这比直接拼接更容易看清类型与边界。
- `kwargs` 是字典，按传入关键字实参的顺序保留。所以 `add(b=10, a=4)` 的日志是 `kwargs={'b': 10, 'a': 4}`，不是 `{'a': 4, 'b': 10}`；但原函数内部按参数名绑定，`a=4, b=10` 仍得 14。

### 2.3 异常与日志的边界

- 如果原函数抛异常，`result = func(...)` 这一行会跳出，后面的「返回」日志与 `return result` 都不执行；异常沿调用栈向上抛。
- 本脚本在 `main` 的调用方用 `try/except ZeroDivisionError` 接住 `divide(6, 0)`，所以整个诊断脚本能正常跑完并 exit 0；这**不代表**异常被装饰器吞掉了。
- 真实项目要注意：原样打印参数可能泄露密码、令牌等敏感数据；日志级别、脱敏与结构化日志是后续工程话题，本日只演示原理。

## 3. 代码对照（6 例，真实输出见 `.out`）

| 案例 | 调用 | 日志实际输出（照 `log_decorator.out`） | 说明 |
| --- | --- | --- | --- |
| 1 | `add(2, 3)` | `[log_calls] 调用 add(args=(2, 3), kwargs={})` → `[log_calls] 返回 add -> 5`；调用方打印 `add(2, 3) -> 5` | 位置参数收进元组，返回值为 5 |
| 2 | `add(b=10, a=4)` | `调用 add(args=(), kwargs={'b': 10, 'a': 4})` → `返回 add -> 14` | 关键字参数收进字典；日志按传入顺序显示；返回 14 |
| 3 | `register("小明", 20, active=False)` | `调用 register(args=('小明', 20), kwargs={'active': False})` → `返回 register -> {'name': '小明', 'age': 20, 'active': False}` | 位置 + 关键字混合；返回字典被原样记下并交还 |
| 4 | `notify("记得交作业")` | `调用 notify(args=('记得交作业',), kwargs={})` → 原函数打印 `通知内容：记得交作业` → `返回 notify -> None`；调用方打印 `notify('记得交作业') -> None` | 原函数无返回值：入口、出口日志都有，`None` 如实记录并返回 |
| 5 | 检查 `register` 元信息 | `register.__name__ / __doc__: register / '登记一个演示用户，返回资料字典。'`；`inspect.signature(register): (name, age, *, active=True)`；`__wrapped__ 是否存在: True` | `@functools.wraps(func)` 生效，日志包装后仍像原函数 |
| 6 | `divide(6, 2)` 与 `divide(6, 0)` | 正常：调用日志 → 返回 3.0；异常：`调用 divide(args=(6, 0), kwargs={})` 之后没有返回日志；调用方打印 `调用方捕获: ZeroDivisionError 除数不能为 0` | 异常向上冒；只有调用方捕获；脚本不崩 |

完整调用顺序（案例 4）：

1. `print("  notify('记得交作业') ->", notify("记得交作业"))` 先求值 `notify("记得交作业")`；
2. 进入 `wrapper`，打印入口日志；
3. `result = func("记得交作业")`：进入原函数，打印 `通知内容：记得交作业`，返回 `None`；
4. `wrapper` 打印出口日志 `返回 notify -> None`，并 `return None`；
5. 最外层 `print` 输出 `notify('记得交作业') -> None`。

## 4. 易错点（根因一句话）

1. **忘了 `return result`**：原函数执行、日志也打印了「返回」，但调用方拿到的是 `None`；这是「日志正确 ≠ 返回值正确」。
2. **把入口日志写在 `func` 调用之后**：原函数抛异常时，连入口日志都没打印，无法知道哪次调用出错；入口日志要放在调用前。
3. **在 `wrapper` 里 `except Exception: return None`**：把异常伪装成正常的 `None` 返回值，调用方无法区分「函数正常返回空」与「函数失败」；本日明确不吞异常。
4. **对日志格式想当然**：`args` 是元组（单元素也有逗号，如 `('记得交作业',)`），`kwargs` 是字典；用 `!r` 才是输出里看到的样子。
5. **用 `@log_calls()` 写法**：`log_calls` 本身是普通装饰器，直接 `@log_calls`；只有带配置的工厂才需要括号，例如 D5-5 的 `@require_role("admin")`。

## 5. 暂停练习（先填预测，再看折叠答案）

> 本人预测、对错、原因三列**留空由本人填写**；最后一列是 AI 实测结果，供对照。

| 题号 | 预测题 | 本人预测（留空） | 对错（留空） | 原因（留空） | 实际输出（AI 实测） |
| --- | --- | --- | --- | --- | --- |
| 1 | 调用 `register("小明", 20, active=False)` 时，入口日志中的 `args` 与 `kwargs` 分别打印成什么？返回值是什么？ |  |  |  | `args=('小明', 20)`，`kwargs={'active': False}`；返回字典 `{'name': '小明', 'age': 20, 'active': False}`（案例 3） |
| 2 | `divide(6, 0)` 会打印几条 `[log_calls]` 日志？分别是哪几条？异常最终由谁处理？ |  |  |  | 只有 1 条入口 `[log_calls] 调用 divide(args=(6, 0), kwargs={})`；没有「返回」日志；由 `main` 的调用方 `try/except` 捕获并打印 `调用方捕获: ZeroDivisionError 除数不能为 0`（案例 6） |
| 3 | 若在 `wrapper` 里用 `try/except Exception` 捕获异常并 `return None`，`divide(6, 0)` 的调用方会看到什么？会收到异常吗？ |  |  |  | 调用方看不到 `ZeroDivisionError`，只会拿到 `None`；异常被吞掉，无法与正常返回 `None` 区分（本装饰器刻意不这样做） |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `args` 是 `('小明', 20)`，`kwargs` 是 `{'active': False}`。位置实参收成元组，关键字实参收成字典；原函数再按 `def register(name, age, *, active=True)` 绑定，返回包含三项的字典，并由出口日志记录 `-> {'name': '小明', 'age': 20, 'active': False}`。
2. 只有 1 条 `[log_calls]` 日志：入口的 `调用 divide(args=(6, 0), kwargs={})`。进入原函数后，`if b == 0: raise ZeroDivisionError("除数不能为 0")` 抛出异常；`result = func(...)` 没有正常返回，所以出口日志不会打印。异常向上越过 `wrapper`，由调用方 `try/except ZeroDivisionError as exc` 捕获并打印类型与消息；脚本自己的 `main` 正常结束，exit 0。
3. 调用方会得到 `None`，不会收到 `ZeroDivisionError`。`wrapper` 的 `except` 把异常转成了正常返回，日志看似「程序没崩」，但错误被隐藏，调用方可能继续用错误的 `None` 参与后续计算。异常记录应由 D6 的专门装饰器在记录后重新抛出，而不是静默吞掉。

</details>

## 6. 限界与下一步

- 本节已完成：入口/出口日志、任意参数、返回值与 `None`、`@wraps` 元信息、异常向上冒与调用方捕获。
- 已知边界：只记录函数名、原始参数与返回值；不记录时间戳、调用耗时、异常堆栈，也不做脱敏与日志级别。D6 才把计时、日志、异常记录组合起来；异常记录装饰器会同时记录异常并保留异常传播。
- 与 D5-5 的关系：权限装饰器会在调用原函数前做检查，检查通过才进入函数体；日志装饰器若与权限装饰器叠加，调用顺序决定是否记录被拒请求（D6 再展开，不在今天提前实现）。

## 7. 本人复盘（留空，可选）

- 我能不看资料写出 `log_calls` 的四步吗：✅ / ❌（本人勾选）
- 我对「不吞异常」的理解：
- 我还说不清的点：

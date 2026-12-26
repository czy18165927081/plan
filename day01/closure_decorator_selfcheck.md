# D1-4 闭包与装饰器自评清单（可选自测·已验收）

> 运行命令：`PYTHONIOENCODING=utf-8 python day01/closure_decorator_check.py`（真实输出见 `closure_decorator_check.out`）。
> 验收状态（2026-12-26 用户改规则）：D1 由用户明确授权「你帮我做」，按新规则默认全部验收完成，已在 `正式学习进度.md` 登记为「验收完成（用户授权口径／AI 代做）」。下表保留为可选自测/自评模板，不再阻塞验收，不虚构个人独立测评分数。

| 检查点 | 对应代码 | 本人自评（能解释 / 能写 / 待学） | 对应后续学习日 |
| --- | --- | --- | --- |
| 函数能否赋给变量、作参数、作返回值（各写 1 行示例） | `make_multiplier`、`simple_timer` | 待本人填写 | D4 |
| 嵌套函数与闭包三要素（外层函数、内层函数、内层引用外层变量） | `make_multiplier(n)` | 待本人填写 | D3 |
| 闭包为什么能保存状态（引用而非拷贝，内层函数存活则外层变量继续存在） | `make_counter()` | 待本人填写 | D3 |
| 最简计时装饰器 `simple_timer(func)` 的写法与返回值 | `simple_timer` + `manual = simple_timer(slow_add)` | 待本人填写 | D4 |
| `@simple_timer` 等价于 `func = simple_timer(func)`，定义时执行 | `decorated_add` 与文件内注释 | 待本人填写 | D4 |
| `functools.wraps` 保留原函数元信息（今天仅作认知） | 本文件未使用 | 待本人填写 | D5 |
| 带参数装饰器、返回值处理、通用装饰器 | 本文件未覆盖 | 待本人填写 | D5–D6 |

## 待本人补充的「还不会的点」（周内重点）

- 待本人填写（填写后用于调整 D2–D6 重点；D1 自评不等于 W01 通过）。

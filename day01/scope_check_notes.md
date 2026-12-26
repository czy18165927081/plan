# D1-3 作用域检查：预测差异与原因（可选自测·已验收）

> 运行命令：`PYTHONIOENCODING=utf-8 python day01/scope_check.py`（真实输出见 `scope_check.out`）。
> 验收状态（2026-12-26 用户改规则）：D1 已由用户明确授权「你帮我做」，按新规则默认验收完成并登记正式账本；本表保留为可选自测模板，原因解释与实测输出为 AI 执行/整理证据，未填预测与判定不再阻塞验收。

## 预测 vs 实际（本人填写预测与判定）

| 例子 | 本人预测（先填） | 实际输出（已实测） | predict 对/错 | 原因 |
| --- | --- | --- | --- | --- |
| ①函数内只读全局变量 | 待本人填写 | `100` | 待判定 | 函数内未给 `GLOBAL_VALUE` 赋值，按作用域链读到模块级全局变量。 |
| ②函数内赋值创建局部变量 | 待本人填写 | `局部 全局` | 待判定 | `value = "局部"` 使 `value` 成为 `assign_local` 的局部变量，不影响外层 `value`。 |
| ③用 `global` 修改全局变量 | 待本人填写 | `1 2 2` | 待判定 | `global counter` 声明使用模块级变量，`+= 1` 直接改写它。 |
| ④先使用后赋值触发 `UnboundLocalError` | 待本人填写 | `UnboundLocalError: cannot access local variable 'value' where it is not associated with a value` | 待判定 | 函数体内存在 `value = "局部"`，编译期即把 `value` 定为局部变量；读取发生在赋值前，故未绑定，不会回退到全局。 |
| ⑤同名局部变量遮蔽全局变量 | 待本人填写 | `局部名 全局名` | 待判定 | 局部名字遮蔽全局同名名字，两个 `shared_name` 是不同对象。 |

## 作为 W01「执行过程说明」首份素材

- 关键机制：Python 在**编译函数时**静态决定名字是局部还是全局——只要函数体内出现对该名字的赋值，它就是局部名字；`global` 可显式改变这一判定。
- 易错点：④ 不是「找不到全局变量」，而是「局部变量尚未绑定」，这是 `UnboundLocalError` 与 `NameError` 的区别。
- D2 重点标注（待本人确认）：LEGB 查找顺序、嵌套作用域（Enclosing）、`nonlocal` 与 `global` 的差别。

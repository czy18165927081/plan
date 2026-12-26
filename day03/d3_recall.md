# D3-1 D2 回忆与缺口定位（本人填写）

> 日期：2026-12-28（周一）｜阶段 1 · W01 · D3｜AI 代做执行交付于 2026-12-26 提前完成。
> 边界：本文件为本人回忆作答模板，AI 不代填、不代判。

## 1. 合上资料回答 3 道回忆题（本人作答）

1. 说出 LEGB 四层顺序，并解释为什么函数体内出现 `count += 1` 时会报 `UnboundLocalError` 而不是去读外层 `count`。
2. `global` 与 `nonlocal` 各解决什么问题？各写一个最小例子。
3. 闭包由哪三要素构成？它与「函数作为返回值」有什么区别？

本人作答：待本人填写

## 2. 对照 AI 侧要点标出说不清的点（本人填写）

| 要点 | AI 侧结论 | 本人是否说清 | 缺口 / 疑问（本人写） |
| --- | --- | --- | --- |
| LEGB 顺序 | Local → Enclosing → Global → Builtins，找到即停 | 待本人填写 | 待本人填写 |
| 编译期局部判定 | 函数体内赋值（含 `+=`、`for` 目标）使该名成为局部名 | 待本人填写 | 待本人填写 |
| `global` | 声明名字指向模块级全局变量，允许重绑定 | 待本人填写 | 待本人填写 |
| `nonlocal` | 声明名字指向最近一层已绑定的外层函数变量，允许重绑定 | 待本人填写 | 待本人填写 |
| 重绑定 vs 原地修改 | `items.append(x)` 不需声明；`items = items + [x]` 需 `nonlocal`/`global` | 待本人填写 | 待本人填写 |
| 闭包三要素预告 | 嵌套函数＋引用外层变量＋外层返回内层 | 待本人填写 | 待本人填写 |

## 3. D1、D2 仍待本人补齐的留空项（不代填）

1. `day01/d1_diagnostic.md`、`day01/scope_check_notes.md`、`day01/closure_decorator_selfcheck.md` 的本人自评与 D1-6 口头 3 题；
2. `day02/d1_recall.md` 本人回忆 3 题；`day02/legb_notes.md`、`day02/scope_global_notes.md`、`day02/nested_notes.md` 的本人预测/对错/根因；`day02/d2_corrections.md` 本人预测与原因；
3. `day02/d2_acceptance.md` 口头 3 题、六维分账、薄弱点与复习队列。

## 4. 缺口进入 D3 重点（本人填写）

- 待本人填写（对应 D3-2 至 D3-5）。

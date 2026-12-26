# D1 回忆与缺口定位（AI 代做执行版）

> 开课前 3 分钟合上资料 self-check；本文件为模板与 AI 侧对照要点，本人回答留空。

## 三道回忆题（本人先答，再看对照）

1. 默认参数何时求值？可变默认参数怎么修？
2. 为什么下面代码报 `UnboundLocalError` 而不是打印全局 `value`？

```python
value = "全局"

def f():
    print(value)
    value = "局部"

f()
```

3. `@simple_timer` 等价于什么写法？在什么时候执行？

## AI 侧对照要点（不算本人掌握）

1. 默认参数在**函数定义时**求值一次；可变默认值改为 `None`，在函数体内初始化。
2. 函数体内出现 `value = "局部"`，编译期即把 `value` 判为局部名；`print(value)` 读取未绑定的局部变量，不回退全局。
3. `@simple_timer` 等价于 `func = simple_timer(func)`，在**函数定义时**执行。

## D1 待本人补齐清单（AI 不代填）

- `day01/d1_diagnostic.md`：6 个知识点三级自评、10–12 道初测预测、对错与错因。
- `day01/scope_check_notes.md`：5 个例子的「本人预测」与「predict 对/错」。
- `day01/closure_decorator_selfcheck.md`：「能解释 / 能写 / 待学」自评与「还不会的点」。
- `day01/delegated_delivery.md` 第 4 条所列 D1-6 口头 3 题、个人理解与 AI 协作分记。

## D2 重点（承接 D1-3 标注）

- LEGB 查找顺序（L/E/G/B）、Enclosing 层、`nonlocal` 与 `global` 的差别。

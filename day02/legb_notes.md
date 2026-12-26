# D2-2 LEGB 名字解析笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day02/legb_lookup.py`（真实输出见 `legb_lookup.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定」列留空，不代填、不代判。

## 今天只要会 3 条

1. **LEGB 是什么**：Python 查找一个裸名字的四层顺序——`Local`（当前函数）→ `Enclosing`（外层函数）→ `Global`（模块级）→ `Builtins`（内置，如 `len`）。找到即停，四层都没有才 `NameError`。
2. **赋值决定局部性**：函数体内只要对该名字有赋值（含 `+=`、`for` 目标），编译期就把它定为局部变量，运行时不会回退读外层同名变量。
3. **遮蔽（shadowing）**：内层同名名字会盖住外层；局部 `len = 10` 会盖住内置的 `len`，调用 `len([1, 2])` 报 `TypeError`。

## 代码对照（6 例，真实输出见 .out）

```python
NAME = "Global"

def case_local_shadow():
    name = "Local"
    return name                 # L：Local

def case_enclosing():
    name = "Enclosing"
    def inner():
        return name             # E：Enclosing
    return inner()

def case_global():
    return NAME                 # G：Global

def case_builtin():
    return len([1, 2, 3])       # B：3
```

编译期局部判定（不是读全局）：

```python
def case_compile_time_local():
    print(name)
    name = "Local after print"  # UnboundLocalError: cannot access local variable 'name'
```

## 易错点

- `UnboundLocalError` = 「已判为局部但尚未绑定」；`NameError` = 「所有层都没找到」。
- 遮蔽内置名后，函数内无法再调用原内置函数；脚本中通过 `builtins.len` 取回原函数仅用于演示。

## 暂停练习（本人填写）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 局部遮蔽全局 | 待本人填写 | `Local` | 待判定 | 待本人填写 |
| 2 编译期局部判定 | 待本人填写 | `UnboundLocalError: ... 'name' ...` | 待判定 | 待本人填写 |
| 3 E 外层作用域 | 待本人填写 | `Enclosing` | 待判定 | 待本人填写 |
| 4 G 模块全局 | 待本人填写 | `Global` | 待判定 | 待本人填写 |
| 5 B 内置函数 | 待本人填写 | `3` | 待判定 | 待本人填写 |
| 6 局部遮蔽内置 | 待本人填写 | `TypeError: 'int' object is not callable` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `Local`：局部名优先于全局同名名。
2. `UnboundLocalError`：函数体有 `name = ...`，编译期判为局部，读取发生在赋值前。
3. `Enclosing`：内层没有 `name`，向上找到外层函数的 `name`。
4. `Global`：函数内外层均无 `NAME`，读到模块级。
5. `3`：四层都无 `len`，读 Builtins。
6. `TypeError`：局部 `len = 10` 遮蔽内置 `len`，整数不可调用。

</details>

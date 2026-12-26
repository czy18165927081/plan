# D3-2 闭包三要素与自由变量笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day03/closure_basics.py`（真实输出见 `closure_basics.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **闭包三要素**：嵌套函数 ＋ 内层引用外层（非全局）变量 ＋ 外层返回内层函数。三要素齐了，外层绑定会随函数对象一起保留。
2. **自由变量**：函数体内使用、但既不是本函数局部也不是全局/内置的名字；来自外层函数作用域的自由变量叫**闭包变量**。
3. **只读与可写**：内层读外层绑定不需要声明；要重新绑定必须写 `nonlocal`，否则该名字会被编译期判为内层局部名。

## 新属性先说明（是什么 / 干什么）

- `__closure__`：函数对象上的属性，保存该函数携带的闭包单元（cell）元组；没有捕获外层变量时为 `None`。用于取证「是不是闭包」。
- `cell.cell_contents`：闭包单元的属性，读取单元里当前保存的值。
- `__code__.co_freevars`：函数代码对象的属性，列出所有自由变量的名字（元组）。

## 代码对照（6 例，真实输出见 .out）

```python
def outer(x):
    def inner(y):
        return x + y     # x 是自由变量 / 闭包变量
    return inner

add10 = outer(10)
print(add10(5))          # 15
print(add10.__closure__ is not None)  # True
```

非闭包对照（只返回函数、不引用外层变量）：

```python
def outer():
    temp = 100
    def inner(y):
        return y + 1     # 没有引用 temp
    return inner

f = outer()
print(f.__closure__ is not None)      # False
```

自由变量与全局同名名并存（例 3，LEGB 的 E 优先于 G）：

```python
NAME = "Global"

def outer():
    NAME = "Enclosing"
    def inner():
        return NAME       # ('NAME',) 来自 E 层
    return inner
```

## 易错点

- 返回函数 ≠ 闭包：必须引用外层变量，`__closure__` 才不是 `None`。
- 例 6 的 `value = 2` **不报错**：内层新建了自己的局部 `value`，外层 `value` 没被修改；与 `n = n + 1` 漏写 `nonlocal` 报 `UnboundLocalError` 不同（见 `closure_drills.py` 题 05）。
- 外层函数返回后，外层局部变量不会消失——只要被内层引用，绑定就保留在闭包单元里。

## 暂停练习（本人填写）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 闭包三要素 | 待本人填写 | `15` / `True` | 待判定 | 待本人填写 |
| 2 非闭包对照 | 待本人填写 | `6` / `False` | 待判定 | 待本人填写 |
| 3 自由变量 vs 全局 | 待本人填写 | `Enclosing` / `Global` / `('NAME',)` | 待判定 | 待本人填写 |
| 4 外层返回后保留绑定 | 待本人填写 | `1 2 3` | 待判定 | 待本人填写 |
| 5 `__closure__` 取证 | 待本人填写 | `('message',)` / `('hello',)` | 待判定 | 待本人填写 |
| 6 内层赋值未声明 `nonlocal` | 待本人填写 | `2` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `15`、`True`：`inner` 引用外层 `x=10`，构成闭包；`5 + 10 = 15`。
2. `6`、`False`：`inner` 只读参数 `y`，没有引用 `temp`，所以没有闭包单元。
3. `Enclosing`、`Global`、`('NAME',)`：按 LEGB，E 层 `NAME` 优先于 G 层；`co_freevars` 记录自由变量名。
4. `1 2 3`：`nonlocal count` 让连续调用共享同一个外层绑定。
5. `('message',)`、`('hello',)`：闭包单元里保存的是 `message` 的当前绑定。
6. `2`：`value = 2` 使 `value` 成为 `inner` 的局部名，外层 `value` 未被改写。

</details>

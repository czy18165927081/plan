# D2-3 局部/全局作用域与 `global` 笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day02/scope_global.py`（真实输出见 `scope_global.out`，5/5 案例执行成功）。
> 边界：本人预测与解释留空，不代填。

## `global` 是什么、干什么

- **是什么**：Python 关键字（语句），写在函数内，格式 `global 变量名`。
- **有什么用**：声明「这个变量名指向模块级全局变量」，让函数可以**重新绑定**它，而不是新建一个同名局部变量。

## 今天只要会 3 条

1. `count += 1` = 读取 + 重新绑定；对全局变量做这个操作，函数内必须 `global count`。
2. `items.append(x)` 只改列表对象内容，没有给 `items` 这个名字重新赋值，**不需要** `global`。
3. `items = items + [x]` 会生成新列表并重新绑定名字，**需要** `global items`。

## 代码对照（真实输出见 .out）

```python
count = 0

def bad():
    count += 1                  # UnboundLocalError

def good():
    global count
    count += 1                  # 模块级 count 变为 1

items = ["init"]

def inplace():
    items.append("appended")    # 无需 global，全局 items 变为 ['init', 'appended']

def rebind():
    global items
    items = items + ["new"]     # 重新绑定，需要 global
```

## 易错点

- 判断要不要 `global`，看的是「**有没有给这个名字赋值**」，不是「有没有改动这个对象」。
- `global` 只能在函数内声明使用；模块顶层本来就是全局作用域。

## 暂停练习（本人填写）

```python
total = 5

def step():
    total = total + 1

step()
```

问：会报什么错？怎么改？

<details>
<summary>参考答案</summary>

- 报 `UnboundLocalError: cannot access local variable 'total' ...`。
- 在 `step()` 内 `total = total + 1` 前加一行 `global total`。

</details>

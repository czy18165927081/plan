# D2-4 嵌套函数与 `nonlocal` 笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day02/nested_nonlocal.py`（真实输出见 `nested_nonlocal.out`，5/5 案例执行成功）。
> 边界：本人预测与自评留空，不代填。

## 两个新关键字是什么、干什么

- **`global`**：声明名字指向**模块级全局变量**，跳过所有外层函数。
- **`nonlocal`**：声明名字指向**最近一层已存在该绑定的外层函数变量**，让内层函数能修改外层函数的变量；常用于计数器、状态保存，是 D3 闭包的基础。注意它不是函数，是关键字。

## 今天只要会 3 条

1. 嵌套函数 = 在函数里再 `def` 一个函数；内层可以**只读**外层变量（Enclosing 层）。
2. 内层要**改写**外层函数变量，必须先写 `nonlocal 变量名`。
3. `nonlocal` 找外层函数，`global` 找模块全局；外层没有该绑定时写 `nonlocal` 直接 `SyntaxError`。

## 代码对照（真实输出见 .out）

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    first = inner()             # 1
    second = inner()            # 2
    return count                # 2
```

`nonlocal` 与 `global` 的差别（真实输出 `2 10` vs `1 2`）：

```python
x = 10

def outer_a():
    x = 1
    def inner():
        nonlocal x
        x = 2
    inner()
    return x                    # 2（改外层函数的 x）

def outer_b():
    x = 1
    def inner():
        global x
        x = 2
    inner()
    return x                    # 1（改模块级 x，外层 x 不变）
```

## 易错点

- `nonlocal` 不能用在模块顶层，也不能指向一个外层不存在的名字：`SyntaxError: no binding for nonlocal 'missing' found`。
- `nonlocal` 只影响**绑定**（重新赋值），原地修改可变对象仍然不需要它。
- 内层返回后仍可访问外层变量的状态保存机制，留到 D3「闭包」展开。

## 暂停练习（本人填写）

```python
def outer():
    n = 0
    def inc():
        nonlocal n
        n += 1
        return n
    return inc

f = outer()
print(f(), f(), f())
```

问：输出什么？为什么不是每次都从 0 开始？

<details>
<summary>参考答案</summary>

- 输出 `1 2 3`。`outer` 的局部变量 `n` 被 `inc` 通过 `nonlocal` 持续改写，`inc` 持有对外层 `n` 的引用，所以状态被保存下来——这就是 D3 要学的闭包。

</details>

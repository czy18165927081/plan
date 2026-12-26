# D4-1 D3 闭包回忆与「函数是对象」笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/functions_as_objects.py`（真实输出见 `functions_as_objects.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **`def` 把函数名绑定到函数对象上**：函数名是「绑定」，函数对象是「值」。`alias = greet` 只是让两个名字指向同一个函数对象，`greet is alias` 为 `True`。
2. **加括号才是调用**：`greet` 是函数对象本身；`greet()` 立即执行并把返回值交回。没有 `return` 的函数调用结果是 `None`。
3. **函数对象可以像其他值一样传递**：作为实参传给另一个函数、作为返回值交出去、存进列表或字典；下一站就是把它作为参数和返回值使用。

## D3 闭包核对要点（回忆后自查）

- **三要素**：嵌套函数＋内层引用外层变量（自由变量）＋外层返回内层函数对象。
- **绑定保留**：内层函数被返回后，外层绑定仍保存在 `__closure__` 的 cell 中；`co_freevars` 列出自由变量名。
- **循环陷阱**：闭包捕获的是绑定而非值快照，循环结束后 `i` 已经是最后一个值；可用 `lambda i=i: i` 或工厂函数修复。
- **`nonlocal` vs `append`**：`count += 1`、`count = count + 1` 是重新绑定，必须声明 `nonlocal`；`history.append(x)` 只读取对象引用并原地修改，不需要。

## 新函数 / 属性先说明（是什么 / 干什么）

- `type(obj)`：返回对象的类型；这里用 `type(greet).__name__` 看到函数对象的类型名是 `function`。
- `id(obj)`：返回对象的身份标识整数；同一对象在生命周期内 `id` 相同，用来配合 `is` 验证两个名字是否指向同一对象。
- `action.__name__`：函数对象的名称字符串；`greet` 的名称是 `"greet"`。
- `is`：判断两个名字是否指向同一个对象（身份比较），不是比较返回值是否相等。

## 代码对照（6 例，真实输出见 `.out`）

```python
def greet():
    print("你好，我是函数对象")

alias = greet                 # 不调用，只绑定同一个函数对象
print(greet is alias)         # True
greet()                       # 调用一次
alias()                       # 通过别名再调用一次，同一个函数对象
```

```python
def run(action):              # action 收到的是函数对象
    print("收到函数对象:", action.__name__)  # greet
    action()                  # 此时才真正调用
```

输出要点：`type(greet).__name__` 是 `function`；`alias("x")` 这类多传参数会报错，因为 `greet` 不接收参数；`print(greet)` 会显示函数对象与内存地址，不是调用结果。

## 易错点

- **`f = greet` 与 `f = greet()`**：前者 `f` 是函数对象，可以继续 `f()`；后者先调用，`f` 得到返回值 `None`，再写 `f()` 会报 `TypeError: 'NoneType' object is not callable`。
- **传函数名不要加括号**：`run(greet)` 正确；`run(greet())` 会先执行 `greet()`，把 `None` 传给 `run`，于是 `action()` 报 `TypeError`。
- **两个内容相同的 `def` 也是两个不同对象**：每次执行 `def` 都创建新的函数对象；这里通过 `alias = greet` 验证的是同一对象。
- **函数对象放进容器后仍是可调用对象**：`lookup["翻倍"](10)` 先取函数对象，再加括号调用。

## 暂停练习（本人填写，实际输出为 AI 运行证据）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 类型与调用 | 待本人填写 | `function`；两行文字 | 待判定 | 待本人填写 |
| 2 别名同一对象 | 待本人填写 | `True` / `True`；两行文字 | 待判定 | 待本人填写 |
| 3 名字 vs 调用结果 | 待本人填写 | `function` / `str`；`你好` | 待判定 | 待本人填写 |
| 4 函数作为实参 | 待本人填写 | `greet`；两行文字 | 待判定 | 待本人填写 |
| 5 存入列表与字典 | 待本人填写 | `[6, 10]`；`11 20`；`True` | 待判定 | 待本人填写 |
| 6 函数作为返回值预告 | 待本人填写 | `function`；`14` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `greet` 是函数对象，类型名 `function`；`greet()` 执行函数体，打印两行文字中的函数体那一行并返回 `None`。
2. `alias = greet` 后两个名字指向同一对象，所以 `greet is alias` 与 `id` 比较都为 `True`；通过 `alias()` 调用执行同一个函数。
3. `make_greeting` 不加括号是函数对象（`function`）；`make_greeting()` 的返回值是字符串 `"你好"`（`str`）。
4. `run(greet)` 把函数对象交给 `action`，`action.__name__` 是 `greet`；`action()` 才执行并打印“你好，我是函数对象”。
5. 列表元素都是函数对象；`[op(5) for op in operations]` 依次调用 `add_one(5)`、`double(5)` 得 `[6, 10]`；字典取出后调用得 `11` 和 `20`；取出的对象就是 `double` 本身，所以 `True`。
6. `choose_operation("double")` 返回已有的 `double` 函数对象（类型 `function`）；`chosen(7)` 得 `14`。注意它返回的是已有函数，不是每次新建函数；下一站学工厂函数每次新建。

</details>

# D4-2 函数作为参数：把「动作」传进函数笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/higher_order_args.py`（真实输出见 `higher_order_args.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **高阶函数**：至少满足一条——接收函数作为参数，或返回函数作为返回值。本站先学「接收函数作为参数」；返回函数是下一站 D4-3。
2. **回调（callback）**：把一个函数对象作为实参传进另一个函数，由对方在合适的时机调用它。**传函数名时不加括号**，加括号就变成「立刻调用并把返回值交出去」。
3. **把变化的部分抽成函数参数**：`apply_twice(func, value)` 的 `func`、`for_each(items, action)` 的 `action`、`sorted(words, key=last_char)` 的 `key` 都是同一个套路——数据不变，动作由调用方传入。

## 新函数 / 关键字先说明（是什么 / 干什么）

- `sorted(iterable, *, key=None, reverse=False)`：返回一个新的已排序列表，不修改原列表。`key` 接收一个函数对象，排序时对每个元素调用它，用返回值作为排序依据；`reverse=True` 表示降序。
- **`key=last_char` 为什么可以**：`sorted` 会对每个单词调用 `last_char(word)`，拿返回值比较；我们只负责提供「怎么取排序键」的函数。
- `lambda`：匿名函数表达式，可以写在需要函数对象的任何位置，例如 `key=lambda w: len(w)`。它等价于一个只含 `return` 的小函数；D3 已用过，这里只做参数传递。
- `apply_twice(func, value)`、`for_each(items, action)` 是本日自定义的高阶函数，不是 Python 内置函数。

## 代码对照（6 例，真实输出见 `.out`）

```python
def last_char(word):          # 排序键函数：取最后一个字母
    return word[-1]

words = ["banana", "apple", "cherry", "fig"]
print(sorted(words, key=last_char))
# ['banana', 'apple', 'fig', 'cherry']
```

```python
def apply_twice(func, value):
    return func(func(value))  # 同一个函数对象被调用两次

def add_three(n):
    return n + 3

print(apply_twice(add_three, 10))   # 16
print(apply_twice(lambda n: n * 2, 10))  # 40
```

```python
def for_each(items, action):
    for item in items:
        action(item)          # 对每个元素回调一次

def report(item):
    print(f"处理 {item}，平方为 {item * item}")

for_each([1, 2, 3], report)   # report 被调用 3 次
```

## 易错点

- **`key=last_char` 不能写成 `key=last_char(word)`**：后者会在调用 `sorted` 之前就执行函数，传进去的若是整数，`sorted` 随后会尝试把整数当函数调用，报 `TypeError: '...' object is not callable`；而且 `word` 在 `sorted` 外并不存在。
- **传函数名 vs 传调用结果**：`call_with_d4(shout)` 把函数对象交给 `callback`，得 `D4!`；`call_with_d4(shout("hello"))` 传进去的是字符串 `"HELLO!"`，再写 `callback("d4")` 报 `TypeError: 'str' object is not callable`。
- **回调的参数个数要匹配**：`for_each` 每次只传一个 `item`，所以 `report` 只接收一个参数；回调若要求两个参数就会 `TypeError`。
- **`sorted` 返回新列表**：原列表 `words` 的顺序不变；需要保留结果时赋值给新变量。
- **lambda 只适合简单表达式**：逻辑一多可读性下降，复杂动作优先写 `def` 命名函数，再把函数名传进去。

## 暂停练习（本人填写，实际输出为 AI 运行证据）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 命名函数作 `key` | 待本人填写 | `['banana', 'apple', 'fig', 'cherry']`；`r` | 待判定 | 待本人填写 |
| 2 lambda 作 `key` | 待本人填写 | 升序 `['fig', 'kiwi', 'banana', 'strawberry']`；降序 `['strawberry', 'banana', 'kiwi', 'fig']` | 待判定 | 待本人填写 |
| 3 `apply_twice` | 待本人填写 | `16` / `40` | 待判定 | 待本人填写 |
| 4 `for_each` 回调 | 待本人填写 | 开始处理、三行平方结果、结束处理 | 待判定 | 待本人填写 |
| 5 传函数名 vs 传调用结果 | 待本人填写 | `D4!` / `function` / `HELLO!` / `TypeError: 'str' object is not callable` | 待判定 | 待本人填写 |
| 6 字典取函数再传参 | 待本人填写 | `True` / `81` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. 按末字母排序：`banana`(a)、`apple`(e)、`fig`(g)、`cherry`(y)；`last_char("pear")` 是 `"r"`。
2. 按长度：`fig`(3)、`kiwi`(4)、`banana`(6)、`strawberry`(10)；降序把最长放前面。`sorted` 本身返回新列表。
3. `add_three` 调用两次：`10 → 13 → 16`；乘以 2 调用两次：`10 → 20 → 40`。`apply_twice` 不关心具体动作，只负责调用两次。
4. `for_each` 依次把 `1、2、3` 传给 `report`，所以先打印“开始处理”，再打印 `1→1、2→4、3→9` 三行，最后打印“结束处理”。开始/结束文字在回调外层，不随元素重复。
5. `shout` 不加括号传的是函数对象，`callback("d4")` 调它得 `D4!`；`shout("hello")` 立刻调用得到字符串 `HELLO!`，字符串不可调用，所以报 `TypeError`。
6. `chosen = strategies["平方"]` 指向的就是 `square`，所以 `is` 为 `True`；`apply_twice(square, 3)` 先算 `3*3=9`，再算 `9*9=81`。

</details>

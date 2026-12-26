# D4-3 函数作为返回值：工厂函数与闭包笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/higher_order_return.py`（真实输出见 `higher_order_return.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **工厂函数**：外层函数接收配置（如 `n = 3`），内部定义使用该配置的内层函数，最后 **返回内层函数对象**（`return inner`，不加括号）。调用工厂才生产出真正的功能函数：`times3 = make_multiplier(3)`。
2. **`return inner` 与 `return inner()` 不同**：前者交回函数对象，得到类型 `function`，之后可以再调用；后者在工厂内部立刻调用内层函数，交回的是它的返回值（本站对照例是字符串 `str`）。
3. **每次调用工厂都是一次新的生产**：`make_multiplier(2)` 调用两次得到两个不同的函数对象，各自有独立的闭包单元（都捕获配置 `2`）；把生产出的函数存进列表，稍后调用仍带着各自的配置。

## 这份知识和 D3 闭包的关系

D3 学的是「闭包是什么」；D4-3 是用「外层返回内层函数」来**生产函数**：外层参数 `n` 被内层引用为自由变量，外层返回内层函数对象时，`n` 的值保存在该函数对象的闭包单元里。`co_freevars`、`__closure__`、`cell_contents` 的用法沿袭 D3。

## 新函数 / 语法先说明（是什么 / 干什么）

- **lambda 工厂**：`return lambda x: x + n` 直接返回一个匿名函数对象；与先 `def add(x): return x + n` 再 `return add` 等价，`n` 同样被闭包捕获。lambda 只能写一个表达式，不能写多条语句。
- **f-string**：`f"{prefix}，{name}！"` 把变量值嵌入字符串，返回普通 `str`，不是函数。
- **`type(obj).__name__`**：查看对象类型名；函数对象显示 `function`，字符串显示 `str`。

## 代码对照（6 例，真实输出见 `.out`）

```python
def make_multiplier(n):       # 外层：工厂，n 是配置
    def multiply(x):          # 内层：真正干活的函数
        return x * n          # n 是自由变量 / 闭包变量
    return multiply           # 返回函数对象，不加括号

times3 = make_multiplier(3)   # 生产一个“乘以 3”的函数
times10 = make_multiplier(10) # 再生产一个“乘以 10”的函数
print(times3(7))              # 21
print(times10(7))             # 70
```

```python
# return inner 与 return inner() 对照
def outer_return_function():
    def inner():
        return "我是内层函数的返回值"
    return inner              # 得到函数对象：function

def outer_return_result():
    def inner():
        return "我是内层函数的返回值"
    return inner()            # 立刻调用：得到字符串：str
```

```python
def make_adder(n):
    return lambda x: x + n    # lambda 工厂

add5 = make_adder(5)
add20 = make_adder(20)
print(add5(3), add20(3))      # 8 23
```

## 易错点

- **忘记加括号调用工厂结果**：`make_multiplier(3)` 是函数对象，要算结果必须写 `make_multiplier(3)(7)` 或先赋给变量；只写 `make_multiplier(3)` 不会算乘法。
- **在工厂里写成了 `return inner()`**：这样返回的是内层函数执行结果，不能再调用；只有确实想立刻求值时才写括号。
- **以为配置相同就是同一个函数**：`times2_a is times2_b` 为 `False`；即使 `n` 同为 2，两次调用也生成两个新对象、两个新闭包单元。`tuple(cell.cell_contents ...)` 都显示 `(2,)` 只是捕获的配置相同。
- **lambda 工厂返回的是函数对象**：`type(add5).__name__` 为 `function`，不是整数；要得到 `8` 要调用 `add5(3)`。
- **较复杂的逻辑用 `def`**：工厂里需要多条语句或条件分支时，lambda 写不下，用嵌套 `def` 更清楚。

## 暂停练习（本人填写，实际输出为 AI 运行证据）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 `make_greeter` 工厂 | 待本人填写 | `function`；`你好，同学！` | 待判定 | 待本人填写 |
| 2 `return inner` vs `inner()` | 待本人填写 | `function` / `str`；内容两行相同字符串 | 待判定 | 待本人填写 |
| 3 `make_multiplier` | 待本人填写 | `21` / `70` | 待判定 | 待本人填写 |
| 4 两次工厂独立 | 待本人填写 | `False`；`10 16`；`(2,) (2,)` | 待判定 | 待本人填写 |
| 5 lambda 工厂 | 待本人填写 | `function`；`8 23` | 待判定 | 待本人填写 |
| 6 保存后再调用 | 待本人填写 | `['[提示] 任务已处理', '[警告] 任务已处理', '[完成] 任务已处理']` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `make_greeter("你好")` 返回内层 `greet` 函数对象，类型 `function`；`hello("同学")` 调用它，`prefix` 已保存在闭包中，得到 `"你好，同学！"`。
2. `outer_return_function()` 返回 `inner` 函数对象；`outer_return_function()()` 再调用才得到字符串。`outer_return_result()` 在返回前已经执行 `inner()`，直接得到 `str`。
3. `times3(7)` 中 `x=7`、自由变量 `n=3`，得 21；`times10(7)` 得 70。两次 `make_multiplier` 调用各建了一个闭包。
4. 两次调用工厂各创建新的函数对象和新的闭包单元，配置都是 2，所以 `is` 为 `False`，`times2_a(5)=10`、`times2_b(8)=16`；取出闭包单元内容均为 `(2,)`，是相同的配置值、不是同一个对象。
5. `make_adder` 返回 lambda 函数对象，类型 `function`；`add5(3)=8`、`add20(3)=23`，两个加法器分别记住 5 和 20。
6. 三个格式化函数在创建时分别捕获 `"提示"`、`"警告"`、`"完成"`；保存进列表后再逐个调用，仍各自读取自己的闭包配置，所以输出三个带不同前缀的字符串。

</details>

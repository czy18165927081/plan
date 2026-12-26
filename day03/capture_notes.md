# D3-3 变量捕获与循环陷阱笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day03/capture_traps.py`（真实输出见 `capture_traps.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **迟绑定**：闭包捕获的是变量绑定，不是定义瞬间的数值快照；循环里创建的多个函数若共享同一个循环变量，调用时都会读到它的最终值。
2. **两种常用修法**：默认参数绑定（`lambda i=i: i`，在定义时把当前值存进默认参数）或工厂函数（每轮调用一次外层函数，产生独立绑定）。
3. **默认参数定义时求值**：默认参数只在 `def` 执行时求值一次；可变默认对象（如 `[]`）会跨调用共享，应改用 `None` 在函数体内新建。

## 新写法先说明（是什么 / 干什么）

- `lambda i=i: i`：匿名函数写法，`lambda 参数: 返回值`；`i=i` 是「形参名=默认参数值」，左边是形参、右边在定义时求值，用来冻结当前循环值。
- `[make_getter(i) for i in range(3)]`：列表推导式，循环调用工厂函数并把每次返回的函数收集成列表。
- `sorted(cache)`：内置函数，返回字典键排序后的列表，仅用于稳定打印缓存内容。

## 代码对照（6 例，真实输出见 .out）

陷阱（例 1）：

```python
funcs = []
for i in range(3):
    funcs.append(lambda: i)

print([f() for f in funcs])   # [2, 2, 2]，循环结束时 i == 2
```

修法 A：默认参数绑定（例 2）：

```python
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)

print([f() for f in funcs])   # [0, 1, 2]
```

修法 B：工厂函数（例 3）：

```python
def make_getter(value):
    def getter():
        return value
    return getter

funcs = [make_getter(i) for i in range(3)]
print([f() for f in funcs])   # [0, 1, 2]
```

捕获取决于调用时机（例 6）：

```python
immediate = []
deferred = []
for i in range(3):
    immediate.append((lambda v: v)(i))   # 立刻调用，传入当前 i
    deferred.append(lambda: i)           # 延后调用，读到最终 i
```

## 易错点

- `lambda i=i: i` 两处 `i` 含义不同：形参 `i` 遮蔽外层 `i`，默认值 `i` 在定义时取外层当前值。
- 默认参数修改用 `None` 哨兵，不要写 `bucket=[]`；这与 D1 函数默认参数求值时机是同一条规则。
- 例 5 说明捕获的是绑定：另一个闭包 `bump()` 改了 `value`，`read()` 随后读到 `11`。

## 暂停练习（本人填写）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 循环捕获陷阱 | 待本人填写 | `[2, 2, 2]` | 待判定 | 待本人填写 |
| 2 默认参数修复 | 待本人填写 | `[0, 1, 2]` | 待判定 | 待本人填写 |
| 3 工厂函数修复 | 待本人填写 | `[0, 1, 2]` | 待判定 | 待本人填写 |
| 4 可变默认参数 vs `None` | 待本人填写 | `[1, 2] [1, 2]` / `[1] [2]` | 待判定 | 待本人填写 |
| 5 捕获绑定不是快照 | 待本人填写 | `10` / `11` | 待判定 | 待本人填写 |
| 6 立即调用 vs 延后调用 | 待本人填写 | `[0, 1, 2]` / `[2, 2, 2]` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. 三个 `lambda` 共享同一个 `i`，循环结束后 `i=2`，调用时都返回 `2`。
2. `lambda i=i: i` 每轮把当前 `i` 求值并绑定到该函数的默认参数上，调用时读自己的形参。
3. 每轮调用 `make_getter(i)` 都新建一个外层作用域，各自持有独立的 `value`。
4. `bucket=[]` 只在定义时创建一次，两次调用共享；`bucket=None` 在函数体内新建空列表。
5. `read` 与 `bump` 共享外层 `value` 绑定，`bump` 改写后 `read` 读到新值。
6. 立即调用在当轮拿到当前值；延后调用统一读到循环最终值。

</details>

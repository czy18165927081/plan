# D3-4 计数器与状态保存函数笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day03/counter_state.py`（真实输出见 `counter_state.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **计数器模板**：外层放状态变量，内层用 `nonlocal` 改它并返回新值，外层返回内层函数（或函数组）。
2. **多实例独立**：每调用一次工厂函数，就新建一个外层作用域；不同实例的状态互不干扰。
3. **状态保存**：闭包可保存累加总和、历史列表、缓存字典等；原地修改（如 `items.append`）不需要 `nonlocal`，重绑定（如 `items = items + [x]`）需要。

## 新写法先说明（是什么 / 干什么）

- `make_counter(start=0, step=1)`：自定义计数器工厂；`start` 是初值，`step` 是每次递增步长，返回 `(递增函数, 重置函数, 读当前值函数)` 三元组。
- `list(history)`：内置函数 `list()` 把列表复制一份返回，避免 snapshot 暴露内部可变列表。
- `if x not in cache:`：判断键是否已存在于字典；不存在才计算并写入，实现「计算一次、后续复用」的缓存。

## 代码对照（6 例，真实输出见 .out）

标准计数器（例 1）：

```python
def make_counter():
    count = 0

    def next_count():
        nonlocal count
        count += 1
        return count

    return next_count
```

多实例独立（例 2）：

```python
c1 = make_counter()
c2 = make_counter()
print(c1(), c1())   # 1 2
print(c2())         # 1，与 c1 独立
```

状态保存：累加器（例 4）与缓存（例 5）：

```python
def make_accumulator():
    total = 0
    history = []

    def add(value):
        nonlocal total
        total += value
        history.append(value)
        return total

    def snapshot():
        return total, list(history)

    return add, snapshot
```

## 易错点

- 例 3 的 `reset()` 把 `count` 设回 `start`，而非 `0`：重置依赖工厂参数，也由闭包保存。
- 例 5 缓存只在首次计算时打印「计算: 4 / 计算: 6」，第二次 `square(4)` 直接命中缓存返回 `16`。
- 例 6 `append_only` 原地改列表不需 `nonlocal`；`rebind` 用 `items = items + [x]` 重新绑定名字，必须写 `nonlocal`（呼应 D2「重绑定 vs 原地修改」）。

## 暂停练习（本人填写）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 `nonlocal` 计数器 | 待本人填写 | `1 2 3` | 待判定 | 待本人填写 |
| 2 多实例独立 | 待本人填写 | `1 2` / `1` | 待判定 | 待本人填写 |
| 3 可配置计数器与 `reset` | 待本人填写 | `15 20 25` / `25` / `15 15` | 待判定 | 待本人填写 |
| 4 累加器与快照 | 待本人填写 | `3 8 10` / `(10, [3, 5, 2])` | 待判定 | 待本人填写 |
| 5 带缓存的平方函数 | 待本人填写 | `16 16 36` / `[4, 6]` | 待判定 | 待本人填写 |
| 6 原地改 vs 重绑定 | 待本人填写 | `[1]` / `[1, 2]` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `nonlocal count` 让三次调用修改同一个 `count`。
2. `make_counter()` 调用两次产生两个独立外层作用域与 `count`。
3. 初值 `10`、步长 `5`：三次递增得 `15, 20, 25`；`reset` 回到 `10`，再递增得 `15`。
4. `total` 累加 `3+5+2=10`，`history` 记录 `[3, 5, 2]`；`list(history)` 返回副本。
5. `square(4)` 首次计算缓存 `16`，第二次直接复用；`square(6)` 计算得 `36`。
6. `append` 原地修改列表对象，名字绑定不变；`items + [x]` 生成新列表并重绑定 `items`，需 `nonlocal`。

</details>

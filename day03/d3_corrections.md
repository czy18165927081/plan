# D3-5 闭包综合练习与 Debug 记录（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day03/closure_drills.py`（真实输出见 `closure_drills.out`，8/8 与 AI 参考预测一致）。
> 边界：本文件记录 AI 侧参考预测、实际输出与根因；「本人预测 / 对/错 / 本人原因」列留空，不代填、不代判。

| 题号 | 本人预测 | 实际输出 | 对/错 | 根因（AI 解释） | 本人原因 |
| --- | --- | --- | --- | --- | --- |
| 题 01 | 待本人填写 | `12` | 待判定 | `outer(3)` 的 `a=3` 被 `inner` 捕获，`3 * 4 = 12` | 待本人填写 |
| 题 02 | 待本人填写 | `[3, 3, 3, 3]` | 待判定 | 四个 `lambda` 共享循环变量 `i`，循环结束 `i=3` | 待本人填写 |
| 题 03 | 待本人填写 | `[0, 1, 2, 3]` | 待判定 | `lambda i=i: i` 在定义时冻结每轮当前值 | 待本人填写 |
| 题 04 | 待本人填写 | `(1, 2, 1, 3)` | 待判定 | `a`、`b` 是两次 `make()` 的独立实例，各自计数 | 待本人填写 |
| 题 05 | 待本人填写 | `UnboundLocalError: cannot access local variable 'n' where it is not associated with a value` | 待判定 | `inner` 内 `n = n + 1` 使 `n` 编译期判为局部，读取时未绑定；须加 `nonlocal n` | 待本人填写 |
| 题 06 | 待本人填写 | `(1, 99)` | 待判定 | `read` 与 `set_x` 共享外层绑定；`set_x(99)` 后 `read` 读到新值 | 待本人填写 |
| 题 07 | 待本人填写 | `(['a', 'b'], ['a', 'b'])` | 待判定 | 可变默认参数 `box=[]` 只在定义时创建一次，两次调用共享同一列表 | 待本人填写 |
| 题 08 | 待本人填写 | `('L:True', 'L:False', 'L:True', (3, True))` | 待判定 | `flip` 用 `nonlocal` 同时切换 `state` 并累加 `calls`，`stats` 读取同一绑定 | 待本人填写 |

## 典型错题修正版

题 05（漏写 `nonlocal`）：

```python
def outer():
    n = 1

    def inner():
        nonlocal n
        n = n + 1
        return n

    return inner()
```

题 07（可变默认参数）：

```python
def collect(v, box=None):
    if box is None:
        box = []
    box.append(v)
    return box
```

题 02（循环捕获陷阱，两种修法任选）：

```python
fs = [lambda i=i: i for i in range(4)]
```

```python
def make_getter(i):
    def getter():
        return i
    return getter

fs = [make_getter(i) for i in range(4)]
```

> 本人复核：请把「预测 → 实际 → 根因 → 修正版」中自己答错或未说清的题重做一遍，不把「脚本运行通过」等同于「解释得清」。

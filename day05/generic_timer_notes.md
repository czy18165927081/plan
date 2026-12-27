# D5-1 通用计时装饰器：`*args`、`**kwargs` 与返回值

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 运行命令：`PYTHONIOENCODING=utf-8 python day05/generic_timer.py`
> 真实输出：`day05/generic_timer.out`（22 行，exit code 0）；脚本：`day05/generic_timer.py`。

## 1. 今天只要会 3 条

1. **收得全**：`wrapper(*args, **kwargs)` 能接住调用方传来的任意位置实参与关键字实参；`*args` 在函数内是元组，`**kwargs` 是字典。
2. **转得对**：调用原函数必须写成 `func(*args, **kwargs)`——`*` 把元组拆成位置实参，`**` 把字典拆成关键字实参。
3. **还得回**：先写 `result = func(*args, **kwargs)`，再 `return result`。只调用不返回，调用方拿到的是 `None`，原函数的返回值就丢了。

## 2. 新语法 / 属性先说明（是什么、干什么）

### 2.1 `*args` 与 `**kwargs`

- **是什么**：函数定义里 `*args` 收集多余的位置实参，函数内是**元组**；`**kwargs` 收集多余的关键字实参，函数内是**字典**。名字 `args`、`kwargs` 是习惯写法，星号才是语法关键。
- **干什么**：让 `wrapper` 不必提前知道原函数有几个参数，先原样接住，再在调用原函数时用 `*`、`**` 拆包交回去。
- **对照**：

| 位置 | 写法 | 作用 |
| --- | --- | --- |
| `def wrapper(*args, **kwargs):` | 定义时带星号 | 收集：调用方给多少，就收成元组／字典 |
| `func(*args, **kwargs)` | 调用时带星号 | 拆包：把元组／字典还原成实参列表交给 `func` |

### 2.2 返回值接力

- `result = func(*args, **kwargs)` 把原函数执行后的返回值保存在局部变量 `result` 里。
- `return result` 把这同一个对象交还给调用方；返回值可以是数字、字符串、字典、`None` 或任何对象，`wrapper` 都不应改变它。

### 2.3 `time.perf_counter()`

- **是什么**：标准库 `time` 提供的单调高精度计时器，返回程序运行过程中的计数值，不受系统时钟被手动调整的影响。
- **干什么**：计时要在原函数执行前取 `start`、执行后取一次并相减，差值才是这次调用的耗时。本脚本中 `time.sleep(0.02)` 用来让 `warm_up` 的耗时可观察。
- 计时只包住原函数执行本身；打印耗时发生在取完终点之后，不把打印开销算进本次耗时。

## 3. 代码对照（6 例，真实输出见 `.out`）

核心代码在 `day05/generic_timer.py:10-18`：

```python
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  计时：{func.__name__} 耗时 {elapsed:.4f} 秒")
        return result

    return wrapper
```

| 案例 | 调用 | 实际输出要点 | 说明 |
| --- | --- | --- | --- |
| 1 | `warm_up()` | 开始执行 → 执行完毕 → `计时：warm_up 耗时 0.02xx 秒`；返回值 `None` | 无参无返回仍可用，和 D4 调用方式兼容；耗时每次会波动 |
| 2 | `add(2, 3)` | `计时：add 耗时 0.0000 秒`；`add(2, 3) -> 5` | 位置实参被 `*args` 收住并转发；`return result` 把 5 交回 |
| 3 | `add(b=10, a=4)` | `add(b=10, a=4) -> 14` | 关键字实参被 `**kwargs` 收住并转发；参数按名字匹配，传参顺序不影响结果 |
| 4 | `describe("D5", 6, mode="混合调用")` | `describe('D5', 6, mode='混合调用') -> D5 共 6 项（模式：混合调用）` | 位置 + 仅关键字参数都原样到达原函数 |
| 5 | `make_summary([1, 2, 3, 4])` | `make_summary([1, 2, 3, 4]) -> {'count': 4, 'sum': 10}` | 容器作为返回值也被原样交还，不丢类型 |
| 6 | 手工包装 `multiply` 后检查元信息 | 原始：`multiply / '返回 a * b。'`；包装后：`wrapper / None`；`__name__` 是否仍为 `multiply`：`False` | 本节的 `timer` 还没加 `@functools.wraps`；D5-3 修复 |

> 关于耗时数字：`time.perf_counter()` 的读数随机器负载变化。仓库 `.out` 是 2026-12-26 的当次真实输出；二次复跑时把 `数字.数字` 统一归一化后逐字一致。`add` 等极短函数显示 `0.0000` 秒是正常的（小于 0.00005 秒会四舍五入显示为 0.0000）。

## 4. 三层执行过程（以 `add(2, 3)` 为例）

1. **装饰阶段**：`@timer` 等价于 `add = timer(add)`。`timer` 返回 `wrapper`，名字 `add` 重新绑定到 `wrapper`；原函数对象被闭包里的 `func` 记住。
2. **调用阶段**：`add(2, 3)` 实际调用 `wrapper(2, 3)`；`args == (2, 3)`，`kwargs == {}`。
3. **计时开始**：`start = time.perf_counter()`。
4. **调用原函数**：`func(*args, **kwargs)` 展开为 `func(2, 3)`，得到结果 5，存入 `result`。
5. **计时结束并打印**：`elapsed = time.perf_counter() - start`，打印函数名与耗时。
6. **返回值**：`return result` 把 5 交给最外层 `print("  add(2, 3) ->", add(2, 3))`。

## 5. 易错点（根因一句话）

1. **只写 `def wrapper(*args):`，漏 `**kwargs`**：关键字实参进不来，会报 `TypeError ... got an unexpected keyword argument 'a'`（见 `d5_drills.py` 题 01）。
2. **调用了原函数但没 `return`**：原函数函数体确实执行了，返回值却留在 `wrapper` 内部，调用方拿到 `None`（题 02）。
3. **写成 `func(args, kwargs)` 忘记拆包**：把元组和字典当成两个位置实参整体传进去，报参数个数不匹配（题 03）。
4. **`@timer` 还没加 `@wraps` 就检查 `__name__`**：会看到 `wrapper`；这是本节的已知遗留，不是运行错误，D5-3 解决。
5. **在 `time.sleep` 前只取一次时间**：那只是一个时间点，不是耗时；必须取两次作差。

## 6. 暂停练习（先填预测，再看折叠答案）

> 本人预测、对错、原因三列**留空由本人填写**；最后一列是 AI 实测结果，供对照。

| 题号 | 预测题 | 本人预测（留空） | 对错（留空） | 原因（留空） | 实际输出（AI 实测） |
| --- | --- | --- | --- | --- | --- |
| 1 | 用本节 `@timer` 装饰 `def add(a, b): return a + b`，执行 `add(2, 3)`，最终返回值是多少？会先打印计时还是先返回？ |  |  |  | 返回 `5`；先打印计时行，再在调用方打印 `add(2, 3) -> 5`（见案例 2） |
| 2 | `add(b=10, a=4)` 的返回值是多少？`**kwargs` 如何把 `b`、`a` 交回原函数？ |  |  |  | 返回 `14`；`kwargs == {'b': 10, 'a': 4}`，拆包后按参数名匹配（见案例 3） |
| 3 | 如果把 `wrapper` 里的 `return result` 删掉，但保留函数调用与计时，`add(2, 3)` 的返回值是什么？原函数有没有真正执行？ |  |  |  | 返回 `None`；原函数确实执行过，只是返回值没被交还（对照 `d5_drills.py` 题 02） |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. **返回 5**。`wrapper` 先取 `start`，再调用原函数 `func(2, 3)` 得到 `5`；取终点并打印计时行，最后 `return result`。调用方 `print(..., add(2, 3))` 先等 `add(2, 3)` 求值，所以计时行先出现，随后才是带 `-> 5` 的那行。
2. **返回 14**。`kwargs` 是 `{'b': 10, 'a': 4}`；`func(*args, **kwargs)` 等价于 `func(**{'b': 10, 'a': 4})`，按参数名交给 `a` 与 `b`，`10 + 4 = 14`。字典的插入顺序不影响按名匹配。
3. **返回 None**；原函数已执行。`func(*args, **kwargs)` 那一行确实运行并把 5 算出来，但没有 `return` 把这个值交出去；`wrapper` 隐式返回 `None`。这说明「执行了」和「返回值送达」是两件事。

</details>

## 7. 限界与下一步

- 本节已完成：通用参数转发、返回值原样交还、无参无返回兼容；案例 6 只用于**观察**元信息丢失，不在本节修复。
- D5-2 学「装饰器工厂」：给装饰器再包一层来接收配置（`repeat(times)`）；D5-3 给所有 `wrapper` 加 `@functools.wraps(func)`。
- D6 才把计时、日志与异常记录组合；本节的 `timer` 遇到原函数抛异常时会直接向外传播，不会打印本次耗时行（`elapsed` 与打印都未执行），异常记录留到 D6。

## 8. 本人复盘（留空，可选）

- 我的预测与实测差异：
- 我还说不清的点：
- 我是否能在不看资料时写出通用 `timer`：✅ / ❌（本人勾选）

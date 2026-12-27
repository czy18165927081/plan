# D5-2 装饰器工厂：三层结构与配置复用

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 运行命令：`PYTHONIOENCODING=utf-8 python day05/decorator_factory.py`
> 真实输出：`day05/decorator_factory.out`（30 行，exit code 0）；脚本：`day05/decorator_factory.py`。

## 1. 今天只要会 3 条

1. **外层收配置**：`repeat(times)` 不是直接装饰函数，而是先记住 `times`，返回一个真正的装饰器 `decorator`。
2. **中层收函数**：`decorator(func)` 记住原函数，返回 `wrapper`；这一层必须 `return wrapper`。
3. **内层管调用**：每次调用 `wrapper(*args, **kwargs)`，把参数转发给 `func`，按 `times` 循环执行，最后把最后一次调用的结果交还调用方。

## 2. 新语法 / 函数先说明（是什么、干什么）

### 2.1 装饰器工厂

- **是什么**：一个「返回装饰器的函数」。普通装饰器接收函数并返回包装器；装饰器工厂先接收配置参数，返回那个「接收函数并返回包装器」的装饰器。
- **干什么**：让装饰器能带配置，例如 `@repeat(3)` 的 3、`@require_role("admin")` 的 `"admin"`。
- **三层对照**：

| 层 | 代码骨架 | 收到什么 | 必须返回什么 | 何时执行 |
| --- | --- | --- | --- | --- |
| 外层（工厂） | `def repeat(times):` | 配置 `times` | `decorator` | 遇到 `@repeat(3)` 时立即执行 `repeat(3)` |
| 中层 | `def decorator(func):` | 原函数 `func` | `wrapper` | 紧接着执行 `repeat(3)(say_hi)` |
| 内层 | `def wrapper(*args, **kwargs):` | 每次调用时的实参 | 原函数（或最后一次调用）的结果 | 每次调用 `say_hi(...)` 时执行 |

### 2.2 `@repeat(3)` 的求值顺序

```python
@repeat(3)
def say_hi():
    print("  你好")
```

等价于：

```python
say_hi = repeat(3)(say_hi)
```

分两步看：

1. `repeat(3)` 先执行，返回 `decorator`（闭包里记住 `times = 3`）；
2. 用这个 `decorator` 装饰 `say_hi`：`say_hi = decorator(say_hi)`，返回 `wrapper`，闭包里记住 `func` 与 `times`。

注意与 D4 的 `@timer` 区分：`@timer` 是把原函数直接交给 `timer`；`@repeat(3)` 是先把 `3` 交给 `repeat`，再把返回的装饰器作用到原函数上。两者在 `@` 下的写法只差括号，但调用链不同。

## 3. 代码对照（6 例，真实输出见 `.out`）

核心代码在 `day05/decorator_factory.py:8-18`：

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator
```

| 案例 | 装饰/调用 | 原函数实际被调用次数 | 真实输出要点 | 说明 |
| --- | --- | --- | --- | --- |
| 1 | `@repeat(3)` 装饰 `say_hi`；调用 `say_hi()` | 3 | 打印 3 次「你好」；`返回值: None` | 无参无返回函数可用；`wrapper` 最后返回最后一次结果 `None` |
| 2 | `@repeat(3)` 装饰 `add(a, b)`；调用 `add(2, 3)` | 3 | 3 行 `执行 add(2, 3)`；`最终返回: 5` | 参数转发 + 返回值；循环里每次结果覆盖 `result`，最后交还 |
| 3 | `@repeat(2)` 装饰 `join3(a, b, c="C")`；调用 `join3("D5", "装饰器", c="工厂")` | 2 | 2 行 `执行 join3('D5', '装饰器', c='工厂')`；`最终返回: D5-装饰器-工厂` | 默认参数与关键字实参原样转发 |
| 4 | `@repeat(1)` 的 `once()` 与 `@repeat(0)` 的 `never()` | 1 与 0 | 打印 1 次 `执行 once`，`once() -> 被调用 1 次`；`never()` 无执行行，`never() -> None` | 边界：`range(1)` 执行一次；`range(0)` 不执行，`result` 保持初值 `None` |
| 5 | `twice = repeat(2)` 后分别装饰 `task_a()` 与 `task_b(label)` | 各 2 | `a2() -> A`；`b2('复用') -> B-复用`；各自的执行行各出现 2 次 | 同一个工厂配置 `twice` 可复用；每个被装饰函数得到自己的 `wrapper` |
| 6 | `repeat(2)` 的 `__name__`；用手工包装 `ping2 = twice(ping)` 后比较 `ping2.__name__` 与 `ping.__name__` | 2 | `repeat(2) 返回的是: decorator`；`ping2.__name__: wrapper | ping.__name__: ping` | 工厂尚未用 `wraps` 保护元信息；留 D5-3 修复 |

> 关于案例 5：`twice = repeat(2)` 得到的是闭包里的 `decorator`，它只记住 `times = 2`。每次调用 `twice(task_a)` 或 `twice(task_b)` 都会创建一个新的 `wrapper`，各自记住对应的 `func`，但共享同一个 `times` 配置值。因此 `a2` 与 `b2` 互不串函数，且各自执行 2 次。

## 4. 易错点（根因一句话）

1. **三层里漏 `return wrapper`**：`decorator(func)` 返回 `None`，装饰后函数名绑定为 `None`，调用时报 `TypeError: 'NoneType' object is not callable`（见 `d5_drills.py` 题 04）。
2. **外层漏 `return decorator`**：`repeat(3)` 返回 `None`，`@repeat(3)` 阶段就会报错（本脚本外层已正确 `return decorator`）。
3. **把 `@repeat(3)` 写成 `@repeat`**：`repeat` 会把被装饰的原函数本身当成 `times` 传进去，并直接返回内层函数 `decorator`；此时被装饰的名字绑定成 `decorator`，不是 `wrapper`，调用它时会因缺少 `func` 参数报 `TypeError`。带配置的工厂必须带括号调用，得到真正的装饰器。
4. **把 `@repeat(3)` 当成只调用原函数 3 次但不返回**：若漏 `return result`，原函数会执行 3 次，但调用方拿到 `None`；返回值仍需单独接力。
5. **`times=0` 时以为一定会报错**：本实现不报错，而是一次也不执行并返回 `None`；理解这是由 `result = None` 与空循环共同决定的边界行为。

## 5. 暂停练习（先填预测，再看折叠答案）

> 本人预测、对错、原因三列**留空由本人填写**；最后一列是 AI 实测或按本节实现推导的结果，供对照。

| 题号 | 预测题 | 本人预测（留空） | 对错（留空） | 原因（留空） | 实际输出（AI 实测） |
| --- | --- | --- | --- | --- | --- |
| 1 | `@repeat(3)` 装饰 `def add(a, b): return a + b`，执行 `add(2, 3)`：原函数被调用几次？最终返回多少？ |  |  |  | 调用 3 次；最终返回 `5`（见案例 2） |
| 2 | `@repeat(0)` 装饰 `def never(): print("  执行 never"); return "x"`，调用 `never()`，会打印什么？返回什么？ |  |  |  | 不打印执行行；返回 `None`（按本节实现与案例 4） |
| 3 | 装饰器工厂有哪三层？哪两处必须分别 `return` 什么？如果中层漏写 `return wrapper`，装饰后的名字是什么？ |  |  |  | 外层 `repeat`、中层 `decorator`、内层 `wrapper`；中层必须 `return wrapper`，外层必须 `return decorator`；中层漏写时函数名绑定为 `None`（见 `d5_drills.py` 题 04） |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. 原函数被调用 **3 次**，最终返回 **5**。`repeat(3)` 让 `wrapper` 循环调用 `func(2, 3)` 三次，每次都得 5，`result` 每次被覆盖为 5，最后一次返回给调用方。
2. 不打印「执行 never」，调用方拿到 **`None`**。`range(0)` 为空，循环体一次都不执行，所以不会调用原函数；`result` 初值是 `None`，直接返回它。若希望零次调用时有别的默认值，需要在外层单独设定，不能误以为原函数一定执行过。
3. 三层是：`repeat(times)` 外层收配置，返回 `decorator`；`decorator(func)` 中层收原函数，返回 `wrapper`；`wrapper(*args, **kwargs)` 内层负责每次调用并返回结果。若中层漏 `return wrapper`，`decorator(func)` 返回 `None`，于是 `say_hi = repeat(3)(say_hi)` 把 `say_hi` 绑定成 `None`，之后调用报 `TypeError: 'NoneType' object is not callable`。

</details>

## 6. 限界与下一步

- 本节已完成：装饰器工厂的三层结构、`@repeat(n)` 求值顺序、任意参数转发、返回值接力、`times=0/1` 边界、配置复用。
- 已知遗留：本节的 `repeat` 返回的 `wrapper` 还没用 `@functools.wraps(func)`，所以 `ping2.__name__ == "wrapper"`，`repeat(2).__name__ == "decorator"`（案例 6）。D5-3 的 `@functools.wraps(func)` 加在最内层 `wrapper` 上；工厂返回的 `decorator` 只是中间函数，不参与原函数名复制。
- D5-4 的 `log_calls` 是普通装饰器（直接写 `@log_calls`，与 D4 的 `@timer` 同层）；D5-5 的 `require_role("member")` 才是带配置的工厂。D6 才把多个装饰器组合。

## 7. 本人复盘（留空，可选）

- 我能不看资料写出三层骨架了吗：✅ / ❌（本人勾选）
- 我对案例 5「配置复用」的解释：
- 我还说不清的点：

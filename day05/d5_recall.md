# D5 开始前的 D4 回忆（可选自测模板）

> 用途：用 5 分钟唤醒 D4 的装饰器基础，再开始 D5。本文是**本人回忆模板**；答案栏留空，不代写。若本人选择直接开始 D5 或由 AI 代做，本页可作为可选复习材料。
> 对应 D4 资料：`day04/decorator_basics_notes.md`、`day04/timer_decorator_notes.md`、`day04/d4_acceptance.md`。

## 1. 三道回忆题

1. 装饰器的本质是什么？`@with_banner` 作用在 `def greet(): ...` 上，等价于哪一条赋值语句？装饰阶段执行了什么，调用阶段又执行了什么？
2. D4 的基础计时装饰器 `@timer` 有哪三个限制？分别会在 D5 的哪一部分被解决？
3. 写出 D4 基础 `timer(func)` 的骨架（只写关键行），并指出 `time.perf_counter()` 为什么要在原函数前后各取一次。

## 2. 我的回忆（请本人填写）

| 题号 | 我的回答（本人填写） | 对照后自评（对／部分对／不会） |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |

## 3. D4 遗留空白（承接，不代填）

- D4 各站笔记的「本人预测／对错／原因」列：若本人选择自己做，可回补；若选择 AI 代做，按 2026-12-26 新规则作为可选自测，不阻塞验收。
- D4-6 的口头 3 题、六维分账、薄弱点：保留在 `day04/d4_acceptance.md`，本人愿意时可自评，不由 AI 代填。
- D1–D3 历史空白继续记录在各自 `delegated_delivery.md`，不因开启 D5 而自动补齐。

## 4. AI 侧参考要点（折叠；先回忆再展开）

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. 装饰器是接收函数并返回可调用对象的高阶函数；`@with_banner` 等价于 `greet = with_banner(greet)`。装饰阶段（定义 `greet` 时）执行 `with_banner(greet)`，得到包装器并重新绑定到 `greet`；调用阶段（每次 `greet()`）才执行包装器，通常在里面调用原函数。原函数对象本身没有被修改，只是名字重新绑定到包装器。
2. D4 基础版只覆盖无参调用、无返回值函数，且没有用 `functools.wraps` 保留元信息。D5-1 用 `*args, **kwargs` 与 `result = func(...); return result` 解决前两项；D5-3 用 `@functools.wraps(func)` 解决元信息。
3. 骨架：

```python
def timer(func):
    def wrapper():
        start = time.perf_counter()
        func()
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} 耗时 {elapsed:.4f} 秒")

    return wrapper
```

     `perf_counter()` 是单调递增的高精度计时器；只有取原函数执行前后的两次读数并相减，差值才表示这次调用消耗的时间。只取一次只是一个时间点，不是耗时。

</details>

## 5. 自评与进入 D5 的选择

- 我的回忆完成情况（本人填写）：
- 我选择的 D5 执行方式（本人填写「自己做」或「你帮我做」）：____________

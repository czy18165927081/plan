# D4-5 基础计时装饰器与综合 Debug 笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/timer_decorator.py`（真实输出见 `timer_decorator.out`，6/6 案例按结构核对一致；耗时数值每次运行允许波动）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。Debug 逐题订正见 `d4_corrections.md`。

## 今天只要会 3 条

1. **`time.perf_counter()` 用来测「一段操作持续了多久」**：返回一个高分辨率计时器的浮点秒数，但起点没有定义，**单独一个返回值没有绝对意义**；必须在操作前取一次 `start`、操作后取一次 `end`，用 `end - start` 得到耗时。它会计入 `time.sleep()` 的睡眠时间。
2. **计时装饰器怎么工作**：外层 `timer(func)` 在装饰时接收原函数并返回 `wrapper`；每次调用被装饰函数时，`wrapper` 取 `start` → 调用 `func()` → 取 `end` → 计算并打印 `end - start`。`@timer` 等价于 `task = timer(task)`；`wrapper` 通过闭包保留原函数，所以能用 `func.__name__` 打印原函数名。
3. **D4 基础版只适用于无参、无返回值函数**：三个限制分别是——不接收参数、丢弃原函数返回值、原函数元信息丢失（`__name__` 变成 `wrapper`）。它们按蓝图分别由 D5 的「带参数装饰器／返回值处理／`functools.wraps`」解决，本站只观察和记录，不要求掌握 D5 的修法。

## 新函数先说明（是什么 / 干什么）

- **`time.perf_counter()`**：`time` 模块里的高精度性能计数器函数，调用后返回一个 `float` 秒数。它用来测短时间段；本次用 `timeout` 之前和之后各调用一次相减。它不是“当前时刻”，不能拿某一次的返回值当绝对开始时间。官方文档注明它包含睡眠时间，且只有两次调用的差值有效。
- **`time.sleep(seconds)`**：让当前调用线程暂停给定秒数（可接受浮点数），用来模拟耗时任务；暂停期间不让出给同线程的其他代码，但现实中耗时仍受系统调度影响，所以 `.out` 的数值每次不同。
- **`f"{elapsed:.4f}"`**：f-string 格式说明符，把浮点数保留 4 位小数显示；只影响打印格式，不改变 `elapsed` 的值。

## 代码对照（6 例，真实输出见 `.out`）

先裸写一次计时：

```python
import time

start = time.perf_counter()
time.sleep(0.05)
elapsed = time.perf_counter() - start
print(f"裸计时耗时: {elapsed:.4f} 秒")
print("耗时不低于 0.04 秒:", elapsed >= 0.04)
```

再把它写成装饰器：

```python
import time

def timer(func):                  # 外层：装饰阶段接收原函数
    def wrapper():                # 每次调用被装饰函数时执行
        start = time.perf_counter()
        func()                    # 调用原函数（闭包变量）
        elapsed = time.perf_counter() - start
        print(f"计时：{func.__name__} 耗时 {elapsed:.4f} 秒")
        # 这里没有 return，调用方拿不到原函数的返回值
    return wrapper                # 返回包装函数对象

@timer                            # 等价于 short_task = timer(short_task)
def short_task():
    time.sleep(0.03)
    print("原函数 short_task 执行完毕")

short_task()
```

当次真实输出摘录（数值会波动）：

```text
案例 1 裸计时 sleep(0.05) 耗时: 0.0504 秒
案例 1 耗时不低于 0.04 秒: True
案例 2 调用被 @timer 装饰的函数:
  原函数 short_task 执行完毕
  计时：short_task 耗时 0.0305 秒
```

## 三个限制与 D5 去向（D4 只观察）

| 限制 | 本站观察证据 | D5 对应内容 |
| --- | --- | --- |
| wrapper 不接收参数 | 案例 6：`@timer` 装饰 `add(a, b)`，调用 `add(1, 2)` 报 `TypeError: timer.<locals>.wrapper() takes 0 positional arguments but 2 were given` | 带参数装饰器：让 wrapper 接收并可转发 `*args, **kwargs` |
| 丢弃原函数返回值 | 案例 5：原函数 `compute_total` 返回 `500500`，被装饰后调用方收到 `None`，类型 `NoneType` | 返回值处理：保存 `func(...)` 的结果并 `return` 给调用方 |
| 原函数元信息丢失 | 案例 4：`task_a.__name__` 为 `wrapper`，原函数名存在闭包 cell 里；`decorator_basics.py` 同样显示 `wrapper` / `save_file` | `functools.wraps`：把原函数的名称、文档等元信息复制到 wrapper 上 |

## 易错点

- **`start = time.perf_counter` 漏括号**：拿到的是内置函数对象，不是数值；`end - start` 报 `TypeError: unsupported operand type(s) for -: 'float' and 'builtin_function_or_method'`。必须写 `time.perf_counter()`。D4-5 题 04。
- **起止顺序写反**：`start - end` 得到负数；要先用 `start`、再执行原函数、最后取 `end`，然后 `elapsed = end - start`。D4-5 题 05。
- **把 `func()` 写成 `func`**：只是取到函数对象，原函数不会执行；wrapper 不会自动调用它。D4-5 题 03。
- **在 `func()` 之前打印耗时**：必须先让原函数跑完再取 `end` 并打印，否则测到的不是执行耗时。
- **误以为耗时应是固定值**：`perf_counter` 是真实单调时钟，调度与系统负载会让数值在小范围波动；自验时看“结构 + 耗时下限”，不逐字比较小数。案例 5 的函数很快，4 位小数可能显示 `0.0000`，不代表没执行（原函数结果仍被忽略、调用方收到 `None`）。
- **`sleep(0.05)` 与阈值**：脚本用 `elapsed >= 0.04` 留出格式与调度余量；不能用 `elapsed == 0.05` 这种精确相等来判断真实耗时。

## 暂停练习（本人填写，实际输出为 AI 运行证据）

| 例子 | 本人预测 | 实际输出（数值会波动） | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 裸计时 | 待本人填写 | `sleep(0.05)` 约 `0.05` 秒；`True` | 待判定 | 待本人填写 |
| 2 `@timer` 基础版 | 待本人填写 | 原函数执行完毕；`short_task` 计时约 `0.03` 秒 | 待判定 | 待本人填写 |
| 3 手动包装 vs 语法糖 | 待本人填写 | 手动包装后与原函数非同一对象（`False`）；两版各打印原函数动作与耗时 | 待判定 | 待本人填写 |
| 4 两个函数各自计时 | 待本人填写 | A 约 `0.02` 秒、B 约 `0.04` 秒；两个包装名均 `wrapper`，闭包原名分别为 `task_a`、`task_b` | 待判定 | 待本人填写 |
| 5 返回值被丢弃 | 待本人填写 | 计时行（`compute_total`，可能显示 `0.0000`）；`500500`；`None`；`NoneType` | 待判定 | 待本人填写 |
| 6 带参函数报错 | 待本人填写 | `TypeError timer.<locals>.wrapper() takes 0 positional arguments but 2 were given`；原函数参数个数 `2` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `start` 在睡眠前、`end` 在睡眠后，`elapsed` 包含 `sleep` 的等待，所以 `>= 0.05` 秒；用 `0.04` 的下限是留调度格式余量，实际 `.out` 为 `0.0504` 秒。
2. `@timer` 等价 `short_task = timer(short_task)`；调用时进入 `wrapper`：先 `start`，再 `func()` 打印“原函数执行完毕”并睡眠约 0.03 秒，然后 `end`、相减、打印 `计时：short_task 耗时 …`。函数名来自闭包中保存的原函数 `func.__name__`。
3. `timer(manual_task)` 每次都新建一个 `wrapper`，所以与 `manual_task` 不是同一对象（`False`）；手动包装与 `@timer` 只是绑定方式不同，调用行为一致，都打印任务动作与计时行（名称分别 `manual_task`、`sugar_task`）。
4. 两个函数各自把 `timer` 调用一次，得到两个独立的 `wrapper`，闭包各自捕获 `task_a` / `task_b` 原函数，所以计时里名称分别是 `task_a`、`task_b`；`wrapper.__name__` 都叫 `wrapper`，不能拿它区分，要区分应看闭包里的原函数名或 D5 的 `wraps`。
5. `compute_total()` 返回 `sum(range(1001)) = 500500`，但 `wrapper` 调用 `func()` 后没有把它返回，`wrapper` 隐式返回 `None`，所以调用方收到 `None`，类型为 `NoneType`；计时行会先打印。修法是 D5 的返回值处理。
6. `wrapper()` 不接收参数，`add(1, 2)` 在进入函数体前就因实参多了而报 `TypeError`；闭包中原函数 `add` 的参数个数仍是 2。修法是 D5 的带参数装饰器。

</details>

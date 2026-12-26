# D4-4 装饰器本质与 `@` 语法笔记（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/decorator_basics.py`（真实输出见 `decorator_basics.out`，6/6 与 AI 参考预测一致）。
> 边界：本笔记为 AI 整理的执行与解释证据；「本人预测 / 对错判定 / 原因」列留空，不代填、不代判。

## 今天只要会 3 条

1. **装饰器是什么**：接收一个函数作为参数，返回一个**包装后的新函数**的函数。包装函数 `wrapper` 在原函数调用前后加上额外动作（如打印开始/结束、计时），原函数对象本身不被修改。
2. **`@` 是语法糖**：`@decorator` 写在 `def` 上方，等价于 `函数名 = decorator(函数名)`。**装饰在 `def` 语句执行时发生一次；包装体的代码在每次调用被装饰函数时运行。**
3. **wrapper 是闭包**：它引用外层 `decorator` 的参数 `func`，所以即使外层已返回，原函数对象仍保存在 `wrapper` 的闭包单元里。D4 的基础版只处理**无参、无返回值**的函数。

## 新语法 / 属性先说明（是什么 / 干什么）

- **`@decorator`**：装饰器语法。读取时记住：定义函数后自动把函数名传给 `decorator`，再让函数名指向返回值；它不是注释，也不是“调用原函数”。
- **`__name__`**：函数对象的名称属性。`original.__name__` 是 `"save_file"`；包装后 `save_file` 这个名字指向 `wrapper`，所以 `save_file.__name__` 变成 `"wrapper"`。这是 D4 基础版的元信息丢失问题，D5 用 `functools.wraps` 处理。
- **`__code__.co_freevars`**：代码对象的自由变量名元组。案例 5 的 `wrapper` 引用外层 `func`，所以是 `('func',)`。
- **`__closure__` 与 `cell.cell_contents`**：`__closure__` 保存闭包单元；`cell_contents` 读取单元里的对象。`save_file.__closure__[0].cell_contents is original` 为 `True`，证明原函数被保留。
- **`wrapper`**：装饰器内部定义的包装函数名，不是 Python 关键字；每写一个装饰器就按此模式定义。

## 代码对照（6 例，真实输出见 `.out`）

手动包装（案例 1）：

```python
def with_banner(func):        # 外层：接收原函数，返回包装函数
    def wrapper():
        print("  === 开始 ===")
        func()                # 调用原函数（闭包变量）
        print("  === 结束 ===")
    return wrapper            # 返回包装函数对象，不加括号

def work():
    print("  执行任务")

wrapped = with_banner(work)   # 手动包一层：work 这个名字没有被改
wrapped()                     # 调用的是 wrapper
```

`@` 语法糖（案例 2）与上面手动包装等价：

```python
@with_banner
def report():
    print("  生成周报")

# 等价于：report = with_banner(report)
report()                      # 打印开始 → 生成周报 → 打印结束
```

装饰的是名字，不是把原函数对象改掉（案例 3）：

```python
original = say_hello
say_hello = with_banner(say_hello)
print(say_hello is original)  # False
original()                    # 直接调用原函数：只打印“你好”，不经过包装
say_hello()                   # 调用包装函数：开始 → 你好 → 结束
```

装饰阶段与调用阶段（案例 4 输出顺序）：

```text
定义被装饰函数之前
装饰阶段：收到函数 task
定义被装饰函数之后，尚未调用
调用阶段：进入 wrapper
原函数 task 正在执行
调用阶段：离开 wrapper
（再次调用 task()：调用阶段的三行再出现一次）
```

## 易错点

- **漏 `return wrapper`**：装饰器返回 `None`，函数名变成 `None`，调用时报 `TypeError: 'NoneType' object is not callable`。D4-5 题 01。
- **误写 `return wrapper()`**：装饰阶段立刻执行包装体，函数名变成包装体返回值 `None`，并且原函数在装饰时就跑了一次；应返回函数对象 `return wrapper`。D4-5 题 02。
- **wrapper 内只写 `func` 不加括号**：只是取到函数对象，没有调用；必须写 `func()`。D4-5 题 03。
- **“装饰时执行”和“调用时执行”混淆**：装饰器外层函数（如 `register`）的函数体在 `def task` 时执行一次；`wrapper` 的函数体在每次 `task()` 时执行。案例 4 中第一次调用前就已经打印了“装饰阶段：收到函数 task”。
- **`@` 之后原函数仍可独立调用**：通过装饰前保存的别名 `original()` 调用，不走包装；但此时名字 `save_file` 已重新绑定，`is` 比较为 `False`。
- **`__name__` 变 `wrapper`**：D4 基础版没有保留原函数元信息；返回值与参数转发也是 D4 的限制，D5 系统处理。
- **装饰顺序**：多个装饰器叠放时从靠近 `def` 的那个开始应用；D4 只要求单装饰器。

## 暂停练习（本人填写，实际输出为 AI 运行证据）

| 例子 | 本人预测 | 实际输出 | 对/错 | 原因（本人写） |
| --- | --- | --- | --- | --- |
| 1 手动包装 | 待本人填写 | 开始 → 执行任务 → 结束（三行带缩进） | 待判定 | 待本人填写 |
| 2 `@with_banner` | 待本人填写 | 开始 → 生成周报 → 结束 | 待判定 | 待本人填写 |
| 3 名字重绑定 vs 原函数 | 待本人填写 | `False`；原函数只打印“你好”；包装名打印开始/你好/结束 | 待判定 | 待本人填写 |
| 4 装饰阶段 vs 调用阶段 | 待本人填写 | 定义前 → 装饰阶段 → 定义后尚未调用 → 两次调用各三行 | 待判定 | 待本人填写 |
| 5 闭包取证与元信息 | 待本人填写 | `('func',)` / `True` / `wrapper` / `save_file`；保存文件、`[完成]` | 待判定 | 待本人填写 |
| 6 每次调用都进入 wrapper | 待本人填写 | 两轮“进入包装函数、原函数 ping 执行”；进入次数 `2` | 待判定 | 待本人填写 |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `wrapped = with_banner(work)` 返回 `wrapper` 函数对象；调用 `wrapped()` 先打印“开始”，再调用闭包里的原函数 `work()` 打印“执行任务”，最后打印“结束”。
2. `@with_banner` 在 `def report` 结束时执行 `report = with_banner(report)`；调用 `report()` 效果与手动包装相同，只是任务内容换成“生成周报”。
3. 先保存 `original = say_hello`，再重新绑定名字 `say_hello = with_banner(say_hello)`；原函数对象没变，所以 `say_hello is original` 为 `False`。`original()` 只执行 `print("  你好")`；`say_hello()` 才是“开始→你好→结束”。
4. `register(task)` 在 `def task` 时被调用一次，所以“装饰阶段：收到函数 task”只出现一次，位于“定义之前/之后”两行之间；`wrapper` 每次被调用都打印“进入 wrapper”“离开 wrapper”并调用 `task()`，两次调用共重复两轮。
5. `wrapper` 只把 `func` 当自由变量，`co_freevars` 为 `('func',)`；唯一的闭包单元内容就是原函数对象，`is original` 为 `True`。但函数对象的 `__name__` 是 `wrapper`，原函数的 `__name__` 是 `save_file`。调用包装函数先执行原函数打印“保存文件”，再打印 `[完成]`。
6. `ping` 已重新绑定为 `wrapper`；每调用一次 `ping()` 就进入一次 `wrapper`，调用一次原函数并把 `"wrapper"` 追加进 `entered`。调用两次，原函数执行两次，`len(entered) == 2`。

</details>

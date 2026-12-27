# D5-3 functools.wraps：保留元信息与签名

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 运行命令：`PYTHONIOENCODING=utf-8 python day05/wraps_meta.py`
> 真实输出：`day05/wraps_meta.out`（30 行，exit code 0）；脚本：`day05/wraps_meta.py`。

## 1. 今天只要会 3 条

1. **给 wrapper 抄名片**：`@functools.wraps(func)` 放在装饰器内部的 `wrapper` 定义上，把原函数的名称、文档、注解等元信息与自定义属性复制给 `wrapper`。
2. **签名被恢复**：`wraps` 会自动给 `wrapper` 添加 `__wrapped__` 指向原函数；`inspect.signature(wrapper)` 默认沿 `__wrapped__` 查找，所以能看到原函数的参数列表，而不是 `(*args, **kwargs)`。
3. **只修元信息，不修逻辑**：`wraps` 不会自动转发参数，也不会自动交还返回值；`wrapper` 仍必须写 `func(*args, **kwargs)` 与 `return result`。

## 2. 新函数 / 属性先说明（是什么、干什么）

### 2.1 `functools.wraps(func)`

- **是什么**：标准库 `functools` 提供的装饰器，用来装饰「装饰器里定义的 `wrapper`」。官方文档说明它是 `update_wrapper()` 的便捷形式，默认把原函数的一组元信息复制到 `wrapper`，并更新 `wrapper.__dict__`，自动设置 `__wrapped__`。
- **干什么**：解决 D4/D5-1/D5-2 的遗留：加了 `wraps` 之后，调试器、日志、文档生成、装饰器叠用看到的是原函数名与说明，而不是千篇一律的 `wrapper`。
- **放哪里**：

```python
def timed_with_wraps(func):
    @functools.wraps(func)          # 紧贴在下面的 wrapper 上
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result

    return wrapper
```

### 2.2 元信息属性与常量

- `__name__`：函数名；`__doc__`：文档字符串；`__annotations__`：形参与返回值上的注解。
- `__dict__`：函数对象上附带的自定义属性字典，例如脚本给 `transfer` 挂了 `retries = 3`。
- `__wrapped__`：`wraps` 自动加上的属性，指向被包装的原函数；可用来做内省、绕过包装器。
- 本机 Python 3.14.6 实测：
  - `functools.WRAPPER_ASSIGNMENTS == ('__module__', '__name__', '__qualname__', '__doc__', '__annotate__', '__type_params__')`
  - `functools.WRAPPER_UPDATES == ('__dict__',)`
  - 不同 Python 版本的属性清单可能略有差异；理解「分配名称/文档/注解等，并更新 `__dict__`」即可，具体以本机输出为准。

### 2.3 `inspect.signature`

- **是什么**：`inspect` 模块中读取可调用对象参数签名的工具。
- **干什么**：不写 `wraps` 时，它只能看到 `wrapper(*args, **kwargs)`；写了 `wraps` 后，它默认跟随 `__wrapped__`，读回原函数的 `(amount: int, *, note: str = '无') -> bool`。这对生成帮助文档、框架参数注入与调试很有用。

## 3. 代码对照（6 例，真实输出见 `.out`）

### 案例 1：裸包装器 vs `@wraps`

`raw_plain`（`day05/wraps_meta.py:12-16`）没有 `wraps`；`raw_wrapped`（`day05/wraps_meta.py:19-24`）使用 `@functools.wraps(func)`。同一个 `transfer(amount: int, *, note: str = "无") -> bool` 分别包装后：

| 观察项 | `plain_transfer`（无 wraps） | `wrapped_transfer`（有 wraps） |
| --- | --- | --- |
| `__name__` | `wrapper` | `transfer` |
| `__doc__` | `None` | `'转账：amount 为正数时返回 True。'` |
| `__wrapped__ is transfer` | 不适用 | `True` |
| 调用 `transfer(10)` 原函数 | `True` | `True` |

此外脚本打印了本机的 `WRAPPER_ASSIGNMENTS` 与 `WRAPPER_UPDATES`（见 2.2）。

### 案例 2：签名恢复

| 对象 | `inspect.signature(...)` 打印结果 |
| --- | --- |
| `plain_transfer` | `(*args, **kwargs)` |
| `wrapped_transfer` | `(amount: int, *, note: str = '无') -> bool` |
| `transfer`（原函数） | `(amount: int, *, note: str = '无') -> bool` |

结论：`wrapped_transfer` 与 `transfer` 的签名逐字一致；`plain_transfer` 只剩通用收集参数。

### 案例 3：注解与自定义属性保留

- `transfer.__annotations__` 与 `wrapped_transfer.__annotations__` 实测都是：

```python
{'amount': <class 'int'>, 'note': <class 'str'>, 'return': <class 'bool'>}
```

- `wrapped_transfer.retries` 输出 `3`：原函数 `__dict__` 里的 `retries` 通过 `WRAPPER_UPDATES = ('__dict__',)` 复制到了包装器。

### 案例 4：通用计时装饰器 + `@wraps`

`timed_with_wraps` 在 `wrapper` 上加了 `@functools.wraps(func)`，内部计时、调用、打印后 `return result`。装饰 `multiply(a, b=1)` 后调用 `multiply(6, 7)`：

- 输出 `[timed] multiply 耗时 0.0000 秒`（数值随运行波动，归一化后一致）；
- 调用方打印 `multiply(6, 7) -> 42`；
- `multiply.__name__ == "multiply"`，`multiply.__doc__ == '返回 a * b。'`。

### 案例 5：多个装饰器叠放

```python
@add_brackets
@add_stars
def headline(text, *, punctuation="!"):
    """给标题加装饰。"""
    return text + punctuation
```

- 装饰顺序从下往上：先 `add_stars`（得到 `*...*`），再 `add_brackets`（给整体加方括号），所以 `headline("D5") -> [*D5!*]`。
- `headline.__name__ / __doc__` 仍是 `headline / '给标题加装饰。'`，因为两个装饰器的 `wrapper` 都用了 `@functools.wraps(func)`。
- `headline.__wrapped__` 指向内层（`add_stars` 包装后的函数），再 `.__wrapped__` 才指向原始 `headline`；脚本直接调用 `headline.__wrapped__.__wrapped__("D5")`，输出 `D5!`（不带星号也不带方括号）。

### 案例 6：装饰实例方法

`class Counter` 的 `increase(self, step=1)` 被 `@record_call` 装饰，而 `record_call` 的 `wrapper` 用了 `@functools.wraps(func)`：

| 调用 | 日志／返回 | 调用后 `counter.value` |
| --- | --- | --- |
| `counter.increase(2)` | `[record_call] increase 返回 2`；调用方打印 `counter.increase(2) -> 2` | 2 |
| `counter.increase(step=3)` | `[record_call] increase 返回 5`；调用方打印 `counter.increase(step=3) -> 5` | 5 |

- `Counter.increase.__name__ == "increase"`，`__doc__ == '增加 step 并返回新值。'`；
- `inspect.signature(Counter.increase)` 输出 `(self, step=1)`：`wraps` 让类上的函数也保留原签名（含 `self`）；
- 调用实例方法时，Python 的绑定机制把 `counter` 作为第一个位置实参传给 `wrapper`，`args` 收到 `(counter, 2)`，再 `func(*args, **kwargs)` 交回原方法，所以 `self.value` 能正确累加。

## 4. 易错点（根因一句话）

1. **`@functools.wraps` 写成注释或放到 `decorator` 上**：它必须紧贴在 `wrapper` 定义上；写到错误位置起不到复制元信息的作用。
2. **以为加了 `wraps` 就会自动返回原函数结果**：`wraps` 只复制元信息、添加 `__wrapped__`；返回值仍要靠 `result = func(...)` 与 `return result`（对照 `d5_drills.py` 题 02 与题 06）。
3. **叠加装饰器时只给外层加 `wraps`**：内层没有 `wraps` 时，外层复制到的名片来自内层 `wrapper`，最终名称仍可能不是原函数；两层包装器都要各自加 `@functools.wraps(func)`。
4. **在实例方法里把 `self` 写死或漏掉**：`wrapper(*args, **kwargs)` 原样转发 `self` 与实参即可，不要单独手动插入 `self`，否则绑定方法时会重复。
5. **把属性清单当成跨版本固定不变**：本机 3.14.6 输出包含 `__annotate__`，与部分版本文档列出的属性名称不同；以运行环境实测为准，关注「复制了什么、用途是什么」。

## 5. 暂停练习（先填预测，再看折叠答案）

> 本人预测、对错、原因三列**留空由本人填写**；最后一列是 AI 实测结果，供对照。

| 题号 | 预测题 | 本人预测（留空） | 对错（留空） | 原因（留空） | 实际输出（AI 实测） |
| --- | --- | --- | --- | --- | --- |
| 1 | 不写 `@wraps` 时，`plain_transfer.__name__` 与 `inspect.signature(plain_transfer)` 分别是什么？ |  |  |  | `wrapper`；`(*args, **kwargs)`（见案例 1、2） |
| 2 | `headline` 叠了 `@add_brackets` 与 `@add_stars`，`headline.__wrapped__.__wrapped__("D5")` 输出什么？`headline("D5")` 呢？ |  |  |  | 直接调用原函数输出 `D5!`；正常调用输出 `[*D5!*]`（见案例 5） |
| 3 | 如果 `timed_with_wraps` 保留 `@wraps` 但删掉 `return result`，`multiply(6, 7)` 返回什么？`multiply.__name__` 还是原函数名吗？ |  |  |  | 返回 `None`；`__name__` 仍是 `multiply`（元信息修复与返回值修复是两件事；返回值现象对照 `d5_drills.py` 题 02） |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. `plain_transfer.__name__` 是 `wrapper`，`inspect.signature(plain_transfer)` 是 `(*args, **kwargs)`；`plain_transfer.__doc__` 是 `None`，注解也为空（裸包装器没有复制原函数的文档与注解）。`inspect.signature` 找不到 `__wrapped__`，只能根据裸包装器的 `*args, **kwargs` 给出通用签名。
2. `headline.__wrapped__` 是内层 `add_stars` 的包装器，它的 `__wrapped__` 才是原始 `headline`；所以 `headline.__wrapped__.__wrapped__("D5")` 直接得到原函数结果 `D5!`；正常 `headline("D5")` 先过 `add_stars` 得 `*D5!*`，再过 `add_brackets` 得 `[*D5!*]`。这展示了装饰是包装器套包装器的洋葱结构，而 `__wrapped__` 可以一层层向内找到原函数。
3. 返回 `None`，因为 `wrapper` 调用了原函数却没把 `result` 交出去；`multiply.__name__` 仍是 `multiply`，因为 `@wraps` 复制元信息与 `wrapper` 是否 `return` 返回值无关。要同时正确，必须保留 `@wraps` 并正确 `return result`。

</details>

## 6. 限界与下一步

- 本节已完成：`wraps` 对名称、文档、注解、`__dict__` 自定义属性、`__wrapped__`、签名的作用；多层装饰与实例方法中的应用。
- 本节 `wraps` 只用于**普通函数与实例方法**；没有展开类装饰器、生成器函数、异步函数的元信息细节，也不在 D5 范围。
- D5-4 的 `@log_calls` 与 D5-5 的 `@require_role` 都要在 `wrapper` 上加 `@functools.wraps(func)`；D6 组合多个装饰器时，每一层的 `wrapper` 都要各自加，才能保证最外层看到的元信息仍属于原函数。

## 7. 本人复盘（留空，可选）

- 我能不看资料说出 `wraps` 修复了哪三类信息吗（名称/文档、签名、自定义属性）：✅ / ❌（本人勾选）
- 我对 `__wrapped__` 与 `inspect.signature` 关系的解释：
- 我还说不清的点：

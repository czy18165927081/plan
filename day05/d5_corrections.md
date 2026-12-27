# D5 订正：Debug 06 与 6 道综合题

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 运行环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 复现命令：`PYTHONIOENCODING=utf-8 python day05/d5_drills.py`
> 真实输出：`day05/d5_drills.out`（32 行，exit code 0）；源码：`day05/d5_drills.py`（240 行）。

## 1. 结论先行

| 题号 | 主题 | 错误版现象（真实输出） | 修正后（真实输出） |
| --- | --- | --- | --- |
| 01 | 漏收 `**kwargs` | `add(a=2, b=3)` 抛 `TypeError ... got an unexpected keyword argument 'a'` | `add_fixed(2, 3)=5`、`add_fixed(a=2, b=3)=5` |
| 02 | 漏 `return result`（trace 装饰器） | 进入包装器并执行原函数，返回 `None`（期望 5） | 返回并打印 `5` |
| 03 | 漏拆包 `*` 与 `**` | `format_score('小明', score=98)` 抛 `TypeError ... takes 1 positional argument but 2 were given` | `小明: 98 分` |
| 04 | 三层工厂漏 `return wrapper` | `@repeat_bad(2)` 后 `announce` 绑定值为 `None`；调用报 `TypeError 'NoneType' object is not callable` | 执行两次，返回 `公告完成` |
| 05 | 漏 `@functools.wraps` | 功能对（`订单 1001（详细=True）`），但 `__name__=wrapper`、`__doc__=None`、签名 `(*args, **kwargs)` | 名称/文档/签名恢复，`__wrapped__` 存在 |
| 06 | 权限通过后漏 `return` | 审批函数体已执行，调用方得到 `None`（期望 `'已批准 5000 元'`） | `admin` 得 `已批准 5000 元`；`member` 仍被 `PermissionError` 拒绝 |

6 题的错误版均能复现，修正版均按预期工作；整个诊断脚本 exit 0。**「错误版能报错/返回 None」与「修正版正确」是两次独立观察**，不是仅凭 exit 0 判断。

## 2. Debug 06：权限装饰器通过后忘了 return（D4 遗留）

### 错误版（`day05/d5_drills.py:197-203`）

```python
def require_admin_bad(func):
    def wrapper(*args, **kwargs):
        if current_user.get("role") != "admin":
            raise PermissionError("需要 admin 角色")
        func(*args, **kwargs)          # 检查通过后漏写 return

    return wrapper
```

### 真实输出（`d5_drills.out` 第 28–29 行）

```text
  [题 06 错误版] 审批函数体已执行，金额=5000
题 06 错误版 approve_budget(5000) 返回值: None （期望 '已批准 5000 元'）
```

### 根因

`func(*args, **kwargs)` 被调用了，原函数内部控制台打印也发生了，但它的返回值没有赋给变量、没有 `return`；`wrapper` 走到函数末尾隐式返回 `None`。权限检查本身是通过的（若没通过会在前面抛异常），所以问题不在权限判断，而在返回值被丢弃。D4 遗留的 Debug 06 正是这个类型；D5-1 的通用计时装饰器、D5-4/D5-5 的 `wrapper` 都必须避免同类错误。

### 修正版（`day05/d5_drills.py:212-219`）

```python
def require_admin_good(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if current_user.get("role") != "admin":
            raise PermissionError("需要 admin 角色")
        return func(*args, **kwargs)   # 检查通过后把结果交还

    return wrapper
```

- 同时补上 `@functools.wraps(func)`，避免修了返回值却丢了元信息。
- 真实输出（第 30–32 行）：

```text
  [题 06 修正版] 审批函数体已执行，金额=5000
题 06 修正版 approve_budget_fixed(5000) 返回值: 已批准 5000 元
题 06 修正版非管理员仍被拒绝: PermissionError 需要 admin 角色
```

- 补充验证：把 `current_user["role"]` 改为 `"member"` 后再调用修正版，仍抛 `PermissionError("需要 admin 角色")`，且审批函数体没有执行。这说明修复返回值没有削弱权限检查。

## 3. 逐题订正

### 题 01：通用 wrapper 漏收关键字参数（`day05/d5_drills.py:11-41`）

- **错误版**（13–17 行）：`def wrapper(*args):` 只收位置参数，再 `func(*args)` 转发。
- **真实现象**：
  - `add(2, 3)` 成功返回 `5`（位置参数没问题）；
  - `add(a=2, b=3)` 报 `TypeError: case_01_missing_kwargs.<locals>.timer_bad.<locals>.wrapper() got an unexpected keyword argument 'a'`。错误发生在 `wrapper` 的入口绑定，还没进入原函数 `add`。
- **根因**：`wrapper` 比原函数少收了一类实参；只要装饰器写了固定签名，就限制住了被装饰函数的调用形态。
- **修正**（29–34 行）：`@functools.wraps(func)`；`def wrapper(*args, **kwargs):`；`return func(*args, **kwargs)`。
- **修正后**：`add_fixed(2, 3) -> 5`，`add_fixed(a=2, b=3) -> 5`。关键字字典被 `**kwargs` 收下并解包转发给原函数。
- **延伸检查**：`timer_good` 有 `@wraps`，元信息不会退化为 `wrapper`；但本题核心是参数转发，不能只看 `__name__`。

### 题 02：调用原函数但没交还返回值（`day05/d5_drills.py:44-76`）

- **错误版**（46–51 行）：`wrapper` 先打印入口，再 `func(*args, **kwargs)`，结果被丢弃。
- **真实现象**：

```text
  [题 02 错误版] 进入包装器
  [题 02 错误版] 原函数 add 正在执行
题 02 错误版 add(2, 3) 返回值: None （期望 5）
```

- **根因**：原函数副作用（打印）发生了，但 `wrapper` 无返回，默认返回 `None`；调用方拿到的是 `None` 而非 `5`。
- **修正**（61–69 行）：`@functools.wraps(func)`；`result = func(*args, **kwargs)`；打印 `拿到返回值`；`return result`。
- **修正后**：

```text
  [题 02 修正版] 进入包装器
  [题 02 修正版] 原函数 add_fixed 正在执行
  [题 02 修正版] 拿到返回值: 5
题 02 修正版 add_fixed(2, 3) 返回值: 5
```

- **与 D5-3 的边界**：`@wraps` 只修元信息，不负责返回值；返回 `result` 的语句仍要手写。反过来只写 `return` 不加 `@wraps`，功能对但元信息会丢（见题 05）。

### 题 03：wrapper 把 `args` / `kwargs` 整体传了进去（`day05/d5_drills.py:79-107`）

- **错误版**（81–85 行）：`return func(args, kwargs)`，把 `args` 元组当成一个位置实参、`kwargs` 字典当成第二个位置实参。
- **真实现象**：`format_score("小明", score=98)` 报 `TypeError: case_03_not_unpacked.<locals>.format_score() takes 1 positional argument but 2 were given`。
- **根因**：`args` 是元组、`kwargs` 是字典，需要 `*` 与 `**` 拆包成原实参序列；整体传过去会被当作两个普通位置实参，`score` 关键字实参也没有真正以关键字形式传入。
- **修正**（96–101 行）：`@functools.wraps(func)`；`return func(*args, **kwargs)`。
- **修正后**：`format_score_fixed('小明', score=98) -> 小明: 98 分`。
- **为什么报错在 `format_score`**：错误版 `wrapper` 没有 `wraps`，但异常文本里出现的 `format_score` 是被调用原函数的名字；诊断时仍要看调用形态与源码，不能只看函数名就以为 wrapper 写对了。

### 题 04：装饰器工厂中间层漏 `return wrapper`（`day05/d5_drills.py:110-153`）

- **错误版**（112–122 行）：`repeat_bad(times)` 返回 `decorator`；`decorator(func)` 内部定义了 `wrapper` 却只 `return decorator`，没有把 `wrapper` 返回出去，`decorator(func)` 实际返回 `None`。
- **真实现象**：

```text
题 04 错误版 @repeat_bad(2) 之后 announce 的绑定值: None
题 04 错误版调用 announce(): TypeError 'NoneType' object is not callable
```

- **根因**：三层调用链「`repeat_bad(2)` → `decorator` → `decorator(announce)` → `wrapper`」在第二拍断了：`@repeat_bad(2)` 把 `decorator(announce)` 的结果绑定到 `announce`，得到 `None`；调用 `None()` 自然 `TypeError`。不是循环次数没生效，而是函数还没执行就已失败。
- **修正**（135–146 行）：`decorator` 内 `return wrapper`；外层 `repeat_good` 仍要 `return decorator`；并补 `@functools.wraps(func)`。
- **修正后**：

```text
  题 04 修正版 announce_fixed 执行一次
  题 04 修正版 announce_fixed 执行一次
题 04 修正版 announce_fixed(): 公告完成
```

- **对照**：D5-5 的 `require_role` 同样是三层，必须两处都 `return`；题 04 的 `times=2` 是配置捕获，与权限阈值一样被闭包记住。

### 题 05：功能正确但没写 `@functools.wraps`（`day05/d5_drills.py:156-190`）

- **错误版**（158–162 行）：`pass_through_bad` 的 `wrapper` 只做 `return func(*args, **kwargs)`，没有 `@functools.wraps(func)`。
- **真实现象**（第 19–22 行）：`fetch_order(1001, detailed=True)` 返回正确的 `订单 1001（详细=True）`，但：
  - `__name__` 为 `wrapper`；
  - `__doc__` 为 `None`；
  - `inspect.signature` 为 `(*args, **kwargs)`。
- **根因**：`wrapper` 本身的名字、文档与签名并没有自动变成原函数的；`wraps` 的工作是把原函数元信息复制过来并设置 `__wrapped__`。功能正确不等于可观测信息正确。
- **修正**（174–179 行）：在 `wrapper` 上紧贴 `@functools.wraps(func)`。
- **修正后**（第 23–27 行）：
  - 返回值仍为 `订单 1001（详细=True）`；
  - `__name__` 为 `fetch_order_fixed`；
  - `__doc__` 为 `'查询订单详情（演示）。'`；
  - 签名为 `(order_id, *, detailed=False)`；
  - `__wrapped__` 存在为 `True`。
- **说明**：错误版/修正版用了两个不同的函数名（`fetch_order` / `fetch_order_fixed`），所以修正版 `__name__` 显示为 `fetch_order_fixed` 是正确结果；要点是它与原函数自身一致，而不再是 `wrapper`。

### 题 06：权限检查通过后漏 `return`（`day05/d5_drills.py:193-231`）

- 完整的错误版、真实输出、根因与修正版已在第 2 节「Debug 06」展开，此处不重复。要点回顾：权限分支先于返回值处理；`raise` 分支正常拒绝，放行分支必须 `return func(*args, **kwargs)`；`@wraps` 不可省略。

## 4. 共因归纳（不是 4 个不同问题）

| 题号 | 本质类别 | 一句话辨别方法 |
| --- | --- | --- |
| 01、03 | 参数接收/转发形态错误 | 先看 `wrapper` 签名是否 `*args, **kwargs`，再看调用原函数时是否拆包 |
| 02、06 | 丢弃返回值 | 看 `wrapper` 中调用 `func` 的那行是否有 `return` 或赋值后 `return result` |
| 04 | 工厂链断裂 | 逐层问「这一层返回的是函数吗」，重点查 `decorator` 末尾是否 `return wrapper` |
| 05 | 元信息未复制 | 看 `wrapper` 上有没有 `@functools.wraps(func)`，以及 `__wrapped__` |

共同点：这些错误大多发生在「装饰器代码本身」，而不是业务函数；业务函数可能执行成功（题 02、06）或根本没有机会执行（题 01、03、04）。调试时应同时观察函数体是否执行、调用方拿到什么、异常类型与元信息，而不是只看脚本有没有报错退出。

## 5. 从 D4 到 D5 的修复闭环

| D4 遗留（D5 目标） | D5 覆盖位置 | 真实证据 |
| --- | --- | --- |
| 基础装饰器只覆盖无参、无返回值函数 | `generic_timer.py`、`decorator_factory.py` | `generic_timer.out` 有位置/关键字/混合/容器返回值；`decorator_factory.out` 有带参、默认参、times=0/1 与多函数复用 |
| `functools.wraps` 未修复 | `wraps_meta.py`，以及 `d5_drills.py` 题 05 的错误/修正对照 | `wraps_meta.out` 的 name/doc/注解/signature/`__wrapped__`；题 05 元信息恢复 |
| Debug 06 | `d5_drills.py` 题 06 错误/修正版 | 错误版返回 `None`；修正版返回 `已批准 5000 元`，member 仍被拒 |

> D5 只声明上述三项在本日材料中得到覆盖；不声称 D4 的全部内容已由本人掌握。D4 Debug 01–05 的修正版已在 D4 交付物中，本文件不复述。

## 6. 自验限制

- 本题集是**教学用诊断脚本**：在 `if __name__ == "__main__":` 中按顺序调用 6 个案例函数，错误版与修正版都真实执行；异常由各案例内部 `try/except` 捕获并打印类型与消息，因此主进程 exit 0。exit 0 只说明诊断脚本自身跑完，不能单独作为全部修正正确的证明；正确性由上表逐项的实际值对照给出。
- 没有跑单元测试框架（本日未引入），没有做性能或并发测试；`inspect.signature` 打印文本已核对，未额外断言全部属性。
- 与 `day04` 的 Debug 06 是否同源未重新打开 D4 脚本逐行比对，依据是 D4 交接登记与 D5 新编写题 06 的复现；如需把「修复 D4 原文件」作为独立交付，需另行确认，不在本次预备材料中冒称。

## 7. 本人复盘（留空，可选）

- 六题中我不看答案能独立找到根因的是哪几题：
- 我下次写装饰器时最先检查的三件事：
- 我仍需要再练的题型：

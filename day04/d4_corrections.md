# D4 综合 Debug 错题订正（AI 代做执行版）

> 运行命令：`PYTHONIOENCODING=utf-8 python day04/d4_drills.py`（真实输出见 `d4_drills.out`，exit code 0）。
> 边界：本文件为 AI 整理的执行与订正证据；「本人预测 / 本人根因」列留空，不代填、不代判。题 06 是 D4 限制的观察题，不要求 D4 修好，只登记 D5 目标。
> 时间数值来自 2026-12-26 当次运行，重新运行会有正常波动（题 05 的 `0.020429` 等只作量级参考）。

## 题 01 漏写 `return wrapper`

- 错误代码（摘要）：
  ```python
  def timer_bad(func):
      def wrapper():
          print("  题 01 错误版包装体执行")
          func()
      # 漏了 return wrapper
  ```
- 错误表现：装饰后的函数名变成 `None`；调用报 `TypeError 'NoneType' object is not callable`。
- 根因：Python 函数没有显式 `return` 时返回 `None`；`@timer_bad` 等价于 `func = timer_bad(func)`，于是名字被重新绑定到 `None`，不再是函数对象。
- 修正版：
  ```python
  def timer_fixed(func):
      def wrapper():
          print("  题 01 修正版包装体执行")
          func()
      return wrapper        # 返回包装函数对象
  ```
- 实测：`题 01 修正版调用:` 后依次打印包装体、原函数两行。
- 本人预测 / 本人根因：待本人填写。

## 题 02 返回 `wrapper()` 而不是 `wrapper`

- 错误代码（摘要）：
  ```python
  def timer_bad(func):
      def wrapper():
          print("  题 02 错误版包装体执行")
          func()
      return wrapper()      # 误加了括号
  ```
- 错误表现：`def` 装饰阶段就立即打印“开始装饰（还没有手动调用）”之后的包装体与原函数两行；装饰后的值为 `None`；再调用报 `TypeError 'NoneType' object is not callable`。
- 根因：`return wrapper()` 在装饰时立刻调用内层函数，返回的是 `wrapper` 的执行结果 `None`；包装函数对象没有被交回。`return wrapper` 才是交回函数对象。
- 修正版：`return wrapper`（去掉括号）；此时装饰阶段只绑定函数，包装体到调用时才执行。
- 实测：修正版调用时打印“修正版包装体执行”和“原函数执行”两行。
- 本人预测 / 本人根因：待本人填写。

## 题 03 wrapper 内只写 `func` 不加括号

- 错误代码（摘要）：
  ```python
  def timer_bad(func):
      def wrapper():
          print("  题 03 错误版包装体执行完毕")
          func              # 只取了函数对象，没有调用
      return wrapper
  ```
- 错误表现：调用只打印包装体那一行，原函数完全没有执行，也没有报错。
- 根因：函数名不加括号是对函数对象的引用，不是调用；语句 `func` 求值后直接丢弃。要通过 `func()` 才会执行原函数。
- 修正版：
  ```python
  def timer_fixed(func):
      def wrapper():
          func()            # 加括号调用原函数
          print("  题 03 修正版：包装体检测到原函数已执行")
      return wrapper
  ```
- 实测：先打印原函数行，再打印包装体检测行。
- 本人预测 / 本人根因：待本人填写。

## 题 04 `time.perf_counter` 漏括号

- 错误代码（摘要）：
  ```python
  def wrapper():
      start = time.perf_counter    # 漏了 ()
      func()
      elapsed = time.perf_counter() - start
  ```
- 错误表现：原函数执行后，相减报 `TypeError unsupported operand type(s) for -: 'float' and 'builtin_function_or_method'`。
- 根因：`time.perf_counter` 不加括号是内置函数对象；`time.perf_counter()` 才是返回浮点秒数的一次调用。浮点数减函数对象类型不支持。
- 修正版：`start = time.perf_counter()`，结束时 `elapsed = time.perf_counter() - start`。
- 实测：修正版原函数执行，打印“修正版耗时 0.0104 秒”（重新运行会波动）。
- 本人预测 / 本人根因：待本人填写。

## 题 05 计时方向写反（`start - end`）

- 错误代码（摘要）：
  ```python
  start = time.perf_counter()
  func()
  end = time.perf_counter()
  elapsed = start - end     # 应为 end - start
  ```
- 错误表现：`elapsed = -0.020284 秒`，`elapsed 为负数: True`。
- 根因：`end` 是较晚的计时读数，`start - end` 得到负数；耗时是“结束减开始”。取数顺序本身是 `start → func() → end`，但最后相减方向反了。
- 修正版：`elapsed = end - start`。
- 实测：修正版 `elapsed = 0.020429 秒`，`elapsed 为正数: True`（数值每次波动）。
- 本人预测 / 本人根因：待本人填写。

## 题 06 D4 限制：丢返回值与带参报错（只观察，D4 不修）

- 现象一（丢返回值）：`total()` 原函数返回 `3`；被基础装饰器包装后调用，收到 `None`。根因：`wrapper` 调用 `func()` 后没有保存结果，也没有 `return`，所以隐式返回 `None`。
- 现象二（带参报错）：被包装的 `add(a, b)` 调用 `add(1, 2)` 报 `TypeError case_06_known_limits_observe_only.<locals>.timer_bad.<locals>.wrapper() takes 0 positional arguments but 2 were given`。根因：基础版 `wrapper()` 不接收参数，实参在进入包装函数前就无法绑定。
- D4 处理：**不修，也不作为 D4 错题扣分**；按蓝图登记为 D5 目标——返回值处理、带参数装饰器（参数转发）。
- 本人预测 / 本人根因：待本人填写。

## 本人预测与自评区（不代填）

| 题号 | 本人预测 | 实际输出是否一致 | 本人根因订正 | 是否掌握 |
| --- | --- | --- | --- | --- |
| 01 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |
| 02 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |
| 03 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |
| 04 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |
| 05 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |
| 06 | 待本人填写 | 待本人填写 | 待本人填写 | 待本人填写 |

## AI 侧执行证据小结（不是本人掌握评分）

- 6/6 题目均产生预期现象；题 01–05 的修正版均通过真实运行验证；题 06 只登记限制，不修改 D4 范围。
- 题 01、02 的 `TypeError` 与题 04 的 `TypeError` 均由脚本 `try/except` 捕获并打印异常类型与消息，因此脚本整体 exit code 为 0；这是“程序正常完成诊断”，不等于“错误代码正确”。

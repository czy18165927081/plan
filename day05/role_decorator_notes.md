# D5-5 带参数的装饰器：@require_role("admin")

> 状态：2026-12-27 已交付（AI 代做）。本人预测与自评为可选练习。
> 环境：Python 3.14.6，Windows；工作目录 `ai-dev-learning`；真实运行日期 2026-12-26。
> 运行命令：`PYTHONIOENCODING=utf-8 python day05/role_decorator.py`
> 真实输出：`day05/role_decorator.out`（16 行，exit code 0）；脚本：`day05/role_decorator.py`。

## 1. 今天只要会 3 条

1. **要写括号**：`@require_role("admin")` 不是直接装饰，而是先调用工厂 `require_role("admin")`，拿到一个「普通装饰器」，再用这个装饰器处理函数。所以要比普通装饰器多一层：外层收配置、中层收原函数、内层 `wrapper` 收调用实参。
2. **进函数之前检查**：权限判断放在 `wrapper` 里、调用 `func` 之前；不通过就 `raise PermissionError(...)`，原函数体不执行，写在业务函数里的 `audit_trail.append(...)` 自然也不会执行；通过才 `return func(*args, **kwargs)`。
3. **缺省拒绝**：`ROLE_RANK.get(role, -1)` 让「当前用户为空」「没有 `role` 字段」「角色名不在 `guest/member/admin` 里」都得到 -1，低于任何合法最低角色，全部拒绝；这比「默认放行」安全。

## 2. 新语法先说明（三层结构和用途）

### 2.1 `@require_role("admin")` 的「两层函数」展开

```python
@require_role("admin")
def delete_account(username):
    ...
```

等价于：

```python
delete_account = require_role("admin")(delete_account)
```

可以拆成三拍看：

| 拍子 | 谁在调用谁 | 结果 | 对应脚本 |
| --- | --- | --- | --- |
| 第一拍：配置 | `require_role("admin")` | 返回 `decorator` 函数，还没接触任何业务函数 | `require_role` 外层（返回 `decorator`） |
| 第二拍：装饰 | `decorator(delete_account)` | 返回 `wrapper`，`min_role` 与 `func` 被闭包记住 | `decorator`（在 `wrapper` 上用 `@functools.wraps(func)`） |
| 第三拍：调用 | `delete_account("temp_user")` | 进入 `wrapper`，先查角色，再决定拒绝或调用原函数 | `wrapper` |

### 2.2 三层各收什么

```python
def require_role(min_role):                 # 收配置；先校验 min_role 是已知角色
    if min_role not in ROLE_RANK:
        raise ValueError(f"未知角色等级：{min_role!r}")

    def decorator(func):                    # 收业务函数
        @functools.wraps(func)
        def wrapper(*args, **kwargs):       # 收本次调用实参
            role = current_user.get("role")
            if ROLE_RANK.get(role, -1) < ROLE_RANK[min_role]:
                raise PermissionError(
                    f"权限不足：{func.__name__} 需要至少 {min_role} 角色，当前角色为 {role!r}"
                )
            return func(*args, **kwargs)

        return wrapper

    return decorator
```

- 对比 D5-2 的 `repeat(3)`：两者都是「工厂 → 装饰器 → wrapper」；`repeat` 用 `times` 控制执行次数，`require_role` 用 `min_role` 控制访问门槛。这就是带参数装饰器的统一骨架。
- `wrapper` 里只有「读当前角色 → 比较等级 → 拒绝或转发」；它不写 `audit_trail`，审计发生在下面的业务函数里。

### 2.3 规则表、当前用户和审计记录

| 名字 | 是什么 | 干什么 | 什么时候读/写 |
| --- | --- | --- | --- |
| `ROLE_RANK` | 字典 `{"guest": 0, "member": 1, "admin": 2}` | 把角色名映射为等级数字，方便比较「至少」 | 只读；模块加载时建立 |
| `current_user` | 模块级字典，初始 `{}` | 模拟「当前登录用户」 | `login_as` **原地**清空并更新它；`wrapper` 每次调用时读取**当时**的 `current_user.get("role")` |
| `audit_trail` | 模块级列表，初始 `[]` | 记录**成功执行**的调用：`(函数名, username)` | 由 `view_profile`（`day05/role_decorator.py:45`）与 `delete_account`（`day05/role_decorator.py:52`）在各自函数体内 `append`；被拒绝的调用进不了函数体，所以不追加 |
| `login_as(name, role=None)` | 辅助函数，无返回值 | 切换演示身份：先 `current_user.clear()`，再写入 `"name"`；只有当 `role is not None` 才写入 `"role"` | `main` 在案例 1–5 开头调用它（案例 6 不重新登录，承接案例 5 的身份）；`role=None` 时字典里没有 `"role"` 键 |
| `try_call(label, func, *args, **kwargs)` | 演示辅助函数 | 在 `try/except PermissionError` 中调用 `func(*args, **kwargs)`：成功打印 `label -> 结果`，被拒打印 `label 被拒绝 -> PermissionError: ...` | 仅用于让 6 个案例在拒绝后继续演示；只捕获 `PermissionError` |

> 读 `current_user` 不需要 `global`（只读取、不重新绑定）；`login_as` 里 `current_user.clear()`、赋值键与 `audit_trail.append(...)` 都是原地修改可变对象，也不需要 `global`。`wrapper` 每次调用重新执行 `current_user.get("role")`，所以切到 `member` 或 `admin` 后检查立即使用新角色，而不是装饰时的旧值。

### 2.4 两个被装饰的业务函数

```python
@require_role("member")
def view_profile(username):
    """查看指定用户的资料。"""
    audit_trail.append(("view_profile", username))
    return f"查看 {username} 的个人资料"


@require_role("admin")
def delete_account(username):
    """删除指定账号（演示）。"""
    audit_trail.append(("delete_account", username))
    return f"已删除账号：{username}（演示）"
```

`guest < member < admin`：`member` 能访问 `member` 接口但不能访问 `admin` 接口；`admin` 同时满足 `member` 与 `admin` 要求（等级比较的传递性）。审计语句写在两个业务函数体内，在权限检查（`wrapper` 中）通过之后才执行。

## 3. 代码对照（6 例，真实输出见 `.out`）

> 脚本按案例依次切换 `current_user`。下表「实际输出」照 `role_decorator.out` 摘录；完整 16 行以文件为准。

| 案例 | 切换成的身份 | 调用 | 实际输出 |
| --- | --- | --- | --- |
| 1 | `guest`（访客） | `view_profile("阿杰")` | `view_profile('阿杰') 被拒绝 -> PermissionError: 权限不足：view_profile 需要至少 member 角色，当前角色为 'guest'` |
| 2 | `member`（阿杰） | `view_profile("阿杰")` | `view_profile('阿杰') -> 查看 阿杰 的个人资料` |
| 3 | `member` | `delete_account("temp_user")` | `delete_account('temp_user') 被拒绝 -> PermissionError: 权限不足：delete_account 需要至少 admin 角色，当前角色为 'member'` |
| 4 | `admin`（管理员） | `delete_account("temp_user")`、`view_profile("阿杰")` | 两次都成功：`delete_account('temp_user') -> 已删除账号：temp_user（演示）`；`view_profile('阿杰') -> 查看 阿杰 的个人资料` |
| 5 | `current_user = {}`（无 role） | `view_profile("阿杰")` | `view_profile('阿杰') 被拒绝 -> PermissionError: 权限不足：view_profile 需要至少 member 角色，当前角色为 None` |
| 6 | 承接案例 5 的身份（未知用户，无 role），不重新登录；打印 `audit_trail`、`view_profile` 元信息与签名 | 不新增调用 | `audit_trail: [('view_profile', '阿杰'), ('delete_account', 'temp_user'), ('view_profile', '阿杰')]`；`view_profile.__name__ / __doc__: view_profile / '查看指定用户的资料。'`；`inspect.signature(view_profile): (username)`；`__wrapped__ 存在: True` |

**审计为什么只有 3 条**：案例 1、3、5 都在 `wrapper` 里抛出 `PermissionError`，调用在进入原函数之前就被拦下，因此没有执行到业务函数体内的 `audit_trail.append`；只有案例 2、4 的三次成功调用（member 查资料、admin 删账号、admin 查资料）被记录，顺序与调用顺序一致。这就是「只有通过的调用才进入函数体」的可见证据。

**拒绝是怎么继续跑完 6 个案例的**：每个拒绝案例的调用方都用 `try/except PermissionError as exc` 接住并打印；异常不会让脚本退出非零。这与 D5-4 的日志装饰器一样：装饰器不吞异常，是**调用方示例**做了捕获展示。

## 4. 易错点（根因一句话）

1. **忘记括号写成 `@require_role`**：这时 Python 会把被装饰的函数对象当作 `min_role` 传给外层；它不是 `ROLE_RANK` 里的角色字符串，`if min_role not in ROLE_RANK` 校验立即不通过，装饰阶段就抛 `ValueError: 未知角色等级：<function ...>`，根本走不到 `decorator`。带参数的装饰器必须写 `@require_role("admin")`。
2. **少一层 `return`**：`require_role` 要 `return decorator`，`decorator` 要 `return wrapper`。外层漏 `return decorator` 时 `@require_role("admin")` 得到 `None`，装饰阶段执行 `None(func)` 会报 `TypeError: 'NoneType' object is not callable`；中层漏 `return wrapper` 时被装饰名字绑定为 `None`，调用业务函数时才报同样的 `TypeError`（对照 D5-2 与题 04 的同类错误）。
3. **装饰时就把用户角色「冻结」**：若写成 `if ROLE_RANK[...] ...` 放在 `decorator` 里、`wrapper` 外，检查只在装饰发生时跑一次，以后切换 `current_user` 不会重新判断；权限检查必须在每次调用时的 `wrapper` 内部。
4. **用 `if role not in ROLE_RANK: return func(...)` 放行**：角色缺失或角色名拼错时默认放行，等于给未知用户开门；应默认拒绝（本脚本用 -1 等级实现）。
5. **以为 `audit_trail` 是 `wrapper` 自动记录的**：本脚本的审计语句写在两个业务函数体内（`day05/role_decorator.py:45` 与 `:52`），`wrapper` 只做权限检查与 `return func(...)`；被拒调用进不了函数体，自然不追加。若把审计搬到 `wrapper`，要明确放在 `func` 成功返回前还是后、是否记录被拒尝试——本日不额外实现「记录被拒尝试」，保持「成功才入审计」的口径。
6. **给 `wrapper` 漏写 `@functools.wraps(func)`**：名称、文档、签名都会退化为 `wrapper` / `(*args, **kwargs)`；`role_decorator.out` 案例 6 的元信息正确，就是因为 `decorator` 里写了它。
7. **误以为这是生产级权限系统**：`current_user` 是进程内可变全局变量，没有认证、令牌校验、持久化或线程隔离；本节只练习装饰器机制，真实接口权限必须在服务端可靠校验，不能信任客户端传入的角色。

## 5. 暂停练习（先填预测，再看折叠答案）

> 本人预测、对错、原因三列**留空由本人填写**；最后一列是 AI 实测结果，供对照。

| 题号 | 预测题 | 本人预测（留空） | 对错（留空） | 原因（留空） | 实际输出（AI 实测） |
| --- | --- | --- | --- | --- | --- |
| 1 | `current_user = {"name": "访客"}`（无 role）调用 `view_profile("阿杰")` 会成功还是被拒？`audit_trail` 会新增吗？ |  |  |  | 被拒：`PermissionError: 权限不足：view_profile 需要至少 member 角色，当前角色为 None`；不新增审计记录（案例 5、6） |
| 2 | `member` 能调用 `delete_account("temp_user")` 吗？如果改成先切到 `admin` 再调用呢？ |  |  |  | `member` 被拒：`需要至少 admin 角色，当前角色为 'member'`；切到 `admin` 后成功返回 `已删除账号：temp_user（演示）`（案例 3、4） |
| 3 | 如果 `decorator` 里没写 `@functools.wraps(func)`，`view_profile.__name__` 与 `inspect.signature(view_profile)` 会变成什么？ |  |  |  | `__name__` 会变成 `wrapper`，签名会退化为 `(*args, **kwargs)`；这是 D5-3 修复的元信息丢失问题（本题未运行，按 `wraps_meta.out` 对照） |

<details>
<summary>参考答案（AI 解释，不是本人预测）</summary>

1. 被拒。`current_user.get("role")` 对没有 `"role"` 键的字典返回 `None`，`ROLE_RANK.get(None, -1)` 得到 -1，小于 `member` 的 1，于是 `wrapper` 在调用 `func` 之前抛出 `PermissionError`，当前角色打印为 `None`。由于没有进入业务函数体，函数体内的 `audit_trail.append` 未执行，列表不新增。默认拒绝体现了「不知道角色就不放行」。
2. `member` 不能调用 `delete_account`：member 的等级 1 小于 admin 的 2，被拒并抛 `PermissionError`。切到 `admin`（等级 2）后 2 不小于 2，检查通过，执行原函数并返回 `已删除账号：temp_user（演示）`，同时审计追加 `('delete_account', 'temp_user')`。这也说明检查读取的是调用当时的 `current_user`，不是装饰时的旧值。
3. 不写 `@functools.wraps(func)` 时，装饰后的 `view_profile` 实际是 `wrapper` 本身：`__name__` 为 `wrapper`，`__doc__` 为 `None`，`inspect.signature` 只能看到 `(*args, **kwargs)`。因为外层 `decorator` 的 `wrapper` 紧贴了 `@functools.wraps(func)`，真实脚本里三者分别是 `view_profile`、`'查看指定用户的资料。'` 与 `(username)`。

</details>

## 6. 限界与下一步

- 本节已完成：带参数装饰器三层结构、等级比较与默认拒绝、`@wraps` 元信息、成功审计、拒绝时原函数不执行、身份切换时每次调用重新检查。
- 已知边界：`audit_trail` 只记录函数名与 `username`，不记录调用时间、调用者身份或完整实参；`guest` 角色目前没有可访问接口；错误提示只用于学习演示，真实项目不应向调用方暴露内部权限细节；无持久化、无并发保护、无真实账号删除。
- 下一步：D5-6 做 6 题订正与验收；D6 会把权限、日志与计时装饰器组合，届时需明确多个装饰器的执行顺序，并补上异常记录与 `@wraps` 叠放等练习。权限装饰器本身不替代服务端鉴权。

## 7. 本人复盘（留空，可选）

- 我能不看资料画出 `require_role("admin")` 展开后的三拍吗：✅ / ❌（本人勾选）
- 我对「每次调用重新检查、成功后才审计」的理解：
- 我还说不清的点：

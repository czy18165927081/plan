# D5 执行命令与自验记录

## 交付复核（2026-12-27）

在仓库根目录运行 `python -B -X utf8 -m unittest discover -s day05 -v`，7 项测试通过。
分别用 `python -B -X utf8 day05/脚本名.py` 复跑下表六个脚本各两次，退出码均为 0。匹配保存输出时仅忽略耗时秒数的变化。

以下保留 2026-12-26 的初次生成与核验记录。命令在仓库根目录执行。

## 1. 生成 / 保存真实输出

在 `ai-dev-learning` 下逐个执行（Git Bash）：

```bash
PYTHONIOENCODING=utf-8 python day05/generic_timer.py   > day05/generic_timer.out
PYTHONIOENCODING=utf-8 python day05/decorator_factory.py > day05/decorator_factory.out
PYTHONIOENCODING=utf-8 python day05/wraps_meta.py      > day05/wraps_meta.out
PYTHONIOENCODING=utf-8 python day05/log_decorator.py   > day05/log_decorator.out
PYTHONIOENCODING=utf-8 python day05/role_decorator.py  > day05/role_decorator.out
PYTHONIOENCODING=utf-8 python day05/d5_drills.py       > day05/d5_drills.out
```

`PYTHONIOENCODING=utf-8` 保证中文输出在 Windows 重定向时按 UTF-8 写入 `.out`，避免 GBK 乱码。

### 保存输出时的运行结果（2026-12-26）

| 脚本 | exit code | `.out` 行数 |
| --- | --- | --- |
| `generic_timer.py` | 0 | 22 |
| `decorator_factory.py` | 0 | 30 |
| `wraps_meta.py`（修正注解后） | 0 | 30 |
| `log_decorator.py` | 0 | 27 |
| `role_decorator.py` | 0 | 16 |
| `d5_drills.py` | 0 | 32 |

> `wraps_meta.py` 首次运行时因 `transfer` 未写类型注解，案例 3 的注解输出为空；补上注解后重新运行并覆盖保存 `.out`（上表为修正后的结果，复跑见下节）。

## 2. 二次自验：重跑并比对已保存输出

目的：确认 `.out` 不是手工粘贴的静态文本，并检查重复运行是否稳定。实际执行命令（临时文件都放在 `day05/`，比对后删除，未留下 `.tmp`/`.norm`）：

```bash
set -u
for name in generic_timer decorator_factory wraps_meta log_decorator role_decorator d5_drills; do
  tmp="day05/.verify_${name}.tmp"
  PYTHONIOENCODING=utf-8 python "day05/$name.py" > "$tmp"
  code=$?
  if [ "$name" = "generic_timer" ] || [ "$name" = "wraps_meta" ]; then
    a="day05/.verify_${name}.a.norm"
    b="day05/.verify_${name}.b.norm"
    sed -E 's/[0-9]+\.[0-9]+ 秒/<TIME> 秒/g' "day05/$name.out" > "$a"
    sed -E 's/[0-9]+\.[0-9]+ 秒/<TIME> 秒/g' "$tmp" > "$b"
    if diff -q "$a" "$b" >/dev/null; then result="identical(normalized)"; else result="DIFF"; fi
    rm -f "$a" "$b"
  else
    if diff -q "day05/$name.out" "$tmp" >/dev/null; then result="identical"; else result="DIFF"; fi
  fi
  echo "$name exit=$code compare=$result lines=$(wc -l < "$tmp")"
  rm -f "$tmp"
done
```

### 复跑实测结果（2026-12-26）

```text
generic_timer exit=0 compare=identical(normalized) lines=22
decorator_factory exit=0 compare=identical lines=30
wraps_meta exit=0 compare=identical(normalized) lines=30
log_decorator exit=0 compare=identical lines=27
role_decorator exit=0 compare=identical lines=16
d5_drills exit=0 compare=identical lines=32
```

## 3. 自验口径与边界

1. **只归一化计时，不改任何其他字符**：`generic_timer.py`、`wraps_meta.py` 的输出包含 `time.perf_counter()` 的实测耗时（四舍五入到 4 位小数，`耗时 N.NNNN 秒`）。把该数值统一替换为 `<TIME>` 后 `diff`；其余所有行（调用表达式、返回值、名称、文档、签名、日志）必须逐字一致。两次输出行数同为 22 / 30。
2. **确定性脚本逐字比对**：`decorator_factory`、`log_decorator`、`role_decorator`、`d5_drills` 不含时间或随机数，直接 `diff -q` 一致。
3. **exit 0 的含义**：仅说明 Python 进程无未捕获异常地跑完。`d5_drills.py` 中错误版的 `TypeError`/`None`/`PermissionError` 是刻意由案例内部 `try/except` 捕获并打印的；正确性依据仍是每个案例的逐项实际值对照（见 `d5_corrections.md`），不是仅凭 exit 0。
4. **耗时数值范围**：非负且保留 4 位小数；极短操作可能输出 `0.0000 秒` 或较小正数，`warm_up` 因含 `time.sleep(0.02)` 通常约 0.02 秒量级；不要求两次运行耗时相同。
5. **未运行项**：未引入 pytest/unittest 等测试框架，未做基准性能测试、并发或跨平台验证；不声称这些已执行。

## 4. 文档锚点核验（外部来源只读）

- 已核验并使用的官方文档锚点：
  - `https://docs.python.org/3/glossary.html#term-decorator`
  - `https://docs.python.org/3/library/functools.html#functools.wraps`
  - `https://docs.python.org/3/tutorial/controlflow.html#defining-functions`（沿用 D4 已核验锚点）
- 曾尝试的 `pymotw.com` 装饰器入门路径（`/3/decorators/primer/index.html` 及相邻路径）返回 404，未采用、未写入引用列表。
- 官方 `functools.wraps` 页面实际展示的是 3.15.3 文档；本地运行环境是 3.14.6。因此笔记中 `WRAPPER_ASSIGNMENTS` 与 `WRAPPER_UPDATES` 的具体元组按**本机实测输出**记录，并提示版本差异；未把网站版本号写成本机版本。

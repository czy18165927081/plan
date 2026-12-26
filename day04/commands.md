# D4 命令与退出码记录（AI 代做执行版）

环境：`Python 3.14.6`、`git version 2.56.0.windows.4.niugit`；工作目录 `D:\dsh_project\计划\ai-dev-learning`；时间 2026-12-26。

## 1. 生成真实输出（.out）

| 命令 | 退出码 | 输出文件 |
| --- | --- | --- |
| `PYTHONIOENCODING=utf-8 python day04/functions_as_objects.py > day04/functions_as_objects.out` | 0 | 17 行，6 例 |
| `PYTHONIOENCODING=utf-8 python day04/higher_order_args.py > day04/higher_order_args.out` | 0 | 18 行，6 例 |
| `PYTHONIOENCODING=utf-8 python day04/higher_order_return.py > day04/higher_order_return.out` | 0 | 14 行，6 例 |
| `PYTHONIOENCODING=utf-8 python day04/decorator_basics.py > day04/decorator_basics.out` | 0 | 38 行，6 例 |
| `PYTHONIOENCODING=utf-8 python day04/timer_decorator.py > day04/timer_decorator.out` | 0 | 25 行，6 例 |
| `PYTHONIOENCODING=utf-8 python day04/d4_drills.py > day04/d4_drills.out` | 0 | 35 行，6 题 |

## 2. 二次自验（不覆盖 .out）

```bash
for name in functions_as_objects higher_order_args higher_order_return decorator_basics timer_decorator d4_drills; do
  PYTHONIOENCODING=utf-8 python "day04/$name.py" > "/tmp/d4_verify_$name.out"
  echo "$name exit=$?"   # 均为 0
done
```

- 四个确定性脚本（`functions_as_objects`、`higher_order_args`、`higher_order_return`、`decorator_basics`）：二次运行输出与仓库 `.out` 用 `diff -q` 比较均为 `identical`。
- `timer_decorator`、`d4_drills`：耗时数值随运行波动；把 `-?数字.数字` 归一化为 `<TIME>` 后再比较，归一化输出均为 `identical`。脚本中的断言/阈值（如 `elapsed >= 0.04`、负数判定）在二次运行中仍符合预期。
- `d4_drills` 中故意触发的 `TypeError` 均由脚本捕获后打印异常类型与消息，所以整体退出码为 0；这表示诊断脚本正常跑完，不表示错误写法本身正确。

## 3. 自验口径

- `.out` 为真实运行输出，不是手填；AI 参考预测/解释写在笔记中，本人预测、对错判定与原因列留空。
- 计时类输出只校验结构、阈值与归一化后的一致性，不要求每次小数逐字相同。
- 提交与工作区状态以仓库 `git log`、`git status` 的真实结果为准；本轮未 push。

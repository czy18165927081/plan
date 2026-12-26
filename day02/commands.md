# D2 命令与退出码记录（AI 代做执行版）

环境：`Python 3.14.6`、`git version 2.56.0.windows.4.niugit`；工作目录 `D:\dsh_project\计划\ai-dev-learning`。

| 命令 | 退出码 | 输出文件 |
| --- | --- | --- |
| `PYTHONIOENCODING=utf-8 python day02/legb_lookup.py` | 0 | `day02/legb_lookup.out`（6 例） |
| `PYTHONIOENCODING=utf-8 python day02/scope_global.py` | 0 | `day02/scope_global.out`（5 例） |
| `PYTHONIOENCODING=utf-8 python day02/nested_nonlocal.py` | 0 | `day02/nested_nonlocal.out`（5 例） |
| `PYTHONIOENCODING=utf-8 python day02/scope_drills.py` | 0 | `day02/scope_drills.out`（8 题） |

> 自验修正：`legb_lookup.py` 案例 6 曾在首次运行时与 AI 参考预测不符，修正脚本后重跑上述命令并覆盖 `.out`，最终 4 个脚本 exit 0、预测全部一致。

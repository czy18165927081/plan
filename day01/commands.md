# D1-5 Git 命令与工具版本记录

## 一、工具版本（2026-12-26 实测）

- `python --version`：Python 3.14.6
- `git --version`：git version 2.56.0.windows.4.niugit
- `git config --global user.name`：czy
- `git config --global user.email`：2158405971@qq.com

## 二、每条命令的作用（手写记录）

| 命令 | 作用 | 对应区 |
| --- | --- | --- |
| `git init` | 在当前目录初始化一个本地 Git 仓库，生成 `.git/` | 建立仓库 |
| `git status` | 查看工作区改动与暂存区状态，确认当前处于哪一步 | 查看工作区/暂存区 |
| `git add .` | 把当前目录下所有改动加入暂存区 | 工作区 → 暂存区 |
| `git commit -m "chore: init day01 learning repo"` | 把暂存区内容打包成一条带说明的提交记录 | 暂存区 → 提交区 |
| `git log --oneline` | 以单行形式查看提交历史 | 查看提交区 |
| `.gitignore` | 列出不纳入版本控制的文件模式（如 `__pycache__/`、`*.pyc`、`.venv/`） | 过滤工作区 |

三区流程：**工作区**（直接编辑的文件）→ `git add` → **暂存区**（准备提交的内容）→ `git commit` → **提交区**（可追溯的历史记录）。本地仓库与远程仓库是两回事，`push`/`pull` 属 D19，今天不要求。

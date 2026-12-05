# 让日历 Agent 记住用户偏好

在本目录运行 `memory.py`。本目录已包含日历流程用到的代码。想沿用第四篇建好的会议，可以把 `memory.py` 放到第四篇的项目里。通用准备见 https://www.rd2ai.com/practice/first-chat/ 。

沿用第一篇的虚拟环境。独立运行本篇需要安装两个包：

```sh
.venv/bin/python -m pip install "langgraph==1.2.25" "langgraph-checkpoint-sqlite==3.1.3"
```

macOS / Linux 可以先验证下面的命令：

```sh
.venv/bin/python memory.py --user lin remember afternoon
.venv/bin/python memory.py --user lin suggest
```

Windows PowerShell 把 .venv/bin/python 换成 .\.venv\Scripts\python.exe，把 python3 换成 py -3。

实际输出和后续练习见 https://www.rd2ai.com/practice/agent-memory/ 。

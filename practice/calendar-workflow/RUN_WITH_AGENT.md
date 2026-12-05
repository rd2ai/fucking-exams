# 第 4 篇 · 练习日历

项目沿用第一篇的 Python 虚拟环境。使用本目录的 `workflow.py`、`calendar_mcp.py`、`calendar_web.py`、`calendar_lab.html` 和 `requirements-calendar.txt`。本目录已经包含第三篇的依赖文件。复用已有虚拟环境时，请用它的 Python 路径运行以下命令。

在项目终端执行：

```sh
.venv/bin/python -m pip install --only-binary=:all: -r requirements-calendar.txt
.venv/bin/python calendar_web.py
```

Windows PowerShell 把 `.venv/bin/python` 换成 `.\.venv\Scripts\python.exe`。看到服务启动后，在本机浏览器打开 http://127.0.0.1:8765/ 。

准备一份下午的草稿，先看日历没有新增事件。确认后检查 MCP 返回的事件编号与日历一致。重复确认应只有一条。再准备一份草稿并拒绝，日历不变。打开 http://127.0.0.1:8765/api/events 可以单独读取事件列表。

网页和 MCP 服务都只在本机运行，不用模型 API。默认保存至项目目录的 `calendar.sqlite`。想在新的数据库上测试，启动时加 `--db calendar-try2.sqlite`。端口被占用时加 `--port 8766`。

# 写一个 AI 聊天机器人 · 交给编程助手运行

在仓库的 `practice/first-chat/` 里运行，目录里应有 `hello.py` 和 `chat.py`。如果用户只发了文章链接，先取得本仓库代码。远程工作区里的安装只在那个工作区生效。

## 准备环境

- 先识别系统，确认当前终端能访问用户的项目。在独立目录开始练习，有原来的代码或练习数据就保留，在旁边开一个新目录。
- 用 `python3 --version`（macOS/Linux）或 `py -3 --version`（Windows PowerShell）检查。教程建议用 Python 3.11 或更新版，已有能跑通这两条练习命令的 Python 可以复用。Windows 若只有可用的 `python`，用它代替 `py -3`。
- 缺 Python 时，走 [macOS](https://www.python.org/downloads/macos/) 或 [Windows](https://www.python.org/downloads/windows/) 的官方安装方式，可以选 3.13。Ubuntu/Debian 用系统包管理器安装 `python3`，需要虚拟环境时安装 `python3-venv`。遇到系统授权界面时，说明需要用户确认的具体一步。
- 把终端切到本篇目录，先跑下面的本地检查。

## 运行与检查

macOS / Linux

```sh
python3 hello.py --offline
python3 chat.py --offline
```

Windows PowerShell

```powershell
py -3 hello.py --offline
py -3 chat.py --offline
```

第一条先打印「离线练习 · 固定答复」，然后打印「收到」。第二条出现「你：」后，逐行输入：

```text
我喜欢打篮球，练习时长两年半
我练习多久了？
/reset
我练习多久了？
/exit
```

清空前应回答「两年半」。清空后再问，应回答「这段对话里还没提到练习时长。」

## 真实模型环境（按用户需要）

在当前项目目录创建虚拟环境，安装并核对指定的 SDK。可以先装好依赖，再由用户决定是否发真实请求。

- macOS/Linux 依次执行 `python3 -m venv .venv` 和 `.venv/bin/python -m pip install openai==2.48.0`。
- Windows 依次执行 `py -3 -m venv .venv` 和 `.\.venv\Scripts\python.exe -m pip install openai==2.48.0`。

创建成功通常没有输出。安装日志出现 `Successfully installed` 或 `Requirement already satisfied` 后，用同一个 Python 运行 `-c "import openai; print(openai.__version__)"`，预期打印 `2.48.0`。

联网时，macOS/Linux 执行 `.venv/bin/python hello.py`，Windows 执行 `.\.venv\Scripts\python.exe hello.py`。运行 `chat.py` 时也用这个 Python。用终端默认的 `python3` 运行，可能提示「没有安装 OpenAI SDK」，即使刚才已经安装成功。

用户要联网时，按文章选择 DeepSeek 或火山方舟，让用户在官方页面登录，在自己的终端粘贴密钥。正常情况下，终端会出现隐藏输入提示；已有 `RD2AI_API_KEY` 环境变量时会直接发请求。取得回复后，检查是否出现答复和 `[用量]`。别索取或记录聊天消息里的密码、验证码和密钥。

## 完成后交代

说明实际完成了什么，给出练习目录路径、工具版本、跑过的命令、关键输出，以及用户能自己复跑的一条命令。仅安装依赖时就报告安装结果。系统授权、账号登录、开通计费等需要用户参与的步骤，指出需要他操作的具体位置。未执行的步骤标为待验证。

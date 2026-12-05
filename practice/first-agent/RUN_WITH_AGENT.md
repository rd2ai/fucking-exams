# 从 0 到 1 实现第一个 Agent

把 `calendar_agent.py` 放在第二篇的项目目录里，和 `hello.py`、`rag_chat.py`、`knowledge/` 放在一起。

macOS 或 Linux 先运行这两条命令：

```sh
python3 calendar_agent.py --offline
python3 calendar_agent.py --offline --draft
```

Windows PowerShell 把 `python3` 换成 `py -3`。

第二条命令会在项目目录生成 `review-draft.json`，示例时间是 14:00。文件已存在时，请先改个名字再重试。

调用模型 API 所需的环境和 Key 见 https://www.rd2ai.com/practice/first-chat/ 。完整示例见 https://www.rd2ai.com/practice/first-agent/ 。

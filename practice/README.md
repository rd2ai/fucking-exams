# RD2AI 实操教程配套代码

每篇目录都带有运行该篇需要的代码、样例数据和一份 `RUN_WITH_AGENT.md`。从第一篇开始，先试一次模拟对话，再按教程逐步调用模型、加入知识库和工具。

在本地打开对应目录，依照文章执行命令。也可以把目录交给能访问本机项目的编程助手，让它按 `RUN_WITH_AGENT.md` 运行并核对结果。

第一次拿代码，可以在终端运行：

```sh
git clone https://github.com/rd2ai/fucking-exams.git
cd fucking-exams/practice/first-chat
python3 hello.py --offline
```

Windows PowerShell 把最后一行的 `python3` 换成 `py -3`。看到「收到」就可以继续第一篇。运行后一篇时，在那篇的目录里执行命令。第 4、5 篇会各自把练习数据保存在当前目录。

| 篇目 | 代码 | 执行说明 |
| --- | --- | --- |
| 01 [写一个 AI 聊天机器人](https://www.rd2ai.com/practice/first-chat/) | [first-chat/](./first-chat/) | [RUN_WITH_AGENT.md](./first-chat/RUN_WITH_AGENT.md) |
| 02 [给聊天机器人加知识库](https://www.rd2ai.com/practice/first-rag/) | [first-rag/](./first-rag/) | [RUN_WITH_AGENT.md](./first-rag/RUN_WITH_AGENT.md) |
| 03 [从 0 到 1 实现第一个 Agent](https://www.rd2ai.com/practice/first-agent/) | [first-agent/](./first-agent/) | [RUN_WITH_AGENT.md](./first-agent/RUN_WITH_AGENT.md) |
| 04 [做一个能调试的日历 Agent](https://www.rd2ai.com/practice/calendar-workflow/) | [calendar-workflow/](./calendar-workflow/) | [RUN_WITH_AGENT.md](./calendar-workflow/RUN_WITH_AGENT.md) |
| 05 [让日历 Agent 记住用户偏好](https://www.rd2ai.com/practice/agent-memory/) | [agent-memory/](./agent-memory/) | [RUN_WITH_AGENT.md](./agent-memory/RUN_WITH_AGENT.md) |

后续实验会在这里更新，欢迎继续关注。

# 给聊天机器人加知识库

在第一篇的项目目录里使用这些文件。保留原来的 `hello.py` 和 `.venv`，把 `rag_chat.py` 和整个 `knowledge/` 目录放到 `hello.py` 同一层。通用的安装步骤参考上一课 https://www.rd2ai.com/practice/first-chat/ 。

先用终端验证本地资料检索。Windows PowerShell 把 `python3` 换成 `py -3`。

```sh
python3 rag_chat.py --offline "技术评审要提前多久发材料？"
python3 rag_chat.py --search "技术评审一般开多久？"
python3 rag_chat.py --inspect "技术评审要提前多久发材料？"
```

第一条应命中 A，输出提前 1 个工作日。第二条应命中 B，原文是 30 分钟。第三条展示本轮用户消息，包含问题和 A 的原文。试改 A 里的天数后重新运行，核对输出同步变化，再恢复样例。

调用模型 API 时用第一篇的虚拟环境启动。macOS / Linux 运行 `.venv/bin/python rag_chat.py`，Windows PowerShell 运行 `.\.venv\Scripts\python.exe rag_chat.py`。需要 Key 时由读者在本机终端输入。

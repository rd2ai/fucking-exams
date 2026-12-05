"""一个会带上最近几轮聊天记录的终端机器人。"""
from hello import RequestFailed, ask, connect, offline_requested, show_usage

SYSTEM = {
    "role": "system",
    "content": (
        "用户告诉你自己的练习时长时，只回答「收到」。"
        "用户问「我练习多久了」或「你练习多久了」时，"
        "用之前的用户消息中提到的练习时长回答，这两个问题都指用户自己的练习时长。"
        "找到时只回复时长，比如「三年」。"
        "如果之前没提到时长，就回答「这段对话里还没提到练习时长。」"
        "其他问题用中文简短回答。"
    ),
}
KEEP_TURNS = 6


def main(offline=False):
    connection, model = connect(offline)
    history = []
    print(f"正在使用 {model}。输入 /reset 清空对话，/exit 退出。")
    with connection as client:
        while True:
            try:
                question = input("你：").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if question == "/exit":
                break
            if question == "/reset":
                history.clear()
                print("对话已清空。")
                continue
            if not question:
                continue

            user_message = {"role": "user", "content": question}
            # 每次请求都显式附上程序此前保存的对话。
            messages = [SYSTEM, *history, user_message]
            try:
                response = ask(client, model, messages)
            except RequestFailed as error:
                print(error)
                continue

            choice = response.choices[0]
            reply = (choice.message.content or "").strip()
            if not reply:
                print("模型没有返回可显示的文本。")
                show_usage(response)
                continue
            print(f"助手：{reply}")
            if choice.finish_reason == "length":
                print("[提示] 回答被截断，可试着把问题缩小一点。")
            show_usage(response)

            # 只有收到回复才保存这一轮，成对保留最近几轮问答。
            history.extend([user_message, {"role": "assistant", "content": reply}])
            history = history[-2 * KEEP_TURNS:]


if __name__ == "__main__":
    main(offline_requested())

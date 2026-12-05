"""给聊天机器人加上团队评审知识库。"""
import argparse
import re
from pathlib import Path


KNOWLEDGE_DIR = Path(__file__).with_name("knowledge")
DOCUMENTS = {
    "A": ("01-materials.md", ("评审", "材料", "提前")),
    "B": ("02-duration.md", ("评审", "时长", "开多久", "多少分钟")),
    "C": ("03-attendees.md", ("评审", "参会", "参加", "邀请")),
}
NO_EVIDENCE = "没找到相关规定。"
SYSTEM = {
    "role": "system",
    "content": (
        "你是团队评审助手。只根据本轮参考资料回答。"
        "在结论后引用对应编号，比如 [A]。保留资料里的时间和适用条件。"
        f"资料无法回答问题时，只回复「{NO_EVIDENCE}」。"
    ),
}


def search(question):
    hits = []
    for source_id, (filename, keywords) in DOCUMENTS.items():
        matched = [word for word in keywords if word in question]
        if len(matched) >= 2:
            text = (KNOWLEDGE_DIR / filename).read_text(encoding="utf-8").strip()
            hits.append((source_id, filename, matched, text))
    return sorted(hits, key=lambda hit: (-len(hit[2]), hit[0]))[:2]


def build_messages(question, hits):
    evidence = "\n\n".join(f"[{source_id}] {text}" for source_id, _, _, text in hits)
    user = {"role": "user", "content": f"问题：{question}\n\n参考资料：\n{evidence}"}
    return [SYSTEM, user]


def show_hits(hits):
    print("[本轮证据]")
    for source_id, filename, matched, text in hits:
        print(f"[{source_id}] {filename} · 命中：{'、'.join(matched)}")
        print(text)


def run_chat():
    from hello import RequestFailed, ask, connect, show_usage

    client, model = connect()
    print(f"正在使用 {model}。输入 /exit 退出。")
    with client:
        while True:
            try:
                question = input("你：").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return
            if question == "/exit":
                return
            if not question:
                continue

            hits = search(question)
            if not hits:
                print(f"助手：{NO_EVIDENCE}")
                continue

            show_hits(hits)
            messages = build_messages(question, hits)
            try:
                response = ask(client, model, messages)
            except RequestFailed as error:
                print(error)
                continue

            choice = response.choices[0]
            reply = (choice.message.content or "").strip()
            citations = set(re.findall(r"\[([A-Z0-9]+)\]", reply))
            allowed = {hit[0] for hit in hits}
            if choice.finish_reason == "length":
                print("助手：回答被截断，可以把问题缩小一点再问。")
            elif reply == NO_EVIDENCE or (citations and citations <= allowed):
                print(f"助手：{reply}")
            else:
                print("助手：这次回答缺少有效引用，请先看上面的原文。")
            show_usage(response)


def main():
    parser = argparse.ArgumentParser(description="团队评审知识库问答")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--offline", metavar="问题", help="查找并直接读出原文")
    modes.add_argument("--search", metavar="问题", help="只看检索结果")
    modes.add_argument("--inspect", metavar="问题", help="预览发给模型的用户消息")
    args = parser.parse_args()
    questions = (args.offline, args.search, args.inspect)
    question = next((value for value in questions if value is not None), None)

    if question is None:
        run_chat()
        return

    hits = search(question)
    if not hits:
        print(NO_EVIDENCE)
        return
    if args.inspect:
        print(build_messages(question, hits)[-1]["content"])
        return
    show_hits(hits)
    if args.offline:
        print("\n[直接引用原文]")
        for source_id, _, _, text in hits:
            print(f"{text} [{source_id}]")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as error:
        raise SystemExit(f"缺少资料：{error.filename}。请核对教程里的文件名和目录。") from None

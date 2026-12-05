"""让模型查团队规定、读样例日历，并在需要时保存本地草稿。"""
import argparse
import json
from functools import partial
from pathlib import Path

from rag_chat import search


DEMO_DAY = "2026-11-27"
DEMO_QUESTION = "请查技术评审要提前多久发材料，再看 2026-11-27 下午有哪些 30 分钟的空档。"
DRAFT_QUESTION = "请先查 2026-11-27 下午的空档，有空就把最早的时间存成评审草稿。"
PERIODS = {"morning": "上午", "afternoon": "下午"}
TOOL_LIMIT = 4
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_rules",
            "description": "查询团队技术评审规定，返回资料原文和出处编号。",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string", "description": "要查的具体规定"}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_calendar",
            "description": "查样例日历里指定日期、时段的 30 分钟空档。",
            "parameters": {
                "type": "object",
                "properties": {
                    "day": {"type": "string", "description": "YYYY-MM-DD 格式的日期"},
                    "period": {"type": "string", "enum": list(PERIODS)},
                },
                "required": ["day", "period"],
            },
        },
    },
]
DRAFT_TOOL = {
    "type": "function",
    "function": {
        "name": "save_draft",
        "description": "用刚查到的一个空档保存评审草稿，只写入练习文件。",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "YYYY-MM-DD 格式的日期"},
                "start": {"type": "string", "description": "从日历结果里选出的 HH:MM 时间"},
            },
            "required": ["day", "start"],
        },
    },
}


def free_slots(day, period):
    if day != DEMO_DAY:
        raise ValueError(f"样例日历只提供 {DEMO_DAY} 的数据。")
    if period not in PERIODS:
        raise ValueError("period 只能是 morning 或 afternoon。")
    return {"morning": ["10:00"], "afternoon": ["14:00", "16:00"]}[period]


def search_rules(query):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query 需要是一句具体的问题。")
    return [
        {"source": f"[{source}]", "text": text}
        for source, _, _, text in search(query)
    ]


def read_calendar(day, period):
    return {"day": day, "free": free_slots(day, period)}


def save_draft(day, start):
    if not any(start in free_slots(day, period) for period in PERIODS):
        raise ValueError("请选择样例日历里的空档。")
    path = Path(__file__).with_name("review-draft.json")
    draft = {"title": "技术评审", "day": day, "start": start, "duration_minutes": 30}
    with path.open("x", encoding="utf-8") as file:
        json.dump(draft, file, ensure_ascii=False, indent=2)
        file.write("\n")
    return {"saved": path.name, "draft": draft}


def dispatch(name, arguments, *, allow_draft=False):
    handlers = {"search_rules": search_rules, "read_calendar": read_calendar}
    if allow_draft:
        handlers["save_draft"] = save_draft
    if name not in handlers:
        return {"error": "未知工具"}
    try:
        return handlers[name](**json.loads(arguments))
    except (ValueError, TypeError) as error:
        return {"error": f"参数无效：{error}"}
    except FileExistsError:
        return {"error": "review-draft.json 已存在。想重试时，请先把旧草稿改个名字。"}
    except OSError as error:
        return {"error": f"保存草稿失败：{error.strerror}"}


def offline_model(messages, *, allow_draft=False):
    """按固定顺序提出工具请求，工具返回值来自本机代码。"""
    results = [message for message in messages if message["role"] == "tool"]
    examples = (
        ("search_rules", {"query": "评审材料要提前多久发？"}),
        ("read_calendar", {"day": DEMO_DAY, "period": "afternoon"}),
    )
    if allow_draft:
        count = len(results)
        if count == 0:
            request = ("read_calendar", {"day": DEMO_DAY, "period": "afternoon"})
        elif count == 1:
            free = json.loads(results[0]["content"])["free"]
            if not free:
                return {"role": "assistant", "content": "下午没有空档，没生成草稿。"}
            request = ("save_draft", {"day": DEMO_DAY, "start": free[0]})
        else:
            result = json.loads(results[1]["content"])
            message = result.get("error") or f"草稿已保存到 {result['saved']}。"
            return {"role": "assistant", "content": message}
    else:
        request = examples[len(results)] if len(results) < len(examples) else None
    if request:
        name, args = request
        return {
            "role": "assistant",
            "content": None,
            "tool_calls": [{
                "id": f"demo-{len(results) + 1}",
                "type": "function",
                "function": {"name": name, "arguments": json.dumps(args, ensure_ascii=False)},
            }],
        }

    sources = json.loads(results[0]["content"])
    calendar = json.loads(results[1]["content"])
    rule = " ".join(f"{item['text']} {item['source']}" for item in sources)
    times = "、".join(calendar["free"])
    return {"role": "assistant", "content": f"{rule}\n{calendar['day']} 下午可选 {times}。"}


def run_agent(question, ask_model, *, allow_draft=False):
    messages = [
        {"role": "system", "content": (
            "按需要查团队规定和日历。引用资料编号。用工具结果作答。"
            + ("用户要求保存时，先查空档，再把查到的时间交给 save_draft。" if allow_draft else "")
        )},
        {"role": "user", "content": question},
    ]
    tool_count = 0
    for _ in range(TOOL_LIMIT + 1):
        reply = ask_model(messages)
        calls = reply.get("tool_calls") or []
        if not calls:
            print(f"助手：{reply['content'] or '模型没有返回文字。'}")
            return

        messages.append(reply)
        for call in calls:
            name = call["function"]["name"]
            arguments = call["function"]["arguments"]
            if tool_count >= TOOL_LIMIT:
                print("工具调用已达到 4 次，本轮到此结束。")
                return
            print(f"[请求 {call['id']}] {name} {arguments}")
            result = json.dumps(dispatch(name, arguments, allow_draft=allow_draft), ensure_ascii=False)
            print(f"[结果 {call['id']}] {result}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
            tool_count += 1


def run_online(question, *, allow_draft=False):
    from hello import connect
    from openai import APIConnectionError, APIStatusError

    client, model = connect()
    tools = [*TOOLS, DRAFT_TOOL] if allow_draft else TOOLS
    with client:
        def ask_model(messages):
            response = client.chat.completions.create(
                model=model, messages=messages, tools=tools, max_tokens=256,
                extra_body={"thinking": {"type": "disabled"}},
            )
            return response.choices[0].message.model_dump(
                include={"role", "content", "tool_calls"}, exclude_none=True,
            )

        try:
            run_agent(question, ask_model, allow_draft=allow_draft)
        except APIStatusError as error:
            raise SystemExit(f"请求失败（HTTP {error.status_code}）。请查第一篇的排错表。") from None
        except APIConnectionError:
            raise SystemExit("未收到服务端响应，请检查网络。") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="回放示例工具请求")
    parser.add_argument("--draft", action="store_true", help="允许工具保存一份本地练习草稿")
    parser.add_argument("question", nargs="?", help="调用模型 API 时可指定问题")
    args = parser.parse_args()
    default_question = DRAFT_QUESTION if args.draft else DEMO_QUESTION
    if args.offline:
        if args.question:
            parser.error("模拟工具请求使用内置问题。想自己提问时，去掉 --offline。")
        print(f"你：{default_question}")
        simulate = partial(offline_model, allow_draft=args.draft)
        run_agent(default_question, simulate, allow_draft=args.draft)
    else:
        run_online(args.question or default_question, allow_draft=args.draft)


if __name__ == "__main__":
    main()

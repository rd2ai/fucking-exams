"""把查到的时段变成草稿，批准后写进练习日历。"""
import argparse
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from calendar_agent import DEMO_DAY, PERIODS, free_slots


DB = Path(__file__).with_name("calendar.sqlite")


class Review(TypedDict, total=False):
    review_id: str
    day: str
    period: str
    start: str
    status: str
    tool_trace: dict


def setup_calendar(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS events (
            review_id TEXT PRIMARY KEY,
            day TEXT NOT NULL,
            start TEXT NOT NULL,
            UNIQUE (day, start)
        )
    """)


def propose_slot(db, day, period):
    booked = {row[0] for row in db.execute("SELECT start FROM events WHERE day = ?", (day,))}
    return next((slot for slot in free_slots(day, period) if slot not in booked), "")


def save_event(db, review_id, day, start):
    with db:
        db.execute("""
            INSERT INTO events (review_id, day, start) VALUES (?, ?, ?)
            ON CONFLICT DO NOTHING
        """, (review_id, day, start))
        event = db.execute("SELECT day, start FROM events WHERE review_id = ?", (review_id,)).fetchone()
    if event == (day, start):
        return {"status": "已建会", "event_id": review_id}
    return {"status": "时段已被占用", "event_id": None}


def build_graph(db, checkpointer, book_node=None):
    def prepare(state):
        start = propose_slot(db, state["day"], state["period"])
        if not start:
            print("[准备草稿] 这个时段没有空档。")
            return {"status": "无空档"}
        print(f"[准备草稿] {state['day']} {start}（30 分钟）")
        return {"start": start, "status": "待确认"}

    def review(state):
        approved = interrupt({"day": state["day"], "start": state["start"]})
        print("[用户确认] 同意" if approved else "[用户确认] 拒绝")
        return {"status": "已同意" if approved else "已取消"}

    def book(state):
        status = save_event(db, state["review_id"], state["day"], state["start"])["status"]
        print(f"[写入日历] {status}")
        return {"status": status}

    graph = StateGraph(Review)
    graph.add_node("prepare", prepare)
    graph.add_node("review", review)
    graph.add_node("book", book_node or book)
    graph.add_edge(START, "prepare")
    graph.add_conditional_edges("prepare", lambda state: state["status"] == "待确认", {True: "review", False: END})
    graph.add_conditional_edges("review", lambda state: state["status"] == "已同意", {True: "book", False: END})
    graph.add_edge("book", END)
    return graph.compile(checkpointer=checkpointer)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("prepare", help="生成草稿")
    create.add_argument("review_id")
    create.add_argument("--period", choices=PERIODS, default="afternoon")
    for action in ("approve", "reject", "status"):
        commands.add_parser(action).add_argument("review_id")
    commands.add_parser("list", help="查看已经建成的会议")
    args = parser.parse_args()

    with closing(sqlite3.connect(DB)) as db, SqliteSaver.from_conn_string(str(DB)) as saver:
        setup_calendar(db)
        if args.action == "list":
            rows = db.execute("SELECT review_id, day, start FROM events ORDER BY day, start").fetchall()
            print(f"日历共有 {len(rows)} 条事件。")
            for review_id, day, start in rows:
                print(f"{review_id}  {day} {start}")
            return

        graph = build_graph(db, saver)
        config = {"configurable": {"thread_id": args.review_id}}
        state = graph.get_state(config)
        if args.action == "prepare":
            if state.values:
                print("这个草稿编号已用过，请换一个编号。")
                return
            result = graph.invoke({
                "review_id": args.review_id, "day": DEMO_DAY, "period": args.period,
            }, config)
        elif not state.values:
            print("找不到这个草稿。")
            return
        elif args.action == "status" or not state.next:
            result = state.values
        else:
            result = graph.invoke(Command(resume=args.action == "approve"), config)
        print(f"{args.review_id} · {result['status']}")


if __name__ == "__main__":
    main()

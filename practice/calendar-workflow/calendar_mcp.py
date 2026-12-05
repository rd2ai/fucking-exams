"""练习日历提供的两个 MCP 工具。"""
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from mcp.server import MCPServer
from typing_extensions import TypedDict

from calendar_agent import free_slots
from workflow import DB, save_event, setup_calendar


class BookingResult(TypedDict):
    status: str
    event_id: str | None


class CalendarEvent(TypedDict):
    event_id: str
    start: str
    title: str


class CalendarState(TypedDict):
    events: list[CalendarEvent]


def make_server(database):
    mcp = MCPServer("RD2AI 练习日历")

    @mcp.tool(structured_output=True)
    def create_event(review_id: str, day: str, start: str) -> BookingResult:
        """把已经确认的技术评审写入练习日历，返回事件编号。"""
        if start not in free_slots(day, "morning") + free_slots(day, "afternoon"):
            raise ValueError("这个时间不在练习日历的可选时段内。")
        with closing(sqlite3.connect(database)) as db:
            setup_calendar(db)
            return save_event(db, review_id, day, start)

    @mcp.tool(structured_output=True)
    def list_events(day: str) -> CalendarState:
        """读取练习日历中这一天已经保存的事件。"""
        with closing(sqlite3.connect(database)) as db:
            setup_calendar(db)
            rows = db.execute(
                "SELECT review_id, start FROM events WHERE day = ? ORDER BY start", (day,),
            ).fetchall()
        return {"events": [
            {"event_id": event_id, "start": start, "title": "技术评审"}
            for event_id, start in rows
        ]}

    return mcp


if __name__ == "__main__":
    database = Path(sys.argv[1]) if len(sys.argv) > 1 else DB
    make_server(database).run(transport="stdio")

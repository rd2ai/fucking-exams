"""打开练习网页，并用 MCP 调用本机日历。"""
import argparse
import asyncio
import sqlite3
import sys
from contextlib import asynccontextmanager, closing
from pathlib import Path
from uuid import uuid4

import uvicorn
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langgraph.types import Command
from langsmith import tracing_context
from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client
from starlette.applications import Starlette
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import FileResponse, JSONResponse
from starlette.routing import Route

from calendar_agent import DEMO_DAY, PERIODS, free_slots
from workflow import DB, build_graph, setup_calendar


HERE = Path(__file__).resolve().parent


async def calendar_tool(client, name, arguments):
    response = await client.call_tool(name, arguments)
    if response.is_error or response.structured_content is None:
        raise RuntimeError(f"日历工具 {name} 没有返回可用结果。")
    return response.structured_content


def create_app(database):
    @asynccontextmanager
    async def lifespan(app):
        params = StdioServerParameters(
            command=sys.executable,
            args=[str(HERE / "calendar_mcp.py"), str(database)],
        )
        async with Client(stdio_client(params), read_timeout_seconds=10) as client:
            with closing(sqlite3.connect(database, check_same_thread=False)) as db:
                setup_calendar(db)
                async with AsyncSqliteSaver.from_conn_string(str(database)) as saver:
                    async def book(state):
                        arguments = {key: state[key] for key in ("review_id", "day", "start")}
                        result = await calendar_tool(client, "create_event", arguments)
                        return {
                            "status": result["status"],
                            "tool_trace": {"name": "create_event", "arguments": arguments, "result": result},
                        }

                    app.state.calendar = client
                    app.state.graph = build_graph(db, saver, book_node=book)
                    app.state.decision_lock = asyncio.Lock()
                    yield

    async def index(request):
        return FileResponse(HERE / "calendar_lab.html", headers={"Cache-Control": "no-store"})

    async def events(request):
        try:
            result = await calendar_tool(request.app.state.calendar, "list_events", {"day": DEMO_DAY})
        except RuntimeError as error:
            return problem(str(error), 502)
        slots = [slot for period in PERIODS for slot in free_slots(DEMO_DAY, period)]
        return JSONResponse(
            {"day": DEMO_DAY, "slots": slots, "events": result["events"]},
            headers={"Cache-Control": "no-store"},
        )

    async def saved_draft(request):
        config = thread(request.path_params["review_id"])
        with tracing_context(enabled=False):
            state = await request.app.state.graph.aget_state(config)
        return JSONResponse({"draft": state.values or None}, headers={"Cache-Control": "no-store"})

    async def prepare(request):
        period = request.path_params["period"]
        if period not in PERIODS:
            return problem("请选择上午或下午。", 400)

        review_id = uuid4().hex[:12]
        config = thread(review_id)
        initial = {"review_id": review_id, "day": DEMO_DAY, "period": period}
        with tracing_context(enabled=False):
            await request.app.state.graph.ainvoke(initial, config)
            state = await request.app.state.graph.aget_state(config)
        return JSONResponse({"draft": state.values})

    async def decide(request):
        action = request.path_params["action"]
        if action not in ("approve", "reject"):
            return problem("请选择确认或拒绝。", 400)

        config = thread(request.path_params["review_id"])
        graph = request.app.state.graph
        async with request.app.state.decision_lock:
            with tracing_context(enabled=False):
                state = await graph.aget_state(config)
                if not state.values:
                    return problem("这个草稿没有找到。", 404)
                if not state.next:
                    return JSONResponse({"draft": state.values, "reused": True})

                if state.next == ("book",):
                    if action == "reject":
                        return problem("这个草稿已确认，请先重新读取日历。", 409)
                    decision = None
                else:
                    decision = Command(resume=action == "approve")
                try:
                    await graph.ainvoke(decision, config)
                except RuntimeError as error:
                    return problem(str(error), 502)
                updated = await graph.aget_state(config)
        return JSONResponse({"draft": updated.values, "reused": False})

    app = Starlette(lifespan=lifespan, routes=[
        Route("/", index),
        Route("/api/events", events),
        Route("/api/drafts/{review_id}", saved_draft),
        Route("/api/prepare/{period}", prepare, methods=["POST"]),
        Route("/api/drafts/{review_id}/{action}", decide, methods=["POST"]),
    ])
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])

    async def check_origin(request, call_next):
        if request.method == "POST":
            origin = request.headers.get("origin")
            if origin and origin != str(request.base_url).rstrip("/"):
                return problem("请在实验页面内操作。", 403)
        return await call_next(request)

    app.add_middleware(BaseHTTPMiddleware, dispatch=check_origin)
    return app


def problem(message, status):
    return JSONResponse({"error": message}, status_code=status)


def thread(review_id):
    return {"configurable": {"thread_id": review_id}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--db", type=Path, default=DB, help="练习所用的 SQLite 文件")
    options = parser.parse_args()
    uvicorn.run(create_app(options.db.resolve()), host="127.0.0.1", port=options.port, access_log=False)

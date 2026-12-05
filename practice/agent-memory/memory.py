"""让团队评审助手记住每个用户默认喜欢上午还是下午。"""
import argparse
import sqlite3
from contextlib import closing
from pathlib import Path

from calendar_agent import DEMO_DAY, PERIODS
from workflow import DB as CALENDAR_DB, propose_slot, setup_calendar


DB = Path(__file__).with_name("preferences.sqlite")


def setup_memory(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS preferences (
            user_id TEXT PRIMARY KEY,
            period TEXT NOT NULL CHECK (period IN ('morning', 'afternoon'))
        )
    """)


def save_preference(db, user_id, period):
    db.execute("""
        INSERT INTO preferences (user_id, period) VALUES (?, ?)
        ON CONFLICT (user_id) DO UPDATE SET period = excluded.period
    """, (user_id, period))


def read_preference(db, user_id):
    row = db.execute("SELECT period FROM preferences WHERE user_id = ?", (user_id,)).fetchone()
    return row[0] if row else None


def print_suggestion(preference, explicit_period):
    if explicit_period:
        candidates = (explicit_period,)
        print(f"本次指定：{PERIODS[explicit_period]}")
    elif preference:
        candidates = (preference, *[period for period in PERIODS if period != preference])
        print(f"读取偏好：{PERIODS[preference]}")
    else:
        candidates = tuple(PERIODS)
        print("读取偏好：暂无")

    with closing(sqlite3.connect(CALENDAR_DB)) as calendar:
        setup_calendar(calendar)
        for period in candidates:
            start = propose_slot(calendar, DEMO_DAY, period)
            if start:
                print(f"建议时段：{DEMO_DAY} {start}")
                return
    print("指定范围内暂无空档。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", required=True, help="练习用用户编号")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("remember", help="保存默认时段").add_argument("period", choices=PERIODS)
    commands.add_parser("suggest", help="查日历并建议时段").add_argument("--period", choices=PERIODS)
    commands.add_parser("show", help="查看偏好")
    commands.add_parser("forget", help="删除偏好")
    args = parser.parse_args()

    with closing(sqlite3.connect(DB)) as db, db:
        setup_memory(db)
        if args.action == "remember":
            save_preference(db, args.user, args.period)
            print(f"已记住 {args.user} 的偏好：{PERIODS[args.period]}")
        elif args.action == "forget":
            db.execute("DELETE FROM preferences WHERE user_id = ?", (args.user,))
            print(f"已删除 {args.user} 的偏好。")
        else:
            period = read_preference(db, args.user)
            if args.action == "show":
                print(f"{args.user} 的偏好：{PERIODS[period] if period else '暂无'}")
            else:
                print_suggestion(period, args.period)


if __name__ == "__main__":
    main()

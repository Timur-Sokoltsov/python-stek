

import argparse
import csv
import json
import sys
from datetime import date, datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
CURRENT = BASE / ".current.json"
LOG = BASE / "log.csv"
FIELDS = ["date", "start", "end", "minutes", "task"]


def ensure_log():
    if not LOG.exists() or LOG.stat().st_size == 0:
        with LOG.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def today_minutes():
    ensure_log()
    total = 0
    with LOG.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["date"] == date.today().isoformat():
                total += int(row["minutes"])
    return total


def cmd_start(args):
    if CURRENT.exists():
        print("A session is already running.")
        return 1
    now = datetime.now()
    data = {"task": args.task, "start": now.isoformat(timespec="seconds")}
    CURRENT.write_text(json.dumps(data), encoding="utf-8")
    print(f"Started: {args.task} at {now:%H:%M}")
    return 0


def cmd_stop(args):
    if not CURRENT.exists():
        print("No active session. Use start first.")
        return 1
    data = json.loads(CURRENT.read_text(encoding="utf-8"))
    started = datetime.fromisoformat(data["start"])
    now = datetime.now()
    minutes = max(1, round((now - started).total_seconds() / 60))
    ensure_log()
    with LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({
            "date": started.date().isoformat(),
            "start": started.strftime("%H:%M"),
            "end": now.strftime("%H:%M"),
            "minutes": minutes,
            "task": data["task"],
        })
    CURRENT.unlink()
    print(f"Stopped: {minutes} min. Today: {today_minutes()} min.")
    return 0


def cmd_status(args):
    if CURRENT.exists():
        data = json.loads(CURRENT.read_text(encoding="utf-8"))
        started = datetime.fromisoformat(data["start"])
        elapsed = max(1, round((datetime.now() - started).total_seconds() / 60))
        print(f"Running: {data['task']} ({elapsed} min)")
    else:
        print("No active session.")
    print(f"Today: {today_minutes()} min.")
    return 0


def cmd_add(args):
    ensure_log()
    with LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({
            "date": date.today().isoformat(),
            "start": "",
            "end": "",
            "minutes": args.minutes,
            "task": args.task,
        })
    print(f"Added {args.minutes} min: {args.task}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description="Study tracker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_start = sub.add_parser("start")
    p_start.add_argument("task")
    p_start.set_defaults(func=cmd_start)

    p_stop = sub.add_parser("stop")
    p_stop.set_defaults(func=cmd_stop)

    p_status = sub.add_parser("status")
    p_status.set_defaults(func=cmd_status)

    p_add = sub.add_parser("add")
    p_add.add_argument("minutes", type=int)
    p_add.add_argument("task")
    p_add.set_defaults(func=cmd_add)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())



# 1

for i in range(1, 11):
    print(i)


# 2

total = 0
num = 0
while num != 101:
    num += 1
    total += num
print(total)


# 3

#не понятно что сделать


# 4

text = input().lower()
dic = 'aeiou'
count = 0
for i in text:
    if i in dic:
        count += 1
    else:
        continue

print(count)


# 5

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
    

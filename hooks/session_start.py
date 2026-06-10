#!/usr/bin/env python3
"""
SessionStart hook — orients Claude with today's open tasks.
Non-blocking: always exits 0, never stops the session.
"""
import json
import sys
from datetime import date
from pathlib import Path
import subprocess


def load_tasks(project_root: Path) -> list[dict]:
    tasks_file = project_root / "shared" / "tasks.json"
    if not tasks_file.exists():
        return []
    with open(tasks_file) as f:
        return json.load(f)


def main():
    # Read event data from stdin (sent by Claude Code)
    try:
        event_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        event_data = {}

    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True
    )
    # Find project root (where settings.json lives)
    project_root = Path(result.stdout.strip()).parent.parent.parent

    tasks = load_tasks(project_root)
    open_tasks = [t for t in tasks if t.get("status") == "open"]
    today = date.today().isoformat()

    if not open_tasks:
        print("AgentFlow SessionStart: No open tasks. Use `agentflow add` to create one.")
        sys.exit(0)

    # Tasks due today or overdue
    urgent = [
        t for t in open_tasks
        if t.get("due_date") and t["due_date"] <= today
    ]

    print(f"\n{'='*50}")
    print(f"AgentFlow — Session Start [{today}]")
    print(f"{'='*50}")
    print(f"Open tasks: {len(open_tasks)}")

    if urgent:
        print(f"\n⚠️  DUE TODAY OR OVERDUE ({len(urgent)}):")
        for t in urgent:
            status_flag = "🔴 OVERDUE" if t["due_date"] < today else "🟡 TODAY"
            print(
                f"  {status_flag} [{t['priority']}] {t['title']} — {t['due_date']}")

    print(f"\n📋 ALL OPEN TASKS:")
    for t in sorted(open_tasks, key=lambda x: x.get("due_date") or "9999"):
        print(
            f"  [{t['priority']:6}] {t['title']} — {t.get('due_date', 'no date')}")

    print(f"{'='*50}\n")
    sys.exit(0)


if __name__ == "__main__":
    main()

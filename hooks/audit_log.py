#!/usr/bin/env python3
"""
PostToolUse hook — logs every bash command Claude runs.
Non-blocking: always exits 0.
"""
import json
import sys
from datetime import datetime
from pathlib import Path
import subprocess


def main():
    try:
        event_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        sys.exit(0)

    # Only log bash tool calls
    tool_name = event_data.get("tool_name", "")
    if tool_name != "Bash":
        sys.exit(0)

    tool_input = event_data.get("tool_input", {})
    tool_result = event_data.get("tool_response", {})

    command = tool_input.get("command", "unknown")
    exit_code = tool_result.get("exit_code", "?")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True
    )
    
    # Write to audit log
    project_root = Path(result.stdout.strip()).parent.parent.parent
    log_file = project_root / ".claude" / "audit.log"

    log_entry = f"[{timestamp}] CMD: {command[:120]} | EXIT: {exit_code}\n"

    with open(log_file, "a") as f:
        f.write(log_entry)

    sys.exit(0)


if __name__ == "__main__":
    main()

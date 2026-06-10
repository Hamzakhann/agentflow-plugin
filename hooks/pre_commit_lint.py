#!/usr/bin/env python3
"""
PreToolUse hook — runs linters before git commits.
BLOCKING: exits 2 with JSON to block, exits 0 to allow.
Only activates on git commit commands.
"""
import json
import subprocess
import sys
from pathlib import Path


def run_command(cmd: list[str], cwd: Path) -> tuple[int, str]:
    """Run a command, return (exit_code, combined_output)."""
    result = subprocess.run(
        cmd,
        cwd=cwd,
        capture_output=True,
        text=True
    )
    output = result.stdout + result.stderr
    return result.returncode, output.strip()


def is_git_commit(command: str) -> bool:
    """Check if the bash command is a git commit."""
    stripped = command.strip()
    return (
        "git commit" in stripped
        and not "--no-verify" in stripped
    )


def main():
    # Read event data from Claude Code
    try:
        event_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        sys.exit(0)  # Can't parse → allow

    # Extract the bash command being run
    tool_input = event_data.get("tool_input", {})
    command = tool_input.get("command", "")

    # Only activate on git commit commands
    if not is_git_commit(command):
        sys.exit(0)  # Not a commit → allow

    # Robust — always finds git root regardless of CWD
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True
    )
    project_root = Path(result.stdout.strip()).parent.parent.parent
    errors = []

    # Run Python linter (ruff) on /cli
    cli_path = project_root / "cli"
    if cli_path.exists():
        code, output = run_command(
            ["uv", "run", "ruff", "check", "."],
            cwd=cli_path
        )
        if code != 0:
            errors.append(f"Python (ruff) errors in /cli:\n{output}")

    # Run TypeScript check on /web
    web_path = project_root / "web"
    if web_path.exists() and (web_path / "package.json").exists():
        code, output = run_command(
            ["pnpm", "lint"],
            cwd=web_path
        )
        if code != 0:
            errors.append(f"TypeScript (eslint) errors in /web:\n{output}")

    if errors:
        # BLOCK the commit
        error_summary = "\n\n".join(errors)
        block_response = {
            "decision": "block",
            "reason": (
                f"Pre-commit linting failed. Fix these errors before committing:\n\n"
                f"{error_summary}\n\n"
                f"Run the linter manually to see full details:\n"
                f"  CLI: uv run ruff check .\n"
                f"  Web: pnpm lint"
            )
        }
        print(json.dumps(block_response))
        sys.exit(2)  # Exit code 2 = block

    # All linters passed → allow the commit
    print("✅ Pre-commit lint passed (ruff + eslint)")
    sys.exit(0)


if __name__ == "__main__":
    main()

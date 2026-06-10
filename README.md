# agentflow-plugin

A complete Claude Code agentic setup for [AgentFlow](https://github.com/YOUR_USERNAME/agentflow) — a personal AI task orchestrator.

## What This Installs

| Component | Count | What it does                                                       |
| --------- | ----- | ------------------------------------------------------------------ |
| Skills    | 5     | Task parsing, prioritizing, scheduling, GitHub sync, Calendar sync |
| Hooks     | 3     | Session orientation, pre-commit linting, audit logging             |
| Commands  | 5     | /tasks, /focus, /standup, /spec, /token-check                      |

## Requirements

- Claude Code >= 2.0.0
- Python >= 3.11
- Node.js >= 18.0.0
- A git-initialized project

## Install — 60 Seconds

```bash
# 1. Clone this plugin
git clone https://github.com/YOUR_USERNAME/agentflow-plugin
cd agentflow-plugin

# 2. Run the installer, pointing at your project
./install.sh ~/path/to/your/project

# 3. Open Claude Code in your project
cd ~/path/to/your/project
claude
```

That's it. The plugin is active.

## Verify It Worked

Open Claude Code and run:

/tasks

You should see your task list. If you see an error — check that your project has a `shared/tasks.json` file.

## What Each Skill Does

**task-parser** — Converts natural language into structured tasks.
Triggers when: "add a task", "remind me to", "I need to", or any sentence describing a future action.

**task-prioritizer** — Ranks your task list using Eisenhower matrix + deadline weighting.
Triggers when: "what should I do first", "prioritize my tasks", "what's most urgent".

**project-scheduler** — Detects scheduling conflicts and suggests focus blocks.
Triggers when: "find time for", "am I free", "when can I do this", "calendar conflicts".

**agentflow-github-sync** — Syncs AgentFlow tasks with GitHub issues.
Triggers when: "sync with github", "import issues", "check PR status".

**agentflow-calendar-sync** — Cross-references tasks with calendar events. Generates morning briefings.
Triggers when: "morning briefing", "check calendar", "am I free", "daily plan".

## What Each Hook Does

**session_start.py** — On every session start, reads your open tasks and prints a summary so Claude starts oriented.

**pre_commit_lint.py** — Before any git commit, runs ruff (Python) and eslint (TypeScript). Blocks the commit if linting fails.

**audit_log.py** — After every bash command, logs it to `.claude/audit.log`. Your audit trail.

## Slash Commands

| Command           | What it does                                     |
| ----------------- | ------------------------------------------------ |
| `/tasks`          | Show all open tasks grouped by priority          |
| `/focus [task]`   | Generate a focused work plan for a specific task |
| `/standup`        | Generate a standup report from git log + tasks   |
| `/spec [feature]` | Generate a technical spec for a new feature      |
| `/token-check`    | Report current session token usage               |

## Uninstall

```bash
rm -rf /path/to/your/project/.claude/skills/task-parser
rm -rf /path/to/your/project/.claude/skills/task-prioritizer
rm -rf /path/to/your/project/.claude/skills/project-scheduler
rm -rf /path/to/your/project/.claude/skills/agentflow-github-sync
rm -rf /path/to/your/project/.claude/skills/agentflow-calendar-sync
rm /path/to/your/project/.claude/hooks/session_start.py
rm /path/to/your/project/.claude/hooks/pre_commit_lint.py
rm /path/to/your/project/.claude/hooks/audit_log.py
rm /path/to/your/project/.claude/commands/tasks.md
rm /path/to/your/project/.claude/commands/focus.md
rm /path/to/your/project/.claude/commands/standup.md
rm /path/to/your/project/.claude/commands/spec.md
rm /path/to/your/project/.claude/commands/token-check.md
```

## Token Budget

This plugin adds approximately:

- Skills (descriptions only at baseline): ~0 tokens (load on demand)
- Hooks: ~0 tokens (scripts, not loaded into context)
- Commands: ~0 tokens (only when invoked)
- **Total baseline impact: 0 tokens**

## License

MIT
EOF

---
name: agentflow-github-sync
description: >
  Use this skill when the user wants to sync AgentFlow tasks with 
  GitHub issues, import issues as tasks, export tasks to GitHub, 
  check PR status, or link a task to a GitHub issue or pull request.
  Triggers include: 'sync with github', 'import issues', 
  'link to github', 'create issue from task', 'check PR status',
  'push to github', 'pull from github', 'agentflow github',
  'what issues are open', 'sync tasks with repo'.
  Do NOT use for local task operations (use task-parser or 
  task-prioritizer), or for calendar operations 
  (use agentflow-calendar-sync).
---

# AgentFlow GitHub Sync

## Your Job

Synchronize AgentFlow's local task list with GitHub issues in the
configured repository. You have access to GitHub MCP tools —
use them to perform the specific workflow requested.

## Repository Context

- Primary repo: read from agentflow/.env as GITHUB_REPO
- Default format: "owner/repository-name"
- If not set: ask the user before proceeding

## The Four Sync Workflows

### Workflow 1 — Import Issues as Tasks

When user says: "import issues", "pull from github", "sync from repo"

Steps:

1. Use GitHub MCP: list_issues(repo, state="open")
2. For each issue, map to AgentFlow Task schema:
   - title: issue title (trim to 6 words if needed)
   - due_date: extract from issue body if present, else null
   - priority: map labels → High(urgent/critical), Medium(enhancement), Low(docs/chore)
   - tags: issue labels as tags
   - source: "github"
   - status: "open"
3. Check for duplicates against existing tasks.json
4. Add only new issues — never overwrite existing tasks
5. Report: "Imported X new tasks from GitHub. Skipped Y duplicates."

### Workflow 2 — Export Task as Issue

When user says: "create issue from task", "push task to github"

Steps:

1. Identify which task (by ID or title)
2. Use GitHub MCP: create_issue(repo, title, body)
   - body template:

**AgentFlow Task Export**
Priority: {priority}
Due: {due_date}
Tags: {tags}

3. Save returned issue URL to task's metadata
4. Report: "Created GitHub issue #{number}: {url}"

### Workflow 3 — Check PR Status

When user says: "check PR", "what PRs are open", "PR status"

Steps:

1. Use GitHub MCP: list_pull_requests(repo, state="open")
2. Format as a clean list:

## Open PRs in {repo}

- **#42** — Fix parser edge case _(2 days old)_ — `awaiting review`
- **#38** — Add prioritizer scoring _(5 days old)_ — `changes requested`

3. Flag any PR older than 7 days as ⚠️ stale

### Workflow 4 — Link Task to Issue

When user says: "link task to issue", "connect task #X to issue #Y"

Steps:

1. Find task by ID in tasks.json
2. Use GitHub MCP: get_issue(repo, issue_number) to verify it exists
3. Add github_issue field to task metadata
4. Report: "Task '{title}' linked to GitHub issue #{number}"

## What NOT To Do

- Never delete GitHub issues — read and create only
- Never modify tasks that have source: "github" without confirming
- Never assume the repo name — read from .env or ask
- Never run a full sync without reporting what will change first

## MCP Tools This Skill Uses

- list_issues
- create_issue
- get_issue
- list_pull_requests

These are the only four tools needed. The other 16+ GitHub MCP
tools are not required for AgentFlow's workflows.

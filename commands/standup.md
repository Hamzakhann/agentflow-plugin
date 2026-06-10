Generate a standup report for AgentFlow based on recent git activity.

Steps:
1. Run: git log --oneline --since="yesterday" --author="$(git config user.name)"
2. Run: cat shared/tasks.json and find tasks with status "done" 
   updated in the last 24 hours
3. Run: cat shared/tasks.json and find tasks with status "in_progress"

Generate this output:

## AgentFlow Standup — [today's date]

**Yesterday**
[Summarize git commits in plain English — not just commit messages.
What was actually accomplished?]

**Today**
[List the top 3 open tasks by priority from tasks.json]

**Blockers**
[List any tasks tagged "blocked:" or flag if none]

Keep it under 10 lines total. Standup should be fast to read.
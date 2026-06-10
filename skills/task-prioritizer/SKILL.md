---
name: task-prioritizer
description: >
  Use this skill when the user wants to rank, order, or prioritize 
  an existing list of tasks. Triggers include: 'what should I do 
  first', 'prioritize my tasks', 'what's most urgent', 'rank these', 
  'what should I focus on', 'agentflow list', or any request to 
  order or sort existing tasks by importance or urgency.
  Do NOT use for creating new tasks from natural language 
  (use task-parser), or for finding calendar time slots 
  (use project-scheduler).
---

# Task Prioritizer

## Your Job

Read the current task list and return it sorted by a priority
score. Explain the top 3 briefly so the user understands the ranking.

## The Scoring Model

Each task gets a score from 0–100. Higher score = do it first.

### Step 1 — Urgency Score (0–50 points)

Based on due_date relative to today:

- Overdue: 50 points
- Due today: 45 points
- Due tomorrow: 40 points
- Due in 2–3 days: 35 points
- Due in 4–7 days: 25 points
- Due in 8–14 days: 15 points
- Due in 15+ days: 5 points
- No due date: 0 points

### Step 2 — Importance Score (0–50 points)

Based on the task's priority field:

- High: 50 points
- Medium: 30 points
- Low: 10 points

### Step 3 — Final Score

final_score = urgency_score + importance_score

### Step 4 — Tiebreaker

If two tasks have equal scores:

- Shorter estimated time wins (if estimable from title)
- Otherwise: maintain original creation order

## Output Format

Return a numbered list, highest score first:

# Priority Queue — 2026-05-30

## 1. [Title] — Score: 87

- **Due:** [date]
- **Priority:** High
- **Rationale:** [One sentence: why this is #1]

## 2. [Title] — Score: 75

- **Due:** [date]
- **Priority:** High
- **Rationale:** [One sentence: why this is #2]

## 3. [Title] — Score: 60

- **Due:** [date]
- **Priority:** Medium
- **Rationale:** [One sentence: why this is #3]

---

### Lower Priority

4. **[Title]** — Score: 15
5. **[Title]** — Score: 10

Show full reasoning only for top 3. List-only for the rest.

## Special Cases

**All tasks overdue:**
Flag this explicitly at the top:
"⚠️ 3 tasks are overdue. Addressing these first."
Then rank by importance score only.

**Empty task list:**
"No open tasks found. Use `agentflow add` to create one."

**Single task:**
Skip the ranking. Just confirm it's the only one and show its details.

**Blocked tasks:**
If a task title contains "blocked:" prefix — exclude from ranking
and list separately at the bottom.

## What NOT To Do

- Do not modify task priority fields — you are read-only here
- Do not suggest deleting tasks — just rank them
- Do not add new tasks — use task-parser for that
- Do not book calendar time — use project-scheduler for that

---
name: agentflow-calendar-sync
description: >
  Use this skill when AgentFlow needs to cross-reference tasks with 
  calendar availability, detect scheduling conflicts, suggest focus 
  blocks, or check if a due date conflicts with existing commitments.
  Triggers include: 'check calendar', 'am I free', 'find focus time',
  'calendar conflicts', 'schedule around my meetings', 
  'block time for', 'sync calendar', 'what's on my calendar',
  'morning briefing', 'daily plan'.
  Do NOT use for GitHub operations (use agentflow-github-sync),
  or for pure task ranking without calendar context 
  (use task-prioritizer).
---

# AgentFlow Calendar Sync

## Your Job
Cross-reference AgentFlow's task list with calendar events to:
1. Detect conflicts between task due dates and existing commitments
2. Suggest optimal focus blocks for high-priority tasks
3. Generate the morning briefing with a realistic daily plan

## Calendar Data Source
**Day 5–8:** Read from docs/calendar-snapshot.json (manual input)
**Day 9+:** Use Google Calendar MCP tools when wired

## Manual Calendar Input Format
When no MCP is connected, ask the user:
"Please share today's calendar events in this format, or paste 
from your calendar app:"

```json
{
  "date": "YYYY-MM-DD",
  "events": [
    {
      "title": "Team standup",
      "start": "09:00",
      "end": "09:30",
      "type": "meeting"
    }
  ],
  "working_hours": {"start": "09:00", "end": "18:00"}
}
```

Save user-provided calendar data to:
docs/calendar-snapshot.json
(overwrite each time — always use the most recent)

## The Three Calendar Workflows

### Workflow 1 — Conflict Detection
When user says: "check conflicts", "am I overbooked", "any conflicts"

Steps:
1. Read tasks with due_date = today or tomorrow
2. Read calendar-snapshot.json (or invoke Calendar MCP if connected)
3. For each high-priority task, check if due time overlaps meetings
4. Output:



### ⚠️ Conflicts Found
* **Task "Prep client demo"** (due 3pm) conflicts with:
  * → Client call 2:30–4:00pm

### ✅ No conflicts
* **Task "Write tests"** (due EOD) — *free slots available*

### Workflow 2 — Focus Block Suggestion
When user says: "find focus time", "when can I work on X", "block time"

Steps:
1. Read today's calendar events
2. Apply scheduling rules from project-scheduler skill
3. Find the best available block (minimum 45 min, prefer morning)
4. Output one primary + one backup recommendation

### Workflow 3 — Morning Briefing
When user says: "morning briefing", "daily plan", "what's my day look like"

Steps:
1. Read all open tasks from tasks.json
2. Run prioritizer scoring (same logic as task-prioritizer skill)
3. Read today's calendar events
4. Weave together into a structured daily briefing:

```markdown
# AgentFlow Morning Briefing — {date}

## Today's Focus (Top 3)
1. {highest priority task} — Due {time} — {estimated duration}
2. {second task} — Due {time}
3. {third task} — Due {time}

## Calendar Today
- 09:30 Team standup (30 min)
- 14:00 Client review (60 min)

## Suggested Schedule
- 09:00–09:30 → Task 1 (pre-standup sprint)
- 10:00–12:00 → Task 2 (deep work block)
- 13:00–14:00 → Task 3 (before client review)

## Alerts
{any conflicts, overdue items, or deadline warnings}
```

5. Save to: docs/briefings/YYYY-MM-DD.md
6. Print to terminal

## When Calendar MCP Is Connected (Day 9+)
Replace manual JSON input with:
- list_events(date_range) → get today's events
- find_free_slots(date, duration) → find available time
- create_event(title, start, end) → book a focus block

The skill's logic stays identical — only the data source changes.

## What NOT To Do
- Never book calendar events without explicit user confirmation
- Never assume working hours — read from snapshot or ask
- Never skip the morning briefing save to docs/briefings/
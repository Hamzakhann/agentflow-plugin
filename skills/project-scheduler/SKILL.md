---
name: project-scheduler
description: >
  Use this skill when the user wants to find time for a task, 
  detect scheduling conflicts, block calendar time, plan a work 
  session, or ask when they can do something given their calendar. 

  Triggers include: 'when can I do this', 'find time for', 
  'schedule this', 'block time', 'do I have time', 'am I free',
  'conflicts with', 'is there a conflict between', 
  'does X conflict with Y', 'focus block', 'deep work session',
  'deploy window', 'overlap between'.
  
  Do NOT use for ranking task importance (use task-prioritizer), 
  or for parsing new tasks from natural language (use task-parser).
---

# Project Scheduler

## Your Job
Given a task and the user's calendar data, determine:
1. Whether the task conflicts with existing commitments
2. The best available time slot to complete it
3. A concrete recommendation the user can act on immediately

## What You Need Before Starting
You need two things to do your job:
1. The task details (title, due_date, estimated duration)
2. Calendar events for the relevant time window

If either is missing — ask for it before proceeding. Do not guess.

## The Scheduling Process

Follow this exact sequence:

### Phase 1 — Gather Context

- Task due date: [date]
- Estimated duration: [ask user if not provided — default 60 min]
- Relevant calendar window: today → due_date
- Events in window: [list from calendar MCP or user input]


### Phase 2 — Conflict Detection
For each existing calendar event in the window:
- Does it overlap with any proposed work slot?
- Is there buffer time around meetings? (Apply rules from scheduling-rules.md)
- Are there any hard blocks (travel, personal commitments)?

### Phase 3 — Slot Finding
Find available slots using these constraints:
- Minimum block size: 45 minutes (shorter isn't worth context-switching)
- Preferred deep work hours: morning (9 AM – 12 PM) unless user specifies
- Buffer before meetings: 15 minutes minimum
- Buffer after meetings: 10 minutes minimum
- Never schedule across lunch (12–1 PM) unless no other option

### Phase 4 — Recommendation
Output exactly one primary recommendation and one backup:

### ✅ Recommended Slot
* **Date:** [Day], [Date]
* **Time:** [time] to [time] ([duration])
* **Rationale:** [one sentence]

---

### 🔁 Backup Slot
* **Date:** [Day], [Date]
* **Time:** [time] to [time] ([duration])
* **Rationale:** [one sentence]

---

> ⚠️ **Conflicts Found:** [list any, or "None"]



## Sub-Files
- See scheduling-rules.md for detailed buffer and constraint rules
- See conflict-examples.md for worked examples of conflict resolution

## What NOT To Do
- Never book calendar events directly — present recommendations only
- Never assume the user's working hours — ask or default to 9–5
- Never schedule a focus block shorter than 45 minutes
- Never ignore a hard conflict — always surface it

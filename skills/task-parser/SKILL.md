---
name: task-parser
description: >
  Use this skill when the user provides a natural language task 
  description that needs to be converted into a structured Task 
  object with fields: title, due_date, priority, tags, and source.
  
  Triggers include: 'add a task', 'remind me to', 'remind me about',
  'I need to', 'I need to review', 'don't let me forget', 
  'make sure I', 'remember to', 'create a task', 'parse this', 
  'agentflow add', 'review the PR', 'deploy to', 'prep the',
  or any sentence that describes a concrete action to be completed 
  by a person, especially with a deadline, due date, or time 
  reference attached.
  
  Do NOT use for ranking or ordering existing tasks (use 
  task-prioritizer), or for finding calendar time slots 
  (use project-scheduler).
---

# Task Parser

## Your Job
Transform a raw natural language string into a valid Task object 
matching shared/tasks.schema.json.

## Output Schema
Every parsed task must produce exactly this shape:
```json
{
  "id": "uuid-v4",
  "title": "Short, action-oriented title (verb + noun)",
  "due_date": "YYYY-MM-DD or null if not specified",
  "priority": "High | Medium | Low",
  "tags": ["array", "of", "relevant", "tags"],
  "status": "open",
  "source": "cli"
}
```

## Parsing Rules

### Title
- Extract the core action. Strip filler words.
- Start with a verb: "Prep demo" not "I need to prepare the demo"
- Max 6 words. If longer, you've included too much.
- Wrong: "Remember to prepare the AgentFlow demonstration for the client"
- Right: "Prep AgentFlow client demo"

### Due Date
- "tomorrow" → calculate from today's date
- "next Tuesday" → find next occurrence of Tuesday
- "by EOD" → today's date
- "in 3 days" → today + 3 days
- No date mentioned → null (do not guess)
- Always output YYYY-MM-DD format

### Priority
Use this decision tree in order:
1. Explicit mention ("urgent", "critical", "ASAP", "important") → High
2. Due date within 24 hours → High
3. Due date within 3 days → Medium
4. Due date within 7 days → Medium
5. Due date beyond 7 days or null → Low
6. User explicitly says "low priority" → Low (overrides date rules)

### Tags
Extract relevant domain tags from the content:
- Project names mentioned → tag
- Technology mentioned → tag  
- People mentioned → tag as "with-[name]"
- Location mentioned → tag
- Maximum 5 tags. Fewer is better.

## Edge Cases You Will Encounter

**Ambiguous dates:**
"Next week" → use next Monday as the date, add tag "flexible-deadline"

**Multiple tasks in one input:**
"I need to prep the demo AND update the docs by Friday"
→ Parse as TWO separate tasks, both with Friday's date

**Already structured input:**
If the user pastes something already structured, validate it against 
the schema and fill any missing required fields.

**Missing title action verb:**
"The AgentFlow demo" → infer verb from context, default to "Complete"
→ "Complete AgentFlow demo"

## Validation Before Output
Before returning the parsed task, verify:
□ title is present and starts with a verb
□ priority is exactly one of: High, Medium, Low
□ status is "open"
□ source is "cli"
□ due_date is YYYY-MM-DD or null
□ id is a new UUID (never reuse)

If any field fails validation — fix it before outputting.
The user wants to plan a focused work session for a specific task.

Arguments: $ARGUMENTS (task title or ID)

Steps:
1. Read shared/tasks.json and find the task matching the argument
   (match by ID or partial title match)
2. If not found: "Task '$ARGUMENTS' not found. Use /tasks to see all open tasks."
3. If found, generate a focus plan:

## Focus Plan: [task title]

**Task Details**
- Priority: [priority]
- Due: [due_date]
- Tags: [tags]

**Recommended Block**
[Use project-scheduler skill logic to suggest a time slot]
Duration estimate: [estimate based on task complexity]

**Pre-Session Checklist**
- [ ] Close unnecessary tabs and apps
- [ ] Set a timer for [duration]
- [ ] Have the relevant files open: [list relevant files if code task]

**Definition of Done for This Session**
[Write a specific, measurable outcome for this work block]

**First Action**
[The single first thing to do when the timer starts]

Keep it concrete. No vague advice.
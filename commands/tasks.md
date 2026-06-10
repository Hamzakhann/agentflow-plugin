Read the file at shared/tasks.json and display all open tasks.

Format the output as a prioritized list:

## AgentFlow Tasks — Open

**🔴 High Priority**
- [title] — Due: [due_date] | Tags: [tags]

**🟡 Medium Priority**  
- [title] — Due: [due_date] | Tags: [tags]

**🟢 Low Priority**
- [title] — Due: [due_date] | Tags: [tags]

If tasks.json does not exist or is empty, say:
"No tasks found. Use `agentflow add 'your task description'` to create one."

Do not modify any files. This is read-only.
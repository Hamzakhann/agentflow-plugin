Report the current token usage for this session.

Steps:

1. Run /cost to get current session statistics
2. Check the sizes of context files:
   - Run: wc -w ~/.claude/CLAUDE.md
   - Run: wc -w .claude/../CLAUDE.md
   - Run: wc -w cli/CLAUDE.md
   - Run: wc -w web/CLAUDE.md
3. List any skills currently loaded this session

Report:

## AgentFlow Token Check

**Session Usage**

- Cost so far: [from /cost]
- Context used: [percentage]

**Context File Sizes** (words × 1.3 ≈ tokens)

- Global CLAUDE.md: [N] words ≈ [N×1.3] tokens
- Root CLAUDE.md: [N] words ≈ [N×1.3] tokens
- /cli CLAUDE.md: [N] words ≈ [N×1.3] tokens
- /web CLAUDE.md: [N] words ≈ [N×1.3] tokens
- **Estimated CLAUDE.md total:** [sum] tokens

**Status**

- Under 600 token target (root CLAUDE.md): PASS / FAIL
- Under 3000 token baseline target: PASS / FAIL

**Recommendation**
[One sentence: is anything worth trimming?]

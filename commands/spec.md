Generate a technical specification for a new AgentFlow feature.

Feature to spec: $ARGUMENTS

Write a specification document with this structure:

# Spec: [Feature Name]
**Date:** [today]  
**Status:** Draft

## Problem
[What problem does this solve? One paragraph.]

## Proposed Solution
[High-level approach. Two to three sentences.]

## Implementation Plan

### Files to Create or Modify
| File | Change |
|------|--------|
| [file] | [what changes] |

### Data Schema Changes
[Any changes to tasks.schema.json or tasks.db structure]

### CLI Changes
[New commands or flags if applicable]

### Web Changes  
[Dashboard changes if applicable]

## Edge Cases
[List 3-5 things that could go wrong]

## Definition of Done
- [ ] [Specific testable criterion 1]
- [ ] [Specific testable criterion 2]
- [ ] [Specific testable criterion 3]

## Token Budget Estimate
Estimated sessions to implement: [number]
Estimated tokens per session: [rough estimate]

Save this spec to docs/specs/[feature-name].md after generating it.
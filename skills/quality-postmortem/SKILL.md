---
name: quality-postmortem
description: Leads blameless analysis of escaped defects and quality incidents to identify root causes, contributing factors, test gaps, and durable improvements. Use when asked for QA postmortem, escaped bug review, incident learning, or defect prevention actions.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Quality Postmortem

Convert one escaped defect or quality incident into verified causal understanding and a small set of owned, testable improvements.

## When to Use

- A defect reached customers or a critical environment.
- A release gate missed a significant regression.
- A recurring defect class appears across releases.
- A quality incident needs team learning without blame.
- A postmortem action list needs follow-through.

## Inputs

- Incident timeline, alert and detection sources, and `.agents/qa-context.md` when present.
- Defect report, affected revision, customer impact, and remediation history.
- Requirements, design decisions, code changes, and review records.
- Test and monitoring evidence present before and after escape.
- Similar historical defects and prior action-item status.
- Team constraints, ownership, and capacity.

## Workflow

1. Establish a blameless purpose, facilitator, participants, and evidence window before discussion.
2. Build a factual timeline from revision, deployment, detection, customer impact, diagnosis, and fix, with uncertainty marked.
3. Describe expected and observed behavior at the user level before examining implementation.
4. Trace contributing factors across requirements, design, implementation, review, testing, data, rollout, and monitoring.
5. Use five-whys or a causal tree only as far as evidence supports; label assumptions and unknowns.
6. Ask why the existing suite, review, or monitoring signal did not detect the failure and what signal could have.
7. Distinguish root causes from triggers and from systemic pressure such as deadline, staffing, or tooling gaps.
8. Define a small set of improvements with owner, success measure, due date, and verification method.
9. Add or adjust a test, review check, alert, or design guardrail and verify it detects the original fault.
10. Review prior postmortem actions for completion and effectiveness, then publish the record with redacted evidence.

## Output

- A blameless timeline with confidence labels and evidence links.
- Causal analysis separating confirmed factors from assumptions.
- A gap analysis across prevention, detection, response, and communication.
- Owned improvement actions with success measures and due dates.
- A verification record showing new controls detect the original failure mode.

## Verification

- Confirm timeline events come from logs, tickets, or named observations.
- Avoid attributing intent or blame to individuals.
- Verify each proposed action would plausibly detect or prevent the causal factor.
- Test the new control against the original failure and healthy behavior.
- Track action completion and actual recurrence.
- Redact customer data and sensitive system details.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- bug-reproduction
- test-code-review
- test-strategy
- shift-left-testing
- observability-testing

## Anti-Patterns

- DO NOT turn the session into a search for an individual to blame.
- MUST NOT stop at a proximate cause when systemic factors remain unexamined.
- NEVER create many vague action items without owners or measures.
- DO NOT claim prevention without testing the new control against the original fault.
- MUST NOT reuse a template conclusion before examining this defect’s evidence.

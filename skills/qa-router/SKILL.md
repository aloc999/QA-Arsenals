---
name: qa-router
description: Routes QA requests to the smallest useful sequence of quality skills based on intent, risk, project evidence, and dependencies when asked which testing skill to use, what tests are needed, how to handle a QA task, or how to split a multi-part quality request.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: foundation
---

# QA Router

Classify the requested quality outcome and produce an actionable handoff without prematurely performing specialist work.

## When to Use

- Responding to “which testing skill?”, “route this QA task”, or “what testing do I need?”.
- Handling broad requests that combine strategy, execution, automation, analysis, and reporting.
- Resolving overlapping intents such as coverage measurement versus test planning.
- Sequencing work when prerequisites, evidence, access, or ownership are missing.
- Re-routing after a failed check, blocked environment, scope change, or new risk signal.

## Inputs

- The original request, desired decision, deliverable, urgency, and explicit constraints.
- Current context brief, change description, risk signals, and existing quality artifacts.
- Available environments, permissions, data, tooling, and execution evidence.
- Known specialist owners and the full set of allowed related skill names.
- Prior route decisions and reasons when the request is a follow-up.

## Workflow

1. Preserve the user's original goal and extract explicit deliverables, deadlines, and constraints.
2. Identify the primary decision: understand, prioritize, design, execute, diagnose, measure, automate, or report.
3. Inspect minimal project evidence to distinguish an existing-project request from a hypothetical or greenfield request.
4. List candidate skills by outcome, then select one primary route that removes the largest current uncertainty.
5. Add prerequisite or follow-up routes only when their inputs and outputs form a clear dependency chain.
6. Split independent intents into separate work items rather than hiding them in one oversized route.
7. Record why close alternatives were deferred and what observation would activate them.
8. Write a handoff containing scope, available inputs, expected output, evidence states, and completion criteria.
9. Keep checks proposed or unrun until a specialist executes them; preserve failed, skipped, and blocked as distinct routing signals.
10. Reassess the route when new evidence changes the objective, risk, or dependency order.

## Output

- A routing card with one primary skill, optional ordered follow-ups, and concise rationale.
- A scope and intent breakdown for multi-part requests, including explicitly deferred intents.
- A handoff packet with current inputs, missing preconditions, expected artifacts, and decision owner.
- An evidence-state summary that does not convert proposed routes into completed testing.
- Activation triggers for revisiting alternatives or escalating an ambiguous ownership decision.

## Verification

- Compare the selected route with the requested outcome rather than matching isolated keywords.
- Confirm every prerequisite produces an input required by the next skill.
- Check that specialist routes fit existing frameworks and project constraints.
- Verify that no route description claims execution, passage, or coverage without supporting evidence.
- Review failed, skipped, and blocked items separately when using them to select the next route.
- Ask a focused clarification only when different answers would materially change the route.

## References

- [guide](references/guide.md)

## Related Skills

- qa-start
- qa-context
- test-strategy
- test-planning
- risk-based-testing
- bug-triage
- release-readiness

## Anti-Patterns

- DO NOT route solely because a request mentions a fashionable tool or test type.
- MUST NOT invoke every plausible skill for a narrow question.
- NEVER hide several unrelated deliverables inside one vague handoff.
- DO NOT label routed work as executed, passed, or completed at routing time.
- MUST NOT discard prior failure or blocker evidence when changing routes.

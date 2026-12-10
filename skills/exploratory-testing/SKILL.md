---
name: exploratory-testing
description: Designs, executes, and debriefs timeboxed exploratory test sessions using charters, heuristics, live observation, and evidence-rich notes when asked to explore a feature, investigate unknown behavior, complement scripted tests, or find risks beyond acceptance criteria.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: strategy
---

# Exploratory Testing

Simultaneously learn, design, and execute investigations around a focused mission while preserving reproducible evidence.

## When to Use

- Exploring new or changed behavior where requirements and risks are still emerging.
- Responding to “run an exploratory session”, “explore this workflow”, or “look for unknown issues”.
- Complementing scripted checks with variation, timing, state, interoperability, and usability investigation.
- Following a surprising failure, coverage gap, production signal, or difficult-to-specify risk.
- Evaluating an existing product without replacing its current test approach or tooling.

## Inputs

- Testable build or environment, revision, access, and permission boundaries.
- Session mission, relevant risks, user journeys, requirements, and known limitations.
- Existing test assets and results to avoid spending the session repeating established checks.
- Representative accounts, data, devices, service controls, and observability access.
- Timebox, evidence storage, defect escalation path, and debrief participants.
- Safety and privacy rules for screenshots, logs, customer-like data, and external calls.

## Workflow

1. Write a charter with mission, target, scope, timebox, starting ideas, and evidence expectations.
2. Inspect current requirements, risks, and test evidence to identify what the session should learn.
3. Prepare the smallest useful set of accounts, data, tools, and environment observations.
4. Divide the session into short cycles of modeling, probing, observing, and note-taking.
5. Vary inputs, sequences, states, timing, roles, and dependencies according to the charter and emerging behavior.
6. Compare observations with multiple oracles such as requirements, consistency, user expectations, comparable products, and system invariants.
7. Capture exact actions, data identifiers, timestamps, environment, expected basis, actual behavior, and supporting artifacts.
8. Record session ideas as proposed until tried and keep executed observations distinct from failed, skipped, blocked, and unrun checks.
9. Pause for evidence preservation and escalation when behavior suggests severe impact or unsafe conditions.
10. Debrief coverage, findings, surprises, new risks, follow-ups, and whether another charter is warranted.

## Output

- A completed or blocked session record tied to charter, build, environment, tester, and timebox.
- Chronological notes with observations, oracles, data references, and evidence links.
- Reproducible issue candidates separated from questions, environmental problems, and accepted behavior.
- A coverage summary of areas explored, areas not reached, and constraints on interpretation.
- Proposed follow-up checks, new charters, risk updates, and automation candidates with explicit status.

## Verification

- Reconstruct each significant observation from notes and artifacts without relying on memory.
- Distinguish actual behavior from the oracle used to judge it and from the interpretation of impact.
- Confirm issue candidates reproduce at the required confidence level before asserting a defect.
- Review whether the session addressed its mission and document diversions that consumed the timebox.
- Check that failed, skipped, blocked, and unrun follow-ups remain separately visible.
- Have a peer debrief the notes for missing state, data, timestamps, or unsupported conclusions.

## References

- [guide](references/guide.md)

## Related Skills

- risk-based-testing
- test-planning
- bug-reproduction
- defect-reporting
- coverage-analysis
- test-data-management

## Anti-Patterns

- DO NOT present an unstructured checklist as exploration or a charter as evidence of execution.
- MUST NOT record an expected result as an observed result.
- NEVER combine environmental blockage with product failure in session conclusions.
- DO NOT turn every observation into an automation candidate without evaluating stability and value.
- MUST NOT retain sensitive user data in screenshots, logs, or session notes.

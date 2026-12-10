---
name: qa-start
description: Starts a QA engagement with a scoped charter, permission boundary, evidence baseline, and concrete next action when asked to start QA, begin testing a repository, plan a QA kickoff, or decide where to begin on an existing project.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: foundation
---

# QA Start

Turn a broad quality request into a safe, evidence-oriented first work session that fits the current project.

## When to Use

- Starting a new QA assignment, repository review, feature assessment, or release engagement.
- Responding to “start QA”, “where do I begin testing?”, “QA kickoff”, or “help me test this repo”.
- Converting an ambiguous quality concern into a bounded objective and first deliverable.
- Restarting work after a long pause when prior test evidence may be stale.
- Establishing working agreements before detailed strategy, automation, or execution begins.

## Inputs

- User goal, target product or change, requested deliverable, and available timebox.
- Repositories, builds, environments, documentation, and permitted access.
- Project instructions, installed tooling, existing test conventions, and CI entry points.
- Known release dates, business risks, incidents, dependencies, and stakeholder availability.
- Safety constraints covering data, production access, state changes, and external services.
- Any existing context brief, test strategy, plan, report, or coverage map.

## Workflow

1. Restate the requested outcome as a testable engagement objective with scope and time boundaries.
2. Identify the decision the work supports, such as design feedback, release readiness, diagnosis, or test improvement.
3. Read local instructions and inspect existing assets before proposing tools, test cases, or execution.
4. Establish permissions for code changes, test execution, data creation, service calls, and evidence retention.
5. Create an evidence ledger at session start; label ideas proposed and unexecuted checks unrun.
6. Detect the project state: discovery, active feature work, stabilization, release, incident learning, or maintenance.
7. Select a small first investigation that reduces the largest uncertainty without assuming a greenfield setup.
8. Route broad context work to qa-context, uncertain specialist selection to qa-router, or a defined objective to the relevant specialist.
9. Execute only the agreed checks, recording environment, revision, command or procedure, result, and artifact location.
10. Close the kickoff with current findings, distinct failed, skipped, and blocked items, owners, and the next decision point.

## Output

- A one-page session charter with objective, scope, decision, timebox, permissions, and deliverables.
- A project-state snapshot linked to current project sources and prior evidence.
- An initial risk or uncertainty list with rationale and a deliberately small first-action queue.
- An evidence ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun work.
- A handoff naming the next skill, required inputs, owner, and explicit re-entry conditions.

## Verification

- Confirm the requester recognizes the stated objective, scope, and first deliverable.
- Check that all suggested tools and commands align with discovered project conventions.
- Ensure permissions and data-handling boundaries are explicit before state-changing activity.
- Trace every claimed result to an artifact and keep proposed checks separate from executed checks.
- Review failed, skipped, blocked, and unrun items individually with reasons and next conditions.
- Verify the next action has one clear purpose, an owner, and a stopping condition.

## References

- [guide](references/guide.md)

## Related Skills

- qa-context
- qa-router
- test-strategy
- test-planning
- risk-based-testing

## Anti-Patterns

- DO NOT begin by installing a preferred framework or generating a large suite in an unfamiliar project.
- MUST NOT treat the kickoff checklist as evidence that any test has run.
- NEVER use “done” for blocked, skipped, unrun, or merely authored checks.
- DO NOT broaden scope because unrelated issues appear during initial reconnaissance.
- MUST NOT use production data or external side effects without the agreed permission boundary.

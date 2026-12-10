---
name: qa-context
description: Builds an evidence-backed map of an existing product, its architecture, test assets, delivery workflow, and quality constraints when asked to understand a project, establish QA context, audit existing tests, or start work in an unfamiliar repository.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: foundation
---

# QA Context

Create a compact, sourced understanding of the current project before recommending or changing quality work.

## When to Use

- Onboarding to an unfamiliar application, repository, or test suite.
- Responding to “understand this project”, “establish QA context”, or “what testing already exists?”.
- Preparing a strategy, plan, coverage review, or automation proposal for an established system.
- Reconstructing context after documentation, ownership, or CI configuration has drifted.
- Comparing documented behavior with observed project structure and available test evidence.

## Inputs

- Repository access, project instructions, manifests, and directory layout.
- Product documentation, acceptance criteria, architecture diagrams, and support runbooks.
- Existing test source, configuration, fixtures, CI workflows, and stored reports.
- Available runtimes, credentials, environments, and permission boundaries.
- Change or release objective, known incidents, and stakeholder concerns.
- Freshness requirements and any areas explicitly outside the current inquiry.

## Workflow

1. State the context question, intended decision, scope, and timebox.
2. Read local instructions first and inventory the project as it exists, including legacy and generated areas.
3. Identify product surfaces, owned components, dependencies, deployment units, and external integrations.
4. Locate test frameworks and conventions from manifests and configuration rather than prescribing a replacement stack.
5. Build a source register with path or URL, owner when known, retrieval date, and the claim each source supports.
6. Separate documented intent, static inspection, and observed runtime behavior in the working notes.
7. Record candidate commands as proposed until run; capture command, working directory, environment, timestamp, and exit result for executed checks.
8. Mark each check authored, executed, passed, failed, skipped, blocked, or unrun, with a reason for skipped or blocked work.
9. Reconcile contradictions, list unknowns by decision impact, and identify the smallest safe follow-up that resolves each important gap.
10. Summarize existing quality strengths, constraints, and risk signals without turning absence of evidence into a defect claim.

## Output

- A dated context brief covering product purpose, architecture, delivery flow, test inventory, and current constraints.
- A source register linking every material conclusion to project evidence or a named stakeholder statement.
- A command and report ledger that distinguishes proposed, executed, passed, failed, skipped, blocked, and unrun items.
- A map of existing test levels, ownership, data setup, environments, and CI triggers.
- A prioritized unknowns list, contradictions log, and recommended next skill or investigation.

## Verification

- Check that each architecture or tooling claim has a current source and that inferred claims are labeled as inference.
- Confirm paths, commands, and framework versions against local files rather than memory.
- Verify executed results from retained output or reports; leave unrun commands visibly unrun.
- Review failed, skipped, and blocked checks separately so their causes and follow-up owners remain clear.
- Ask a project stakeholder to confirm business-critical flows, ownership, and environmental limitations where possible.
- Test whether another contributor can reproduce the context brief using only its cited sources.

## References

- [guide](references/guide.md)

## Related Skills

- qa-start
- qa-router
- test-strategy
- coverage-analysis
- test-environments

## Anti-Patterns

- DO NOT assume a greenfield stack or replace established conventions before understanding them.
- MUST NOT describe a command, test, or metric as executed without retained observed evidence.
- NEVER merge failed, skipped, blocked, and unrun work into a single “not passed” bucket.
- DO NOT treat old documentation or a green historical build as proof of current behavior.
- MUST NOT expose secrets or sensitive environment values while collecting context.

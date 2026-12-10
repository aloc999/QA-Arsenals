---
name: defect-reporting
description: Turns observed failures into precise defect reports with severity, impact, minimal reproduction, environment, evidence, regression status, and stakeholder communication. Use when asked to write a bug report, document a defect, or escalate a quality issue.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Defect Reporting

Create reports that let another engineer reproduce, diagnose, prioritize, and verify a defect without extra clarification cycles.

## When to Use

- A test, user signal, or exploratory session reveals a defect.
- An existing report is ambiguous or missing key evidence.
- A defect needs severity, component, and stakeholder routing.
- A regression needs a clear verification path after a fix.
- A recurring report needs consolidation or a better repro.

## Inputs

- Observed failure with application revision, environment, account, and data state.
- Expected behavior from requirement, contract, design, or prior healthy behavior.
- Reproduction steps, artifacts, logs, traces, and redaction needs.
- Severity and priority conventions, component ownership, and issue tracker workflow.
- Related duplicate reports, known incidents, and workarounds.
- User-impact information available without accessing private customer content.

## Workflow

1. Confirm the behavior is actually unexpected by locating the requirement, contract, or agreed design.
2. Isolate the smallest reliable reproduction and remove unrelated steps, data, and configuration.
3. Record preconditions, account role, revision, environment, locale, and data state exactly as observed.
4. Describe steps in imperative, numbered form with one action per step and observable outcome after each.
5. Attach logs, traces, screenshots, network evidence, and test results after applying the approved redaction procedure.
6. State user impact, affected journeys, frequency, and whether production, staging, or local evidence supports it.
7. Assign severity using the project convention and propose priority with rationale, marking owner decisions clearly.
8. Search for duplicates, related incidents, and regression introductions before creating a new record.
9. Write acceptance criteria for the fix, including the failed case and relevant healthy controls.
10. Communicate status, verification evidence, and closure conditions to affected stakeholders.

## Output

- A concise defect report with title, summary, impact, and reproduction.
- Redacted evidence and a minimal repro script or test where practical.
- Severity and priority rationale using project conventions.
- Regression or verification criteria for the fix.
- Duplicate, related-incident, and escalation notes.

## Verification

- Verify another person can reproduce from the written steps and artifacts.
- Confirm expected behavior has a source rather than personal preference.
- Ensure identifiers, tokens, customer data, and secrets are redacted.
- Check that evidence is attached and accessible to intended readers.
- Distinguish confirmed reproduction from intermittent observation.
- Record fix verification against the original failing case and healthy control.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- bug-reproduction
- bug-triage
- test-code-review
- accessibility-testing
- security-testing

## Anti-Patterns

- DO NOT hide reproduction steps behind screenshots or verbal explanations.
- MUST NOT include tokens, passwords, customer data, or unredacted logs.
- NEVER claim certainty about root cause before diagnosis evidence exists.
- DO NOT report an intermittent failure without attempt counts and conditions.
- MUST NOT close a report without verifying the original reproduction.

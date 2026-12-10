---
name: test-case-management
description: Authors, organizes, imports, and maintains manual and hybrid test cases with traceability, reusable steps, execution records, and suite hygiene. Use when asked for manual test cases, TestRail, Xray, Zephyr, Qase cases, or test documentation.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Test Case Management

Create maintainable test cases that trace to requirements, execute consistently, and remain synchronized with automation and product changes.

## When to Use

- Manual or hybrid regression cases need authoring or import.
- A requirement or user story needs testable acceptance coverage.
- A tracker migration or bulk import is planned.
- Execution results need traceable evidence for release review.
- Stale or duplicated cases need cleanup or automation mapping.

## Inputs

- Requirements, user stories, designs, risk matrix, and `.agents/qa-context.md` when present.
- Existing test cases, naming conventions, folders, custom fields, and automation links.
- Target tracker capabilities, import format, API limits, and permissions.
- Supported platforms, roles, environments, and test data rules.
- Historical defects and exploratory findings relevant to the scope.
- Execution schedule, owners, and reporting needs.

## Workflow

1. Confirm tracker conventions, folder structure, custom fields, and permission model before creating content.
2. Decompose each requirement into observable acceptance scenarios and boundary cases.
3. Write case titles around component, condition, and expected user outcome.
4. Use reusable prerequisites, data references, and step language; place setup in shared items where the tracker supports it.
5. Define explicit expected results and evidence requirements for each important step.
6. Map each case to requirement, risk, automated coverage, platform, and owner fields.
7. Draft an import or API payload using a representative sample and validate field mappings before bulk creation.
8. Execute a pilot set, capture pass/fail/skipped/blocked states, and correct case usability issues.
9. Review duplicates, obsolete cases, and automation overlaps; archive with reason and links.
10. Publish traceability and execution summaries for release or audit review.

## Output

- A requirement-to-case traceability matrix.
- Consistent test cases with reusable prerequisites and clear expected results.
- Validated import/API artifacts and field-mapping notes.
- Execution results distinguishing all outcome states.
- An archived or automated-overlap list with reasons.

## Verification

- Verify each case traces to a current requirement or approved charter.
- Check expected results are observable, not implementation-specific.
- Validate import mappings on a sample before bulk changes.
- Execute representative cases and revise ambiguous steps.
- Confirm automation links point to current suites.
- Ensure sensitive data and credentials are absent from case text and attachments.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- test-planning
- risk-based-testing
- test-suite-curation
- defect-reporting
- release-readiness

## Anti-Patterns

- DO NOT copy UI text into expected results when behavior is the actual oracle.
- MUST NOT create duplicate cases across folders without linking them.
- NEVER bulk import without validating field mapping and permissions.
- DO NOT let archived cases remain active in release execution.
- MUST NOT store credentials or customer data in test-case attachments.

---
name: accessibility-testing
description: Audits web and mobile experiences with automated rules, keyboard paths, focus, screen readers, zoom, and reduced motion. Use when asked about accessibility, a11y, WCAG, axe audits, or inclusive UX regressions.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Accessibility Testing

Build a reproducible accessibility assessment that combines rule-based scanning with human-observable interaction evidence.

## When to Use

- A page, component, or journey needs a WCAG-oriented audit.
- An axe-core scan needs triage, remediation, and retesting.
- Keyboard, focus, screen-reader, zoom, or motion behavior needs verification.
- An accessibility defect needs a minimal reproducible regression check.
- A release requires evidence for its stated accessibility target.

## Inputs

- The target WCAG level, product commitments, and `.agents/qa-context.md` when present.
- Critical journeys, supported platforms, assistive technology matrix, and application revision.
- Existing axe, Playwright, Cypress, lint, and component-test configuration.
- Design annotations, accessible names, roles, states, and expected interaction patterns.
- Test accounts, representative content, and permission to exercise the target environment.
- Prior audit results, exceptions, and their owners and expiry dates.

## Workflow

1. Confirm the audit scope, target standard, platforms, and user journeys from project evidence.
2. Inspect the installed accessibility tooling and reuse its rules, reporters, and test lifecycle.
3. Map each journey to pages, states, dialogs, errors, and dynamic content rather than scanning only a landing page.
4. Run the existing automated checks and preserve rule IDs, targets, HTML snippets, and tool versions.
5. Exercise the complete keyboard path, including skip links, visible focus, focus order, traps, and return focus.
6. Inspect accessible names, roles, states, headings, landmarks, labels, instructions, and live announcements.
7. Check zoom, reflow, text spacing, contrast, target size, orientation, and reduced-motion behavior applicable to the scope.
8. Confirm representative behavior with the agreed screen-reader and browser combinations, recording exact observations.
9. Classify findings by user impact and reproducibility, then connect each to a focused fix and regression check.
10. Rerun the failed check and its healthy control after remediation; retain unresolved manual-review items separately.

## Output

- A journey-and-state accessibility coverage map.
- Findings with rule references, user impact, reproduction steps, and exact evidence.
- Focused remediation notes or regression tests using project conventions.
- An execution ledger separating automated, manual, passed, failed, skipped, blocked, and unrun checks.
- A residual-risk summary with exceptions, owners, and reassessment triggers.

## Verification

- Verify every scanned route and state was actually reached before interpreting a clean result.
- Complete each critical journey without a pointer and inspect focus after every transition.
- Confirm accessible names and announcements from observed output rather than DOM attributes alone.
- Recheck fixes at the agreed zoom, viewport, browser, and assistive-technology combination.
- Distinguish automated rule passes from manual conformance judgments.
- Ensure findings contain reproducible evidence and avoid copying unrelated user data.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- playwright-automation
- cross-browser-testing
- test-code-review
- defect-reporting
- release-readiness

## Anti-Patterns

- DO NOT treat an axe-clean page as proof of complete WCAG conformance.
- MUST NOT hide keyboard or screen-reader checks behind an automated scan percentage.
- NEVER accept a remediation without rerunning the original failing path.
- DO NOT report best-practice suggestions as confirmed violations without explaining the distinction.
- MUST NOT include sensitive user content in screenshots or audit artifacts.

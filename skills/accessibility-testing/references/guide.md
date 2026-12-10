# Accessibility Testing Guide

Use the worksheet to keep automated findings and human observations connected to the same journey and state. Examples below are illustrative and unrun until connected to a real project.

## Field Worksheet

```text
Objective: [decision or behavior this work supports]
Scope: [included components and environments]
Revision: [commit, build, or release candidate]
Authorization: [owner, permission, and safety boundary]
Inputs used: [requirements, configuration, data, and reports]
Unknowns: [missing evidence that changes the approach]
Owner: [person or team responsible for follow-up]
Timebox: [start, end, and revisit trigger]
```

## Accessibility Finding and Journey Record

Adapt the fields to the team’s tracker. The keyboard sequence is an example to replace with the actual user journey.

```markdown
# Accessibility audit: [journey]
Revision: [commit/build]
Target: [WCAG level and product commitment]
Environment: [browser, OS, viewport, assistive technology]

## Journey and state matrix
| State | Route or trigger | Automated scan | Keyboard | Screen reader | Zoom/reflow | Evidence |
|---|---|---|---|---|---|---|
| Default | [entry] | [run ID] | [result] | [result] | [result] | [artifact] |
| Validation error | [action] | [run ID] | [result] | [result] | [result] | [artifact] |
| Dialog open | [action] | [run ID] | [result] | [result] | [result] | [artifact] |
| Success | [action] | [run ID] | [result] | [result] | [result] | [artifact] |

## Keyboard observation script
1. Enter at [location] and record the initial focused element.
2. Move forward through every interactive control.
3. Activate [control] and record focus placement.
4. Reverse through the path and note order changes.
5. Open and close [dialog/menu] and record return focus.
6. Confirm any live status message through observed speech.

## Finding
- Identifier: [issue ID]
- State and exact reproduction: [steps]
- User impact: [task prevented or degraded]
- Rule/criterion mapping: [rule and reviewer confidence]
- Observed result: [actual behavior]
- Expected result: [source-backed behavior]
- Evidence: [screenshot, speech note, DOM snapshot, run ID]
- Retest: [same path, healthy control, result, and date]
```

## Execution Checklist

- [ ] Include empty, loading, error, success, and authenticated states where relevant.
- [ ] Check focus visibility against both light and dark backgrounds.
- [ ] Test menus and dialogs for containment, Escape behavior, and focus restoration.
- [ ] Verify form errors are associated, announced, and understandable.
- [ ] Inspect headings and landmarks in the accessibility tree.
- [ ] Check 200% and 400% zoom using the product’s supported viewport.
- [ ] Compare reduced-motion mode with the default experience.
- [ ] Record tool version and disabled rules for every automated run.

## Evidence Record

Use one row per check. Attach command, working directory, environment, revision, timestamp, and artifact path for executed work.

| Check | Intended signal | State | Evidence | Next action |
|---|---|---|---|---|
| [identifier] | [behavior or risk] | proposed | [planned command or inspection] | [approval needed] |
| [identifier] | [behavior or risk] | authored / unrun | [file and line] | [run condition] |
| [identifier] | [behavior or risk] | executed / passed | [output and artifact] | [retain or expand] |
| [identifier] | [behavior or risk] | executed / failed | [failure and reproduction] | [triage owner] |
| [identifier] | [behavior or risk] | skipped / blocked | [reason] | [unblock or revisit] |

A retry is another attempt rather than erasure of the original result. Record infrastructure failures separately from product assertion failures.

## Review Checklist

- [ ] Every critical journey has coverage for its important states.
- [ ] Automated findings were manually reviewed for relevance and duplicates.
- [ ] Keyboard evidence records actual focus movement.
- [ ] Screen-reader notes identify software, browser, and exact announcement.
- [ ] Retests reproduce the original defect before confirming the fix.
- [ ] Open exceptions have an owner and expiry or review trigger.

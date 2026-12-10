---
name: compliance-testing
description: Verifies engineering behavior behind privacy, consent, accessibility commitments, retention, and disclosure requirements, producing reviewable evidence for qualified compliance owners. Use when asked about GDPR/CMP testing, cookie consent, privacy checks, or regulatory test evidence.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Compliance Testing

Test the observable product behavior that compliance requirements depend on while clearly separating engineering evidence from legal interpretation.

## When to Use

- A consent banner, preference center, tag behavior, or data request flow changes.
- A release needs evidence for privacy, retention, or accessibility commitments.
- A compliance owner requests product-behavior verification.
- A regional rollout introduces consent or disclosure requirements.
- An audit or incident requires reproducible evidence.

## Inputs

- Applicable policy or requirement summary supplied by qualified owners and `.agents/qa-context.md` when present.
- Consent management configuration, regional variants, and tag or vendor list.
- Data flows, retention rules, deletion/export paths, and logging behavior.
- Supported jurisdictions, languages, and accessibility commitments.
- Existing browser, API, and analytics test conventions.
- Privacy-approved synthetic data and redaction rules.

## Workflow

1. Obtain the applicable requirement summary from the responsible compliance or legal owner and define the engineering scope.
2. Map each requirement to observable application behavior, data fields, tags, retention, and user-facing text.
3. Identify regional variants, languages, and environments that can be tested without exposing real user data.
4. Exercise consent default, grant, deny, withdraw, and persistence behavior across relevant surfaces.
5. Verify consent-gated tags, identifiers, and network calls using controlled interception and sanitized evidence.
6. Test data access, correction, export, deletion, and account-closure paths where the product provides them.
7. Check retention-visible behavior, logs, backups statements, and user-facing disclosures against provided requirements.
8. Validate required disclosures, age or jurisdiction gates, and accessibility commitments where implemented.
9. Record environment, revision, timestamps, redacted evidence, and every skipped or unrun regional case.
10. Hand findings to the qualified compliance owner for legal interpretation and track product fixes to retest.

## Output

- A requirement-to-behavior traceability table with source responsibility.
- Consent and data-rights test results with sanitized evidence.
- A list of regional or legal variants that remain untested in the environment.
- Defect findings routed to product and compliance owners.
- A retest record after product or policy changes.

## Verification

- Confirm requirement interpretation remains with qualified compliance or legal reviewers.
- Verify each tested behavior against the stated revision and environment.
- Inspect network payloads for prohibited identifiers and personal data.
- Test consent persistence across navigation, login state, and regional settings.
- Separate product-behavior evidence from policy conclusions.
- Ensure artifacts follow the approved privacy redaction procedure.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- analytics-testing
- security-testing
- accessibility-testing
- release-readiness
- defect-reporting

## Anti-Patterns

- DO NOT provide legal conclusions without a qualified compliance reviewer.
- MUST NOT test consent or data flows with real customer data.
- NEVER retain raw payloads containing personal identifiers in evidence.
- DO NOT assume one jurisdiction proves behavior in another.
- MUST NOT treat a clean automated check as proof of regulatory compliance.

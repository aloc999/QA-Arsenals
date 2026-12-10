---
name: security-testing
description: Plans and executes authorized, evidence-bound application security checks across code, dependencies, authentication, authorization, sessions, and inputs. Use when asked for security testing, OWASP review, DAST, SAST, or vulnerability validation.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Security Testing

Validate security behavior within explicit authorization, preferring safe local or staging proof and minimizing data exposure and system impact.

## When to Use

- An owned or explicitly authorized application needs a security assessment.
- A security defect needs safe reproduction, impact validation, or a regression test.
- A release needs dependency, static-analysis, and runtime security evidence.
- Authentication, authorization, session, or input-handling behavior changes.
- A scanner result requires manual triage and an appropriate retest.

## Inputs

- Written authorization, target inventory, allowed methods, data limits, and emergency contacts.
- Application architecture, trust boundaries, roles, and `.agents/qa-context.md` when present.
- Existing SAST, dependency, DAST, secret-scanning, and application test configuration.
- Test accounts for each authorized role and synthetic records with ownership markers.
- Security requirements, abuse cases, prior findings, and accepted-risk records.
- Logging, artifact retention, redaction, and stop conditions.

## Workflow

1. Confirm ownership or explicit authorization and translate scope into allowed hosts, accounts, methods, and time windows.
2. Model assets, trust boundaries, roles, and abuse cases before selecting checks.
3. Inventory existing scanners and tests; pin versions and preserve their configuration and limitations.
4. Establish healthy controls for authentication, authorization, and critical application behavior.
5. Run proportionate dependency, secret, static-analysis, and configuration checks and triage reachability where evidence permits.
6. Test identity, session lifecycle, object-level and function-level authorization using only authorized test identities.
7. Exercise input validation and output handling with benign canaries appropriate to the suspected bug class.
8. Validate suspected server-side requests, file handling, or deserialization with controlled local targets and minimal callbacks.
9. Stop at the smallest proof that establishes impact; redact secrets and personal data from all retained artifacts.
10. Add a regression check where practical, verify remediation with the original and healthy cases, and record residual uncertainty.

## Output

- A scope and authorization record with methods, limits, and stop conditions.
- A threat-model-to-test traceability matrix.
- Findings with safe reproduction, observed impact, affected revision, and redacted evidence.
- Scanner inventory with versions, configuration, false-positive decisions, and unreviewed results.
- Retest evidence, regression coverage, residual risks, and explicit untested areas.

## Verification

- Confirm every request and artifact belongs to the authorized scope.
- Verify healthy controls alongside negative security cases.
- Demonstrate cross-account behavior with owned test identities only.
- Ensure callbacks and uploaded content use controlled infrastructure and synthetic data.
- Separate scanner signals from confirmed vulnerabilities.
- Review logs and artifacts for secrets, tokens, personal data, and excessive impact.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- api-testing
- ai-system-testing
- defect-reporting
- ci-cd-testing
- release-readiness

## Anti-Patterns

- DO NOT expand targets, accounts, or methods beyond explicit authorization.
- MUST NOT use real customer data, credentials, or destructive payloads for convenience.
- NEVER describe a scanner match or clean scan as proof without its limitations.
- DO NOT retain secrets or personal data in reports and proof-of-concept artifacts.
- MUST NOT continue exploitation after sufficient safe impact evidence exists.

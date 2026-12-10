---
name: email-testing
description: Tests signup, reset, magic-link, OTP, notification, and rendered email flows with controlled inboxes. Use when asked about email testing, Mailpit, Mailosaur, MailSlurp, reset links, deliverability flow, or email templates.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Email Testing

Verify application-to-inbox behavior, token lifecycle, and email rendering using owned mail capture and synthetic identities.

## When to Use

- Signup, password reset, magic-link, OTP, or notification email needs end-to-end coverage.
- Email links, expiry, replay, recipient binding, or template content changes.
- A local or staging SMTP capture integration needs setup.
- An email client rendering or accessibility regression needs investigation.
- A mail-flow fix needs delivery and application-state retesting.

## Inputs

- Mail provider, capture API, environment, sender configuration, and `.agents/qa-context.md` when present.
- Email trigger, expected recipient, subject, text/HTML content, and link or token contract.
- Synthetic inbox and account lifecycle, polling limits, and cleanup permissions.
- Existing Playwright, API, provider, and inbox helper conventions.
- Token expiry, single-use, session binding, and rate-limit requirements.
- Target email clients, accessibility expectations, and artifact redaction rules.

## Workflow

1. Identify the mail provider and existing capture helpers, then use an owned local or sandbox inbox.
2. Create a unique synthetic recipient per test and record the pre-trigger inbox state.
3. Trigger the email through the real application path and persist the application-side result.
4. Poll the capture API with bounded time and match message ID, recipient, subject, and trigger correlation.
5. Assert plain-text and HTML content, sender, recipient, headers, and the expected link or code format.
6. Follow the link or submit the code through the application and verify the resulting account state.
7. Exercise expiry, replay, wrong-recipient, invalidated, and repeated-request cases required by the contract.
8. Inspect links and images for environment correctness and remove tokens from retained logs and screenshots.
9. Check representative text, HTML, accessibility, and client-rendering behavior without assuming one client proves all clients.
10. Clean up owned messages and accounts, then record delivery timing, retries, failures, and unexecuted client coverage.

## Output

- Reusable inbox allocation, polling, and message-matching helpers.
- Email flow tests covering trigger, content, token use, and application state.
- Negative lifecycle cases for expiry, replay, and recipient or session binding.
- Redacted message evidence and a client-rendering coverage record.
- Cleanup results and separate provider, application, and unrun statuses.

## Verification

- Confirm the captured message belongs to the current synthetic recipient and trigger.
- Assert both email content and the resulting server-side account state.
- Verify used or expired tokens fail independently of the success case.
- Check text and HTML alternatives where both are part of the contract.
- Ensure URLs point to the intended environment and tokens are redacted.
- Distinguish SMTP acceptance, capture visibility, and real-world deliverability.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- playwright-automation
- api-testing
- test-data-management
- security-testing
- test-reliability

## Anti-Patterns

- DO NOT send test email to real users or uncontrolled recipient addresses.
- MUST NOT treat SMTP acceptance as proof of inbox placement across providers.
- NEVER log live reset links, OTPs, authorization headers, or session cookies.
- DO NOT match only the newest inbox message without recipient and correlation checks.
- MUST NOT assume fixed sleeps prove delivery latency or provider behavior.

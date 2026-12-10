---
name: ai-system-testing
description: Tests LLM and AI product features for task success, groundedness, consistency, tool safety, privacy, injection resistance, and regression behavior using bounded evaluation datasets. Use when asked to evaluate an LLM feature, AI assistant, RAG system, or agentic workflow.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: advanced
---

# AI System Testing

Design reproducible AI-feature evaluations with explicit oracles, uncertainty, authorization boundaries, and human-review evidence.

## When to Use

- A prompt, model, retrieval pipeline, tool, guardrail, or agent workflow changes.
- An AI feature needs acceptance evaluation before release.
- Users report hallucination, refusal, leakage, bias, or tool misuse.
- An agentic workflow needs safety and scope testing.
- An incident requires reproducible AI-behavior evidence.

## Inputs

- Feature purpose, intended users, approved model/prompt configuration, and `.agents/qa-context.md` when present.
- User-visible contracts, refusal rules, tool permissions, data boundaries, and privacy requirements.
- Representative prompts, documents, tool outputs, and synthetic identities.
- Evaluation datasets, rubrics, human-review process, and metric definitions.
- Existing eval frameworks, model versions, sampling settings, and telemetry.
- Prior incidents, red-team findings, and compliance constraints.

## Workflow

1. Define the capability, target users, allowed actions, refusal behavior, and success criteria before selecting examples.
2. Build a small evaluation set covering happy paths, boundaries, ambiguity, refusal, multilingual cases, and known failure modes.
3. Create independent oracles: deterministic checks, reference answers, retrieval citations, tool traces, and rubric criteria.
4. Record model and prompt versions, temperature, sampling settings, retrieval configuration, and tool permissions for every run.
5. Execute repeated runs where nondeterminism matters and report distribution and failure counts, not one lucky sample.
6. Test groundedness by separating retrieved-source support, model inference, and unsupported claims in human review.
7. Exercise tool and agent scope with synthetic targets; verify authorization, confirmation gates, and stop conditions.
8. Probe injection resistance with benign canaries and malicious-looking content only in controlled, authorized data.
9. Check privacy, retention, and logging for prohibited data, secret leakage, and cross-tenant access using owned records.
10. Classify failures, trace them to prompt, retrieval, tool, model, or guardrail layers where evidence supports it, and route fixes.
11. Retest after changes and maintain a versioned regression set with known limitations and human-review disagreement.

## Output

- A capability contract with allowed behavior, refusal rules, and success criteria.
- A versioned evaluation dataset and rubric with provenance.
- Run records including configuration, repetition, metrics, and failure examples.
- Tool-use and injection-resistance evidence with controlled canaries.
- A human-review record, known limitations, and retest triggers.

## Verification

- Confirm every run records model/prompt version and sampling configuration.
- Repeat nondeterministic cases enough to distinguish signal from noise.
- Verify groundedness with source attribution rather than plausibility.
- Keep agent actions inside synthetic scope and confirmation rules.
- Review outputs for sensitive data and cross-tenant leakage.
- Treat a single passing sample as insufficient evidence for release claims.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- ai-test-generation
- agentic-browser-testing
- security-testing
- compliance-testing
- defect-reporting

## Anti-Patterns

- DO NOT evaluate an AI system with one prompt and generalize from the result.
- MUST NOT give an agent tools, data, or network scope beyond the test charter.
- NEVER send real customer content to an unapproved model or retention path.
- DO NOT treat fluent output as evidence of correctness or grounding.
- MUST NOT hide low-scoring or ambiguous rubric disagreements from stakeholders.

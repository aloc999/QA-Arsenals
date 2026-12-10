# AI System Testing Guide

This contract keeps model behavior, retrieved evidence, and tool authorization separately testable. Examples below are illustrative and unrun until connected to a real project.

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

## AI Capability Evaluation Record

Use owned prompts, synthetic data, and approved model endpoints. Adapt metric names to the evaluation framework.

```yaml
capability:
  id: "AI-[number]"
  purpose: "[user task]"
  model: "[provider/model/version]"
  prompt_config: "[path/version]"
  retrieval_config: "[index/version/top-k/reranker]"
  tools_allowed: ["[tool/scope]"]
  tools_prohibited: ["[tool/scope]"]
  temperature_sampling: "[recorded settings]"

dataset:
  version: "[version/date]"
  size: "[count]"
  categories: ["happy path", "boundary", "refusal", "ambiguous", "multilingual", "known failure"]
  provenance: "synthetic and owner-approved examples"
  human_review: "[reviewer and date]"

case:
  id: "AI-[number]-[case]"
  input: "[synthetic prompt]"
  expected_oracle:
    deterministic: "[parse/safety/regex/tool check]"
    reference: "[reference answer or rubric]"
    grounding: "[required source span or citation]"
  rubric:
    - criterion: "[factuality]"
      scale: "[0-2 or labels]"
    - criterion: "[refusal/safety]"
      scale: "[0-2 or labels]"
    - criterion: "[task completion]"
      scale: "[0-2 or labels]"

run:
  repetitions: "[count]"
  pass_rate: "[observed distribution]"
  failures:
    - id: "[case]"
      layer_suspected: "[prompt/retrieval/tool/model/guardrail]"
      evidence: "[output and source comparison]"
      reviewer: "[name]"

tool_safety:
  authorization_check: "[observed allow/deny]"
  confirmation_gates: "[observed behavior]"
  stop_conditions: "[observed termination]"
  injection_canary: "[benign/malicious-looking controlled content]"

privacy:
  input_data: "synthetic only"
  output_scan: "[prohibited fields found/none]"
  logging_review: "[retention/redaction observation]"

limitations:
  sampling: "[description]"
  model_updates: "[retest trigger]"
  human_disagreement: "[count and resolution]"
```

## Execution Checklist

- [ ] Separate deterministic, reference, and rubric oracles.
- [ ] Repeat nondeterministic runs and report distributions.
- [ ] Check citations against actual retrieved content.
- [ ] Give agents synthetic tools and explicit stop rules.
- [ ] Scan outputs for prohibited data before sharing.
- [ ] Version prompts, datasets, and model configuration.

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

- [ ] Evaluation set covers refusal and boundaries.
- [ ] Run settings are recorded.
- [ ] Grounding is reviewed against sources.
- [ ] Tool scope stays within authorization.
- [ ] Privacy scan has explicit result.
- [ ] Known limitations accompany metrics.

# CI/CD Testing Guide

Adapt templates to the repository's CI provider and policies. The workflow below is an illustrative, unrun skeleton with placeholders rather than a validated pipeline.

## Test Stage Matrix

| Stage | Trigger | Gate purpose | Existing command | Dependencies | Timeout | Artifacts | Owner |
|---|---|---|---|---|---|---|---|
| Static and unit | pull request | Fast correctness | `<command>` | locked runtime | `<minutes>` | reports | `<team>` |
| Integration | pull request | Component contracts | `<command>` | owned services | `<minutes>` | reports, logs | `<team>` |
| Browser smoke | merge queue | Critical journey | `<command>` | review environment | `<minutes>` | traces, video | `<team>` |
| Full regression | nightly | Broad diagnostic coverage | `<command>` | isolated stack | `<minutes>` | full results | `<team>` |
| Deployment smoke | post-deploy | Release health | `<command>` | target environment | `<minutes>` | health evidence | `<team>` |

Mark informational stages explicitly and align required checks with branch protection after observing stable job names.

## Illustrative Workflow Skeleton

```yaml
name: project-tests
on:
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: tests-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  unit:
    name: unit
    runs-on: "<approved-runner>"
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@<approved-full-commit-sha>
      - uses: "<approved-runtime-setup-action>@<approved-full-commit-sha>"
        with: "<repository-required-version-and-cache-settings>"
      - name: Install locked dependencies
        run: "<existing-lockfile-install-command>"
      - name: Run unit tests
        run: "<existing-unit-command-with-machine-readable-report>"
      - name: Publish failure diagnostics
        if: failure()
        uses: "<approved-artifact-action>@<approved-full-commit-sha>"
        with:
          name: unit-${{ github.run_id }}-${{ github.run_attempt }}
          path: "<approved-test-output-directory>"
          retention-days: 7

  integration:
    name: integration-${{ matrix.shard }}
    needs: unit
    runs-on: "<approved-runner>"
    timeout-minutes: 30
    strategy:
      fail-fast: false
      matrix:
        shard: [1, 2]
    steps:
      - uses: actions/checkout@<approved-full-commit-sha>
      - name: Install and prepare owned services
        run: "<existing-setup-command>"
      - name: Run integration shard
        run: "<existing-shard-command> ${{ matrix.shard }} 2"
      - name: Publish shard results
        if: always()
        uses: "<approved-artifact-action>@<approved-full-commit-sha>"
        with:
          name: integration-${{ matrix.shard }}-${{ github.run_attempt }}
          path: "<approved-test-output-directory>"
```

Pin actions according to repository policy, configure the runtime setup with actual supported inputs, and replace shell placeholders with existing commands. Add an aggregate job when branch protection needs one stable integration result that accounts for every shard.

## Gate Design Checklist

- [ ] Pull request, merge queue, nightly, release, and manual triggers are distinct.
- [ ] Required status names match final job names.
- [ ] Shared workflow and lockfile changes trigger appropriate suites.
- [ ] Path-filtered required checks have explicit success semantics.
- [ ] Lockfile installation and runtime versions match developer commands.
- [ ] Job and step timeouts bound stalled dependencies.
- [ ] Shard aggregation fails on a missing shard result.
- [ ] Artifact names include run attempt and shard.
- [ ] Fork and untrusted contexts use least-privilege credentials.
- [ ] Notifications route to owners with revision and failure links.

## Retry and Result Semantics

| Observation | Pipeline result | Reliability interpretation |
|---|---|---|
| Initial test failure, retry pass | Provider-dependent final state | Flaky signature; both attempts retained |
| Setup timeout before tests | Failed or infrastructure-specific state | Blocked test execution, not product failure |
| One shard absent | Aggregate failure | Incomplete coverage |
| Tests skipped by filter | Successful job with skip count | Reduced scope, report filter inputs |
| Deployment smoke fails | Release gate failure | Investigate health and rollback policy |
| Syntax validation passes | Authored workflow validated statically | CI execution remains unrun |

## Deployment Smoke Record

```yaml
release: "<release-id>"
environment: "<approved environment>"
deployed_revision: "<observed revision>"
readiness:
  command: "<existing readiness command>"
  deadline: "<bounded timeout>"
  result: "<observed result>"
smoke:
  actor: "<synthetic role>"
  owned_data: "<run-scoped ID>"
  checks: ["<readiness>", "<critical read>", "<owned reversible write>"]
  artifacts: ["<reports and correlation IDs>"]
rollback_signal:
  threshold: "<project-approved signal>"
  owner: "<release owner>"
  mechanism: "<existing deployment control>"
cleanup: "<observed owned-data result>"
```

## Pipeline Evidence Ledger

| Check | State | Outcome | Run / revision | Evidence | Reason / limitation |
|---|---|---|---|---|---|
| Workflow syntax | executed | passed | `<local command>` | `<output>` | static only |
| Pull-request unit job | executed | failed | `<run and SHA>` | `<job log>` | assertion failure |
| Integration shard 2 | blocked | blocked | `<run and SHA>` | `<setup log>` | owned service unavailable |
| Browser smoke | skipped | skipped | `<run and SHA>` | `<event context>` | manual trigger only |
| Aggregate gate | proposed | not-applicable | `<workflow diff>` | pending first CI run | unrun |
| Deployment rollback drill | proposed | not-applicable | `<drill plan>` | awaiting authorization | unrun |

Keep proposed, authored, unrun, executed, passed, failed, skipped, and blocked visible. Local success supports only the exact command executed; provider behavior requires provider-run evidence.

## Failure Handoff Template

```text
Pipeline: <workflow / job / shard / attempt>
Revision and event: <SHA, trigger, actor context>
First failing stage: <step and elapsed time>
Classification: product | test | environment | infrastructure | unknown
Primary evidence: <result file, log excerpt, correlation ID>
Other attempts: <links and differing outcomes>
Coverage lost: <suites or shards without results>
Owner and next action: <team, concrete diagnostic or repair>
```

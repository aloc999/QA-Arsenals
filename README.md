# QA-Arsenals

Original, evidence-focused QA and test-automation skills for agents supporting the Agent Skills Standard.

[![Skills](https://img.shields.io/badge/Skills-50-blue.svg)](#skill-catalogue)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Standard-purple.svg)](https://agentskills.io)

50 skills across 10 categories: strategy, browser/API/mobile automation, specialized testing, AI-assisted QA, infrastructure, metrics, process, production, and resilience. Each skill pairs a concise `SKILL.md` with an on-demand practical guide.

## Install

Install the complete collection with the skills CLI:

```bash
npx skills add aloc999/QA-Arsenals
```

Install only selected skills:

```bash
npx skills add aloc999/QA-Arsenals playwright-automation api-testing test-strategy
```

Or clone the repository and copy selected directories from `skills/` into the skills directory supported by your agent:

```bash
git clone https://github.com/aloc999/QA-Arsenals.git
```

### Install in Claude Code

Copy all skills into Claude Code's project-level skills directory:

```bash
git clone https://github.com/aloc999/QA-Arsenals.git /tmp/QA-Arsenals
mkdir -p .claude/skills
cp -R /tmp/QA-Arsenals/skills/* .claude/skills/
```

Or install globally for all projects:

```bash
git clone https://github.com/aloc999/QA-Arsenals.git /tmp/QA-Arsenals
mkdir -p ~/.claude/skills
cp -R /tmp/QA-Arsenals/skills/* ~/.claude/skills/
```

After copying, start or restart Claude Code and confirm that skills such as `playwright-automation`, `api-testing`, or `test-strategy` are available.

## Use

Ask naturally, or name a skill to make routing explicit. Start with `qa-context` to capture project-specific conventions in `.agents/qa-context.md`; use `qa-start` for a new QA setup.

| Request | Skill |
|---|---|
| "Write Playwright tests for checkout" | `playwright-automation` |
| "Build a risk-based release test plan" | `risk-based-testing` + `test-planning` |
| "Generate tests from this PRD" | `ai-test-generation` |
| "Diagnose this flaky suite" | `test-reliability` |
| "Test REST contracts and error handling" | `api-testing` |
| "Audit WCAG keyboard behavior" | `accessibility-testing` |
| "Evaluate our LLM feature" | `ai-system-testing` |
| "Prepare a go/no-go release review" | `release-readiness` |

## Skill catalogue

- **Foundation:** [qa-context](skills/qa-context) · [qa-start](skills/qa-start) · [qa-router](skills/qa-router)
- **Strategy:** [test-strategy](skills/test-strategy) · [test-planning](skills/test-planning) · [risk-based-testing](skills/risk-based-testing) · [exploratory-testing](skills/exploratory-testing)
- **Automation:** [playwright-automation](skills/playwright-automation) · [cypress-automation](skills/cypress-automation) · [api-testing](skills/api-testing) · [unit-testing](skills/unit-testing) · [integration-testing](skills/integration-testing) · [mobile-testing](skills/mobile-testing) · [visual-testing](skills/visual-testing) · [performance-testing](skills/performance-testing)
- **Specialized:** [accessibility-testing](skills/accessibility-testing) · [security-testing](skills/security-testing) · [cross-browser-testing](skills/cross-browser-testing) · [database-testing](skills/database-testing) · [email-testing](skills/email-testing) · [payment-testing](skills/payment-testing) · [analytics-testing](skills/analytics-testing)
- **AI-assisted QA:** [ai-test-generation](skills/ai-test-generation) · [bug-triage](skills/bug-triage) · [test-reliability](skills/test-reliability) · [test-code-review](skills/test-code-review) · [bug-reproduction](skills/bug-reproduction) · [agentic-browser-testing](skills/agentic-browser-testing)
- **Infrastructure:** [ci-cd-testing](skills/ci-cd-testing) · [test-environments](skills/test-environments) · [test-data-management](skills/test-data-management) · [contract-testing](skills/contract-testing) · [service-virtualization](skills/service-virtualization)
- **Metrics:** [quality-metrics](skills/quality-metrics) · [quality-dashboards](skills/quality-dashboards) · [coverage-analysis](skills/coverage-analysis)
- **Process:** [shift-left-testing](skills/shift-left-testing) · [qa-onboarding](skills/qa-onboarding) · [release-readiness](skills/release-readiness) · [quality-postmortem](skills/quality-postmortem) · [compliance-testing](skills/compliance-testing) · [defect-reporting](skills/defect-reporting) · [test-case-management](skills/test-case-management) · [test-suite-curation](skills/test-suite-curation)
- **Production and observability:** [production-testing](skills/production-testing) · [synthetic-monitoring](skills/synthetic-monitoring) · [observability-testing](skills/observability-testing)
- **Advanced and migration:** [ai-system-testing](skills/ai-system-testing) · [chaos-testing](skills/chaos-testing) · [test-migration](skills/test-migration)

## Evidence model

Skills distinguish proposed, authored, executed, passed, failed, skipped, blocked, and unrun work. Examples are starting points: agents must read the target project's contracts, installed versions, data, and environment before making execution claims.

Security, payment, production, and chaos workflows require appropriate authorization and bounded test environments. Compliance workflows support engineering review and are not legal advice.

## Repository checks

Python 3.10+ is sufficient; there are no runtime dependencies.

```bash
python3 scripts/validate_skills.py
python3 scripts/build_index.py --check
python3 -m unittest discover -s tests -v
```

`evals/routing.json` contains static routing fixtures in English and Indonesian. It is not a model success-rate benchmark. See [CONTRIBUTING.md](CONTRIBUTING.md) for authoring rules and [AGENTS.md](AGENTS.md) for agent-specific repository guidance.

## License

MIT. See [LICENSE](LICENSE). Vendor and product names belong to their respective owners; no vendor affiliation or endorsement is implied.

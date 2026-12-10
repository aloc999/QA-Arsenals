---
name: unit-testing
description: Builds fast, deterministic unit tests for business rules, boundaries, and failure behavior using the host project's runner and isolation style. Use when asked to write unit tests, improve function-level coverage, characterize pure logic, or debug a focused unit failure.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Unit Testing

## When to Use

- Activate for individual functions, classes, components, or modules with logic testable without live services.
- Use for calculations, state machines, parsing, validation, and branching business rules.
- Use to characterize existing behavior before a focused refactor.
- Use when an integration failure can be reduced to a deterministic logic example.
- Use to cover boundaries and error paths more economically than browser workflows allow.

## Inputs

- Source behavior, public interface, acceptance examples, and relevant defect history.
- Installed test runner, assertion/mocking APIs, language version, module system, and file conventions.
- Existing test builders, fakes, coverage settings, and CI commands.
- Boundary values, error contracts, time/randomness dependencies, and side-effect boundaries.
- Current execution evidence and any characterization assumptions requiring review.

## Workflow

1. Read the implementation and neighboring tests; extend the installed runner and current project style.
2. Identify the public behavior under test and partition inputs into equivalence classes and boundaries.
3. Prefer observable outputs, state transitions, and collaborator interactions required by the contract.
4. Build the smallest arrange-act-assert sequence with explicit, minimal inputs and one behavioral purpose per test.
5. Inject clocks, randomness, and I/O through existing seams; use real value objects and pure collaborators where practical.
6. Cover representative normal cases, zero/empty limits, maximums, invalid input, and error propagation.
7. Parameterize only cases sharing the same behavior and assertion structure; name each variation clearly.
8. Run the focused file, then related tests and coverage; inspect uncovered branches for risk rather than chasing totals.
9. Mutate or temporarily reason through a boundary to confirm an assertion can discriminate incorrect behavior.
10. Record exact commands, statuses, and assumptions separately from implementation claims.

## Output

- Focused unit tests and small test-data builders or fakes where they reduce duplication.
- A behavior matrix mapping rules and boundaries to named cases.
- Execution evidence with failed assertions, stack context, coverage deltas, and commands.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Open questions where tests characterize ambiguous legacy behavior.

## Verification

- Review that each test fails for a meaningful behavioral reason when the rule is broken.
- Confirm tests are deterministic under repetition and independent of execution order and local environment.
- Check mocks against the real collaborator's interface and keep contract verification at an integration boundary.
- Compare changed and uncovered branches with the intended risk, including exception and cancellation paths.
- Report compile/discovery failures separately from behavioral assertion failures.

## References

- [Unit case design, dependency-free JavaScript examples, and review checklist](references/guide.md)
- Match examples to the installed runner and language documentation before execution.

## Related Skills

- `coverage-analysis`
- `integration-testing`
- `test-code-review`
- `test-reliability`
- `shift-left-testing`
- `bug-reproduction`

## Anti-Patterns

- DO NOT mirror the implementation line by line or assert private state that callers cannot observe.
- MUST NOT mock every collaborator when the behavior under test becomes the mock configuration itself.
- NEVER relax a correct boundary assertion merely to preserve legacy output without recording the decision.
- DO NOT use coverage percentage as the sole proof that business rules are tested.
- MUST NOT claim discovered, compiled, passed, or failed counts without runner output.

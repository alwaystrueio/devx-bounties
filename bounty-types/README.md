# Bounty type guide

The [Phase 1](../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and [Phase 2](../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) allocations map projects to these briefs.

## Maintainer bounties

Agree on a task, supported interface, version, fixture, expected behaviour and replay command before starting. Tools with the same capability share the same tests. Each project can use its own setup and commands. A README, documentation page or [Cardano Dev Skills](https://github.com/cardano-foundation/cardano-dev-skills) can host the guidance. A PR to Cardano Dev Skills is optional in both phases.

### Phase 1

> Use [URL], build [task].

Give two different coding agents the same prompt in fresh sessions. The URL leads to setup, supported versions, examples and sample inputs. Both agents must build a runnable solution using the project without extra instructions. If either needs help, record it, improve the linked guidance and retry in a fresh session.

Run the fixed checks against each build and vary an agreed input. For example, inspect the recipient and 2,000,000 lovelace in a test payment, then repeat with a different amount. Printing the expected answer alone cannot pass.

### Phase 2

> Use [URL], update [working implementation] to support [change].

1. Verify a passing build from Phase 1 or a pinned upstream baseline.
2. Change one dependency, requirement, input or environment condition. Reproduce the specific failure on unchanged code. Separate setup errors from the intended failure.
3. Give a fresh agent the baseline and change request. Let it diagnose the failure, patch the implementation and update affected guidance without human repair instructions.
4. Replay the patch. The failing check must now pass and all unaffected behaviour must still pass. Identify any expectation explicitly replaced by the new specification.

### Independent review

Keep the grader and expected results outside the agent’s editable files. Link the exact prompt or trigger, URL, versions, agent settings, fixture, generated code or diff, replay command and observed results. Include before and after results for a repair. A reviewer reruns the checks from a clean checkout, records pass or findings and flags setup blockers separately. If the shared category runner is pending, use the equivalent fixed project checks.

## Maintainer categories

### [Validator tooling](maintainers/validator-tooling.md)

### [Transaction and wallet SDKs](maintainers/transaction-and-wallet-sdks.md)

### [Transaction encoding and inspection](maintainers/transaction-encoding-and-inspection.md)

### [Chain data and indexing](maintainers/chain-data-and-indexing.md)

### [Local devnets](maintainers/local-devnets.md)

### Autonomous maintenance

The [Phase 2 maintenance allocation](../BOUNTY-PROPOSAL.md#autonomous-maintenance) reserves up to four maintainer awards. Demonstrate one maintenance routine that runs from an agreed trigger through a reviewable harness update. Use a release, dependency change, or another upstream event and show how a reviewer can replay it.

- [ ] Replay a change that breaks a previously passing check. The event initiates detection and repair without a human prompt.
- [ ] Rerun the changed and unaffected checks. Prepare a verified pull request for human review. If verification fails, report the error and withhold the ready-for-review result.
- [ ] Link the event, failing check, patch, rerun results and replay instructions. Use a controlled repository for demonstrations as needed. Maintainers retain merge authority.

## Open bounties

These shared DevX bounties invite proposals for improvements that can serve multiple projects. [Browse Open briefs](open/).

To propose a scope, identify where the workflow would live, what triggers it, which source it reads, and what a reviewer should see in a sample run. Use the examples below to agree a reproducible demonstration and handover with the upstream maintainer.

### [Docs Drift](open/docs-drift.md)

### [Protocol Parameter Alert](open/protocol-parameter-alert.md)

### [Evaluation frameworks](open/evaluation-frameworks.md)

Each of the five US$3,000 bounties supplies reusable build and repair checks for one category across two projects. The contributor demonstrates the agent repairing a project, learning from a failed check, and applying the improved approach to a second project. A reviewer at the shared host can replay the scores. Each category has its own [open bounty brief](open/README.md).

# Bounty type guide

The [Phase 1](../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and [Phase 2](../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) allocations map projects to these briefs.

## Maintainer bounties

Agree one developer task and its repeatable check with the responsible tool maintainer. [Browse Maintainer briefs](maintainers/).

The project’s [Cardano Dev Skills](https://github.com/cardano-foundation/cardano-dev-skills) entry point leads to setup, supported versions, references and task guidance. Link the upstream example, fixture and executable check. Give reviewers the command and expected result for a clean-checkout run.

- **Phase 1** demonstrates the harness with one task. Give two different coding agents the same entry URL and prompt in fresh sessions. Record whether each found the guidance, ran the example and needed help.
- **Phase 2** extends or maintains a working harness. For compatibility or regression work, change one input, version, runtime or service condition and assert the expected result or diagnostic. For an autonomous maintenance award, use the checks below.

### [Validator tooling](maintainers/validator-tooling.md)

### [Transaction and wallet SDKs](maintainers/transaction-and-wallet-sdks.md)

### [Transaction encoding and inspection](maintainers/transaction-encoding-and-inspection.md)

### [Chain data and indexing](maintainers/chain-data-and-indexing.md)

### [Local devnets](maintainers/local-devnets.md)

### Autonomous maintenance

The [Phase 2 maintenance allocation](../BOUNTY-PROPOSAL.md#autonomous-maintenance) reserves up to four maintainer awards. Demonstrate one maintenance routine that runs from an agreed trigger through a reviewable harness update. Use a release, dependency change, or another upstream event and show how a reviewer can replay it.

- [ ] Replay a controlled change that makes a version pin, instruction, example, or fixture stale.
- [ ] Show the routine detect the change, run the relevant checks, draft an update, and verify it without manual steps after the trigger.
- [ ] Keep the trigger, test results, and proposed diff as review evidence. If verification fails, report the failing check. Document how to rerun the workflow. Follow the project's review process for merging changes.

## Open bounties

These shared DevX bounties invite proposals for improvements that can serve multiple projects. [Browse Open briefs](open/).

To propose a scope, identify where the workflow would live, what triggers it, which source it reads, and what a reviewer should see in a sample run. Use the examples below to agree a reproducible demonstration and handover with the upstream maintainer.

### [Docs Drift](open/docs-drift.md)

### [Protocol Parameter Alert](open/protocol-parameter-alert.md)

### [Evaluation frameworks](open/evaluation-frameworks.md)

Each of the five US$3,000 bounties builds a way to measure how well a coding agent maintains projects in one domain. The contributor demonstrates the agent repairing a project, learning from a failed check, and applying the improved approach to a second project. A reviewer at the shared host can replay the scores. The brief gives a maintenance task for each category and asks contributors to document how another project can adopt the evaluation.

## Future open bounty ideas

These briefs are available for future scoping.

### [Issue Triage](open/issue-triage.md)

### [Shared Workflow Check](open/shared-workflow-check.md)

# Bounty type guide

The [Phase 1](../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and [Phase 2](../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) proposals map projects to these reusable briefs. Use the type’s task and checks to scope the upstream issue.

## Maintainer bounties

Scope these bounties with the responsible tool maintainer. [Browse Maintainer briefs](maintainers/).

The main deliverable is a developer harness for the project. The contribution to [Cardano Dev Skills](https://github.com/cardano-foundation/cardano-dev-skills) gives developers and coding agents a public starting point for the tool. It organizes the setup, supported versions, authoritative references and task guidance. The tool's upstream repository supplies the example, fixture and executable check that the harness points to.

Demonstrate the harness with one task from the linked bounty type. Give two different coding agents the same entry URL and task prompt in fresh sessions. Record whether each agent found the right guidance, ran the example and needed help. The reviewer should be able to reproduce the result from a clean checkout using a local fixture or mock.

For a follow-up, extend the harness to cover one changed input, version, runtime or service condition against a pinned baseline. Update the Cardano Dev Skills guidance and add a check for the expected result or diagnostic. Use the project’s existing test entry point where practical.

### [Validator tooling](maintainers/validator-tooling.md)

### [Transaction and wallet SDKs](maintainers/transaction-and-wallet-sdks.md)

### [Transaction encoding and inspection](maintainers/transaction-encoding-and-inspection.md)

### [Chain data and indexing](maintainers/chain-data-and-indexing.md)

### [Local devnets](maintainers/local-devnets.md)

## Open bounties

These shared DevX bounties invite proposals for improvements that can serve multiple projects. [Browse Open briefs](open/).

To propose a scope, identify where the workflow would live, what triggers it, which source it reads, and what a reviewer should see in a sample run. Use the examples below to agree a reproducible demonstration and handover with the upstream maintainer.

### [Docs Drift](open/docs-drift.md)

### [Protocol Parameter Alert](open/protocol-parameter-alert.md)

### [Issue Triage](open/issue-triage.md)

### [Shared Workflow Check](open/shared-workflow-check.md)

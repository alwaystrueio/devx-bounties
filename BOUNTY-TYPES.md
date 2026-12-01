# Bounty type guide

The [Phase 1](BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and [Phase 2](BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) proposals map projects to these reusable briefs. Use the type’s task and checks, then agree the project inputs with the maintainer in the upstream issue.

## Maintainer bounties

The main deliverable is a developer harness for the project. The contribution to [Cardano Dev Skills](https://github.com/cardano-foundation/cardano-dev-skills) gives developers and coding agents a public starting point for the tool. It organizes the setup, supported versions, authoritative references and task guidance. The tool's upstream repository supplies the example, fixture and executable check that the harness points to.

Demonstrate the harness with one task from the linked bounty type. Give two different coding agents the same entry URL and task prompt in fresh sessions. Record whether each agent found the right guidance, ran the example and needed help. The reviewer should be able to reproduce the result from a clean checkout using a local fixture or mock.

For a follow-up, extend the harness to cover one changed input, version, runtime or service condition against a pinned baseline. Update the Cardano Dev Skills guidance and add a check for the expected result or diagnostic. Use the project’s existing test entry point where practical.

### [Validator tooling](bounty-types/validator-tooling.md)

### [Transaction and wallet SDKs](bounty-types/transaction-and-wallet-sdks.md)

### [Transaction encoding and inspection](bounty-types/transaction-encoding-and-inspection.md)

### [Chain data and indexing](bounty-types/chain-data-and-indexing.md)

### [Local devnets](bounty-types/local-devnets.md)

## Shared DevX bounties

For shared workflows, agree the source or inputs, trigger, sample run, expected output and handover instructions. Use a saved fixture or replay where possible so reviewers can reproduce the result.

### [Docs Drift](bounty-types/docs-drift.md)

### [Protocol Parameter Alert](bounty-types/protocol-parameter-alert.md)

### [Issue Triage](bounty-types/issue-triage.md)

### [Shared Workflow Check](bounty-types/shared-workflow-check.md)

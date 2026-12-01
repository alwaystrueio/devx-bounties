# Bounty type guide

The [Phase 1](BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and [Phase 2](BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) proposals map projects to these reusable briefs. Use the type’s task and checks, then agree the project inputs with the maintainer in the upstream issue.

## Maintainer bounties

The main deliverable is a contribution to [Cardano Dev Skills](https://github.com/cardano-foundation/cardano-dev-skills) that adds or improves one versioned developer workflow. Give it a public entry point with setup, inputs, the command to run and the expected result. Pair the guidance with a runnable example and executable check in the tool's upstream repository.

The reviewer should reproduce the result from a clean checkout using a local fixture or mock. Give two different coding agents the same entry URL and task prompt in fresh sessions. Record whether each agent found the instructions, ran the workflow and needed help.

For a follow-up, update the Cardano Dev Skills workflow for one changed input, version, runtime or service condition against a pinned baseline. Add a check for the expected result or diagnostic. Use the project’s existing test entry point where practical.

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

# Chain data and indexing

The main deliverable is a developer harness for a chain data service or indexer. Its Cardano Dev Skills entry point leads developers and coding agents to setup, supported query interfaces, reference inputs and checks. Running a read query against known data demonstrates that the harness works.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for maintainer bounties](../README.md#maintainer-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue where the bounty will be posted. Identify the target Cardano Dev Skills contribution and the reference example and test in the tool repo.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed change and the maintainer's willingness to review it.

## Problem

Identify where developers or coding agents get stuck when finding the supported query interface or verifying the response. Check the project’s documentation and Cardano Dev Skills entry with the maintainer. Agree the version, one supported endpoint, and the exact records or response fields the fixture should return.

## Acceptance criteria

Use the common checks and the checks for the phase being scoped.

- [ ] A [Cardano Dev Skills contribution](https://github.com/cardano-foundation/cardano-dev-skills/blob/main/docs/CONTRIBUTING.md) adds or improves the project’s entry point and routes users to supported versions, setup, authoritative references, and task guidance. The demonstrated task links to the runnable example and test in the tool repo and gives the inputs, commands, and expected result.
- [ ] A reviewer can run the documented check from a clean checkout at the pinned version and verify the result against the fixture.

### Phase 1 · Demonstrate the harness

- [ ] Run one versioned read query using a known address, transaction or UTxO. Assert the expected records or response fields against a deterministic fixture.
- [ ] Give two different coding agents the same entry URL and task prompt in fresh sessions. Record whether each found the guidance, ran the workflow, and needed help.

### Phase 2 · Extend the harness

- [ ] Start from the published harness or an agreed upstream baseline. Repeat the query under one controlled service or version change and assert the expected response, recovery or error.
- [ ] Extend the Cardano Dev Skills guidance with the changed condition, what to rerun, and how to interpret the result. Include downstream verification when it is part of the agreed scope.

## Definition of done

Link the Cardano Dev Skills contribution, the tool repo change, and the reviewer’s reproduction result from the tracking issue. Both changes meet their repos’ review and merge requirements. The harness leads to the example and command the reviewer actually checked.

## Size

Choose the size in the issue form based on the agreed work. Identify whether it reuses a fixture, adds a check, or includes downstream verification.

## Impact

Identify who needs the workflow, what currently blocks them, and what the maintainer gains from the new reference or regression check.

## Proposed reward

Use the project’s proposed USD amount from the [allocation](../../BOUNTY-PROPOSAL.md) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for both repositories’ review and merge steps.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

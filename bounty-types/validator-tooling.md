# Validator tooling

The main deliverable is a versioned Cardano Dev Skills workflow that teaches a developer or coding agent to compile a validator and evaluate it against a known fixture. The tool repository provides the runnable example and test that back up the guidance.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for maintainer bounties](../BOUNTY-TYPES.md#maintainer-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue where the bounty will be posted. Identify the target Cardano Dev Skills contribution and the reference example and test in the validator tooling repo.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed change and the maintainer's willingness to review it.

## Problem

Identify one missing or stale Cardano Dev Skills recipe, the validator task it blocks, and the supported tool release. Check the existing skill and tool documentation with the maintainer. Describe the outcome the developer needs to verify. For example, a spending validator might allow the expected signer and reject a different signer.

## Acceptance criteria

Use the common checks and the checks for the phase being scoped.

- [ ] A [Cardano Dev Skills contribution](https://github.com/cardano-foundation/cardano-dev-skills/blob/main/docs/CONTRIBUTING.md) adds or updates the workflow. It gives an entry point, supported versions, setup, inputs, commands, and the expected result. It links to the runnable example and test in the tool repo.
- [ ] A reviewer can run the documented check from a clean checkout at the pinned version and verify the result against the fixture.

### Phase 1 · Compile and evaluate

- [ ] Compile a small validator and evaluate it against the agreed fixture. The executable check asserts the expected evaluation result and the recipe explains how to interpret it.
- [ ] Give two different coding agents the same entry URL and task prompt in fresh sessions. Record whether each found the guidance, ran the workflow, and needed help.

### Phase 2 · Maintain the workflow

- [ ] Start from the published workflow or an agreed upstream baseline. Change one compiler version or evaluation input and assert the expected result or diagnostic in an executable check.
- [ ] Update the Cardano Dev Skills recipe with the changed condition, what to rerun, and how to interpret the result. Include downstream verification when it is part of the agreed scope.

## Definition of done

Link the Cardano Dev Skills contribution, the tool repo change, and the reviewer’s reproduction result from the tracking issue. Both changes meet their repos’ review and merge requirements. The skill points to the example and command the reviewer actually checked.

## Size

Choose the size in the issue form based on the agreed work. Identify whether it reuses a fixture, adds a check, or includes downstream verification.

## Impact

Identify who needs the workflow, what currently blocks them, and what the maintainer gains from the new reference or regression check.

## Proposed reward

Use the project’s proposed USD amount from the [allocation](../BOUNTY-PROPOSAL.md) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for both repositories’ review and merge steps.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

# Protocol Parameter Alert

The deliverable is a reusable alert that detects a published protocol parameter change and reports what changed, when it takes effect, and where it was published.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for open bounties](../README.md#open-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue in the repository that will host the workflow and bounty. Identify the sources or project recipes used in the demonstration and where the workflow will run.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed workflow and the maintainer's willingness to review it.

## Problem

Identify who needs to notice parameter changes and what information they need to take action. Agree the authoritative source, when to check it, and which recorded change will be used in the demonstration.

**Example alert using illustrative values.** `maxTxSize` changes from 16,384 to 18,432 bytes, effective in epoch 700. The alert links to the source record for that change. For the actual demonstration, replay an agreed recorded change so a reviewer can compare each alert field against the source.

## Acceptance criteria

### Demonstrate the workflow

- [ ] Document the agreed inputs, trigger, configuration, and command. Supply the sample inputs or the instructions to replay them.
- [ ] Replay one recorded change from the agreed source. Use the published values and effective epoch as the expected results.

### Review the result

- [ ] Verify that the alert identifies the changed parameter, its previous and new values, the effective epoch and a link to the authoritative source.
- [ ] A reviewer can reproduce the result using the documented command and sample inputs.

## Definition of done

Link the workflow change, reproducible demonstration and reviewer’s result from the tracking issue. The upstream change meets the repository’s review and merge requirements. Include handover instructions for running the check and reviewing its output.

## Size

Choose the size based on the source format and the alert output agreed for the demonstration.

## Impact

Identify which maintainers or tool users rely on timely parameter updates and how they would use the alert.

## Proposed reward

Use the proposed USD amount in the [Phase 1 allocation](../../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for the sample run, review and merge.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

# Docs Drift

The deliverable is a reusable check that compares project guidance with an authoritative release. When it finds a mismatch, it shows the evidence and drafts a correction for review.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for open bounties](../README.md#open-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue in the repository that will host the workflow and bounty. Identify the sources or project recipes used in the demonstration and where the workflow will run.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed workflow and the maintainer's willingness to review it.

## Problem

Identify how a release can leave an example, command or reference stale. Agree which guidance to check, which release source governs it, and when the check should run.

**Example demonstration.** Use two saved cases. One project's quickstart still uses `--output json` and the pinned release's command reference lists `--format json`. Another project's setup guide uses a configuration key that the pinned release renamed. For each case, show the stale line, the release reference, and the exact correction a maintainer could review.

## Acceptance criteria

### Demonstrate the workflow

- [ ] Document the agreed inputs, trigger, configuration, and command. Supply the sample inputs or the instructions to replay them.
- [ ] Run the same check against saved release and documentation inputs for two projects. For each project, agree the expected mismatch and point the check at the authoritative release.

### Review the result

- [ ] For each demonstrated mismatch, report the affected documentation, the release source and what changed. Produce a draft correction supported by that evidence.
- [ ] A reviewer can reproduce the result using the documented command and sample inputs.

## Definition of done

Link the workflow change, reproducible demonstration and reviewer’s result from the tracking issue. The upstream change meets the repository’s review and merge requirements. Include handover instructions for running the check and reviewing its output.

## Size

Choose the size based on the source and documentation formats the agreed examples need to support.

## Impact

Identify who relies on the guidance and how the check helps maintainers find and review updates after a release.

## Proposed reward

Use the proposed USD amount in the [Phase 1 allocation](../../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for the sample run, review and merge.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

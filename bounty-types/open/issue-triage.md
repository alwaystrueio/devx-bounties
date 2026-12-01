# Issue Triage

The deliverable is a reusable workflow that classifies issues and suggests labels and reviewer routes, with a reason a maintainer can check.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for open bounties](../README.md#open-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue in the repository that will host the workflow and bounty. Identify the sources or project recipes used in the demonstration and where the workflow will run.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed workflow and the maintainer's willingness to review it.

## Problem

Identify which issue types are hard to route consistently. Agree the labels, reviewer routes, sample issues and expected suggestions with the upstream maintainer.

**Example demonstration.** A report about a broken quickstart link gets a suggested `documentation` label and a route to a docs reviewer. A report about a failed build command goes to the tooling reviewer. Each recommendation includes the issue detail that triggered the rule. Use the upstream project's actual labels and review routes for the demonstration.

## Acceptance criteria

### Demonstrate the workflow

- [ ] Document the agreed inputs, trigger, configuration, and command. Supply the sample inputs or the instructions to replay them.
- [ ] Run the same configurable ruleset against the agreed sample issues. Record the suggested classification and reviewer route for each issue.

### Review the result

- [ ] Compare the suggested labels and routes with the agreed results. Verify that each suggestion gives the maintainer a reason they can use to review it.
- [ ] A reviewer can reproduce the result using the documented command and sample inputs.

## Definition of done

Link the workflow change, reproducible demonstration and reviewer’s result from the tracking issue. The upstream change meets the repository’s review and merge requirements. Include handover instructions for running the check and reviewing its output.

## Size

Choose the size based on the agreed ruleset, routing options and sample issue coverage.

## Impact

Identify who currently reviews incoming issues and which triage decisions the workflow helps them make.

## Proposed reward

Use the proposed USD amount in the [Phase 2 allocation](../../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for the sample run, review and merge.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

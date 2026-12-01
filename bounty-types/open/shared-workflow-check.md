# Shared Workflow Check

This optional Phase 2 bounty proposes one reusable check that runs the same kind of developer task against multiple projects. It reports whether each project’s recipe still works and shows which step needs attention.

Use this brief to scope one upstream issue, then track it with the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Start from the [common requirements for open bounties](../README.md#open-bounties).

## Terms

Use the Terms supplied by the tracking form.

## Upstream issue

Link the issue in the repository that will host the workflow and bounty. Identify the sources or project recipes used in the demonstration and where the workflow will run.

## Maintainer confirmation

Link the upstream comment confirming the gap, the proposed workflow and the maintainer's willingness to review it.

## Problem

Identify a common task that can be checked in two project recipes. Agree each recipe’s command, fixture and expected result, plus one controlled mismatch to demonstrate failure reporting.

**Example demonstration.** Run a read query against known fixture data in two chain-data tool recipes. Each recipe supplies its own query command and expected record. Both pass on the first run. Change one fixture so a query returns no records. The report shows which recipe failed, identifies the query-result check, and displays the expected record and the empty response.

## Acceptance criteria

### Demonstrate the workflow

- [ ] Document the agreed inputs, trigger, configuration, and command. Supply the sample inputs or the instructions to replay them.
- [ ] Run one common check against both project recipes. Use each project’s declared command, fixture and expected result, then replay the agreed mismatch.

### Review the result

- [ ] Verify that the report includes an outcome for each project. For the failing run, it names the step that failed and shows the observed and expected result.
- [ ] A reviewer can reproduce the result using the documented command and sample inputs.

## Definition of done

Link the workflow change, reproducible demonstration and reviewer’s result from the tracking issue. The upstream change meets the repository’s review and merge requirements. Include handover instructions for running the check and reviewing its output.

## Size

Choose the size based on the run configuration and reporting needed for the two recipes.

## Impact

Identify who maintains the project recipes and how the shared report would help them locate a broken step.

## Proposed reward

Use the proposed USD amount in the [Phase 2 allocation](../../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation) and confirm it against the agreed scope.

## Proposed duration

Agree the duration using the issue form’s five-day minimum. Allow time for the sample run, review and merge.

## Readiness

- [ ] A maintainer has confirmed the scope and review on the upstream issue.
- [ ] The upstream issue states the problem, acceptance criteria, and definition of done.
- [ ] The GitHoney app is installed on the upstream repository.
- [ ] The spend is approved and recorded in the bounty register.

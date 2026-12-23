# Local devnets

Build or improve the project’s developer workflow for running a local devnet. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Build from one URL

Example prompt

> Use [URL], build a local test that starts the devnet, submits a test transaction and checks that it appears on the ledger.

- [ ] Apply the [Phase 1 check](../README.md#phase-1) to the agreed task.
- [ ] Start a pinned local network, check readiness, submit a test transaction and verify the resulting output.

### Phase 2 · Repair after a change

Example request

> Use [URL]. The node release changes a startup option. Update the devnet setup.

- [ ] Apply the [Phase 2 check](../README.md#phase-2) to the approved scope.
- [ ] Show the previous configuration fails. Recover clean startup, readiness and transaction confirmation under the changed version.

#### Autonomous maintenance within Phase 2

- [ ] On a node or image release, run startup, readiness, and transaction checks and prepare a verified update to the setup guidance or image pin. Follow the [shared autonomous maintenance checks](../README.md#autonomous-maintenance).

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify the gap in startup, readiness, or transaction lookup. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link [independent review evidence](../README.md#independent-review). Include both builds for Phase 1, the failed and repaired cases for Phase 2, and the event and verified PR for automation. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

# Chain data and indexing

Build or improve the project’s developer workflow for querying chain data. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Build from one URL

Example prompt

> Use [URL], build a script that lists the unspent outputs for the sample address.

- [ ] Apply the [Phase 1 check](../README.md#phase-1) to the agreed task.
- [ ] Query the known chain state and compare records and values with the fixture. For a query by output reference, use the agreed identifier in place of the address.

### Phase 2 · Repair after a change

Example request

> Use [URL]. The chain rolled back after indexing. Update the consumer to recover correctly.

- [ ] Apply the [Phase 2 check](../README.md#phase-2) to the approved scope.
- [ ] Reproduce stale data. Verify that reverted outputs disappear and surviving outputs remain without duplicates. For reconnect or startup changes replay the original query after recovery.

#### Autonomous maintenance within Phase 2

- [ ] On an API or service release, rerun the query fixture and prepare a verified update to the example, response guidance, or version pin. Follow the [shared autonomous maintenance checks](../README.md#autonomous-maintenance).

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify where developers get stuck choosing the query interface or verifying the response. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link [independent review evidence](../README.md#independent-review). Include both builds for Phase 1, the failed and repaired cases for Phase 2, and the event and verified PR for automation. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

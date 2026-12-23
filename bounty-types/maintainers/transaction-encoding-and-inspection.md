# Transaction encoding and inspection

Build or improve the project’s developer workflow for reading and checking transaction data. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Build from one URL

Example prompt

> Use [URL], build a tool that reports the recipient and lovelace amount of the first output in the sample transaction.

- [ ] Apply the [Phase 1 check](../README.md#phase-1) to the agreed task.
- [ ] Compare decoded fields to reference values. For encoders, check round-trip semantics. Include downstream checks where agreed.

### Phase 2 · Repair after a change

Example request

> Use [URL]. The target format now carries a new field. Update the inspector.

- [ ] Apply the [Phase 2 check](../README.md#phase-2) to the approved scope.
- [ ] Show the old reader mishandles the field. Verify the new field, legacy input and malformed input diagnostic. For offline validation use an agreed unsupported field and preserve valid input acceptance.

#### Autonomous maintenance within Phase 2

- [ ] On a decoder or binding release, replay the transaction fixture and prepare a verified update to the inspection example or guidance. Follow the [shared autonomous maintenance checks](../README.md#autonomous-maintenance).

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify the gap in loading a transaction or reading its decoded fields. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link [independent review evidence](../README.md#independent-review). Include both builds for Phase 1, the failed and repaired cases for Phase 2, and the event and verified PR for automation. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

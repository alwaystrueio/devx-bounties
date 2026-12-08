# Transaction encoding and inspection

Build or improve the project’s Cardano Dev Skills harness for reading and checking transaction data. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Demonstrate the harness

- [ ] Load a known transaction or body and assert one output’s recipient and lovelace amount. Include a round trip or downstream check where scoped.

### Phase 2 · Extend or maintain the harness

Use the checks for the approved scope.

#### Compatibility or regression

- [ ] Verify the declared fields or validation result at one other supported boundary, such as a browser binding, block reader, or offline CLI.

#### Autonomous maintenance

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
| Definition of done | Link the Cardano Dev Skills change, upstream check, and review evidence. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

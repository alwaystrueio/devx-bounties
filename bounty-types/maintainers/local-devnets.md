# Local devnets

Build or improve the project’s Cardano Dev Skills harness for running a local devnet. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Demonstrate the harness

- [ ] Start a pinned devnet, check readiness, and run one test transaction. Verify it through the supported query path.

### Phase 2 · Extend or maintain the harness

Use the checks for the approved scope.

#### Compatibility or regression

- [ ] Change one lifecycle or configuration condition. Assert the devnet status or transaction outcome.

#### Autonomous maintenance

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
| Definition of done | Link the Cardano Dev Skills change, upstream check, and review evidence. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

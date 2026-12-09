# Chain data and indexing

Build or improve the project’s Cardano Dev Skills harness for querying chain data. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Demonstrate the harness

- [ ] Query a known address, transaction, or UTxO. Assert the expected records or fields against a deterministic fixture.

### Phase 2 · Extend or maintain the harness

Use the checks for the approved scope.

#### Compatibility or regression

- [ ] Repeat the query under one service or version change. Assert the response, recovery, or expected error.

#### Autonomous maintenance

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
| Definition of done | Link the Cardano Dev Skills change, upstream check, and review evidence. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

# Transaction and wallet SDKs

Build or improve the project’s Cardano Dev Skills harness for its transaction, wallet, or sponsorship step. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Demonstrate the harness

- [ ] Run a test ADA payment with a local fixture. Verify the recipient, lovelace amount, and SDK result. Supply an unsigned transaction for wallet- or sponsorship-only flows.

### Phase 2 · Extend the harness

- [ ] Check one wallet, provider, or sponsorship failure, or one transaction-building compatibility change. Assert the caller-visible result.

### Phase 3 · Demonstrate autonomous maintenance

- [ ] On an SDK or dependency release, rerun the payment or failure-path check and prepare a verified update to the SDK example or guidance. Follow the [shared Phase 3 checks](../README.md#phase-3--demonstrate-autonomous-maintenance).

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify where developers get stuck in the supported SDK step. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link the Cardano Dev Skills change, upstream check, and review evidence. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Assign Phase 3 awards from the [maintenance envelope](../../BOUNTY-PROPOSAL.md#phase-3-autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

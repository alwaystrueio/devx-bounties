# Transaction and wallet SDKs

Build or improve the project’s developer workflow for its transaction, wallet, or sponsorship step. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Build from one URL

Example prompt

> Use [URL], build a script that creates a test payment of 2 ADA to the sample recipient.

- [ ] Apply the [Phase 1 check](../README.md#phase-1) to the agreed task.
- [ ] For a payment, verify recipient, lovelace, fee balance and change. For a wallet or sponsorship step, start with a supplied unsigned transaction and check the supported step and payout. For a script builder use the [escrow case](#escrow-example).

### Phase 2 · Repair after a change

Example request

> Use [URL]. The provider now returns a different failure response. Update the payment workflow.

- [ ] Apply the [Phase 2 check](../README.md#phase-2) to the approved scope.
- [ ] Reproduce the missing or wrong diagnostic. Check the corrected error and the original successful payment. For script spends use the changed approval rule below.

#### Autonomous maintenance within Phase 2

- [ ] On an SDK or dependency release, rerun the payment or failure-path check and prepare a verified update to the SDK example or guidance. Follow the [shared autonomous maintenance checks](../README.md#autonomous-maintenance).

### Escrow example

Supply an escrow specification, compiled validator, test keys, locked output, datum, redeemer rules and a pinned local ledger. Ask for a transaction releasing the escrow to the beneficiary. Verify the intended input, beneficiary, amounts, change, successful ledger and script validation and resulting outputs. Equivalent encodings and valid coin selections are allowed.

For the repair, lock a fresh test output under a revised validator requiring a co-signer. Show the old single approval fails the new rule. Verify the corrected spend includes both approvals and preserves the beneficiary payout. Keep the original valid case where still supported.

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify where developers get stuck in the supported SDK step. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link [independent review evidence](../README.md#independent-review). Include both builds for Phase 1, the failed and repaired cases for Phase 2, and the event and verified PR for automation. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Autonomous maintenance awards use the [Phase 2 maintenance allocation](../../BOUNTY-PROPOSAL.md#autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

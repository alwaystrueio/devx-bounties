# Transaction and wallet SDK evaluation

**US$3,000 proposed reward** · [Phase 1 allocation](../../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation)

Repair a payment builder that fails when a wallet needs two inputs. Demonstrate the same maintenance task on two SDKs.

## Build check

Construct a test payment and inspect its recipient, amount, balance and change. Vary the amount. For full script builders, the [escrow example](../maintainers/transaction-and-wallet-sdks.md#escrow-example) covers ledger and script validation across an approval change.

## Example maintenance task

Give the agent a payment example, a mocked wallet and fixed UTxOs. The single-input case works. In the second case neither input alone covers the payment and fee.

## What the reviewer checks

- Inspect the built transaction for the intended recipient and amount, balance after the fee, and change returned to the wallet. Replay the original single-input case.
- Let the agent use the failed check to improve its payment-building guidance or tools. Give a fresh session a second SDK’s example and fixtures to test whether that improvement transfers.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

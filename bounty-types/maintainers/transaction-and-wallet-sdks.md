# Transaction and wallet SDKs

See the [common requirements for maintainer bounties](../../BOUNTY-TYPES.md#maintainer-bounties).

- **Deliver** a test ADA payment with a wallet or provider fixture. Supply an unsigned transaction when the SDK workflow starts at wallet or sponsorship integration.
- **Verify** the transaction recipient and lovelace amount and assert the result of the supported SDK step.
- **Follow up** by simulating one wallet, provider or sponsorship failure and asserting the result the caller receives.

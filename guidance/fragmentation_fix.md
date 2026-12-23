# Reusable Guidance: Multi-Input Transaction Handling

When building transactions for Cardano SDKs, agents must implement explicit UTXO selection logic to handle fragmented funds.

### Required Pattern
1. **Fetch all UTXOs**: Do not assume a single UTXO is sufficient.
2. **Calculate Required Amount**: Sum (Target Output + Estimated Fee [~0.2 ADA]).
3. **Iterative Selection**:
   - Sort UTXOs or iterate until `sum(selected) >= required`.
   - Pass the *array* of selected UTXOs to the transaction builder.

### SDK Specifics
- **Lucid**: Use `tx.collectFrom(selectedUtxos)` where `selectedUtxos` is an array.
- **Mesh**: Use `tx.from(selectedUtxos)` where `selectedUtxos` is an array.

### Verification Check
If `totalAvailable < required`, the agent should throw a descriptive "Insufficient Funds" error rather than attempting to build an unbalanced transaction.

# Chain data and indexing evaluation

**US$3,000 proposed reward** · [Phase 2 allocation](../../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation)

Repair a chain-data consumer that returns a stale UTxO after a rollback. Use a saved chain segment so a reviewer can reproduce the state change.

## Build check

Query a known chain state and compare the output set and values with the saved fixture. Vary the address or chain point.

## Example maintenance task

Give the agent a consumer, a chain segment that introduces an output, and a rollback that removes that output. Include an unaffected output that should remain queryable.

## What the reviewer checks

- Query both outputs before and after the rollback. Check that the rolled-back output disappears and that the unaffected record still matches its expected fields.
- Use the second project’s replay and query commands with a different chain fixture. Apply the same rules for the removed and surviving outputs.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

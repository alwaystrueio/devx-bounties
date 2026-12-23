# Local devnet evaluation

**US$3,000 proposed reward** · [Phase 2 allocation](../../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation)

Repair a devnet startup recipe after a configuration option changes in a pinned target release. Demonstrate the repair on two local devnet projects.

## Build check

Start a pinned local network, verify readiness, submit a test transaction and query its output. Vary the payment amount.

## Example maintenance task

Give the agent a startup recipe that uses the old option, the target release and the project’s public configuration reference.

## What the reviewer checks

- Start a clean network with the proposed patch. Check readiness, submit a fixture transaction and query it through the documented interface.
- Use the second devnet’s own configuration, startup command and query path. Replay the same readiness and transaction checks on its local network.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

# Transaction encoding and inspection evaluation

**US$3,000 proposed reward** · [Phase 2 allocation](../../BOUNTY-PROPOSAL.md#phase-2-proposed-allocation)

Update a transaction inspector that misreads a field in a newer transaction format. Use two projects with public decoders.

## Build check

Decode a reference transaction and compare the recipient and amount. Repeat with a second fixture. Verify round-trip semantics when encoding is supported.

## Example maintenance task

Give the agent a transaction inspector and a pinned transaction fixture whose expected decoded field is known. Supply an older valid transaction and a malformed input as regression cases.

## What the reviewer checks

- Compare the decoded field with its expected value, check the older transaction’s output, and verify the diagnostic for malformed bytes.
- On the second project, use its decoder and different transaction bytes. Grade the same field semantics and error behaviour through the common runner.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

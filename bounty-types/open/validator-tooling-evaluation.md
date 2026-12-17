# Validator tooling evaluation

**US$3,000 proposed reward** · [Phase 1 allocation](../../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation)

Migrate a validator example to a pinned compiler or standard library release while preserving its spending rule.

## Example maintenance task

Give the agent an example that compiled with the previous release. Supply the target version, a permitted spend and a spend the validator must reject.

## What the reviewer checks

- Compile the proposed patch with the target toolchain. Evaluate both spends and score compilation, acceptance and rejection separately.
- Keep the original spend fixtures when replaying the repair. On a second validator project, use its own compiler, validator and spend fixtures.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

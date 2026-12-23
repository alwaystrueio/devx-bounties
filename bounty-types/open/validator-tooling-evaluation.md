# Validator tooling evaluation

**US$3,000 proposed reward** · [Phase 1 allocation](../../BOUNTY-PROPOSAL.md#phase-1-proposed-allocation)

Change an owner-only rule to require an additional approver while preserving all other spending restrictions.

## Build check

Build an owner-authorised validator from a spending rule. Compile, accept the owner and reject a different signer. Vary the owner in the fixture.

## Example maintenance task

Start with a working owner-only spend. Show that it passes without the newly required co-signer. Provide the revised rule and the pinned compiler version.

## What the reviewer checks

- Compile the patch. Accept both signers together, reject either alone and preserve the rejection of unrelated signers. Score each check separately.
- Keep the original spend fixtures when replaying the repair. On a second validator project, use its own compiler, validator and spend fixtures.
- Show the agent’s baseline patch, the failure that prompted it to change its instructions or tools, and the scored patches from fresh runs on both projects.

Use the [shared evaluation framework](evaluation-frameworks.md) for the runner, fixed scoring, replay command and instructions for adding another project.

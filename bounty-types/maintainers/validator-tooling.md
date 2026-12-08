# Validator tooling

Build or improve the project’s Cardano Dev Skills harness for compiling and evaluating validators. Use the [shared maintainer requirements](../README.md#maintainer-bounties).

## Acceptance criteria

### Phase 1 · Demonstrate the harness

- [ ] Compile a validator and evaluate an agreed fixture. Assert the expected result.

### Phase 2 · Extend the harness

- [ ] Change one compiler version or evaluation input. Assert the expected result or diagnostic.

### Phase 3 · Demonstrate autonomous maintenance

- [ ] On a compiler or evaluator release, replay the validator fixtures and prepare a verified update to the harness’s version pin or guidance. Follow the [shared Phase 3 checks](../README.md#phase-3--demonstrate-autonomous-maintenance).

## Bounty issue fields

Use the [Bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml).

| Field | What to enter |
| --- | --- |
| Terms | Keep the form’s default text. |
| Upstream issue | Link the issue that will host the bounty. |
| Maintainer confirmation | Link the maintainer’s scope and review confirmation. |
| Problem | Identify the setup, compiler, or evaluation guidance gap. |
| Acceptance criteria | Use the matching phase above. Add the version, fixture, command, and expected result. |
| Definition of done | Link the Cardano Dev Skills change, upstream check, and review evidence. |
| Size | Reflect any new fixture, runtime, or downstream check in scope. |
| Impact | Name who needs the harness and what it unblocks. |
| Proposed reward | Use the [phase allocation](../../BOUNTY-PROPOSAL.md). Assign Phase 3 awards from the [maintenance envelope](../../BOUNTY-PROPOSAL.md#phase-3-autonomous-maintenance). |
| Proposed duration | Follow the form’s five-day minimum and allow time for review. |
| Readiness | Complete the readiness checks in the issue form. |

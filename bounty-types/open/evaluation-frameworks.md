# Evaluation frameworks for AI project maintenance

Each category is a separate **US$3,000 open bounty**. Supply reusable checks for both [building from a URL and repairing a controlled failure](../README.md#maintainer-bounties). The allocation phase sets the funding schedule. Both checks belong in every suite.

## Shared category tests

- **Build.** Given only the public entry URL and task, run the generated implementation against known inputs. Vary one in-scope input to expose hardcoded answers. Support independent replay of both fresh builds.
- **Repair.** Pin a passing implementation, introduce one controlled change and demonstrate the intended failure on unmodified code. Grade the patch against the new requirement and the unaffected behaviour. Keep expected results fixed across attempts.
- **Portability.** Apply the same behavioural assertions to two projects with different setup and fixture configurations. Preserve each tool’s supported boundary. Compare outcomes and diagnostics, allowing different valid implementations.

## What to build

- **A maintenance task and a grader.** Give the agent a project checkout or runnable example, a maintenance request and the project’s public guidance. Pin the target release. Write executable checks for the requested change and for behaviour the patch must preserve. Score the patch by the number of checks passed out of the fixed total. Report each result with expected and observed behaviour so the agent can act on a failure. Flag setup blockers separately.
- **Two project configurations.** Use the shared runner interface and report format across categories. Put each project’s version, setup command, fixtures and test commands in its own configuration. Document how a maintainer can add a third project using that configuration and the same category checks.
- **A repeatable agent run.** Supply the task prompt, agent and model settings, allowed tools, and starting revision. The agent works in a disposable checkout and produces a diff for human review. Keep the grader and its expected results outside the files the agent can edit.

## Demonstrate one improvement cycle

1. **Measure the baseline.** Run the agent in fresh checkouts of both projects using its starting instructions. Save its proposed patches and scores. Use a controlled maintenance case on the first project that exposes a specific failure. Reserve the second project’s result until the final comparison.
2. **Let the agent learn from the failure.** Give it the first project’s diagnostic. Have it record a reusable change to its working instructions, debugging procedure or tooling. Save that change separately from the project patch so another agent session can use it.
3. **Test the improvement.** Start fresh sessions from the same project revisions with the revised instructions or tooling. Keep the maintenance requests, model settings and grader fixed. Show that the first failure is resolved, that earlier passing checks still pass, and that the revised agent can complete the same kind of maintenance on the second project using its own fixtures.
4. **Make the result reviewable.** Report baseline and follow-up scores side by side for each project. Include the diffs and per-check diagnostics. Give the reviewer one command to re-score the saved patches from a clean checkout and instructions to run a fresh agent attempt.

## Category tasks

Choose one maintenance task per award. Each brief gives a repair scenario and a way to grade it. Contributors can propose an equivalent task that fits both demonstration projects.

### Validator tooling

[Read the validator tooling evaluation brief](validator-tooling-evaluation.md).

### Transaction and wallet SDKs

[Read the transaction and wallet SDK evaluation brief](transaction-and-wallet-sdk-evaluation.md).

### Transaction encoding and inspection

[Read the transaction encoding and inspection evaluation brief](transaction-encoding-and-inspection-evaluation.md).

### Chain data and indexing

[Read the chain data and indexing evaluation brief](chain-data-and-indexing-evaluation.md).

### Local devnets

[Read the local devnet evaluation brief](local-devnet-evaluation.md).

## Definition of done

Agree the category, projects and independent reviewer with the shared host’s maintainer in the [bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Public releases and fixtures are sufficient for the demonstration. If a tool is blocked, record the reason and use another project in the category. The demonstration projects can participate through their public artifacts alone.

- [ ] The reviewer replays the build checks and the passing baseline, controlled failure and repaired result on the two configured projects.
- [ ] The shared host accepts the runner contribution, category checks, two project configurations and instructions for adding a project.
- [ ] The tracking issue links the baseline, the agent’s reusable improvement, and the scored patches for both projects.
- [ ] An independent reviewer replays the saved patches and confirms the reported improvement, regression checks and second-project result.

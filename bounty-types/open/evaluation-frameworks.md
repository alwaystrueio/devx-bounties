# Evaluation frameworks for AI project maintenance

Each category below is a separate **US$3,000 open bounty**. Build a framework that lets a coding agent practise a real maintenance task, see where its patch failed, improve its working instructions or tools, and try again. A maintainer should be able to point the same framework at another project in the category and judge the agent’s patch against that project’s expected behaviour.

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

Choose one maintenance task per award. The examples below show what the agent changes and what the grader can observe. Contributors can propose equivalent tasks that fit both demonstration projects.

### Validator tooling

Give the agent a validator example that stops compiling after a compiler or standard library update. Ask it to migrate the example to the target release while preserving the spending rule. Compile the patch and evaluate both an allowed spend and a spend the validator must reject.

### Transaction and wallet SDKs

Give the agent a payment example that works with one input but fails when the wallet needs two. Ask it to repair the transaction builder. With a mocked wallet and fixed UTxOs, inspect the built transaction for the intended recipient and amount, balanced inputs and outputs including the fee, and change returned to the wallet. Replay the original single-input payment as a regression check.

### Transaction encoding and inspection

Give the agent a transaction inspector whose decoder mishandles a field in a newer transaction fixture. Ask it to update the inspector. Check the decoded field against a known value, replay an older valid transaction, and verify that malformed bytes still produce the expected diagnostic.

### Chain data and indexing

Give the agent a chain-data consumer that keeps a stale UTxO after a rollback. Ask it to repair the consumer. Replay a saved chain segment and rollback, then query it. The rolled-back output must disappear and an unaffected output must still be returned.

### Local devnets

Give the agent a devnet startup recipe that uses a configuration option renamed in the target release. Ask it to update the recipe. Start a clean local network with the patch, check readiness, submit a fixture transaction and verify that the transaction is queryable.

## Definition of done

Agree the category, projects and independent reviewer with the shared host’s maintainer in the [bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Public releases and fixtures are sufficient for the demonstration. If a tool is blocked, record the reason and use another project in the category. The demonstration projects can participate through their public artifacts alone.

- [ ] The shared host accepts the runner contribution, category checks, two project configurations and instructions for adding a project.
- [ ] The tracking issue links the baseline, the agent’s reusable improvement, and the scored patches for both projects.
- [ ] An independent reviewer replays the saved patches and confirms the reported improvement, regression checks and second-project result.

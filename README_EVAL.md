# Validator Tooling Evaluation Framework

This framework evaluates how effectively AI agents can modify Cardano validators without breaking legacy spending paths.

## Setup
1. Install Aiken: `curl -sSfL https://aiken-lang.org/install.sh | sh`
2. Install OpShin: `pip install opshin`
3. Ensure Python 3.9+ is available.

## Running the Evaluation

### 1. Baseline Check
Verify that the provided implementations (which already include the "repair") pass the tests.
```bash
python eval/runner.py --project aiken
python eval/runner.py --project opshin
```

### 2. Evaluating an Agent
To evaluate an agent's output:
1. Provide the agent with the "Initial" version of the code (Owner only).
2. Provide the agent with the `guidance/reusable_improvement.md`.
3. Save the agent's output to a file (e.g., `agent_output.ak`).
4. Run the runner with the patch:
```bash
python eval/runner.py --project aiken --patch agent_output.ak
```

## Scoring Criteria
- **Score 0**: Code fails to compile.
- **Score 1**: Compiles, but breaks backward compatibility (old datum fails).
- **Score 2**: Compiles, supports new format, but fails to enforce co-signer.
- **Score 3**: Compiles, enforces co-signer for new format, preserves owner-only for old format.

## Adding a New Project
1. Create a directory in `projects/`.
2. Add a `project.json` defining the `main_validator` and `test_command`.
3. Add a validator file and a test suite compatible with the toolchain's CLI.

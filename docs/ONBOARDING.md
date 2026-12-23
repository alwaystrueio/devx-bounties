# Adding a New Project to Payment Evaluation

To add a new Cardano SDK to this evaluation suite:

1.  **Create Project Config**:
    Add a JSON file in `projects/` (e.g., `projects/cardano-serialization-lib.json`).
    ```json
    {
        "name": "CSL",
        "sdk_type": "csl",
        "guide_url": "..."
    }
    ```

2.  **Update Mock Validator**:
    Open `evals/validator.js` and add a mock implementation for the new SDK's transaction builder. Ensure it tracks `inputs` and `outputs` and performs a balance check.

3.  **Define Scenarios**:
    The runner currently uses standard ADA scenarios. If the SDK is asset-specific, update `evals/runner.py` to include multi-asset UTXO sets.

4.  **Run Evaluation**:
    ```bash
    python3 evals/runner.py --config projects/new_sdk.json --single-code path/to/code.js --fragmented-code path/to/code.js
    ```

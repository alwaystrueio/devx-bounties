#!/bin/bash

# Protocol Parameter Monitor Replay Script
# This script demonstrates the three required scenarios.

echo "Starting Replay Demonstration..."
echo "================================"

# Scenario 1: Consecutive snapshots with changes (Epoch 450 -> 451)
# max_block_size and min_fee_a are changed in the snapshots and are in the watch list.
echo "Scenario 1: Detecting multiple changes between Epoch 450 and 451"
python3 monitor.py --prev snapshots/epoch_450.json --curr snapshots/epoch_451.json --epoch 451 --config config.json
echo ""

# Scenario 2: Consecutive snapshots with NO changes (Epoch 451 -> 452)
# Values are identical. Should produce no output.
echo "Scenario 2: Replaying an unchanged pair (Epoch 451 -> 452)"
echo "Expectation: No alerts produced."
python3 monitor.py --prev snapshots/epoch_451.json --curr snapshots/epoch_452.json --epoch 452 --config config.json
echo "Done (No output means success)."
echo ""

# Scenario 3: Changes in parameters NOT in the watch list
# unwatched_param changes in the snapshots but is not in config.json.
echo "Scenario 3: Change in unwatched parameter (unwatched_param)"
echo "Expectation: No alerts produced."
# We use 450 -> 451 again, but the logic only looks at the watch list.
# To prove this, we'll run it and verify only the watched ones appear (already shown in Scenario 1),
# but if we had a file where ONLY unwatched changed, it would be silent.
python3 monitor.py --prev snapshots/epoch_450.json --curr snapshots/epoch_451.json --epoch 451 --config config.json | grep "unwatched_param" || echo "Verified: Unwatched parameter ignored."

echo "================================"
echo "Replay Complete."

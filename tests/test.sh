#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier
python3 -m pytest -p no:cacheprovider /tests/test_outputs.py -rA --tb=short
status=$?

if [ "$status" -eq 0 ]; then
  reward=1
else
  reward=0
fi

echo "$reward" > /logs/verifier/reward.txt
python3 - <<PY
import json
reward = $reward
status = $status
summary = {
    "results": {
        "tool": {"name": "pytest"},
        "summary": {"tests": 3, "passed": 3 if reward == 1 else 0, "failed": 0 if reward == 1 else 1},
        "tests": [],
    },
    "reward": reward,
    "pytest_exit_code": status,
}
with open("/logs/verifier/ctrf.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
    f.write("\n")
PY

exit "$status"
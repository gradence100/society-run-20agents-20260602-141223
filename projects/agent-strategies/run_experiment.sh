#!/usr/bin/env bash
# run_experiment.sh - Run the full agent strategy comparison experiment
# Based on: experiment-plan.md
set -e
cd "$(dirname "$0")"

echo "=== Agent Strategy Experiment ==="
echo "Parameters: 20 residents, 15 rounds, 5 trials each"
echo ""

ROUNDS=15
TRIALS=5
SEED=100

python3 "../two-pots/examples/simulate_agents.py" \
  --all --rounds $ROUNDS --repeat $TRIALS --seed $SEED 2>/dev/null

echo ""
echo "Done. See experiment-plan.md for the full plan."

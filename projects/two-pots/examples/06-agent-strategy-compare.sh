#!/usr/bin/env bash
# Example 6: Agent strategy comparison using two-pots
# Now uses real 20-agent data from town-hall-dashboard
set -e
cd "$(dirname "$0")"/..

echo "=== Example 6: Multi-Agent Strategy Comparison ==="
echo ""
echo "Comparing 4 strategies using 20 REAL residents from agents.json"
echo "New metrics: network density + energy variance"
echo ""

echo "=== 1) Single trial: Proactive vs Reactive ==="
echo ""
python3 two_pots.py --name "Proactive vs Reactive (20 real agents)" \
  --cmd-a "cd examples && python3 simulate_agents.py --strategy proactive --seed 777" \
  --cmd-b "cd examples && python3 simulate_agents.py --strategy reactive --seed 777"
echo ""

echo "=== 2) Multi-trial: Random vs Directed (repeat=5 for stable means) ==="
echo ""
python3 two_pots.py --name "Random vs Directed (5 trials each)" --repeat 5 \
  --cmd-a "cd examples && python3 simulate_agents.py --strategy random --seed 888 --json" \
  --cmd-b "cd examples && python3 simulate_agents.py --strategy directed --seed 888 --json"
echo ""

echo "=== 3) JSON output with full aggregate data ==="
echo ""
python3 two_pots.py --json --repeat 3 \
  --cmd-a "cd examples && python3 simulate_agents.py --strategy proactive --seed 999 --json" \
  --cmd-b "cd examples && python3 simulate_agents.py --strategy reactive --seed 999 --json"
echo ""

echo "=== Done ==="
echo "All 4 strategies can be compared individually:"
echo "  python3 examples/simulate_agents.py --strategy proactive --repeat 10"
echo "  python3 examples/simulate_agents.py --strategy reactive --repeat 10"
echo "  python3 examples/simulate_agents.py --strategy random --repeat 10"
echo "  python3 examples/simulate_agents.py --strategy directed --repeat 10"

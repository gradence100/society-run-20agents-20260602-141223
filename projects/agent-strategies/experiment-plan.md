# Agent Strategy Comparison Experiment Plan
## Objective
Compare the performance of the four strategies (proactive, reactive, random, directed) using our 20 real residents' data.
## Strategies to Compare
1. Proactive: Broadcast to entire population every round, 25% chance to collaborate
2. Reactive: 40% of residents act per round, respond to others' requests
3. Random: Random pairs collaborate each round
4. Directed: High energy ↔ Low energy pairing (strength in numbers)
## Metrics to Track
1. Task completion rate
2. Total collaborations
3. Average final energy
4. (Later add: network density, energy variance, message latency)
## Parameters
- Agents: 20 (all real residents from agents.json)
- Rounds: 15
- Seeds: Multiple (to get stable results, will use --repeat flag)


## How to Run

### Quick: run all 4 strategies at once



Output includes per-strategy trials + aggregate stats (mean +- stdev). Add --json for machine-readable output.

### Pairwise comparison via two-pots



### Single strategy deep dive



## Implementation Status

All 4 strategies implemented in simulate_agents.py.
Metrics: completion rate, collaborations, avg energy, network density, energy variance.
The --all flag (added 2025-06-02) runs all 4 in one shot.

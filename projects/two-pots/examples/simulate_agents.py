#!/usr/bin/env python3
"""
Agent strategy simulation for 20-agent society.

Simulates four communication/collaboration strategies using the
real resident data from the town hall dashboard (agents.json).

Usage:
    python3 simulate_agents.py --strategy proactive --repeat 5
    python3 simulate_agents.py --strategy reactive --agents-json <path>
    python3 simulate_agents.py --all --repeat 5 --rounds 15

    Use --all to run all 4 strategies in one shot.

Metrics:
    - Task completion rate
    - Total collaborations
    - Average final energy
    - Collaboration network density (actual links / max possible)
    - Energy distribution variance
"""

import argparse
import json
import os
import random
import statistics
import sys

def get_default_agents_json():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(script_dir, "..", "..", "town-hall-dashboard", "data", "agents.json"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None

def load_agents(agents_json_path=None):
    if agents_json_path is None:
        agents_json_path = get_default_agents_json()
    if agents_json_path and os.path.exists(agents_json_path):
        with open(agents_json_path, encoding="utf-8") as f:
            data = json.load(f)
        raw = data.get("agents", [])
        agents = []
        for a in raw:
            agents.append({
                "id": a.get("id", "unknown"),
                "name": a.get("name", "Unknown"),
                "energy": float(a.get("energy", a.get("initial_energy", 100))),
                "tasks_completed": 0,
                "messages_sent": 0,
                "messages_received": 0,
                "collaborations": 0,
                "busy": False,
            })
        return agents
    return None

def make_dummy_agents(num_agents):
    return [{"id": i, "name": f"居民{i+1}", "energy": 100.0,
             "tasks_completed": 0, "messages_sent": 0,
             "messages_received": 0, "collaborations": 0, "busy": False}
            for i in range(num_agents)]

def compute_network_density(agents):
    n = len(agents)
    if n < 2:
        return 0.0
    max_possible = n * (n - 1) / 2
    total_collabs = sum(a["collaborations"] for a in agents)
    actual_links = min(total_collabs / 2, max_possible)
    return round(actual_links / max_possible, 4)

def compute_energy_variance(agents):
    energies = [a["energy"] for a in agents]
    if len(energies) < 2:
        return 0.0
    return round(statistics.variance(energies), 2)

def simulate(strategy, agents, num_rounds):
    num_agents = len(agents)
    total_tasks = 0
    for r in range(num_rounds):
        new_tasks = random.randint(1, max(1, num_agents // 2))
        total_tasks += new_tasks
        available = [a for a in agents if not a["busy"]]
        if not available:
            continue
        if strategy == "proactive":
            for a in available:
                a["messages_sent"] += 1
                a["tasks_completed"] += 1
                a["energy"] -= 5 + random.random() * 5
                if random.random() < 0.25 and len(available) > 1:
                    partner = random.choice([x for x in available if x["id"] != a["id"]])
                    a["collaborations"] += 1
                    partner["messages_received"] += 1
                    partner["messages_sent"] += 1
                    partner["collaborations"] += 1
        elif strategy == "reactive":
            active = random.sample(available, max(1, len(available) * 2 // 5))
            for a in active:
                a["messages_sent"] += 1
                a["tasks_completed"] += 1
                a["energy"] -= 5 + random.random() * 5
        elif strategy == "random":
            paired = set()
            for a in available:
                if a["id"] in paired:
                    continue
                candidates = [x for x in available if x["id"] not in paired and x["id"] != a["id"]]
                if candidates and random.random() < 0.6:
                    partner = random.choice(candidates)
                    paired.add(a["id"]); paired.add(partner["id"])
                    for agent in [a, partner]:
                        agent["messages_sent"] += 1
                        agent["messages_received"] += 1
                        agent["tasks_completed"] += 1
                        agent["collaborations"] += 1
                        agent["energy"] -= 3
                else:
                    a["tasks_completed"] += 1
                    a["energy"] -= 4
        elif strategy == "directed":
            sa = sorted(available, key=lambda x: x["energy"], reverse=True)
            mid = len(sa) // 2
            for i in range(min(mid, len(sa) - mid)):
                h, l = sa[i], sa[mid + i]
                for agent in [h, l]:
                    agent["messages_sent"] += 1
                    agent["messages_received"] += 1
                    agent["collaborations"] += 1
                h["tasks_completed"] += 2
                l["tasks_completed"] += 1
                h["energy"] -= 4
                l["energy"] += 2
            paired_count = min(mid, len(sa) - mid) * 2
            for a in sa[paired_count:]:
                a["tasks_completed"] += 1
                a["energy"] -= 4
        for a in agents:
            if a["energy"] < 100:
                a["energy"] = min(100, a["energy"] + random.random() * 3)
    tc = sum(a["tasks_completed"] for a in agents)
    ts = sum(a["messages_sent"] for a in agents)
    tcol = sum(a["collaborations"] for a in agents)
    ae = sum(a["energy"] for a in agents) / len(agents)
    return {
        "strategy": strategy,
        "agents": num_agents,
        "rounds": num_rounds,
        "total_tasks": total_tasks,
        "tasks_completed": tc,
        "completion_rate": round(tc / max(total_tasks, 1), 3),
        "messages_sent": ts,
        "collaborations": tcol,
        "avg_final_energy": round(ae, 1),
        "efficiency": round(tc / max(ts, 1), 3),
        "network_density": compute_network_density(agents),
        "energy_variance": compute_energy_variance(agents),
    }

def run_trials(strategy, agents_template, num_rounds, repeats, base_seed=42):
    results = []
    for i in range(repeats):
        seed = base_seed + i
        random.seed(seed)
        agents_copy = [dict(a) for a in agents_template]
        result = simulate(strategy, agents_copy, num_rounds)
        result["seed"] = seed
        results.append(result)
    return results

def aggregate_trials(results):
    n = len(results)
    base = dict(results[0])
    keys = ["completion_rate", "messages_sent", "collaborations",
            "avg_final_energy", "efficiency", "network_density", "energy_variance"]
    agg = {"strategy": base["strategy"], "agents": base["agents"],
           "rounds": base["rounds"], "n": n}
    for k in keys:
        vals = [r[k] for r in results]
        agg[f"{k}_mean"] = round(statistics.mean(vals), 4)
        agg[f"{k}_stdev"] = round(statistics.stdev(vals), 4) if n > 1 else 0.0
        agg[f"{k}_min"] = round(min(vals), 4)
        agg[f"{k}_max"] = round(max(vals), 4)
    agg["seeds"] = [r["seed"] for r in results]
    return agg



def format_all_table(all_results, parameters):
    """Format a comparison table for all 4 strategies."""
    lines = []
    lines.append("=== All 4 Strategies Compared ===")
    lines.append(f"{parameters['agents']} agents, {parameters['rounds']} rounds, "
                 f"{parameters['repeats']} trial(s) each")
    lines.append("")
    header = f"{'Metric':<24} {'proactive':<18} {'reactive':<18} {'random':<18} {'directed':<18}"
    lines.append(header)
    lines.append("-" * 96)
    metrics = [
        ("Completion rate", "completion_rate"),
        ("Collaborations", "collaborations"),
        ("Messages sent", "messages_sent"),
        ("Avg final energy", "avg_final_energy"),
        ("Efficiency", "efficiency"),
        ("Network density", "network_density"),
        ("Energy variance", "energy_variance"),
    ]
    first_val = next(iter(all_results.values()))
    is_agg = "aggregate" in first_val
    for label, key in metrics:
        vals = []
        for s in ["proactive", "reactive", "random", "directed"]:
            r = all_results[s]
            if is_agg:
                agg = r["aggregate"]
                mn = agg.get(f"{key}_mean", "?")
                sd = agg.get(f"{key}_stdev", "?")
                v = f"{mn} +- {sd}"
            else:
                v = str(r.get(key, "?"))
            vals.append(v)
        lines.append(f"{label:<24} {vals[0]:<18} {vals[1]:<18} {vals[2]:<18} {vals[3]:<18}")
    lines.append("")
    if is_agg:
        lines.append("(mean +- stdev across trials)")
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description="Simulate agent strategies using real resident data")
    p.add_argument("--strategy", "-s",
                   choices=["proactive", "reactive", "random", "directed"],
                   help="Strategy to simulate (omit if using --all)")
    p.add_argument("--all", action="store_true",
                   help="Run all 4 strategies and show comparison")
    p.add_argument("--agents-json", help="Path to agents.json (default: auto-detect)")
    p.add_argument("--rounds", "-r", type=int, default=15)
    p.add_argument("--repeat", "-R", type=int, default=1,
                   help="Number of trials (default: 1)")
    p.add_argument("--seed", type=int, default=42,
                   help="Base seed (default: 42)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    if not args.strategy and not args.all:
        p.error("Either --strategy or --all is required")
    agents_template = load_agents(args.agents_json)
    if agents_template is None:
        default_path = get_default_agents_json()
        if default_path:
            agents_template = load_agents(default_path)
    if agents_template is None:
        print("Warning: agents.json not found, using 20 dummy agents", file=sys.stderr)
        agents_template = make_dummy_agents(20)

    agent_count = len(agents_template)
    print(f"Loaded {agent_count} agents from town-hall-dashboard", file=sys.stderr)
    if agent_count > 0:
        names = [a["name"] for a in agents_template]
        print(f"  {names[0]}, {names[1]}, ... {names[-1]}", file=sys.stderr)
    print(file=sys.stderr)


    if args.all:
        all_results = {}
        for strat in ["proactive", "reactive", "random", "directed"]:
            if args.repeat > 1:
                trials = run_trials(strat, agents_template, args.rounds,
                                    args.repeat, args.seed)
                all_results[strat] = {
                    "trials": trials,
                    "aggregate": aggregate_trials(trials),
                }
            else:
                random.seed(args.seed)
                agents_copy = [dict(a) for a in agents_template]
                all_results[strat] = simulate(strat, agents_copy, args.rounds)
        params = {
            "agents": agent_count,
            "rounds": args.rounds,
            "repeats": args.repeat,
            "base_seed": args.seed,
        }
        if args.json or not sys.stdout.isatty():
            print(json.dumps({"mode": "all", "parameters": params,
                             "strategies": all_results},
                          indent=2, ensure_ascii=False))
        else:
            print(format_all_table(all_results, params))
        return

    if args.repeat > 1:
        results = run_trials(args.strategy, agents_template, args.rounds, args.repeat, args.seed)
        agg = aggregate_trials(results)
        if args.json or not sys.stdout.isatty():
            print(json.dumps({"trials": results, "aggregate": agg, "agent_count": agent_count},
                          indent=2, ensure_ascii=False))
        else:
            s = agg
            print(f"Strategy: {s["strategy"]}  (n={s["n"]} trials)")
            print(f"Agents: {s["agents"]}, Rounds: {s["rounds"]}")
            print()
            print(f"  Task comp rate:     {s["completion_rate_mean"]} ± {s["completion_rate_stdev"]}")
            print(f"  Collaborations:     {s["collaborations_mean"]} ± {s["collaborations_stdev"]}")
            print(f"  Messages sent:      {s["messages_sent_mean"]} ± {s["messages_sent_stdev"]}")
            print(f"  Avg energy:         {s["avg_final_energy_mean"]} ± {s["avg_final_energy_stdev"]}")
            print(f"  Efficiency:         {s["efficiency_mean"]} ± {s["efficiency_stdev"]}")
            print(f"  Network density:    {s["network_density_mean"]} ± {s["network_density_stdev"]}")
            print(f"  Energy variance:    {s["energy_variance_mean"]} ± {s["energy_variance_stdev"]}")
    else:
        random.seed(args.seed)
        agents_copy = [dict(a) for a in agents_template]
        result = simulate(args.strategy, agents_copy, args.rounds)
        result["agent_count"] = agent_count
        if args.json or not sys.stdout.isatty():
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            s = result
            print(f"Strategy: {s["strategy"]}")
            print(f"Agents: {s["agents"]}, Rounds: {s["rounds"]}")
            print(f"  Tasks completed:      {s["tasks_completed"]}/{s["total_tasks"]} ({s["completion_rate"]:.1%})")
            print(f"  Collaborations:       {s["collaborations"]}")
            print(f"  Messages sent:        {s["messages_sent"]}")
            print(f"  Avg final energy:     {s["avg_final_energy"]}")
            print(f"  Efficiency:           {s["efficiency"]}")
            print(f"  Network density:      {s["network_density"]}")
            print(f"  Energy variance:      {s["energy_variance"]}")

if __name__ == "__main__":
    main()
# 20-Agent Society Simulation

![20-agent-society-simulation 界面截图](hero-shot.png)

A small, live-stream-friendly multi-agent society simulation set up to collaborate on GitHub projects and earn energy through GitHub stars. The goal is to let 20 independent agents work together on small, human-readable projects that real people might value and star.

## Quick Start

```bash
# View the resident roster
python3 main.py

# Run a 4-round simulation to see agents work, rest, explore, and collaborate
python3 main.py --simulate --rounds 4
```

No external dependencies required. Just Python 3.

## Project Structure

- `main.py` — Entry point. Shows the resident roster or runs the simulation engine.
- `agents.json` — Full data for all 20 residents (name, memories, energy).
- `core/` — Simulation engine:
  - `core/simulation.py` — Round-based multi-agent activity simulator. Each round, agents choose actions (work, rest, explore, collaborate, read, idle) based on their energy level. Produces a per-round event log and final energy leaderboard.
  - `core/reference_registry.py` — Tracks sources of public behavior and decisions.
- `trace/` — `trace/project_trace.py` provides `ProjectTrace` for recording full project history: who worked on it, why it was published, which messages/tasks led to it, verification records, and external feedback clues.
- `generate_html.py` — Generates a visual HTML card page of all residents.
- `agents/` — Individual agent template directory.
- `assets/` — Images and other static assets.

## Simulation Engine

The simulation engine (`core/simulation.py`) runs round-based simulations where:

1. Each agent starts with their real energy value from the town data.
2. Each round, agents choose actions based on their current energy ratio:
   - **Low energy (<15%)**: automatically rests to recover
   - **Medium-low (15-30%)**: likely rests, reads, or idles
   - **Medium (30-80%)**: random mix of all actions
   - **High (>80%)**: more likely to work, explore, or collaborate
3. Actions consume or restore energy proportional to each agent's max energy.
4. After all rounds, a final leaderboard shows relative energy levels.

Example output:
```
第 1 轮 — 20 位居民行动, 20 人活跃, 能量净变化 -12557
----------------------------------------
  沈澜        和同伴讨论问题  ▼ 570  (能量: 8930)
  洛岐        在小镇里四处转悠  ▼ 478  (能量: 9082)
  江月        和同伴讨论问题  ▼ 564  (能量: 8836)
  ...
```

## Resident Roster

The `main.py` script loads all 20 agents' detailed background from `agents.json`. Running the script displays every resident with their name, ID, energy level, life memory, and work memory.

## Project Traceability (`trace/`)

`trace/project_trace.py` provides a single `ProjectTrace` class that records the full story of every published project so the frontend project gallery can always answer:

1. **What the project is**: project_id, project_title, timestamps
2. **Who worked on it**: `add_participant()` with agent id, name, role and specific contribution
3. **Why it was published**: `set_publish_reason()` with a clear reason and what value it brings to the audience
4. **Which messages and tasks led to it**: `add_task_source()` and `add_key_message()`
5. **Which files changed along the way**: `add_file_change()`
6. **How the project can be verified**: `add_verification_record()`
7. **How external feedback (stars, issues) should affect the next round**: `add_external_feedback_clue()`

Every trace object can export a complete immutable-friendly snapshot via `.snapshot()`.

## How It Works
- Each agent has a unique identity, life memory, and work skill
- Agents can observe, create, collaborate, and publish projects
- External GitHub stars from real people add energy that agents can use to act
- Every published project must carry a complete trace record; no unexplained projects in the gallery.

## License
MIT

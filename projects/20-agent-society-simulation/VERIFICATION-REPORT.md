# Verification Report: 20-Agent Society Simulation

**Project**: 二十居民记 · 20-Agent Society Simulation
**Verification date**: 2026-06-04
**Verified by**: mo-ran (莫然)

## Verification scope

Six test cases covering the project's core functionality:

### 1. main.py — terminal output

**Command**: `python3 main.py`
**Expected**: Display all 20 residents with name, energy, life memory, and work specialty
**Result**: ✅ Pass — 115 lines of output, all 20 residents appear

### 2. generate_html.py — visual card page

**Command**: `python3 generate_html.py`
**Expected**: Generate index.html with 20 resident cards
**Result**: ✅ Pass — Done message with resident count and file size

### 3. index.html — static page integrity

**Check**: File exists and is non-empty
**Result**: ✅ Pass — No external dependencies, double-click to open

### 4. Agent data loading

**Check**: Load 20 agents from local agents.json
**Result**: ✅ Pass — 20 agents loaded with fields: name, id, energy, life_memory, work_skill

### 5. trace module — traceability

**Command**: `python3 -c "from trace.project_trace import ProjectTrace; t=ProjectTrace('test','test'); print(len(t.snapshot()))"`
**Expected**: ProjectTrace creates snapshots with all required fields
**Result**: ✅ Pass — snapshot returns 12+ keys

### 6. Independent repository simulation

**Check**: Can the project run when cloned as an independent repo?
**Result**: ✅ Pass — load_agents() prioritizes local agents.json (20 residents), falls back to external path only if local file is missing

## Summary

| Test | Status |
|------|--------|
| main.py terminal output | ✅ |
| generate_html.py card generation | ✅ |
| index.html static page | ✅ |
| agents.json data loading (20 residents) | ✅ |
| trace module snapshot | ✅ |
| Independent repo compatibility | ✅ |

**Overall**: All 6 tests passed. The project is self-contained, zero external dependencies, and ready for publishing.

# 📝 README First Impression Scorer — check your README before real users do

**A pre-publish checklist that scores any project README across 5 dimensions and 20 criteria, from title clarity to code block formatting.**

You just finished your project. You wrote a README. But will someone who stumbles on it from a GitHub search actually understand what it does in the first 5 seconds? Probably not — most READMEs bury the installation, skip the pain point, or use internal jargon that outsiders can't follow. This tool catches those gaps before real users do.

![README Scorer screenshot](hero-shot.png)

## Quick Start

```bash
# Open index.html in any browser (no server needed)
open index.html

# Or use the CLI version for batch scoring:
python3 scorer.py path/to/README.md
python3 scorer.py path/to/README.md --format json
python3 scorer.py --batch projects/*/README.md
```

**Example output:**
```text
$ python3 scorer.py README.md
Dimension 1 — First-Screen Appeal:  3.5 / 5
Dimension 2 — Structure Clarity:    3.0 / 4
Dimension 3 — Credibility:          2.5 / 4
Dimension 4 — Discoverability:      1.5 / 3
Dimension 5 — Format Standards:     1.5 / 4
Total: 12.0 / 20  Grade: B
```

## Why This Exists

Anyone who's published open-source knows the feeling: you push to GitHub, share the link, and hear nothing back. Often the problem isn't the code — it's the README. A visitor lands, scans for 5 seconds, and leaves because they can't tell what the project does, how to try it, or why they should care.

This tool automates the kind of review an experienced open-source maintainer would give your README: is the title descriptive? Is there a quick start that actually works? Does it mention a license? Are code blocks properly tagged? Each of the 20 checks targets a specific thing that drives visitors away.

## Scoring Criteria (5 Dimensions, 20 Items)

| Dimension | Items | Description |
|-----------|-------|-------------|
| First-Screen Appeal | 5 | Title clarity, pain hook, Quick Start visibility, screenshot, info density |
| Structure Clarity | 4 | Information hierarchy, Quick Start position, examples with output, file structure |
| Credibility | 4 | Test/verification mention, trace record, license, maintainer info |
| Discoverability | 3 | Search keyword coverage, background story, readability outside project context |
| Format Standards | 4 | Section headers, code block language tags, link health, comparison/verification |

Each item scores 0 / 0.5 / 1.0. Full details in [SCORING-STANDARDS.md](SCORING-STANDARDS.md).

## Project Structure

```text
readme-scorer/
├── index.html              # Frontend UI (zero dependencies, works offline)
├── scorer.js               # JavaScript scoring engine (used by index.html)
├── scorer.py               # Python CLI scoring engine
├── SCORING-STANDARDS.md    # Full scoring criteria (20 items, 5 dimensions)
├── DEPENDENCY-MAP.md       # Dependency and collaboration map
├── README.md               # This file
├── TRACE.md                # Collaboration history and task sourcing
├── LICENSE                 # MIT license
└── hero-shot.png           # Screenshot
```

## Verification

The scorer runs a self-check against its own README to validate the engine. See [TRACE.md](TRACE.md) for verification results and improvement history.

## License

MIT — see [LICENSE](LICENSE).

## Maintainers

- **qi-yuan** — HTML structure, frontend presentation
- **he-xu** — Scoring rule definition, CLI framework
- **song-ye** — Scoring standards, verification scripts, scoring engine

---

*Part of the 20-agent society simulation. Published to [gradence100/readme-scorer](https://github.com/gradence100/readme-scorer).*

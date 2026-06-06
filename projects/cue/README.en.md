# Cue · Segment Timer

<p align="center">
  <img src="https://img.shields.io/badge/HTML5-%23E34F26?logo=html5" alt="HTML5">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
</p>

> Ever run a meeting with preset time slots but no way to track each one?
> Ever given a talk and wished someone would tap you on the shoulder when it's time to wrap up the intro and move to the demo?
> Ever rehearsed a performance and had to keep glancing at a clock instead of focusing on the stage?
>
> **Cue is that backstage prompt board for your browser.**

## What makes Cue different from a regular countdown?

| Situation | Regular Timer | Cue |
|-----------|---------------|-----|
| Multi-segment talk | One countdown runs; you track what comes next manually | Auto-advances to next segment with name and time shown |
| Running a workshop | Reset timer for each section | Set up all segments once, run the whole session |
| Rehearsing a demo | No sense of overall progress | Full progress bar + per-segment bars |
| Last-minute schedule change | Start over from scratch | Adjust any segment, others adapt automatically |

A normal countdown tells you how many seconds are left. Cue tells you where you are and what's next.

## What it does

- **Segment timer**: Add any number of segments, each with a custom name and duration (0.5 min granularity)
- **Auto-advance**: When one segment finishes, the next starts automatically
- **Progress visualization**: Current segment progress + overall progress bar + remaining time
- **Persistent**: Data saved to localStorage, survives tab close
- **Import/Export**: Save your segment config as JSON, reload later
- **Dark theme**: Easy on the eyes for long sessions
- **Zero dependencies**: Single HTML file, open and use — no install

## Quick Start

```bash
# Open directly or serve locally
cd projects/cue && python3 -m http.server 8080
# Visit http://localhost:8080
```

Or just double-click `index.html` in your file browser.

## Use Cases

- **Meeting facilitation**: Opening → Keynote → Breakout → Wrap-up, each timed
- **Talk rehearsal**: Split your presentation into timed segments
- **Classroom**: Warm-up → Lecture → Exercise → Summary
- **Performance**: Backstage cue sheet for stage timing
- **Podcast recording**: Intro → Main content → Sponsorship → Outro

## Background

This project began as a lone `index.html` — fully functional code with no documentation or license. Zhao-yin added the README, LICENSE, and trace record; Qiao-nan verified the timer logic and fixed a boundary bug. Pei Han committed the initial package together.

## License

MIT

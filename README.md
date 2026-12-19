# Git & GitHub workshop (instructor materials)

A 90-minute live-demo workshop for beginning Python programmers:
**Part 1** git basics on the laptop (~35 min), **Part 2** GitHub and a simple SDLC workflow in the browser (~45–50 min).

The demo project is `my-calculator`, a small tkinter keypad calculator. Part 1 builds it and adds an xʸ button on a branch;
in Part 2 a √ button goes through issue → branch → pull request → CI → review → merge → release.

## Contents

| Path | What it is |
|---|---|
| `01-git-basics-script.md` | Part 1 instructor script: commands, what to say, timings, follow-alongs, pitfalls |
| `02-github-script.md` | Part 2 instructor script: every GitHub step as clicks in the browser |
| `reset-demo.sh` | Rebuilds `~/my-calculator` at any checkpoint (0–9) if the live demo goes wrong |
| `protect-main.sh` | Backup: creates the "Protect main" ruleset with `gh` (prep only) |
| `snapshots/` | Every version of the demo code, tests, CI workflow and README, to copy during the demo |
| `starter/` | The first version of the calculator, handed to students before class |
| `slides/git-workshop-slides.pdf` | **The slides for both parts as a PDF** (25 slides, opens right on GitHub) |
| `slides/index.html` | The same slides as a presentation: open in a browser, ← → to move, N for speaker notes |
| `slides/source/`, `slides/assets/` + `build.py` | The deck's source files and pictures from claude.ai; `python slides/build.py` rebuilds `index.html` |

Slides: [`slides/git-workshop-slides.pdf`](slides/git-workshop-slides.pdf) (editable original on claude.ai: https://claude.ai/artifact/6oJpZMu3J4xSgYxmHvBoBc, owner only)

## Quick start

```bash
./reset-demo.sh 9                     # the finished calculator in ~/my-calculator
cd ~/my-calculator && python app.py   # needs tkinter (Arch: pacman -S tk)
```

## Conventions

- Students and the live demo use **plain `git` on the laptop and the GitHub website**.
  The `gh` CLI is only for preparing and rehearsing.

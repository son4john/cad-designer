# cad_engineer

Personal build123d design workflow for parts printed on a Bambu Lab A1 or H2D.

## Setup

macOS:
```
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
brew install f3d   # headless preview rendering
```

Windows (PowerShell; tested with Python 3.14):
```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
winget install --id f3d-app.f3d -e   # headless preview rendering
```
The F3D installer doesn't add itself to PATH; it lands in
`C:\Program Files\F3D\bin`.

## Layout
- `lib/` — shared dimension constants (e.g. Arduino board outlines, hardware
  clearance sizes) as plain Python modules.
- `parts/` — reusable component functions (e.g. an Arduino mount base),
  parameterized with `lib/` values as defaults but overridable per call.
  Each returns a build123d `Part`.
- `projects/<name>/<version>/` — final assemblies. `assembly.py` combines
  parts into the finished design and exports it; `notes.md` tracks
  assumptions, print settings, and fit issues found; `exports/` holds
  generated STL/STEP/PNG (gitignored — regenerate anytime).
- `printer/` — specs and design tolerance rules of thumb for each printer:
  `bambu_a1.md` and `bambu_h2d.md`.

Scripts import across folders as regular Python modules (e.g.
`from lib.dimensions_arduino import UNO_WIDTH`) — run them from the repo
root with `PYTHONPATH=.` set so those imports resolve (see the skill for
the exact command).

## Workflow
Handled by the `cad-design` skill (`.claude/skills/cad-design/SKILL.md`):
describe a part → clarify missing dimensions → parametric build123d code →
preview render (F3D) → manufacturability check → STL/STEP export → you
slice manually in Bambu Studio.

## Why build123d
Chosen over OpenSCAD: it's a pip-installed Python library (no signed macOS
app, so no Gatekeeper issues), it's actively developed, and it does true
B-rep modeling (real fillets/booleans, plus STEP export for interchange
with real CAD tools) instead of OpenSCAD's mesh-based CSG.

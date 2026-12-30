---
name: cad-design
description: Design a 3D-printable part in build123d for the Bambu Lab A1 or H2D, from a plain-language description through to an exported STL. Use whenever the user asks to design, model, mount, bracket, enclosure, or print a physical part in this project.
---

# CAD design workflow

This project designs parts in build123d (Python) and prints them on a
Bambu Lab A1 or H2D. Follow this workflow end to end for every new part or
revision.

## 1. Intake

Get a plain-language description of what's needed: what it's for, how it
attaches to anything else, and roughly what size it is.

Also establish which printer it's for: `printer/bambu_a1.md` or
`printer/bambu_h2d.md`. If the user doesn't say, design to fit the A1
(256mm cube, single nozzle) so it prints on either, and say so. Ask only if
the part needs something just the H2D has. Record the printer in `notes.md`.

## 2. Clarify — never guess a dimension

For any measurement not explicitly given (critical lengths, hole sizes,
wall thickness, tolerances, orientation), ask rather than assume. Check
`lib/dimensions_arduino.py` and `lib/dimensions_hardware.py` first — if
the value already exists there, use it and say so instead of asking.

If a dimension truly can't be known up front (e.g. "however thick makes it
strong enough"), pick a value from the rules of thumb in the printer's `printer/` file
and record it as an assumption in `notes.md` rather than leaving it silent.

## 3. Decide where the code lives

- **Reusable across projects** (e.g. a generic Arduino mount base, a
  standoff): goes in `parts/<name>.py` as a function that returns a
  build123d `Part`, with parameters defaulting to `lib/` values.
- **One-off geometry specific to this design**: goes directly in the
  project's `assembly.py`.
- **New shared constants** (a board outline, a hardware size not yet
  captured): add to the relevant `lib/dimensions_*.py` file rather than
  hardcoding, so future parts can reuse it.

New project → create `projects/<name>/v1/`. Revising an existing design →
create the next `projects/<name>/vN/` folder rather than editing an old
version in place, so past versions stay comparable.

## 4. Write the build123d code

- Import constants and parts as regular Python: `from lib.dimensions_arduino import UNO_WIDTH`, `from parts.arduino_mount_base import arduino_mount_base`.
- Parameters at the top of `assembly.py`, named, no magic numbers inline.
- Part functions in `parts/` take parameters with `lib/` values as
  defaults so they can be overridden per call if one project needs a
  variant.
- `assembly.py` ends by exporting STL and STEP to its own `exports/`
  folder:

```python
from pathlib import Path
from build123d import export_stl, export_step

out = Path(__file__).parent / "exports"
out.mkdir(exist_ok=True)
export_stl(final_part, str(out / "part.stl"))
export_step(final_part, str(out / "part.step"))  # CAD-interchange format, not needed for printing but cheap to keep
```

Run scripts from the repo root with `PYTHONPATH=.` so cross-folder imports
resolve:

```
# macOS
PYTHONPATH=. .venv/bin/python projects/<name>/<version>/assembly.py
```
```powershell
# Windows (PowerShell)
$env:PYTHONPATH = "."; .venv\Scripts\python projects/<name>/<version>/assembly.py
```

## 5. Preview before exporting

After the script runs and produces `exports/part.stl`, render a headless
preview and confirm the shape with the user before treating the design as
final:

```
# macOS
f3d --filename=false --output=projects/<name>/<version>/exports/preview.png --resolution=1000,800 projects/<name>/<version>/exports/part.stl
```
```powershell
# Windows (PowerShell) - F3D isn't on PATH; f3d-console.exe prints output/errors, f3d.exe doesn't
& "C:\Program Files\F3D\bin\f3d-console.exe" --filename=false --output=projects/<name>/<version>/exports/preview.png --resolution=1000,800 projects/<name>/<version>/exports/part.stl
```

Read the resulting PNG to check it. Describe what changed since the last
preview if this is a revision. Don't consider the design done until the
shape is confirmed.

## 6. Manufacturability check

Before treating the export as final, check the design against the chosen
printer's file in `printer/`:

- Fits the build volume
- Wall thickness ≥ `MIN_WALL_THICKNESS` (0.8mm) anywhere load-bearing
- No unsupported overhangs beyond 45° from vertical (or flag that supports
  will be needed)
- Hole diameters use the appropriate clearance constant from
  `lib/dimensions_hardware.py` for their fit type (loose/standard/press)
- Bridging spans reasonable (~10mm) or flagged

Flag any violation to the user instead of silently calling it done — a
thin wall or bad overhang found after printing is a wasted print.

## 7. Record it

Update `notes.md` in the project version folder with: assumptions made,
dimensions/tolerances used, any manufacturability flags, and (after the
user prints it) what fit and what didn't — this is what makes the next
revision faster instead of starting from scratch.

## 8. Handoff

Slicing and printing are manual — hand off the STL path (`exports/part.stl`)
and let the user slice in Bambu Studio themselves. Don't attempt to invoke
a slicer.

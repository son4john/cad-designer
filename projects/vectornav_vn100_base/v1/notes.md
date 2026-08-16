# VectorNav VN-100/200 Development Board — mounting base, v1

## Source of dimensions
VectorNav UM002 "VN-100/200 Development Board User Manual" Rev 2, Mechanical
Drawings section. Board is 02-0007-R1.

- Board: 2.980in x 2.980in (75.69mm x 75.69mm) square, R0.375in (9.53mm)
  rounded corners, 0.062in (1.57mm) PCB thickness.
- 4 mounting holes, Ø0.125in (3.18mm), inset 0.365in (9.27mm) from both
  nearest edges → 2.25in x 2.25in (57.15mm x 57.15mm) center-to-center
  square pattern, symmetric about the board center.
- Recorded in `lib/dimensions_vectornav.py`.

## Design
- Reusable part: `parts/board_mount_base.py` — sizes a rounded-rect plate to
  a board footprint + margin, cuts through-holes at the board's own hole
  pattern. Not VectorNav-specific; reusable for other boards.
- This project (`assembly.py`) just supplies the VN-100/200 numbers:
  - Margin: 10mm border beyond the board footprint on each side → base is
    96mm x 96mm.
  - Thickness: 4mm.
  - Corner radius: 4mm (base's own corners, independent of the board's).
  - Hole diameter: 3.4mm (`M3_CLEARANCE` from `lib/dimensions_hardware.py`)
    — the board's own hole is 3.18mm (a snug fit for the screw shank), but
    the base's holes use the standard clearance fit so the same screw
    passes through the base freely. Both boards' and base's holes align to
    the same 57.15mm x 57.15mm pattern, so a screw (or standoff + screw)
    goes through the board hole and then through the base hole.

## Assumptions (not explicitly given by the user — flagged here per workflow)
- 10mm margin around the board footprint — arbitrary, adjust if the base
  needs to fit a specific enclosure or mounting location.
- 4mm plate thickness — comfortably rigid for a hand-sized plate, well over
  the 0.8mm minimum wall guideline.
- No standoffs/counterbores modeled — holes are straight through; assumed
  the board sits flush on the plate (or off-the-shelf standoffs are used
  between the board and plate). Say the word if you want standoffs or
  counterbored screw heads modeled instead.

## Manufacturability
Flat plate, no overhangs, no bridging, holes at 3.4mm — no flags against
`printer/bambu_a1.md` rules of thumb.

## Handoff
STL: `projects/vectornav_vn100_base/v1/exports/part.stl`
STEP: `projects/vectornav_vn100_base/v1/exports/part.step`
Slice and print separately — not done by this workflow.

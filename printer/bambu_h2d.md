# Bambu Lab H2D — print profile notes

## Machine
- Build volume (X x Y x Z):
  - One nozzle: 325 x 320 x 325 mm
  - Both nozzles in one print: 300 x 320 x 325 mm. Design two-material
    parts to this size.
  - 350 x 320 x 325 mm is the combined reach of the two nozzles, not a
    normal part limit. Don't design to it.
- Nozzles: two, 0.4mm (stock); 0.2, 0.6 and 0.8mm sold separately
- Max nozzle temperature: 350°C
- Max bed temperature: 120°C
- Heated chamber: up to 65°C
- Typical material: not recorded yet — ask

Specs come from Bambu Lab and retailer listings (looked up 2026-12-30), not
measured on this machine.

## Default slicer settings (starting point)
Same as the A1 until real prints say otherwise:
- Layer height: 0.2mm (0.12mm or finer for small threads)
- Perimeters/walls: 2 minimum for structural parts
- Infill: 15% general use, 30%+ for load-bearing parts

## Design rules of thumb (unconfirmed — no calibration print done yet)
The general FDM guidelines in `printer/bambu_a1.md` (walls, clearances,
overhangs, bridging) assume a 0.4mm nozzle, so they are the starting point
here too. Record H2D-specific results in this file: a clearance that works
on one printer may not work on the other.

## What it allows that the A1 doesn't
- Parts over 256mm, within the volumes above
- Two materials in one print without purging at each swap, e.g. a separate
  support material
- Heated, enclosed chamber for materials that warp in open air (ABS, ASA,
  PC, nylon)

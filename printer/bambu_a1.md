# Bambu Lab A1 — print profile notes

## Machine
- Build volume: 256 x 256 x 256 mm
- Nozzle: 0.4mm (stock)
- Typical material: PLA

## Default slicer settings (starting point)
- Layer height: 0.2mm
- Perimeters/walls: 2 minimum for structural parts
- Infill: 15% general use, 30%+ for load-bearing parts

## Design rules of thumb (unconfirmed — no calibration print done yet)
These are standard published FDM guidelines, not measured on this specific
printer/filament yet. Update this file as real prints confirm or contradict
them.

- **Min wall thickness**: 0.8mm (2 perimeters at 0.4mm nozzle)
- **Hole clearance for a slip fit** (e.g. a shaft that should spin freely): +0.4mm over nominal
- **Hole clearance for a standard fit** (e.g. a screw): +0.2mm over nominal
- **Hole clearance for a press fit**: +0.1mm over nominal
- **Max unsupported overhang**: 45° from vertical without supports
- **Bridging**: fine up to ~10mm unsupported span; longer needs supports or redesign
- **First-layer/bed adhesion**: avoid sharp small-footprint bases; add a chamfer or brim if a part tips easily

See `lib/dimensions_hardware.py` for the same clearance values as Python constants.

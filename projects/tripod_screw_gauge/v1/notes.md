# Tripod screw gauge, v1

Five labeled male test screws for finding the thread size of an unknown
hole in a tripod. For identification only, not a load-bearing part.

## Given by the user
- Shaft 30mm long, last 10mm threaded, about 5mm diameter
- Base about 20 x 20mm, any shape
- The part screws into the tripod

The original request said mm; the user confirmed cm. The dimensions are
estimates: the tripod has not been measured.

## Sizes

| Label | Nominal dia | Pitch | Printed dia |
|---|---|---|---|
| M4 | 4.00 | 0.70 | 3.80 |
| 10-24 | 4.83 | 1.06 | 4.63 |
| M5 | 5.00 | 0.80 | 4.80 |
| M6 | 6.00 | 1.00 | 5.80 |
| 1/4-20 | 6.35 | 1.27 | 6.15 |

## Assumptions
- Thread diameter reduced by `CLEARANCE_STANDARD` (0.2mm) for print fit;
  not yet confirmed on this printer.
- 30mm is measured from the top of the base to the tip.
- Base 4mm thick, 1mm fillet at the shaft, label engraved 0.6mm deep.
- Right-hand coarse threads only.

## Manufacturability
- Thread flanks overhang 60 degrees from vertical, past the 45 degree
  guideline. Each step is under 0.8mm deep, so print without supports.
- Thin upright shafts (M4 core is 2.9mm) are weak across layers.
- Suggested: base down, 0.12mm layers or finer, 4 walls, print all five
  together so layers have time to cool.

## Verification
Pitch, major and minor diameters measured on the exported STEP match the
table; all STLs are watertight.

## Fit results
Not printed yet.

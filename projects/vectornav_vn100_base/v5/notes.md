# VectorNav VN-100/200 Development Board — mounting base, v5

## Change from v4
Rotated the left-side relief pocket 90 degrees so it runs parallel to the
right-edge (SMA) pocket instead of perpendicular to it. Done by
transposing the pocket's x/y extents in place: v4's 30mm-wide x 5mm-tall
horizontal slot near the bottom edge (x:[14.14,44.14], y:[5,10]) becomes a
5mm-wide x 30mm-tall vertical slot near the left edge (x:[5,10],
y:[14.14,44.14]) — same corner region, same depth (3mm), same total size,
just turned 90 degrees. It now runs from just above the bottom-left
mounting hole up toward the top-left one, matching the vertical orientation
of the SMA pocket on the right.

## Verification
Volume unchanged at 62845.67mm³ (matches v3/v4 exactly) — confirms the
rotation didn't resize the pocket or clip a mounting hole. Checked
explicitly: the bottom-left hole (9.27, 9.27) with its 3.4mm clearance
diameter reaches y=10.97, and the pocket starts at y=14.14 — a 3.17mm gap,
no overlap.

## Open question carried over from v3/v4
Still unconfirmed against the physical board: whether this pocket's
position actually lines up with the RS232/DB9 solder joints. Worth a check
before printing, especially now that its orientation has changed twice.

## Handoff
STL: `projects/vectornav_vn100_base/v5/exports/part.stl`
STEP: `projects/vectornav_vn100_base/v5/exports/part.step`

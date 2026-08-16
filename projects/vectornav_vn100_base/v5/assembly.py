"""Mounting base plate for a VectorNav VN-100/200 Development Board — v5.

Same as v4, but the longer relief pocket is rotated 90 degrees so it runs
parallel to the shorter (SMA) pocket instead of perpendicular to it. Both
now run vertically (parallel to the left/right edges): the short pocket
hugs the right edge, the long pocket runs up the left side from near the
bottom-left mounting hole toward the top-left one.
"""

from pathlib import Path

from build123d import export_stl, export_step

from lib.dimensions_vectornav import (
    VN100_200_DEV_WIDTH,
    VN100_200_DEV_DEPTH,
    VN100_200_DEV_HOLES,
)
from lib.dimensions_hardware import M3_CLEARANCE
from lib.utils import centered
from parts.board_mount_base import board_mount_base

MARGIN = 10.0  # mm border beyond the board footprint on each side
THICKNESS = 7.0  # mm base plate thickness — 3mm pocket depth + the original 4mm floor below it
CORNER_RADIUS = 4.0  # mm base plate corner rounding
HOLE_DIAMETER = M3_CLEARANCE  # 3.4mm — M3 clearance fit so a screw passes through freely

# Uniform pocket depth, carried over from v3/v4.
POCKET_DEPTH = 3.0

# Solder-joint relief pockets, corner-origin (origin at board bottom-left,
# mm).
VN100_200_DEV_POCKETS = [
    # Right-edge cluster (SMA connectors): unchanged since v3 — flush against
    # the right edge, 17.5mm down from the top edge, 20mm tall x 7.5mm deep.
    {
        "x_min": VN100_200_DEV_WIDTH - 7.5,
        "x_max": VN100_200_DEV_WIDTH,
        "y_min": VN100_200_DEV_DEPTH - 17.5 - 20.0,
        "y_max": VN100_200_DEV_DEPTH - 17.5,
        "depth": POCKET_DEPTH,
    },
    # Left-side cluster (assumed RS232/DB9): v4's bottom-left pocket
    # (x:[14.14,44.14], y:[5,10] — a 30mm-wide x 5mm-tall horizontal slot)
    # rotated 90 degrees in place by transposing its x/y extents, so it's
    # now a 5mm-wide x 30mm-tall vertical slot running parallel to the
    # right-edge pocket, from near the bottom-left mounting hole up toward
    # the top-left one.
    {
        "x_min": 5.0,
        "x_max": 5.0 + 5.0,
        "y_min": 14.14,
        "y_max": 14.14 + 30.0,
        "depth": POCKET_DEPTH,
    },
]

hole_positions = centered(VN100_200_DEV_HOLES, VN100_200_DEV_WIDTH, VN100_200_DEV_DEPTH)

base = board_mount_base(
    board_width=VN100_200_DEV_WIDTH,
    board_depth=VN100_200_DEV_DEPTH,
    hole_positions=hole_positions,
    hole_diameter=HOLE_DIAMETER,
    margin=MARGIN,
    thickness=THICKNESS,
    corner_radius=CORNER_RADIUS,
    pockets=VN100_200_DEV_POCKETS,
)

out = Path(__file__).parent / "exports"
out.mkdir(exist_ok=True)
export_stl(base, str(out / "part.stl"))
export_step(base, str(out / "part.step"))

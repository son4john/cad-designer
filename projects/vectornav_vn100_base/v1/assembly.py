"""Mounting base plate for a VectorNav VN-100/200 Development Board.

Flat plate sized to the board's footprint plus a margin, with 4 through-holes
matching the board's own mounting-hole pattern so the board can be secured
to the base with screws (e.g. through standoffs).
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
THICKNESS = 4.0  # mm base plate thickness
CORNER_RADIUS = 4.0  # mm base plate corner rounding
HOLE_DIAMETER = M3_CLEARANCE  # 3.4mm — M3 clearance fit so a screw passes through freely

hole_positions = centered(VN100_200_DEV_HOLES, VN100_200_DEV_WIDTH, VN100_200_DEV_DEPTH)

base = board_mount_base(
    board_width=VN100_200_DEV_WIDTH,
    board_depth=VN100_200_DEV_DEPTH,
    hole_positions=hole_positions,
    hole_diameter=HOLE_DIAMETER,
    margin=MARGIN,
    thickness=THICKNESS,
    corner_radius=CORNER_RADIUS,
)

out = Path(__file__).parent / "exports"
out.mkdir(exist_ok=True)
export_stl(base, str(out / "part.stl"))
export_step(base, str(out / "part.step"))

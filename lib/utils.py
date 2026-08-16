"""Shared helper functions for building parts with build123d.

Import with `from lib.utils import ...` (run scripts with the repo root on
PYTHONPATH — see the cad-design skill for the exact command).
"""

from build123d import (
    BuildPart,
    BuildSketch,
    Locations,
    RectangleRounded,
    Hole,
    Box,
    Mode,
    add,
    extrude,
)


def centered(positions, width, depth):
    """Convert corner-origin hole positions (as published in datasheets,
    origin at a part's bottom-left corner) to center-origin positions
    (as build123d expects, origin at the part's center)."""
    return [(x - width / 2, y - depth / 2) for x, y in positions]


def rounded_plate(width, depth, thickness, radius=2):
    """A flat plate with rounded vertical edges, centered at the origin."""
    with BuildPart() as bp:
        with BuildSketch():
            RectangleRounded(width, depth, radius)
        extrude(amount=thickness)
    return bp.part


def add_holes(part, positions, diameter, depth):
    """Cut a hole at each (x, y) in `positions` (center-origin — see
    `centered()`) straight down through `part`."""
    with BuildPart() as bp:
        add(part)
        with Locations(list(positions)):
            Hole(radius=diameter / 2, depth=depth)
    return bp.part


def add_pockets(part, pockets, board_width, board_depth, plate_thickness):
    """Cut rectangular relief pockets into the top face of `part`, for
    components (e.g. solder joints) that protrude past a board's back
    surface and would otherwise prop the board up off the plate.

    Each pocket in `pockets` is a dict with x_min/x_max/y_min/y_max (mm,
    corner-origin against the board footprint, same convention as the raw
    positions passed to `centered()`) and `depth` (mm, cut down from the
    plate's top face). `board_width`/`board_depth` place the board's
    corner-origin footprint onto the plate's center-origin coordinates.
    """
    with BuildPart() as bp:
        add(part)
        for p in pockets:
            (x_min, y_min), (x_max, y_max) = centered(
                [(p["x_min"], p["y_min"]), (p["x_max"], p["y_max"])],
                board_width,
                board_depth,
            )
            width = x_max - x_min
            length = y_max - y_min
            cx = (x_min + x_max) / 2
            cy = (y_min + y_max) / 2
            with Locations((cx, cy, plate_thickness - p["depth"] / 2)):
                Box(width, length, p["depth"], mode=Mode.SUBTRACT)
    return bp.part

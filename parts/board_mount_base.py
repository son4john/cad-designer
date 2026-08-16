"""Generic flat mounting base for an electronics board.

Sizes a rounded-rectangle plate to a board's footprint plus a margin, and
cuts through-holes matching the board's own mounting-hole pattern so the
board can be screwed straight down onto the plate.
"""

from lib.utils import rounded_plate, add_holes, add_pockets


def board_mount_base(
    board_width,
    board_depth,
    hole_positions,
    hole_diameter,
    margin=10.0,
    thickness=4.0,
    corner_radius=4.0,
    pockets=None,
):
    """Build the base plate.

    Args:
        board_width, board_depth: board footprint (mm) the plate is sized around.
        hole_positions: hole centers (mm), center-origin — see lib.utils.centered().
        hole_diameter: through-hole diameter (mm).
        margin: border beyond the board footprint on each side (mm).
        thickness: plate thickness (mm).
        corner_radius: plate corner rounding (mm).
        pockets: optional list of relief-pocket dicts (see lib.utils.add_pockets)
            for board components (e.g. solder joints) that protrude past the
            board's back surface.
    """
    base_width = board_width + 2 * margin
    base_depth = board_depth + 2 * margin
    plate = rounded_plate(base_width, base_depth, thickness, radius=corner_radius)
    plate = add_holes(plate, hole_positions, hole_diameter, thickness)
    if pockets:
        plate = add_pockets(plate, pockets, board_width, board_depth, thickness)
    return plate

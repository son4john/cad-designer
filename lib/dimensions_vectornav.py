"""VectorNav development board outlines & mounting hole positions (mm).

Sourced from VectorNav UM002 "VN-100/200 Development Board User Manual",
Mechanical Drawings section (Rev 2). Values converted from the published
inch dimensions.
"""

# --- VN-100/200 Development Board (board 02-0007-R1) ---
VN100_200_DEV_WIDTH = 75.69  # 2.980in, includes R9.53mm (0.375in) rounded corners
VN100_200_DEV_DEPTH = 75.69
VN100_200_DEV_THICKNESS = 1.57  # 0.062in, PCB only, excludes connectors/components
VN100_200_DEV_CORNER_RADIUS = 9.53  # 0.375in

# Mounting hole centers, origin at board's bottom-left corner (mm).
# Each hole is inset 9.27mm (0.365in) from both nearest edges.
VN100_200_DEV_HOLES = [
    (9.27, 9.27),
    (9.27, 66.42),
    (66.42, 9.27),
    (66.42, 66.42),
]
VN100_200_DEV_HOLE_DIAMETER = 3.18  # 0.125in, as drawn — close to M3, see lib/dimensions_hardware.py

# NOTE: solder-joint relief pocket geometry (SMA/RS232 connector standoff
# fix) is NOT recorded here — unlike the board outline and hole pattern
# above (sourced from the datasheet), the pocket locations are user-measured
# by hand and have already been revised once. That data is one-off and
# specific to a given print attempt, so it lives directly in each
# projects/vectornav_vn100_base/vN/assembly.py instead of here — see v3 for
# the current values.

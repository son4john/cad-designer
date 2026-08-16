"""Arduino board outlines & mounting hole positions (mm).

Values are from commonly published reference dimensions. Board revisions
vary slightly — VERIFY with calipers against your actual board before
finalizing a tight-tolerance mount.
"""

# --- Arduino Uno R3 ---
UNO_WIDTH = 68.6
UNO_DEPTH = 53.4
UNO_HEIGHT = 1.6  # PCB thickness only, excludes components/headers

# Mounting hole centers, origin at board's bottom-left corner (mm)
UNO_HOLES = [
    (15.24, 2.54),
    (15.24, 50.80),
    (66.04, 35.56),
    (66.04, 7.62),
]
UNO_HOLE_DIAMETER = 3.2  # fits M3 close-fit — see lib/dimensions_hardware.py

# --- Arduino Nano ---
NANO_WIDTH = 45.0
NANO_DEPTH = 18.0
NANO_HEIGHT = 1.6
# Standard Nano has no mounting holes (header-mounted) — add here if your
# specific variant does.

"""Standard hardware dimensions (mm) — screws, standoffs, print-fit tolerances.

Sourced from published ISO metric fastener standards. Heat-set insert
dimensions vary by brand — verify against your actual inserts before
finalizing a tight-tolerance hole.
"""

# --- FDM tolerance rules of thumb (0.4mm nozzle, PLA; A1 and H2D) ---
# See printer/*.md — update these as real prints confirm/refute them.
NOZZLE_DIAMETER = 0.4
MIN_WALL_THICKNESS = NOZZLE_DIAMETER * 2  # 0.8mm, ~2 perimeters

CLEARANCE_LOOSE = 0.4  # easy slip fit, moving/removable parts
CLEARANCE_STANDARD = 0.2  # default fit for screws/pins
CLEARANCE_PRESS = 0.1  # press fit, light force to assemble

# --- ISO metric screw clearance holes (medium/free fit) ---
M2_CLEARANCE = 2.4
M2_5_CLEARANCE = 2.9
M3_CLEARANCE = 3.4
M4_CLEARANCE = 4.5

# --- ISO metric screw close-fit holes (tighter, self-tapping into plastic) ---
M2_CLOSE = 2.2
M2_5_CLOSE = 2.7
M3_CLOSE = 3.2
M4_CLOSE = 4.3

# --- Common brass heat-set insert dims (generic FDM inserts — VERIFY against yours) ---
M3_INSERT_OD = 4.0
M3_INSERT_LENGTH = 5.7
M3_INSERT_HOLE = 4.0  # pilot hole diameter to melt the insert into

# --- Standoff outer diameters (common off-the-shelf sizes) ---
M2_5_STANDOFF_OD = 5.0
M3_STANDOFF_OD = 6.0

# --- Screw thread sizes: (nominal major diameter, pitch) in mm ---
# ISO 261 coarse metric and ASME B1.1 unified; both use a 60 degree profile.
MM_PER_INCH = 25.4
THREAD_M4 = (4.0, 0.7)
THREAD_M5 = (5.0, 0.8)
THREAD_M6 = (6.0, 1.0)
THREAD_10_24 = (0.190 * MM_PER_INCH, MM_PER_INCH / 24)
THREAD_1_4_20 = (0.250 * MM_PER_INCH, MM_PER_INCH / 20)

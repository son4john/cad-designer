"""Test screws for identifying an unknown threaded hole in a tripod, v1."""

from pathlib import Path

from build123d import Compound, Pos, export_step, export_stl

from lib.dimensions_hardware import (
    THREAD_1_4_20,
    THREAD_10_24,
    THREAD_M4,
    THREAD_M5,
    THREAD_M6,
)
from parts.thread_gauge import thread_gauge

SHAFT_LENGTH = 30.0  # mm, base top to tip, including the thread
THREAD_LENGTH = 10.0  # mm of thread at the tip
BASE_SIZE = 20.0  # mm square
SPACING = 26.0  # mm between gauge centers on the bed
STL_TOLERANCE = 0.01  # mm, finer than default so small threads stay smooth

# (engraved label, file name, thread)
GAUGES = [
    ("M4", "m4", THREAD_M4),
    ("10-24", "10-24", THREAD_10_24),
    ("M5", "m5", THREAD_M5),
    ("M6", "m6", THREAD_M6),
    ("1/4-20", "quarter-20", THREAD_1_4_20),
]

out = Path(__file__).parent / "exports"
out.mkdir(exist_ok=True)

placed = []
for i, (label, name, thread) in enumerate(GAUGES):
    gauge = thread_gauge(
        label,
        thread,
        shaft_length=SHAFT_LENGTH,
        thread_length=THREAD_LENGTH,
        base_size=BASE_SIZE,
    )
    export_stl(gauge, str(out / f"{name}.stl"), tolerance=STL_TOLERANCE)
    placed.append(Pos((i - (len(GAUGES) - 1) / 2) * SPACING, 0, 0) * gauge)

test_set = Compound(children=placed)
export_stl(test_set, str(out / "part.stl"), tolerance=STL_TOLERANCE)
export_step(test_set, str(out / "part.step"))

"""Labeled male test screw for identifying an unknown threaded hole.

A square base (used as the handle) with a shaft standing on it, threaded
at the tip. Right-hand, 60 degree profile (ISO metric and UNC/UNF).
"""

from math import pi, radians, tan

from build123d import (
    Align,
    Axis,
    Cylinder,
    FontStyle,
    GeomType,
    Helix,
    Plane,
    Polygon,
    Pos,
    Text,
    chamfer,
    extrude,
    fillet,
    sweep,
)

from lib.dimensions_hardware import CLEARANCE_STANDARD
from lib.utils import rounded_plate

THREAD_DEPTH_RATIO = 0.6134  # external thread depth / pitch (ISO 68-1 basis)
CREST_RATIO = 1 / 8  # flat crest width / pitch
CUT_OVERSHOOT = 0.5  # mm the groove cutter extends past the shaft surface


def thread_groove(major_diameter, pitch, z_start, z_end):
    """Helical cutter that leaves a 60 degree thread on a shaft."""
    radius = major_diameter / 2
    depth = THREAD_DEPTH_RATIO * pitch
    half_outer = pitch * (1 - CREST_RATIO) / 2
    half_root = half_outer - depth * tan(radians(30))
    # Carry the flanks slightly past the shaft surface before going straight,
    # so no cutter edge lies exactly on the surface.
    past = pitch / 20
    half_past = half_outer + past * tan(radians(30))
    path = Pos(0, 0, z_start) * Helix(pitch, z_end - z_start, radius)
    # Drawn in the XZ plane at the helix start: local x = radial, y = axial.
    profile = Plane(origin=(radius, 0, z_start), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(
        (-depth, -half_root),
        (past, -half_past),
        (CUT_OVERSHOOT, -half_past),
        (CUT_OVERSHOOT, half_past),
        (past, half_past),
        (-depth, half_root),
        align=None,
    )
    return sweep(profile, path, is_frenet=True)


def threaded_rod(diameter, pitch, length):
    """Threaded rod standing on Z=0, with a 45 degree lead-in at the top.

    The groove is cut right through an over-long rod which is then trimmed.
    Ending the groove inside the shaft makes the boolean silently cut
    nothing for some sizes, while still reporting a valid solid.
    """
    base_align = (Align.CENTER, Align.CENTER, Align.MIN)
    radius = diameter / 2
    depth = THREAD_DEPTH_RATIO * pitch
    blank = Pos(0, 0, -3 * pitch) * Cylinder(radius, length + 6 * pitch, align=base_align)
    cut = blank - thread_groove(diameter, pitch, -1.5 * pitch, length + 1.5 * pitch)
    rod = cut & Cylinder(radius + 1, length, align=base_align)

    # Guard against a failed boolean: compare with the calculated volume.
    crest = pitch * CREST_RATIO
    ridge_area = depth * (crest + depth * tan(radians(30)))
    expected = (
        pi * (radius - depth) ** 2 * length
        + ridge_area * 2 * pi * (radius - depth / 2) * length / pitch
    )
    if abs(rod.volume / expected - 1) > 0.03:
        raise RuntimeError(f"thread cut failed: {rod.volume:.1f} mm^3, expected ~{expected:.1f}")

    trim = Cylinder(radius + 1, length, align=base_align)
    return rod & chamfer(trim.edges().sort_by(Axis.Z)[-1], depth + 1)


def thread_gauge(
    label,
    thread,
    shaft_length=30.0,
    thread_length=10.0,
    base_size=20.0,
    base_thickness=4.0,
    base_corner_radius=2.0,
    shaft_fillet=1.0,
    clearance=CLEARANCE_STANDARD,
    label_size=4.5,
    label_depth=0.6,
):
    """Build one gauge, base on Z=0.

    Args:
        label: text engraved in the base.
        thread: (nominal major diameter, pitch) in mm.
        shaft_length: base top to tip, including the thread.
        thread_length: threaded length at the tip.
        clearance: taken off the thread diameter so it fits its real size.
    """
    nominal, pitch = thread
    diameter = nominal - clearance
    shank_length = shaft_length - thread_length

    body = rounded_plate(base_size, base_size, base_thickness, base_corner_radius)
    shaft = Pos(0, 0, base_thickness) * Cylinder(
        diameter / 2, shank_length, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    body = body + shaft
    root = [
        e
        for e in body.edges().filter_by(GeomType.CIRCLE)
        if abs(e.center().Z - base_thickness) < 1e-3 and abs(e.radius - diameter / 2) < 1e-3
    ]
    body = fillet(root, shaft_fillet)

    body = body + Pos(0, 0, base_thickness + shank_length) * threaded_rod(
        diameter, pitch, thread_length
    )

    label_y = -(base_size / 2 + diameter / 2 + shaft_fillet) / 2
    text = Pos(0, label_y, base_thickness) * Text(label, label_size, font_style=FontStyle.BOLD)
    return body - extrude(text, amount=-label_depth)

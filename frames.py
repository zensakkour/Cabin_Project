from config import COL_OPENINGS
from geometry import cube
from layout import closed_x_max, closed_y_min
from openings import *


def build_window_door_frames(mats):
    dark = mats["dark"]
    glass = mats["glass"]
    screw = mats["screw"]

    cube(
        "window left structural jamb",
        (window_x1, closed_y_min - 0.090, (window_z1 + window_z2) / 2),
        (0.08, 0.08, window_h + 0.20),
        dark,
        COL_OPENINGS,
    )
    cube(
        "window right structural jamb",
        (window_x2, closed_y_min - 0.090, (window_z1 + window_z2) / 2),
        (0.08, 0.08, window_h + 0.20),
        dark,
        COL_OPENINGS,
    )
    cube(
        "window structural sill",
        (0, closed_y_min - 0.090, window_z1),
        (window_w + 0.35, 0.09, 0.08),
        dark,
        COL_OPENINGS,
    )
    cube(
        "window structural lintel",
        (0, closed_y_min - 0.090, window_z2),
        (window_w + 0.35, 0.09, 0.08),
        dark,
        COL_OPENINGS,
    )
    cube(
        "window glass",
        (0, closed_y_min - 0.115, window_z),
        (window_w, 0.025, window_h),
        glass,
        COL_OPENINGS,
    )

    cube(
        "door left jamb",
        (closed_x_max + 0.090, door_y1, (door_z1 + door_z2) / 2),
        (0.08, 0.08, door_h),
        dark,
        COL_OPENINGS,
    )
    cube(
        "door right jamb",
        (closed_x_max + 0.090, door_y2, (door_z1 + door_z2) / 2),
        (0.08, 0.08, door_h),
        dark,
        COL_OPENINGS,
    )
    cube(
        "door lintel",
        (closed_x_max + 0.090, door_y_center, door_z2),
        (0.08, door_w + 0.28, 0.09),
        dark,
        COL_OPENINGS,
    )
    cube(
        "door panel",
        (closed_x_max + 0.120, door_y_center, door_z1 + door_h / 2),
        (0.045, door_w, door_h),
        dark,
        COL_OPENINGS,
    )
    cube(
        "door handle",
        (closed_x_max + 0.155, door_y_center - 0.22, door_z1 + 1.05),
        (0.035, 0.08, 0.035),
        screw,
        COL_OPENINGS,
    )

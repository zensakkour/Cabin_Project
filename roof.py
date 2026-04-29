from config import *
from geometry import cube
from layout import *


def build_roof(mats):
    z_roof = z_wall_max + 0.22
    roof_mat = mats["roof"]

    cube(
        "closed cabin roof panel",
        ((closed_x_min + closed_x_max) / 2, (closed_y_min + closed_y_max) / 2, z_roof),
        (CLOSED_WIDTH + 2 * ROOF_OVERHANG, CLOSED_LENGTH + 2 * ROOF_OVERHANG, ROOF_THICKNESS),
        roof_mat,
        COL_ROOF,
    )

    cube(
        "open double cell roof panel",
        ((open_x_min + open_x_max) / 2, (open_y_min + open_y_max) / 2, z_roof),
        (OPEN_WIDTH + 2 * ROOF_OVERHANG, OPEN_LENGTH + 2 * ROOF_OVERHANG, ROOF_THICKNESS),
        roof_mat,
        COL_ROOF,
    )

    cube(
        "L side roof panel",
        ((l_x_min + l_x_max) / 2, (l_y_min + l_y_max) / 2, z_roof),
        (L_ARM_WIDTH + 2 * ROOF_OVERHANG, L_ARM_LENGTH + 2 * ROOF_OVERHANG, ROOF_THICKNESS),
        roof_mat,
        COL_ROOF,
    )

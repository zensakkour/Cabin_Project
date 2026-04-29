from config import COL_FOUNDATIONS
from geometry import cube
from layout import *


def build_foundations(mats):
    concrete = mats["concrete"]

    cube(
        "existing full concrete slab under closed cabin",
        ((closed_x_min + closed_x_max) / 2, (closed_y_min + closed_y_max) / 2, -0.12),
        (CLOSED_WIDTH + 0.25, CLOSED_LENGTH + 0.25, 0.24),
        concrete,
        COL_FOUNDATIONS,
    )

    def footing(name, x, y):
        cube(name, (x, y, -0.12), (0.42, 0.42, 0.24), concrete, COL_FOUNDATIONS)

    for i, (x, y) in enumerate([
        (open_x_min, open_y_min),
        (open_x_min, open_y_max),
        (open_x_max, open_y_min),
        (open_x_max, open_y_max),
        ((open_x_min + open_x_max) / 2, open_y_min),
        ((open_x_min + open_x_max) / 2, open_y_max),
        (l_x_min, l_y_min),
        (l_x_max, l_y_min),
    ]):
        footing(f"isolated concrete footing {i+1}", x, y)

import math
from geometry import label
from layout import *


def build_labels(mats):
    label_mat = mats["label"]
    label("WALL 1", (0, closed_y_min - 0.25, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, 0))
    label("WALL 2", (closed_x_max + 0.25, 0, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(-90)))
    label("WALL 3", (0, closed_y_max + 0.25, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(180)))
    label("WALL 4", (closed_x_min - 0.25, 0, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(90)))
    label("WALL 5", (open_x_min - 0.25, (open_y_min + open_y_max) / 2, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(90)))
    label("WALL 6", ((open_x_min + open_x_max) / 2, open_y_max + 0.25, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(180)))
    label("WALL 7", (l_x_min - 0.25, (l_y_min + l_y_max) / 2, z_floor + 1.55), label_mat, rot=(math.radians(90), 0, math.radians(90)))
    label("WALL 8 NO WALL", ((l_x_min + l_x_max) / 2, l_y_min - 0.25, z_floor + 1.10), label_mat, rot=(math.radians(90), 0, 0), size=0.18)
    label("WALL 9 NO WALL", (open_x_max + 0.18, 0, z_floor + 1.10), label_mat, rot=(math.radians(90), 0, math.radians(-90)), size=0.18)
    label("WALL 10 NO WALL", (l_x_max + 0.18, (l_y_min + l_y_max) / 2, z_floor + 1.10), label_mat, rot=(math.radians(90), 0, math.radians(-90)), size=0.18)
    label("NEW OPEN CELL", ((l_x_max + open_x_max) / 2, open_y_min - 0.25, z_floor + 1.10), label_mat, rot=(math.radians(90), 0, 0), size=0.18)

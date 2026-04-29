from config import *
from geometry import cube
from layout import *


def add_floor(area, x1, x2, y1, y2, mats, parent_collection):
    dark = mats["dark"]
    floor_mat = mats["floor"]
    screw_mat = mats["screw"]

    structure_col = parent_collection + "/Structure"
    boards_col = parent_collection + "/Boards"
    screws_col = parent_collection + "/Screws"

    joist_spacing = 0.40
    y = y1
    while y <= y2 + 0.001:
        cube(
            f"{area} joist",
            ((x1 + x2) / 2, y, JOIST_HEIGHT / 2),
            (x2 - x1, 0.05, JOIST_HEIGHT),
            dark,
            structure_col,
            parent_collection=parent_collection,
        )
        y += joist_spacing

    cube(f"{area} perimeter front", ((x1 + x2) / 2, y1, JOIST_HEIGHT / 2), (x2 - x1, 0.08, JOIST_HEIGHT), dark, structure_col, parent_collection=parent_collection)
    cube(f"{area} perimeter back", ((x1 + x2) / 2, y2, JOIST_HEIGHT / 2), (x2 - x1, 0.08, JOIST_HEIGHT), dark, structure_col, parent_collection=parent_collection)
    cube(f"{area} perimeter left", (x1, (y1 + y2) / 2, JOIST_HEIGHT / 2), (0.08, y2 - y1, JOIST_HEIGHT), dark, structure_col, parent_collection=parent_collection)
    cube(f"{area} perimeter right", (x2, (y1 + y2) / 2, JOIST_HEIGHT / 2), (0.08, y2 - y1, JOIST_HEIGHT), dark, structure_col, parent_collection=parent_collection)

    plank_w = 0.14
    x = x1
    i = 0
    while x < x2:
        w = min(plank_w, x2 - x)
        cube(
            f"{area} floor plank {i}",
            (x + w / 2, (y1 + y2) / 2, z_floor - FLOOR_THICKNESS / 2),
            (w, y2 - y1, FLOOR_THICKNESS),
            floor_mat,
            boards_col,
            parent_collection=parent_collection,
        )

        if SHOW_SCREWS:
            y = y1
            while y <= y2 + 0.001:
                cube(
                    f"{area} floor screw {i}",
                    (x + w / 2, y, z_floor + 0.004),
                    (SCREW_SIZE, SCREW_SIZE, 0.006),
                    screw_mat,
                    screws_col,
                    parent_collection=parent_collection,
                )
                y += joist_spacing

        x += plank_w + 0.01
        i += 1


def build_flooring(mats):
    if BUILD_INTERIOR_FLOORING:
        add_floor(
            "closed cabin",
            closed_x_min,
            closed_x_max,
            closed_y_min,
            closed_y_max,
            mats,
            COL_INTERIOR_FLOOR,
        )

    if BUILD_EXTERIOR_FLOORING:
        add_floor(
            "open double cell",
            open_x_min,
            open_x_max,
            open_y_min,
            open_y_max,
            mats,
            COL_EXTERIOR_FLOOR,
        )
        add_floor(
            "L side",
            l_x_min,
            l_x_max,
            l_y_min,
            l_y_max,
            mats,
            COL_EXTERIOR_FLOOR,
        )

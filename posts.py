from config import *
from geometry import cube, equal_positions
from layout import *
from openings import *


def add_post(name, x, y, base_z, mats):
    return cube(
        name,
        (x, y, base_z + WALL_HEIGHT / 2),
        (POST_SIZE, POST_SIZE, WALL_HEIGHT),
        mats["dark"],
        COL_POSTS,
    )


def compute_wall_posts():
    wall1_posts = equal_positions(closed_x_min, closed_x_max, MAX_POST_SPACING)
    wall3_posts = equal_positions(closed_x_min, closed_x_max, MAX_POST_SPACING)

    wall1_posts += [window_x1, window_x2]
    wall1_posts = sorted(set(round(p, 4) for p in wall1_posts))

    wall2_posts = [closed_y_min, door_y1, door_y2, closed_y_max]
    wall2_posts = sorted(set(round(p, 4) for p in wall2_posts))

    wall4_posts = equal_positions(closed_y_min, closed_y_max, MAX_POST_SPACING)
    wall5_posts = equal_positions(open_y_min, open_y_max, MAX_POST_SPACING)
    wall6_posts = equal_positions(open_x_min, open_x_max, MAX_POST_SPACING)
    wall7_posts = equal_positions(l_y_min, l_y_max, MAX_POST_SPACING)

    return {
        "wall1": wall1_posts,
        "wall2": wall2_posts,
        "wall3": wall3_posts,
        "wall4": wall4_posts,
        "wall5": wall5_posts,
        "wall6": wall6_posts,
        "wall7": wall7_posts,
    }


def build_posts(mats):
    posts = compute_wall_posts()

    for x in posts["wall1"]:
        add_post("WALL 1 post", x, closed_y_min, z_closed_wall_min, mats)
    for y in posts["wall2"]:
        add_post("WALL 2 post", closed_x_max, y, z_closed_wall_min, mats)
    for x in posts["wall3"]:
        add_post("WALL 3 post", x, closed_y_max, z_closed_wall_min, mats)
    for y in posts["wall4"]:
        add_post("WALL 4 post", closed_x_min, y, z_closed_wall_min, mats)
    for y in posts["wall5"]:
        add_post("WALL 5 post", open_x_min, y, z_open_wall_min, mats)
    for x in posts["wall6"]:
        add_post("WALL 6 post", x, open_y_max, z_open_wall_min, mats)
    for y in posts["wall7"]:
        add_post("WALL 7 post", l_x_min, y, z_open_wall_min, mats)

    add_post("WALL 8 left post", l_x_min, l_y_min, z_open_wall_min, mats)
    add_post("WALL 8 right post", l_x_max, l_y_min, z_open_wall_min, mats)

    for y in [open_y_min, open_y_max]:
        add_post("middle open cell post", l_x_max, y, z_open_wall_min, mats)

    return posts

import math
from geometry import label
from layout import *
from posts import compute_wall_posts
from config import COL_LABELS, SHOW_POST_NUMBERS


WALL_LABEL_COLLECTION = "Debug_Wall_Numbers"
COLUMN_LABEL_COLLECTION = "Debug_Column_Numbers"


def outside_label(text, loc, rot_z_deg, material, size, collection_name):
    return label(
        text,
        loc,
        material,
        rot=(math.radians(90), 0, math.radians(rot_z_deg)),
        size=size,
        collection=collection_name,
        parent_collection=COL_LABELS,
    )


def build_post_labels(mats):
    if not SHOW_POST_NUMBERS:
        return

    label_mat = mats["label"]
    post_positions = []
    posts = compute_wall_posts()

    post_positions += [(x, closed_y_min) for x in posts["wall1"]]
    post_positions += [(closed_x_max, y) for y in posts["wall2"]]
    post_positions += [(x, closed_y_max) for x in posts["wall3"]]
    post_positions += [(closed_x_min, y) for y in posts["wall4"]]
    post_positions += [(open_x_min, y) for y in posts["wall5"]]
    post_positions += [(x, open_y_max) for x in posts["wall6"]]
    post_positions += [(l_x_min, y) for y in posts["wall7"]]
    post_positions += [
        (l_x_min, l_y_min),
        (l_x_max, l_y_min),
        (l_x_max, open_y_min),
        (l_x_max, open_y_max),
    ]

    seen = set()
    numbered_posts = []
    for x, y in post_positions:
        key = (round(x, 4), round(y, 4))
        if key not in seen:
            seen.add(key)
            numbered_posts.append((x, y))

    for index, (x, y) in enumerate(numbered_posts, start=1):
        if abs(y - l_y_min) < 0.001 or abs(y - closed_y_min) < 0.001:
            outside_label(f"C{index}", (x, y - 0.18, z_wall_max + 0.26), 0, label_mat, 0.12, COLUMN_LABEL_COLLECTION)
        elif abs(y - open_y_max) < 0.001 or abs(y - closed_y_max) < 0.001:
            outside_label(f"C{index}", (x, y + 0.18, z_wall_max + 0.26), 180, label_mat, 0.12, COLUMN_LABEL_COLLECTION)
        elif abs(x - l_x_min) < 0.001 or abs(x - open_x_min) < 0.001 or abs(x - closed_x_min) < 0.001:
            outside_label(f"C{index}", (x - 0.18, y, z_wall_max + 0.26), 90, label_mat, 0.12, COLUMN_LABEL_COLLECTION)
        else:
            outside_label(f"C{index}", (x + 0.18, y, z_wall_max + 0.26), -90, label_mat, 0.12, COLUMN_LABEL_COLLECTION)


def build_labels(mats):
    label_mat = mats["label"]
    outside_label("W1", (0, closed_y_min - 0.25, z_floor + 1.55), 0, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W2", (closed_x_max + 0.25, 0, z_floor + 1.55), -90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W3", (0, closed_y_max + 0.25, z_floor + 1.55), 180, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W4", (closed_x_min - 0.25, 0, z_floor + 1.55), 90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W5", (open_x_min - 0.25, (open_y_min + open_y_max) / 2, z_floor + 1.55), 90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W6", ((open_x_min + open_x_max) / 2, open_y_max + 0.25, z_floor + 1.55), 180, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W7", (l_x_min - 0.25, (l_y_min + l_y_max) / 2, z_floor + 1.55), 90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W8", ((l_x_min + l_x_max) / 2, l_y_min - 0.25, z_floor + 1.10), 0, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W9", (open_x_max + 0.18, 0, z_floor + 1.10), -90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    outside_label("W10", (l_x_max + 0.18, (l_y_min + l_y_max) / 2, z_floor + 1.10), -90, label_mat, 0.18, WALL_LABEL_COLLECTION)
    build_post_labels(mats)

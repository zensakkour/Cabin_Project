from config import *
from geometry import cube
from layout import *
from openings import *


def split_segment_by_opening_x(segment, opening):
    a, b = segment
    ox1, ox2, oz1, oz2, z, h = opening
    if z + h <= oz1 or z >= oz2:
        return [(a, b)]
    pieces = []
    if a < ox1:
        pieces.append((a, min(b, ox1)))
    if b > ox2:
        pieces.append((max(a, ox2), b))
    return [(p, q) for p, q in pieces if q - p > 0.02]


def split_segment_by_opening_y(segment, opening):
    a, b = segment
    oy1, oy2, oz1, oz2, z, h = opening
    if z + h <= oz1 or z >= oz2:
        return [(a, b)]
    pieces = []
    if a < oy1:
        pieces.append((a, min(b, oy1)))
    if b > oy2:
        pieces.append((max(a, oy2), b))
    return [(p, q) for p, q in pieces if q - p > 0.02]


def wall_screw_front(name, x, y, z, mats):
    if not SHOW_SCREWS:
        return
    cube(name, (x, y, z), (SCREW_SIZE, 0.006, SCREW_SIZE), mats["screw"], COL_SCREWS)


def wall_screw_side(name, x, y, z, mats):
    if not SHOW_SCREWS:
        return
    cube(name, (x, y, z), (0.006, SCREW_SIZE, SCREW_SIZE), mats["screw"], COL_SCREWS)


def boards_x(name, x1, x2, y, outside_y, posts, mats, base_z, top_z, openings=[]):
    z = base_z
    row = 0
    step = BOARD_LENGTH - BOARD_OVERLAP

    while z < top_z:
        h = min(BOARD_HEIGHT, top_z - z)
        zc = z + h / 2
        start_offset = 0 if row % 2 == 0 else -step / 2
        x = x1 + start_offset
        col = 0

        while x < x2:
            a = max(x, x1)
            b = min(x + BOARD_LENGTH, x2)
            segments = [(a, b)] if b - a > 0.02 else []

            for op in openings:
                op2 = (*op, z, h)
                new_segments = []
                for seg in segments:
                    new_segments += split_segment_by_opening_x(seg, op2)
                segments = new_segments

            for a2, b2 in segments:
                cube(
                    f"{name} board row {row} col {col}",
                    ((a2 + b2) / 2, y, zc),
                    (b2 - a2, BOARD_THICKNESS, h),
                    mats["wood"],
                    COL_WALLS,
                )
                for px in posts:
                    if a2 - 0.01 <= px <= b2 + 0.01:
                        wall_screw_front(f"{name} outside screw upper", px, outside_y, z + h * 0.72, mats)
                        wall_screw_front(f"{name} outside screw lower", px, outside_y, z + h * 0.28, mats)

            x += step
            col += 1

        z += BOARD_HEIGHT + BOARD_GAP
        row += 1


def boards_y(name, x, outside_x, y1, y2, posts, mats, base_z, top_z, openings=[]):
    z = base_z
    row = 0
    step = BOARD_LENGTH - BOARD_OVERLAP

    while z < top_z:
        h = min(BOARD_HEIGHT, top_z - z)
        zc = z + h / 2
        start_offset = 0 if row % 2 == 0 else -step / 2
        y = y1 + start_offset
        col = 0

        while y < y2:
            a = max(y, y1)
            b = min(y + BOARD_LENGTH, y2)
            segments = [(a, b)] if b - a > 0.02 else []

            for op in openings:
                op2 = (*op, z, h)
                new_segments = []
                for seg in segments:
                    new_segments += split_segment_by_opening_y(seg, op2)
                segments = new_segments

            for a2, b2 in segments:
                cube(
                    f"{name} board row {row} col {col}",
                    (x, (a2 + b2) / 2, zc),
                    (BOARD_THICKNESS, b2 - a2, h),
                    mats["wood"],
                    COL_WALLS,
                )
                for py in posts:
                    if a2 - 0.01 <= py <= b2 + 0.01:
                        wall_screw_side(f"{name} outside screw upper", outside_x, py, z + h * 0.72, mats)
                        wall_screw_side(f"{name} outside screw lower", outside_x, py, z + h * 0.28, mats)

            y += step
            col += 1

        z += BOARD_HEIGHT + BOARD_GAP
        row += 1


def build_walls(mats, posts):
    if not SHOW_WALL_CLADDING:
        return

    boards_x(
        "WALL 1",
        closed_x_min,
        closed_x_max,
        closed_y_min - 0.055,
        closed_y_min - 0.080,
        posts["wall1"],
        mats,
        z_closed_wall_min,
        z_closed_wall_max,
        openings=[(window_x1, window_x2, window_z1, window_z2)],
    )

    boards_y(
        "WALL 2",
        closed_x_max + 0.055,
        closed_x_max + 0.080,
        closed_y_min,
        closed_y_max,
        posts["wall2"],
        mats,
        z_closed_wall_min,
        z_closed_wall_max,
        openings=[(door_y1, door_y2, door_z1, door_z2)],
    )

    boards_x("WALL 3", closed_x_min, closed_x_max, closed_y_max + 0.055, closed_y_max + 0.080, posts["wall3"], mats, z_closed_wall_min, z_closed_wall_max)
    boards_y("WALL 4", closed_x_min - 0.055, closed_x_min - 0.080, closed_y_min, closed_y_max, posts["wall4"], mats, z_closed_wall_min, z_closed_wall_max)
    boards_y("WALL 5", open_x_min - 0.055, open_x_min - 0.080, open_y_min, open_y_max, posts["wall5"], mats, z_open_wall_min, z_open_wall_max)
    boards_x("WALL 6", open_x_min, open_x_max, open_y_max + 0.055, open_y_max + 0.080, posts["wall6"], mats, z_open_wall_min, z_open_wall_max)
    boards_y("WALL 7", l_x_min - 0.055, l_x_min - 0.080, l_y_min, l_y_max, posts["wall7"], mats, z_open_wall_min, z_open_wall_max)


def build_plates(mats):
    def plate_x(name, x1, x2, y, base_z, top_z):
        cube(name + " bottom plate", ((x1 + x2) / 2, y, base_z + 0.025), (x2 - x1, 0.09, 0.05), mats["dark"], COL_POSTS)
        cube(name + " top plate", ((x1 + x2) / 2, y, top_z - 0.025), (x2 - x1, 0.09, 0.05), mats["dark"], COL_POSTS)

    def plate_y(name, x, y1, y2, base_z, top_z):
        cube(name + " bottom plate", (x, (y1 + y2) / 2, base_z + 0.025), (0.09, y2 - y1, 0.05), mats["dark"], COL_POSTS)
        cube(name + " top plate", (x, (y1 + y2) / 2, top_z - 0.025), (0.09, y2 - y1, 0.05), mats["dark"], COL_POSTS)

    def beam_x(name, x1, x2, y, top_z):
        cube(name, ((x1 + x2) / 2, y, top_z - TOP_FRAME_DEPTH / 2), (x2 - x1, TOP_FRAME_WIDTH, TOP_FRAME_DEPTH), mats["dark"], COL_POSTS)

    def beam_y(name, x, y1, y2, top_z):
        cube(name, (x, (y1 + y2) / 2, top_z - TOP_FRAME_DEPTH / 2), (TOP_FRAME_WIDTH, y2 - y1, TOP_FRAME_DEPTH), mats["dark"], COL_POSTS)

    plate_x("WALL 1", closed_x_min, closed_x_max, closed_y_min, z_closed_wall_min, z_closed_wall_max)
    plate_y("WALL 2", closed_x_max, closed_y_min, closed_y_max, z_closed_wall_min, z_closed_wall_max)
    plate_x("WALL 3", closed_x_min, closed_x_max, closed_y_max, z_closed_wall_min, z_closed_wall_max)
    plate_y("WALL 4", closed_x_min, closed_y_min, closed_y_max, z_closed_wall_min, z_closed_wall_max)
    plate_y("WALL 5", open_x_min, open_y_min, open_y_max, z_open_wall_min, z_open_wall_max)
    plate_x("WALL 6", open_x_min, open_x_max, open_y_max, z_open_wall_min, z_open_wall_max)
    plate_y("WALL 7", l_x_min, l_y_min, l_y_max, z_open_wall_min, z_open_wall_max)

    # Tie the freestanding exterior posts into a continuous roof-support frame.
    beam_x("open front top beam", open_x_min, open_x_max, open_y_min, z_open_wall_max)
    beam_x("open back top beam", open_x_min, open_x_max, open_y_max, z_open_wall_max)
    beam_y("open left top beam", open_x_min, open_y_min, open_y_max, z_open_wall_max)
    beam_x("L rear top beam", l_x_min, l_x_max, l_y_max, z_open_wall_max)
    beam_x("L front top beam", l_x_min, l_x_max, l_y_min, z_open_wall_max)
    beam_y("L left top beam", l_x_min, l_y_min, l_y_max, z_open_wall_max)
    beam_y("middle spine top beam", l_x_max, l_y_min, open_y_max, z_open_wall_max)

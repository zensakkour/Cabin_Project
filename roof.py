from config import *
from geometry import cube, sloped_box_x, tapered_box_x, equal_positions
from layout import *
from posts import compute_wall_posts


ROOF_GLOBAL_FRONT_Y = min(closed_y_min, open_y_min, l_y_min)
ROOF_GLOBAL_BACK_Y = max(closed_y_max, open_y_max, l_y_max)


def roof_bottom_at_y(y):
    span = ROOF_GLOBAL_BACK_Y - ROOF_GLOBAL_FRONT_Y
    if span == 0:
        return z_wall_max + ROOF_BACK_CLEARANCE
    back_bottom = z_wall_max + ROOF_BACK_CLEARANCE
    return back_bottom + ROOF_SLOPE_DROP * ((ROOF_GLOBAL_BACK_Y - y) / span)


def build_roof_panel(name, x_min, x_max, y_min, y_max, roof_mat):
    sloped_box_x(
        name,
        x_min - ROOF_OVERHANG,
        x_max + ROOF_OVERHANG,
        y_min - ROOF_OVERHANG,
        y_max + ROOF_OVERHANG,
        roof_bottom_at_y(y_min - ROOF_OVERHANG),
        roof_bottom_at_y(y_max + ROOF_OVERHANG),
        ROOF_THICKNESS,
        roof_mat,
        COL_ROOF,
    )


def build_roof_rafters(name_prefix, x_min, x_max, y_min, y_max, mats):
    dark = mats["dark"]
    x_positions = equal_positions(x_min, x_max, RAFTER_MAX_SPACING)
    for index, x in enumerate(x_positions):
        sloped_box_x(
            f"{name_prefix} rafter {index}",
            x - RAFTER_WIDTH / 2,
            x + RAFTER_WIDTH / 2,
            y_min,
            y_max,
            roof_bottom_at_y(y_min) - RAFTER_DEPTH,
            roof_bottom_at_y(y_max) - RAFTER_DEPTH,
            RAFTER_DEPTH,
            dark,
            COL_POSTS,
        )


def build_post_extension(name, x, y, base_top_z, top_z, mats):
    if top_z <= base_top_z + 0.001:
        return
    cube(
        name,
        (x, y, base_top_z + (top_z - base_top_z) / 2),
        (POST_SIZE, POST_SIZE, top_z - base_top_z),
        mats["dark"],
        COL_POSTS,
    )


def build_sloped_support_frame(mats):
    dark = mats["dark"]
    posts = compute_wall_posts()

    def support_bottom(y):
        return roof_bottom_at_y(y) - TOP_FRAME_DEPTH

    def support_center(y):
        return support_bottom(y) + TOP_FRAME_DEPTH / 2

    def beam_x(name, x1, x2, y):
        cube(
            name,
            ((x1 + x2) / 2, y, support_center(y)),
            (x2 - x1, TOP_FRAME_WIDTH, TOP_FRAME_DEPTH),
            dark,
            COL_POSTS,
        )

    def beam_y(name, x, y1, y2):
        sloped_box_x(
            name,
            x - TOP_FRAME_WIDTH / 2,
            x + TOP_FRAME_WIDTH / 2,
            y1,
            y2,
            support_bottom(y1),
            support_bottom(y2),
            TOP_FRAME_DEPTH,
            dark,
            COL_POSTS,
        )

    beam_x("closed front sloped support beam", closed_x_min, closed_x_max, closed_y_min)
    beam_x("closed back sloped support beam", closed_x_min, closed_x_max, closed_y_max)
    beam_y("closed left sloped support beam", closed_x_min, closed_y_min, closed_y_max)
    beam_y("closed right sloped support beam", closed_x_max, closed_y_min, closed_y_max)

    beam_x("open front sloped support beam", open_x_min, open_x_max, open_y_min)
    beam_x("open back sloped support beam", open_x_min, open_x_max, open_y_max)
    beam_y("open left sloped support beam", open_x_min, open_y_min, open_y_max)

    beam_x("L front sloped support beam", l_x_min, l_x_max, l_y_min)
    beam_x("L rear sloped support beam", l_x_min, l_x_max, l_y_max)
    beam_y("L left sloped support beam", l_x_min, l_y_min, l_y_max)
    beam_y("middle spine sloped support beam", l_x_max, l_y_min, open_y_max)

    for x in posts["wall1"]:
        build_post_extension("WALL 1 roof support post", x, closed_y_min, z_closed_wall_max, support_bottom(closed_y_min), mats)
    for y in posts["wall2"]:
        build_post_extension("WALL 2 roof support post", closed_x_max, y, z_closed_wall_max, support_bottom(y), mats)
    for x in posts["wall3"]:
        build_post_extension("WALL 3 roof support post", x, closed_y_max, z_closed_wall_max, support_bottom(closed_y_max), mats)
    for y in posts["wall4"]:
        build_post_extension("WALL 4 roof support post", closed_x_min, y, z_closed_wall_max, support_bottom(y), mats)
    for y in posts["wall5"]:
        build_post_extension("WALL 5 roof support post", open_x_min, y, z_open_wall_max, support_bottom(y), mats)
    for y in posts["wall7"]:
        build_post_extension("WALL 7 roof support post", l_x_min, y, z_open_wall_max, support_bottom(y), mats)
    build_post_extension("WALL 8 left roof support post", l_x_min, l_y_min, z_open_wall_max, support_bottom(l_y_min), mats)
    build_post_extension("WALL 8 right roof support post", l_x_max, l_y_min, z_open_wall_max, support_bottom(l_y_min), mats)
    build_post_extension("middle open cell front roof support post", l_x_max, open_y_min, z_open_wall_max, support_bottom(open_y_min), mats)
    build_post_extension("middle open cell back roof support post", l_x_max, open_y_max, z_open_wall_max, support_bottom(open_y_max), mats)


def build_wall_top_closures(mats):
    wood = mats["wood"]
    def closure_x(name, x1, x2, y_center, y_ref, wall_top_z):
        top_z = roof_bottom_at_y(y_ref)
        gap = top_z - wall_top_z
        if gap <= 0.001:
            return
        cube(
            name,
            ((x1 + x2) / 2, y_center, wall_top_z + gap / 2),
            (x2 - x1, ROOF_CLOSURE_THICKNESS, gap),
            wood,
            COL_WALLS,
        )

    def closure_y(name, x_center, y1, y2, wall_top_z):
        front_top = roof_bottom_at_y(y1)
        back_top = roof_bottom_at_y(y2)
        if front_top <= wall_top_z + 0.001 and back_top <= wall_top_z + 0.001:
            return
        tapered_box_x(
            name,
            x_center - ROOF_CLOSURE_THICKNESS / 2,
            x_center + ROOF_CLOSURE_THICKNESS / 2,
            y1,
            y2,
            wall_top_z,
            wall_top_z,
            max(front_top, wall_top_z),
            max(back_top, wall_top_z),
            wood,
            COL_WALLS,
        )

    closure_x("W1 roof closure", closed_x_min, closed_x_max, closed_y_min - 0.055, closed_y_min, z_closed_wall_max)
    closure_y("W2 roof closure", closed_x_max + 0.055, closed_y_min, closed_y_max, z_closed_wall_max)
    closure_x("W3 roof closure", closed_x_min, closed_x_max, closed_y_max + 0.055, closed_y_max, z_closed_wall_max)
    closure_y("W4 roof closure", closed_x_min - 0.055, closed_y_min, closed_y_max, z_closed_wall_max)
    closure_y("W5 roof closure", open_x_min - 0.055, open_y_min, open_y_max, z_open_wall_max)
    closure_x("W6 roof closure", open_x_min, open_x_max, open_y_max + 0.055, open_y_max, z_open_wall_max)
    closure_y("W7 roof closure", l_x_min - 0.055, l_y_min, l_y_max, z_open_wall_max)


def build_roof(mats):
    roof_mat = mats["roof"]

    build_sloped_support_frame(mats)

    build_roof_panel("closed cabin roof panel", closed_x_min, closed_x_max, closed_y_min, closed_y_max, roof_mat)
    build_roof_rafters("closed cabin roof", closed_x_min, closed_x_max, closed_y_min, closed_y_max, mats)
    build_wall_top_closures(mats)

    build_roof_panel("open double cell roof panel", open_x_min, open_x_max, open_y_min, open_y_max, roof_mat)
    build_roof_rafters("open double cell roof", open_x_min, open_x_max, open_y_min, open_y_max, mats)

    build_roof_panel("L side roof panel", l_x_min, l_x_max, l_y_min, l_y_max, roof_mat)
    build_roof_rafters("L side roof", l_x_min, l_x_max, l_y_min, l_y_max, mats)

import importlib
import os
import sys

# Blender's Python needs this so imports work when running main.py from this folder.
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

FAST_PREVIEW_MODE = False

import config
import collections_utils
import geometry
import layout
import openings
import materials
import foundations
import flooring
import posts
import walls
import frames
import roof
import labels
import lights_camera


def reload_project_modules():
    modules = [
        config,
        collections_utils,
        geometry,
        layout,
        openings,
        materials,
        foundations,
        flooring,
        posts,
        walls,
        frames,
        roof,
        labels,
        lights_camera,
    ]
    for module in modules:
        importlib.reload(module)


def apply_preview_mode():
    config.FAST_PREVIEW_MODE = FAST_PREVIEW_MODE
    config.SHOW_SCREWS = not FAST_PREVIEW_MODE
    config.SHOW_WALL_CLADDING = not FAST_PREVIEW_MODE

    flooring.SHOW_SCREWS = config.SHOW_SCREWS
    walls.SHOW_SCREWS = config.SHOW_SCREWS
    walls.SHOW_WALL_CLADDING = config.SHOW_WALL_CLADDING


def build_model():
    reload_project_modules()
    apply_preview_mode()
    collections_utils.clean_scene()
    mats = materials.create_materials()

    foundations.build_foundations(mats)
    flooring.build_flooring(mats)
    wall_posts = posts.build_posts(mats)
    walls.build_walls(mats, wall_posts)
    frames.build_window_door_frames(mats)
    walls.build_plates(mats)
    labels.build_labels(mats)
    roof.build_roof(mats)
    lights_camera.build_lights_camera()

    print("Cabin model generated from modular project.")
    print(f"FAST_PREVIEW_MODE = {FAST_PREVIEW_MODE}")
    print(f"BUILD_INTERIOR_FLOORING = {config.BUILD_INTERIOR_FLOORING}")
    print(f"BUILD_EXTERIOR_FLOORING = {config.BUILD_EXTERIOR_FLOORING}")
    print(f"SHOW_SCREWS = {config.SHOW_SCREWS}")
    print(f"SHOW_WALL_CLADDING = {config.SHOW_WALL_CLADDING}")
    print(f"SHOW_POST_NUMBERS = {config.SHOW_POST_NUMBERS}")
    print("Exterior flooring is bundled in collection: 03_Exterior_Floor_All")


if __name__ == "__main__":
    build_model()

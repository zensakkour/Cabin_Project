import os
import sys

# Blender's Python needs this so imports work when running main.py from this folder.
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

from collections_utils import clean_scene
from materials import create_materials
from foundations import build_foundations
from flooring import build_flooring
from posts import build_posts
from walls import build_walls, build_plates
from frames import build_window_door_frames
from roof import build_roof
from labels import build_labels
from lights_camera import build_lights_camera
from config import BUILD_EXTERIOR_FLOORING, SHOW_SCREWS


def build_model():
    clean_scene()
    mats = create_materials()

    build_foundations(mats)
    build_flooring(mats)
    posts = build_posts(mats)
    build_walls(mats, posts)
    build_window_door_frames(mats)
    build_plates(mats)
    build_labels(mats)
    build_roof(mats)
    build_lights_camera()

    print("Cabin model generated from modular project.")
    print(f"BUILD_EXTERIOR_FLOORING = {BUILD_EXTERIOR_FLOORING}")
    print(f"SHOW_SCREWS = {SHOW_SCREWS}")
    print("Exterior flooring is bundled in collection: 03_Exterior_Floor_All")


if __name__ == "__main__":
    build_model()

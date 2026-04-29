import math

# =========================
# MAIN DIMENSIONS (meters)
# =========================
CLOSED_WIDTH  = 4.20
CLOSED_LENGTH = 2.40
WALL_HEIGHT   = 2.40

OPEN_MODULE = CLOSED_WIDTH / 2
OPEN_WIDTH  = OPEN_MODULE * 2
OPEN_LENGTH = 2.40

L_ARM_WIDTH  = OPEN_MODULE
L_ARM_LENGTH = 2.40

JOIST_HEIGHT = 0.16
FLOOR_THICKNESS = 0.08

POST_SIZE = 0.12
MAX_POST_SPACING = 1.40

BOARD_LENGTH = 2.05
BOARD_HEIGHT = 0.13
BOARD_THICKNESS = 0.022
BOARD_OVERLAP = 0.25
BOARD_GAP = 0.005

SCREW_SIZE = 0.025

ROOF_THICKNESS = 0.08
ROOF_OVERHANG = 0.20

# =========================
# VISIBILITY / BUILD FLAGS
# =========================
# Turn this to False if you want no exterior flooring at all.
BUILD_EXTERIOR_FLOORING = True

# Turn this to False if screws make Blender too slow while designing.
SHOW_SCREWS = True

# =========================
# COLLECTION NAMES
# =========================
COL_FOUNDATIONS = "01_Foundations"
COL_INTERIOR_FLOOR = "02_Interior_Floor_All"
COL_EXTERIOR_FLOOR = "03_Exterior_Floor_All"
COL_POSTS = "04_Posts"
COL_WALLS = "05_Walls"
COL_OPENINGS = "06_Window_Door_Frames"
COL_ROOF = "07_Roof"
COL_SCREWS = "08_Screws"
COL_LABELS = "09_Labels"
COL_LIGHTS_CAMERA = "10_Lights_Camera"
COL_OTHER = "99_Other"

# Collections deleted before each full rebuild.
GENERATED_COLLECTION_PREFIXES = (
    "01_Foundations",
    "02_Interior_Floor_All",
    "03_Exterior_Floor_All",
    "04_Posts",
    "05_Walls",
    "06_Window_Door_Frames",
    "07_Roof",
    "08_Screws",
    "09_Labels",
    "10_Lights_Camera",
    "99_Other",
)

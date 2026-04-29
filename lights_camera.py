import bpy
import math
from collections_utils import move_to_collection
from config import COL_LIGHTS_CAMERA


def build_lights_camera():
    bpy.ops.object.light_add(type="SUN", location=(4, -6, 7))
    sun = bpy.context.object
    sun.name = "Sun"
    sun.data.energy = 3
    move_to_collection(sun, COL_LIGHTS_CAMERA)

    bpy.ops.object.camera_add(
        location=(6.5, -7.0, 4.5),
        rotation=(math.radians(60), 0, math.radians(38)),
    )
    camera = bpy.context.object
    bpy.context.scene.camera = camera
    move_to_collection(camera, COL_LIGHTS_CAMERA)

    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0

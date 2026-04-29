import bpy
import math
from collections_utils import move_to_collection
from config import COL_OTHER, COL_LABELS


def cube(name, loc, dim, material, collection=COL_OTHER, parent_collection=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dim
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    move_to_collection(obj, collection, parent=parent_collection)
    return obj


def label(text, loc, material, rot=(math.radians(90), 0, 0), size=0.22):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = "LABEL_" + text
    obj.data.body = text
    obj.data.size = size
    obj.data.align_x = "CENTER"
    obj.data.align_y = "CENTER"
    obj.data.materials.append(material)
    move_to_collection(obj, COL_LABELS)
    return obj


def equal_positions(a, b, max_spacing):
    length = b - a
    n = max(1, math.ceil(length / max_spacing))
    step = length / n
    return [a + i * step for i in range(n + 1)]

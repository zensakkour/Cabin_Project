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


def tapered_box_x(
    name,
    x1,
    x2,
    y1,
    y2,
    z_front_bottom,
    z_back_bottom,
    z_front_top,
    z_back_top,
    material,
    collection=COL_OTHER,
    parent_collection=None,
):
    mesh = bpy.data.meshes.new(name + "_mesh")
    verts = [
        (x1, y1, z_front_bottom),
        (x2, y1, z_front_bottom),
        (x2, y2, z_back_bottom),
        (x1, y2, z_back_bottom),
        (x1, y1, z_front_top),
        (x2, y1, z_front_top),
        (x2, y2, z_back_top),
        (x1, y2, z_back_top),
    ]
    faces = [
        (0, 3, 2, 1),
        (4, 5, 6, 7),
        (0, 1, 5, 4),
        (3, 7, 6, 2),
        (0, 4, 7, 3),
        (1, 2, 6, 5),
    ]
    mesh.from_pydata(verts, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(material)
    move_to_collection(obj, collection, parent=parent_collection)
    return obj


def sloped_box_x(
    name,
    x1,
    x2,
    y1,
    y2,
    z_front_bottom,
    z_back_bottom,
    thickness,
    material,
    collection=COL_OTHER,
    parent_collection=None,
):
    return tapered_box_x(
        name,
        x1,
        x2,
        y1,
        y2,
        z_front_bottom,
        z_back_bottom,
        z_front_bottom + thickness,
        z_back_bottom + thickness,
        material,
        collection,
        parent_collection,
    )


def label(text, loc, material, rot=(math.radians(90), 0, 0), size=0.22, collection=COL_LABELS, parent_collection=None):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = "LABEL_" + text
    obj.data.body = text
    obj.data.size = size
    obj.data.align_x = "CENTER"
    obj.data.align_y = "CENTER"
    obj.data.materials.append(material)
    move_to_collection(obj, collection, parent=parent_collection)
    return obj


def equal_positions(a, b, max_spacing):
    length = b - a
    n = max(1, math.ceil(length / max_spacing))
    step = length / n
    return [a + i * step for i in range(n + 1)]

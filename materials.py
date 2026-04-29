import bpy

MATERIALS = {}


def mat(name, color):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
    MATERIALS[name] = m
    return m


def create_materials():
    return {
        "wood": mat("horizontal cladding boards", (0.60, 0.40, 0.20, 1)),
        "dark": mat("structural posts and frames", (0.28, 0.16, 0.07, 1)),
        "floor": mat("floor decking", (0.50, 0.31, 0.13, 1)),
        "roof": mat("roof panels", (0.08, 0.08, 0.075, 1)),
        "glass": mat("glass", (0.65, 0.85, 1.0, 0.35)),
        "concrete": mat("concrete", (0.48, 0.48, 0.45, 1)),
        "screw": mat("black screw heads", (0.01, 0.01, 0.01, 1)),
        "label": mat("black labels", (0.01, 0.01, 0.01, 1)),
    }

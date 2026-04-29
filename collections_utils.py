import bpy
from config import GENERATED_COLLECTION_PREFIXES

COLLECTIONS = {}


def get_collection(name, parent=None):
    if name in bpy.data.collections:
        col = bpy.data.collections[name]
    else:
        col = bpy.data.collections.new(name)

    if parent is None:
        if col.name not in bpy.context.scene.collection.children:
            try:
                bpy.context.scene.collection.children.link(col)
            except RuntimeError:
                pass
    else:
        parent_col = get_collection(parent)
        try:
            parent_col.children.link(col)
        except RuntimeError:
            pass

    COLLECTIONS[name] = col
    return col


def move_to_collection(obj, collection_name, parent=None):
    col = get_collection(collection_name, parent=parent)
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def delete_generated_collections():
    for col in list(bpy.data.collections):
        if col.name.startswith(GENERATED_COLLECTION_PREFIXES):
            bpy.data.collections.remove(col)
    COLLECTIONS.clear()


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()
    delete_generated_collections()

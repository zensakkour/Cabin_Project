# Cabin Blender Project

This is a modular Blender Python project for the cabin model.

## How to run

1. Open Blender.
2. Go to **Scripting**.
3. Open `main.py` from this folder.
4. Click **Run Script**.

## Important configuration

Open `config.py` to change flags:

```python
BUILD_EXTERIOR_FLOORING = True
SHOW_SCREWS = True
```

Set:

```python
BUILD_EXTERIOR_FLOORING = False
```

if you want to generate the model with no exterior flooring.

## Exterior flooring collection

Exterior flooring is bundled under:

```text
03_Exterior_Floor_All
```

Inside it are subcollections:

```text
03_Exterior_Floor_All/Structure
03_Exterior_Floor_All/Boards
03_Exterior_Floor_All/Screws
```

So if you hide or delete `03_Exterior_Floor_All`, the exterior joists, boards, and screws disappear together.

Interior flooring is bundled separately under:

```text
02_Interior_Floor_All
```

## Main generated collections

```text
01_Foundations
02_Interior_Floor_All
03_Exterior_Floor_All
04_Posts
05_Walls
06_Window_Door_Frames
07_Roof
08_Screws
09_Labels
10_Lights_Camera
```

## Notes

- `main.py` is the only file you need to run.
- Edit dimensions in `config.py`.
- Edit walls in `walls.py`.
- Edit flooring in `flooring.py`.
- Edit roof in `roof.py`.

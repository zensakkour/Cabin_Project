# AZURE.md — Cabin Blender Project Specification

## Purpose
This file defines the rules, structure, and constraints of the cabin modeling project.
It must be followed by any code modification (Codex or human) to ensure consistency.

---

## GLOBAL PRINCIPLES

- The model is **construction-oriented**, not decorative.
- Every element must represent something buildable:
  - posts
  - beams
  - horizontal boards
  - screws
  - concrete supports
- No floating geometry unless explicitly intended.

---

## DIMENSIONS

- Closed cabin: 4.20m (width) x 2.40m (depth)
- Wall height: 2.40m
- Open module = CLOSED_WIDTH / 2
- Open area = multiple modules (modular extension)
- L wing extends from the far-left open module

---

## STRUCTURE OVERVIEW

### 1. Closed Cabin
- Fully enclosed (4 walls)
- Sits on full concrete slab
- Wall 1: window
- Wall 2: door
- Walls 3 & 4: standard walls

### 2. Open Exterior Area
- Built from modular cells
- Sits on isolated concrete footings
- No full slab
- Can be extended by adding modules

### 3. L-Shaped Wing
- Starts at far-left open module
- Extends forward
- Partially open (posts only on some sides)

---

## WALL RULES

- Walls are made of **horizontal boards**
- Boards must:
  - overlap slightly
  - be evenly spaced
  - attach to posts
- No vertical planks allowed

### Posts
- Must be evenly spaced
- Maximum spacing constraint applies
- Always aligned and structural

### Openings
- Windows and doors must have:
  - vertical jambs
  - horizontal lintel
- No floating openings

---

## FLOORING

### Interior Flooring
Collections:
- 02A_Interior_Floor_Structure
- 03A_Interior_Floor_Boards

### Exterior Flooring
Collections:
- 02B_Exterior_Floor_Structure
- 03B_Exterior_Floor_Boards

Rules:
- Exterior flooring must be **fully removable**
- Removing it must NOT affect:
  - posts
  - walls
  - interior floor

---

## SCREWS

Collection:
- 08_Screws

Rules:
- Screws must exist:
  - at board/post intersections
  - on flooring
- Exterior flooring screws must belong ONLY to exterior collections logic

---

## ROOF

Collection:
- 07_Roof

Rules:
- Roof must cover each section independently
- Slight offset above walls is allowed (realistic placement)
- No floating excessive gaps

---

## COLLECTION STRUCTURE (MANDATORY)

- 01_Foundations
- 02A_Interior_Floor_Structure
- 03A_Interior_Floor_Boards
- 02B_Exterior_Floor_Structure
- 03B_Exterior_Floor_Boards
- 04_Posts
- 05_Walls
- 06_Window_Door_Frames
- 07_Roof
- 08_Screws
- 09_Labels
- 10_Lights_Camera

Do NOT merge or rename these.

---

## MODULARITY RULES

- Adding space must:
  - add modules
  - NOT stretch geometry
- L wing must shift when modules are added
- Never distort existing proportions

---

## FOR CODE MODIFICATIONS

When editing code:
- Do NOT break collection separation
- Do NOT merge interior/exterior elements
- Respect board logic (horizontal, overlapping)
- Keep structural realism

---

## FINAL GOAL

- Model must remain:
  - realistic
  - modular
  - editable
  - physically plausible

Any modification must preserve these properties.

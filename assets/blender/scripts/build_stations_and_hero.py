"""Build the 7 redesigned Night Market Tycoon stations, furniture, and Hero props.

Outputs:
  - assets/blender/<subdir>/<Asset>.blend
  - assets/blender/exports/<Asset>.fbx          (global_scale=0.01, USF=1.0, exact 1:1 stud)
  - assets/blender/exports/glb/<Asset>.glb      (roblox-3d-model native GLB)
  - assets/blender/exports/textures/<Asset>_{color,normal,roughness}.png
  - assets/blender/previews/<Asset>_{Front,Back,3Q,...}.png

Run:
  blender --background --python build_stations_and_hero.py [-- --only Name1,Name2]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import bpy
from mathutils import Euler, Matrix, Vector
import nmt_common as nc


# ---------------------------------------------------------------------------
# 1. NMT_SateMalam_Grill (7.20 x 3.00 x 2.80 Roblox studs, <= 3000 tris)
# ---------------------------------------------------------------------------
def build_sate_malam_grill():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_SateMalam_Grill", mats)

    # Legs with flared brass foot shoes (cart footprint fits cleanly inside 7.20 x 2.80)
    leg_xs = (-3.12, 3.12)
    leg_ys = (-1.02, 1.02)
    for lx in leg_xs:
        for ly in leg_ys:
            # Dark iron/brass shoe plinth (bottom Z = 0.0)
            pb.tapered_box((0.50, 0.50), (0.44, 0.44), 0.14, center_z_bot=0.0, center_xy=(lx, ly), mat="Charcoal")
            pb.box((0.46, 0.46, 0.12), (lx, ly, 0.20), mat="Gold")
            # Chamfered main leg post
            pb.box((0.36, 0.36, 1.90), (lx, ly, 1.21), mat="DarkWood_V", bevel=0.03, segments=1)
            # Upper corner brass collar bracket
            pb.box((0.41, 0.41, 0.10), (lx, ly, 1.92), mat="Gold_Dark")

    # Lower stretchers & slatted wood storage shelf (Z = 0.68..0.82)
    for ly in (-1.02, 1.02):
        pb.box((6.20, 0.18, 0.16), (0.0, ly, 0.66), mat="DarkWood_H")
    for lx in (-3.12, -1.55, 0.0, 1.55, 3.12):
        pb.box((0.16, 2.02, 0.14), (lx, 0.0, 0.66), mat="DarkWood_H")
    for i in range(6):
        sy = -0.84 + i * 0.336
        pb.box((6.06, 0.26, 0.07), (0.0, sy, 0.765), mat="LightWood_H")

    # Subtle realistic storage props on lower shelf (charcoal crate + ash scoop)
    pb.box((1.42, 1.12, 0.48), (-1.75, 0.08, 1.04), mat="DarkWood_H")
    pb.box((1.48, 1.18, 0.07), (-1.75, 0.08, 1.28), mat="LightWood_H")
    pb.box((0.64, 0.04, 0.22), (-1.75, -0.49, 1.05), mat="WarmCream")
    pb.box((0.92, 0.68, 0.32), (1.72, 0.12, 0.96), mat="Iron_Matte")
    pb.box((0.80, 0.56, 0.06), (1.72, 0.12, 1.13), mat="CharcoalLump")

    # Main apron skirt around upper cart frame (Z = 1.62..2.12)
    pb.box((6.56, 2.34, 0.46), (0.0, 0.0, 1.87), mat="DarkWood_H")
    # Recessed slatted wood paneling on front & back aprons
    for side_y in (-1.18, 1.18):
        pb.box((5.76, 0.06, 0.30), (0.0, side_y, 1.87), mat="LightWood_H")
        # Decorative lantern-red trim strip on apron top
        pb.box((5.96, 0.05, 0.07), (0.0, side_y + (-0.025 if side_y < 0 else 0.025), 2.02), mat="LanternRed")
    # Decorative mitered brass-framed front emblem plaque (faces -Y / Roblox -Z)
    pb.box((1.56, 0.08, 0.38), (0.0, -1.23, 1.85), mat="Gold", bevel=0.02, segments=1)
    pb.box((1.36, 0.06, 0.26), (0.0, -1.26, 1.85), mat="LanternRed_Bright")
    for rx in (-0.62, 0.62):
        for rz in (1.75, 1.95):
            pb.box((0.055, 0.04, 0.055), (rx, -1.285, rz), mat="BulbLight", rot=(0.0, math.pi * 0.25, 0.0))

    # Side push/towel bar handles (left/right ends reach exactly +/-3.60 -> width 7.20!)
    for sx in (-1, 1):
        base_x = sx * 3.30
        bar_x = sx * 3.54
        for hy in (-0.62, 0.62):
            pb.cylinder(0.055, 0.048, 0.28, (base_x + sx * 0.12, hy, 1.94), segs=8, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))
            pb.cylinder(0.085, 0.085, 0.05, (base_x, hy, 1.94), segs=8, mat="Gold", rot=(0.0, math.pi / 2, 0.0))
        pb.cylinder(0.058, 0.058, 1.48, (bar_x, 0.0, 1.94), segs=8, mat="LightWood_H", rot=(math.pi / 2, 0.0, 0.0))
        for cap_y in (-0.76, 0.76):
            pb.cylinder(0.062, 0.062, 0.05, (bar_x, cap_y, 1.94), segs=8, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))

    # Thick oiled hardwood countertop slab (Z = 2.10..2.28, full depth 2.80 -> Y = -1.40..+1.40)
    pb.box((6.92, 2.80, 0.18), (0.0, 0.0, 2.19), mat="CounterTop", bevel=0.035, segments=1)

    # Corner iron angle straps on tabletop rim
    for lx in (-3.32, 3.32):
        for ly in (-1.28, 1.28):
            pb.box((0.28, 0.24, 0.05), (lx, ly, 2.28), mat="Iron_Seasoned")

    # Heavy seasoned cast-iron firebox trough (Z = 2.28..2.88, open recessed top!)
    pb.box((6.16, 2.14, 0.34), (0.0, -0.02, 2.45), mat="Iron_Matte")
    for wy, sgn in ((-1.02, -1), (0.98, 1)):
        pb.box((6.24, 0.18, 0.56), (0.0, wy, 2.58), mat="Iron_Seasoned", bevel=0.028, segments=1)
        pb.box((6.34, 0.24, 0.08), (0.0, wy + sgn * 0.03, 2.88), mat="Charcoal")
        for vx in (-2.05, -0.95, 0.95, 2.05):
            pb.box((0.62, 0.04, 0.16), (vx, wy + sgn * 0.10, 2.56), mat="Charcoal")
            pb.box((0.50, 0.05, 0.04), (vx, wy + sgn * 0.115, 2.56), mat="Ember")
    for wx in (-3.06, 3.06):
        pb.box((0.18, 2.18, 0.58), (wx, -0.02, 2.59), mat="Iron_Seasoned", bevel=0.028, segments=1)
        pb.box((0.24, 2.26, 0.08), (wx, -0.02, 2.88), mat="Charcoal")
    pb.box((0.28, 2.16, 0.58), (0.0, -0.02, 2.59), mat="Iron_Seasoned")
    pb.box((0.36, 2.20, 0.09), (0.0, -0.02, 2.91), mat="Gold_Dark", bevel=0.018, segments=1)
    for rx in (-3.06, -0.10, 0.10, 3.06):
        for ry in (-1.06, 1.02):
            pb.box((0.055, 0.055, 0.036), (rx, ry, 2.92), mat="Gold", rot=(0.0, 0.0, math.pi * 0.25))

    # Raised rear splashguard / skewer-rest rail (+Y side, tops out at exact Z = 3.000!)
    pb.box((6.24, 0.14, 0.12), (0.0, 1.04, 2.94), mat="Charcoal")
    pb.box((6.28, 0.08, 0.05), (0.0, 1.04, 2.975), mat="Gold")

    # Organic ash bed + sculpted dark charcoal lumps + glowing ember nuggets (2 bays)
    rng = random.Random(42)
    for bay_x in (-1.53, 1.53):
        pb.box((2.76, 1.78, 0.10), (bay_x, -0.02, 2.66), mat="AshBed")
        pb.box((2.50, 1.48, 0.06), (bay_x, -0.02, 2.71), mat="Ember")
        for k in range(10):
            ox = bay_x + rng.uniform(-1.14, 1.14)
            oy = -0.02 + rng.uniform(-0.64, 0.64)
            oz = rng.uniform(2.725, 2.775)
            rad = (rng.uniform(0.15, 0.26), rng.uniform(0.13, 0.22), rng.uniform(0.055, 0.085))
            is_hot = k % 4 == 0
            is_warm = k % 3 == 1
            mk = "EmberHot" if is_hot else ("Ember" if is_warm else "CharcoalLump")
            pb.sphere(rad, (ox, oy, oz), u_segs=5, v_segs=3, mat=mk, rot=(0.0, 0.0, rng.uniform(0, 6.28)), noise_amp=0.22, seed=k + 10, smooth=False)

    # Crisp round-profiled steel grate bars (top sits RIGHT at Z = 2.920!)
    # 2 bays x 6 longitudinal bars spanning cleanly over the ember beds
    for bay_x in (-1.53, 1.53):
        for i in range(6):
            gy = -0.78 + i * 0.305
            pb.cylinder(0.032, 0.032, 2.92, (bay_x, gy, 2.888), segs=6, mat="Iron_Seasoned", rot=(0.0, math.pi / 2, 0.0), smooth=True)
        # Cross support tie bars tucked slightly under main grate bars
        for cx in (bay_x - 0.85, bay_x + 0.85):
            pb.cylinder(0.024, 0.024, 1.84, (cx, -0.02, 2.848), segs=6, mat="Charcoal", rot=(math.pi / 2, 0.0, 0.0), smooth=True)

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.38, ao_distance=0.9, ao_samples=20)
    meta = nc.save_and_export("NMT_SateMalam_Grill", "sate_malam", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_SateMalam_Grill", [ob])
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_WokApiMalam_Stove (5.00 x 3.00 x 3.24 Roblox studs, <= 3000 tris)
# ---------------------------------------------------------------------------
def build_wok_stove():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_WokApiMalam_Stove", mats)

    # Foot shoes & sturdy corner cabinet posts (width 5.00, depth 3.24: Y = -1.62..+1.62)
    for lx in (-2.24, 2.24):
        for ly in (-1.34, 1.34):
            pb.tapered_box((0.46, 0.46), (0.40, 0.40), 0.14, center_z_bot=0.0, center_xy=(lx, ly), mat="Charcoal")
            pb.box((0.42, 0.42, 0.11), (lx, ly, 0.195), mat="Gold")
            pb.box((0.34, 0.34, 2.16), (lx, ly, 1.33), mat="DarkWood_V", bevel=0.028, segments=1)

    pb.box((4.40, 2.66, 0.12), (0.0, 0.0, 0.56), mat="LightWood_H")
    pb.box((4.34, 2.60, 1.66), (0.0, 0.02, 1.44), mat="DarkWood_V")

    for dx in (-1.04, 1.04):
        pb.box((1.92, 0.07, 1.18), (dx, -1.29, 1.24), mat="LightWood_V")
        pb.box((1.62, 0.06, 0.88), (dx, -1.32, 1.24), mat="DarkWood_H")
        pull_x = dx + (0.58 if dx < 0 else -0.58)
        pb.box((0.10, 0.08, 0.24), (pull_x, -1.36, 1.32), mat="Gold")
    pb.box((4.20, 0.06, 0.11), (0.0, -1.30, 1.94), mat="LanternRed")
    pb.box((4.12, 0.06, 1.32), (0.0, 1.33, 1.34), mat="LightWood_V")
    for sx in (-1.2, 0.0, 1.2):
        pb.box((0.10, 0.08, 1.34), (sx, 1.35, 1.34), mat="DarkWood_V")

    for sgn in (-1, 1):
        for hy in (-0.72, 0.72):
            pb.cylinder(0.06, 0.06, 0.18, (sgn * 2.34, hy, 1.88), segs=8, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))
        pb.cylinder(0.052, 0.052, 1.62, (sgn * 2.448, 0.0, 1.88), segs=8, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))

    pb.box((4.88, 3.16, 0.24), (0.0, 0.0, 2.39), mat="Iron_Seasoned", bevel=0.032, segments=1)
    pb.box((4.94, 0.14, 0.10), (0.0, -1.55, 2.52), mat="Charcoal")
    pb.box((4.94, 0.08, 0.045), (0.0, -1.56, 2.58), mat="Gold_Dark")
    for sgn in (-1, 1):
        pb.box((0.14, 3.20, 0.12), (sgn * 2.41, 0.0, 2.53), mat="Charcoal")
        pb.box((0.08, 3.14, 0.045), (sgn * 2.42, 0.0, 2.60), mat="Gold_Dark")

    pb.box((4.48, 0.22, 0.34), (0.0, -1.42, 2.13), mat="Iron_Matte", rot=(0.24, 0.0, 0.0))
    for kx in (-1.25, 1.25):
        pb.cylinder(0.19, 0.20, 0.06, (kx, -1.54, 2.12), segs=12, mat="Charcoal", rot=(math.pi / 2 + 0.24, 0.0, 0.0))
        pb.cylinder(0.14, 0.14, 0.05, (kx, -1.57, 2.11), segs=12, mat="Gold_Dark", rot=(math.pi / 2 + 0.24, 0.0, 0.0))
        pb.cylinder(0.065, 0.065, 0.08, (kx, -1.56, 2.11), segs=10, mat="Gold", rot=(math.pi / 2 + 0.24, 0.0, 0.0))
        pb.box((0.28, 0.068, 0.072), (kx, -1.585, 2.10), mat="LanternRed_Bright", rot=(0.24, 0.0, 0.0))
    pb.cylinder(0.12, 0.12, 0.06, (0.0, -1.54, 2.12), segs=12, mat="Gold", rot=(math.pi / 2 + 0.24, 0.0, 0.0))
    pb.cylinder(0.095, 0.095, 0.05, (0.0, -1.56, 2.11), segs=12, mat="WarmCream", rot=(math.pi / 2 + 0.24, 0.0, 0.0))
    pb.box((0.02, 0.02, 0.08), (0.0, -1.588, 2.12), mat="LanternRed")

    pb.box((4.94, 0.18, 0.44), (0.0, 1.53, 2.74), mat="Iron_Seasoned")
    pb.box((4.96, 0.22, 0.08), (0.0, 1.51, 2.96), mat="Gold")
    pb.box((4.86, 0.06, 0.10), (0.0, 1.44, 2.80), mat="LanternRed")
    pb.cylinder(0.036, 0.036, 4.20, (0.0, 1.38, 2.86), segs=6, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))
    for rx in (-1.95, 0.0, 1.95):
        pb.cylinder(0.04, 0.04, 0.10, (rx, 1.43, 2.86), segs=6, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))

    pb.box((0.46, 1.54, 0.08), (0.0, -0.10, 2.55), mat="LightWood_H")
    pb.box((0.36, 0.46, 0.09), (0.0, 0.36, 2.60), mat="Iron_Matte")
    pb.cylinder(0.09, 0.09, 0.05, (0.0, 0.36, 2.65), segs=10, mat="Gold_Dark")

    ring_prof = [
        (1.06, 2.50),
        (1.05, 2.64),
        (0.96, 2.78),
        (0.86, 2.83),
        (0.75, 2.76),
        (0.68, 2.52),
        (0.02, 2.50),
    ]
    for bx in (-1.25, 1.25):
        pb.lathe(ring_prof, segs=20, center=(bx, -0.12, 0.0), mat="Charcoal", smooth=True)
        pb.torus(0.46, 0.085, major_segs=18, minor_segs=6, center=(bx, -0.12, 2.63), mat="Ember", smooth=True)
        pb.lathe([(0.34, 2.52), (0.34, 2.63), (0.20, 2.70), (0.02, 2.71)], segs=14, center=(bx, -0.12, 0.0), mat="Iron_Matte", smooth=True)
        pb.sphere((0.15, 0.15, 0.06), (bx, -0.12, 2.72), u_segs=8, v_segs=4, mat="EmberHot", smooth=True)
        for ci in range(6):
            ang = ci * (math.pi / 3.0) + math.pi / 6.0
            cx = bx + math.cos(ang) * 0.87
            cy = -0.12 + math.sin(ang) * 0.87
            pb.box((0.20, 0.13, 0.12), (cx, cy, 2.80), mat="Gold_Dark", rot=(0.0, 0.0, ang))
        pb.cylinder(0.032, 0.032, 0.42, (bx, -1.24, 2.55), segs=6, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.38, ao_distance=0.85, ao_samples=20)
    meta = nc.save_and_export("NMT_WokApiMalam_Stove", "wok_api_malam", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_WokApiMalam_Stove", [ob])
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_KedaiBoba_Dispenser (4.20 x 5.20 x 2.40 Roblox studs, <= 3000 tris)
# ---------------------------------------------------------------------------
def build_boba_dispenser():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_KedaiBoba_Dispenser", mats)

    # Lower cabinet body (Z = 0.0..2.84, width 4.20 max at countertop, depth 2.40 max!)
    for lx in (-1.78, 1.78):
        for ly in (-0.90, 0.90):
            pb.tapered_box((0.40, 0.40), (0.34, 0.34), 0.12, center_z_bot=0.0, center_xy=(lx, ly), mat="Charcoal")
            pb.box((0.36, 0.36, 0.10), (lx, ly, 0.17), mat="Gold")
            pb.box((0.30, 0.30, 2.60), (lx, ly, 1.52), mat="DarkWood_V")

    pb.box((3.52, 1.76, 2.52), (0.0, 0.0, 1.54), mat="DarkWood_V")
    pb.box((3.62, 1.84, 0.18), (0.0, 0.0, 0.31), mat="Charcoal")

    for i in range(7):
        sx = -1.32 + i * 0.44
        pb.box((0.32, 0.07, 1.72), (sx, -0.90, 1.32), mat="LightWood_V")
    pb.box((3.68, 0.09, 0.24), (0.0, -0.92, 2.44), mat="LanternRed")
    pb.box((3.72, 0.05, 0.05), (0.0, -0.95, 2.31), mat="Gold")
    pb.box((3.72, 0.05, 0.05), (0.0, -0.95, 2.57), mat="Gold")
    for rx in (-1.66, -0.82, 0.82, 1.66):
        pb.box((0.055, 0.04, 0.055), (rx, -0.96, 2.44), mat="Gold", rot=(0.0, math.pi * 0.25, 0.0))

    for i in range(7):
        sx = -1.32 + i * 0.44
        pb.box((0.32, 0.06, 1.86), (sx, 0.90, 1.40), mat="LightWood_V")

    for sgn in (-1, 1):
        pb.box((0.06, 0.92, 0.08), (sgn * 1.93, 0.0, 1.88), mat="Gold_Dark")
        for hy in (-0.36, 0.36):
            pb.box((0.12, 0.10, 0.10), (sgn * 1.86, hy, 1.88), mat="Gold")

    pb.box((4.20, 2.40, 0.16), (0.0, 0.0, 2.92), mat="WarmCream", bevel=0.03, segments=1)
    pb.box((4.16, 2.36, 0.045), (0.0, 0.0, 2.82), mat="Gold_Dark")

    pb.box((3.62, 0.56, 0.06), (0.0, -0.82, 3.02), mat="Iron_Matte")
    for i in range(11):
        gx = -1.50 + i * 0.30
        pb.box((0.06, 0.48, 0.035), (gx, -0.82, 3.062), mat="Charcoal")

    pb.box((3.92, 0.20, 1.86), (0.0, 0.90, 3.93), mat="DarkWood_V")
    pb.box((3.62, 0.08, 1.56), (0.0, 0.78, 3.88), mat="WarmCream")
    for sgn in (-1, 1):
        pb.box((0.18, 1.48, 1.86), (sgn * 1.87, 0.22, 3.93), mat="DarkWood_V")
        pb.box((0.10, 0.14, 1.78), (sgn * 1.88, -0.50, 3.90), mat="Gold")

    tanks = [
        (-1.15, "Drink_Lemon", "Gold"),
        (0.00,  "Drink_Boba",  "Gold_Dark"),
        (1.15,  "Drink_Berry", "LanternRed_Bright"),
    ]
    base_prof = [(0.48, 3.00), (0.48, 3.12), (0.43, 3.38), (0.45, 3.45)]
    tank_prof = [(0.41, 3.44), (0.43, 3.52), (0.43, 4.40), (0.45, 4.46)]
    lid_prof = [(0.47, 4.46), (0.47, 4.54), (0.36, 4.62), (0.12, 4.70), (0.04, 4.75)]
    for tx, liq_mat, accent_mat in tanks:
        pb.lathe(base_prof, segs=14, center=(tx, 0.08, 0.0), mat="Charcoal", smooth=True)
        pb.lathe(tank_prof, segs=16, center=(tx, 0.08, 0.0), mat=liq_mat, smooth=True)
        pb.torus(0.435, 0.020, major_segs=14, minor_segs=4, center=(tx, 0.08, 4.26), mat="Gold", smooth=True)
        pb.lathe(lid_prof, segs=14, center=(tx, 0.08, 0.0), mat="Gold", smooth=True)
        pb.box((0.085, 0.085, 0.075), (tx, 0.08, 4.77), mat=accent_mat, rot=(0.0, 0.0, math.pi * 0.25))
        pb.cylinder(0.075, 0.075, 0.14, (tx, -0.36, 3.84), segs=6, mat="Charcoal", rot=(math.pi / 2, 0.0, 0.0))
        pb.tube(
            [(tx, -0.38, 3.84), (tx, -0.76, 3.84), (tx, -0.81, 3.76)],
            [0.048, 0.046, 0.038],
            segs=6,
            mat="Gold",
            smooth=True,
        )
        pb.box((0.055, 0.06, 0.16), (tx, -0.66, 3.96), mat=accent_mat, rot=(-0.22, 0.0, 0.0))

    pb.box((4.16, 2.08, 0.24), (0.0, 0.06, 4.90), mat="DarkWood_H")
    pb.box((4.20, 2.18, 0.10), (0.0, 0.04, 5.05), mat="LanternRed")
    pb.box((4.20, 2.24, 0.10), (0.0, 0.02, 5.15), mat="Gold", bevel=0.02, segments=1)
    for vi in range(7):
        vx = -1.62 + vi * 0.54
        vm = "LanternRed_Bright" if vi % 2 == 0 else "WarmCream"
        pb.box((0.46, 0.05, 0.18), (vx, -0.99, 4.86), mat=vm)
    for tx in (-1.15, 0.0, 1.15):
        pb.cylinder(0.08, 0.09, 0.05, (tx, -0.32, 4.77), segs=6, mat="Gold_Dark")
        pb.sphere((0.065, 0.065, 0.055), (tx, -0.32, 4.73), u_segs=6, v_segs=3, mat="BulbLight")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.35, ao_distance=0.85, ao_samples=20)
    meta = nc.save_and_export("NMT_KedaiBoba_Dispenser", "kedai_boba", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_KedaiBoba_Dispenser", [ob])
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Lapak_Counter_A (8.00 x 3.00 x 3.00 Roblox studs, <= 3000 tris)
# ---------------------------------------------------------------------------
def build_lapak_counter():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_Lapak_Counter_A", mats)

    # Exact outer footprint 8.00 x 3.00 (X = -4.0..+4.0, Y = -1.50..+1.50, Z = 0.0..3.00)
    # Corner pilasters + stepped iron & brass foot shoes
    for lx in (-3.62, 3.62):
        for ly in (-1.14, 1.14):
            pb.tapered_box((0.46, 0.46), (0.40, 0.40), 0.14, center_z_bot=0.0, center_xy=(lx, ly), mat="Charcoal", bevel=0.02, segments=1)
            pb.box((0.42, 0.42, 0.12), (lx, ly, 0.20), mat="Gold", bevel=0.018, segments=1)
            pb.box((0.36, 0.36, 2.58), (lx, ly, 1.54), mat="DarkWood_V", bevel=0.03, segments=1)

    # Core structural body (recessed slightly so pilasters, molding & rear shelves read clearly)
    pb.box((7.30, 1.96, 2.54), (0.0, -0.18, 1.55), mat="DarkWood_V", bevel=0.02, segments=1)
    # Lower kickplate base plinth
    pb.box((7.56, 2.48, 0.24), (0.0, -0.02, 0.24), mat="Charcoal", bevel=0.02, segments=1)

    # Front (-Y, facing NPC customers): 9 individual beveled vertical wood slats + mitered molding
    for i in range(9):
        sx = -3.04 + i * 0.76
        mk = "LightWood_V" if i % 2 == 0 else "DarkWood_V"
        pb.box((0.58, 0.08, 1.72), (sx, -1.19, 1.32), mat=mk, bevel=0.018, segments=1)
        # Tiny top brass stud on alternating slats
        if i % 2 == 0:
            pb.sphere(0.028, (sx, -1.24, 2.08), u_segs=8, v_segs=6, mat="Gold")
    # Front horizontal dado rail + LanternRed carnival frieze + stepped Gold trim (no Z-fighting!)
    pb.box((7.54, 0.12, 0.10), (0.0, -1.22, 0.44), mat="DarkWood_H", bevel=0.015, segments=1)
    pb.box((7.58, 0.11, 0.28), (0.0, -1.22, 2.42), mat="LanternRed", bevel=0.018, segments=1)
    pb.box((7.64, 0.12, 0.065), (0.0, -1.26, 2.26), mat="Gold", bevel=0.014, segments=1)
    pb.box((7.64, 0.12, 0.065), (0.0, -1.26, 2.58), mat="Gold", bevel=0.014, segments=1)
    # Decorative corner diamond escutcheons on frieze
    for rx in (-3.28, 0.0, 3.28):
        pb.box((0.14, 0.05, 0.14), (rx, -1.29, 2.42), mat="Gold", bevel=0.012, segments=1, rot=(0.0, math.pi / 4, 0.0))

    # Side end panels with raised wooden frame panels
    for sgn in (-1, 1):
        pb.box((0.08, 1.98, 1.72), (sgn * 3.68, 0.0, 1.34), mat="LightWood_V", bevel=0.018, segments=1)
        pb.box((0.06, 1.56, 1.24), (sgn * 3.72, 0.0, 1.34), mat="DarkWood_H", bevel=0.015, segments=1)
        pb.box((0.08, 2.06, 0.24), (sgn * 3.68, 0.0, 2.42), mat="LanternRed", bevel=0.015, segments=1)

    # Rear (+Y, vendor working side): recessed open storage shelf + 2 beveled cash/utensil drawers!
    pb.box((6.92, 0.62, 0.10), (0.0, 0.96, 0.88), mat="LightWood_H", bevel=0.015, segments=1)  # middle shelf
    pb.box((6.92, 0.62, 0.10), (0.0, 0.96, 0.36), mat="LightWood_H", bevel=0.015, segments=1)  # bottom shelf
    for dx in (-3.40, 0.0, 3.40):
        pb.box((0.16, 0.64, 1.74), (dx, 0.96, 1.22), mat="DarkWood_V", bevel=0.015, segments=1)
    # Two upper rear drawers
    for dx in (-1.68, 1.68):
        pb.box((3.04, 0.56, 0.38), (dx, 0.98, 2.38), mat="LightWood_H", bevel=0.018, segments=1)
        pb.box((0.46, 0.10, 0.12), (dx, 1.28, 2.38), mat="Gold", bevel=0.018, segments=1)

    # Overhanging oiled hardwood serving tabletop — EXACT 8.00 x 3.00, 100% FLAT top at Z = 3.000!
    pb.box((8.00, 3.00, 0.20), (0.0, 0.0, 2.90), mat="CounterTop", bevel=0.035, segments=2)
    # Subtle brass corner bumper plates wrapped along outer bottom edge (flush below Z=2.99!)
    for lx in (-3.84, 3.84):
        for ly in (-1.34, 1.34):
            pb.box((0.28, 0.28, 0.09), (lx, ly, 2.84), mat="Gold_Dark")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.36, ao_distance=0.95, ao_samples=20)
    meta = nc.save_and_export("NMT_Lapak_Counter_A", "shared", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_Lapak_Counter_A", [ob])
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_Prop_TrashBin (1.90 x 2.50 x 1.90 Roblox studs, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_trash_bin():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_Prop_TrashBin", mats)

    # Exact outer footprint 1.90 x 1.90 x 2.50 (bottom Z=0.0, top finial Z=2.50)
    # Heavy chamfered cast-iron plinth & 4 corner feet
    for fx in (-0.64, 0.64):
        for fy in (-0.64, 0.64):
            pb.box((0.28, 0.28, 0.10), (fx, fy, 0.05), mat="Charcoal")
    pb.tapered_box((1.50, 1.50), (1.46, 1.46), 0.16, center_z_bot=0.08, mat="Iron_Seasoned")

    pb.tapered_box((1.34, 1.34), (1.58, 1.58), 1.78, center_z_bot=0.24, mat="DarkWood_V")

    slope = (1.58 - 1.34) * 0.5 / 1.78
    tilt = math.atan(slope)
    for face_idx in range(4):
        rot_z = face_idx * math.pi * 0.5
        for si in range(5):
            u = -0.52 + si * 0.26
            slat_h = 1.62
            mid_z = 1.13
            mid_r = 0.67 + (mid_z - 0.24) * slope + 0.022
            ca, sa = math.cos(rot_z), math.sin(rot_z)
            px = u * ca + mid_r * sa
            py = u * sa - mid_r * ca
            pb.box((0.18, 0.045, slat_h), (px, py, mid_z), mat="LightWood_V", rot=(-tilt, 0.0, rot_z))

    for bz in (0.34, 1.94):
        w = 1.34 + (bz - 0.24) * 2.0 * slope + 0.09
        pb.box((w, w, 0.11), (0.0, 0.0, bz), mat="Charcoal")

    for sx in (-1, 1):
        for sy in (-1, 1):
            mid_z = 1.13
            off = (1.34 * 0.5 + (mid_z - 0.24) * slope) + 0.015
            ang_x = -tilt * sy
            ang_y = tilt * sx
            pb.box((0.13, 0.13, 1.76), (sx * off, sy * off, mid_z), mat="Iron_Seasoned", rot=(ang_x, ang_y, 0.0))
            for rz in (0.58, 1.14, 1.70):
                ro = 1.34 * 0.5 + (rz - 0.24) * slope + 0.075
                pb.box((0.048, 0.048, 0.048), (sx * ro, sy * ro, rz), mat="Gold", rot=(0.0, 0.0, math.pi * 0.25))

    chute_r = 0.67 + (1.56 - 0.24) * slope + 0.03
    pb.box((0.94, 0.10, 0.44), (0.0, -chute_r, 1.56), mat="LightWood_H", bevel=0.018, segments=1, rot=(-tilt, 0.0, 0.0))
    pb.box((0.82, 0.07, 0.34), (0.0, -chute_r - 0.025, 1.56), mat="Gold_Dark", rot=(-tilt, 0.0, 0.0))
    pb.box((0.72, 0.08, 0.24), (0.0, -chute_r - 0.038, 1.56), mat="CharcoalLump", rot=(-tilt, 0.0, 0.0))
    pb.box((0.64, 0.04, 0.14), (0.0, -chute_r - 0.055, 1.53), mat="Iron_Seasoned", rot=(-tilt + 0.18, 0.0, 0.0))

    for sgn in (-1, 1):
        hr = 0.67 + (1.26 - 0.24) * slope + 0.04
        pb.box((0.06, 0.56, 0.12), (sgn * hr, 0.0, 1.26), mat="Charcoal")
        pb.tube(
            [(sgn * (hr + 0.02), -0.22, 1.26), (sgn * (hr + 0.11), -0.18, 1.22), (sgn * (hr + 0.11), 0.18, 1.22), (sgn * (hr + 0.02), 0.22, 1.26)],
            0.034,
            segs=6,
            mat="Gold",
            smooth=True,
        )

    pb.tapered_box((1.90, 1.90), (1.84, 1.84), 0.12, center_z_bot=2.00, mat="Charcoal")
    pb.tapered_box((1.62, 1.62), (1.28, 1.28), 0.18, center_z_bot=2.11, mat="DarkWood_H", bevel=0.022, segments=1)
    pb.tapered_box((1.12, 1.12), (0.96, 0.96), 0.09, center_z_bot=2.27, mat="Gold_Dark")
    knob_prof = [(0.16, 2.34), (0.16, 2.37), (0.09, 2.40), (0.15, 2.46), (0.12, 2.49), (0.02, 2.50)]
    pb.lathe(knob_prof, segs=14, center=(0.0, 0.0, 0.0), mat="Gold", smooth=True)

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.38, ao_distance=0.75, ao_samples=20)
    meta = nc.save_and_export("NMT_Prop_TrashBin", "sate_malam", [ob], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Prop_TrashBin", [ob])
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_StreetGoal_Gong (HERO PROP — 4.40 x 5.25 x 1.10, 2 sub-meshes, 1024 PBR!)
# ---------------------------------------------------------------------------
def build_street_goal_gong():
    nc.reset_scene()
    mats = nc.make_palette_materials()

    # Sub-mesh 1: NMT_StreetGoal_Gong_Rangka (static timber & eaves arch)
    pr = nc.PartBuilder("NMT_StreetGoal_Gong_Rangka", mats)
    # Flared multi-stepped plinth feet (width 4.40 max at roof, depth 1.10 max at feet!)
    for px in (-1.78, 1.78):
        pr.tapered_box((0.82, 1.10), (0.76, 1.00), 0.22, center_z_bot=0.0, center_xy=(px, 0.0), mat="Iron_Seasoned", bevel=0.028, segments=2)
        pr.tapered_box((0.72, 0.88), (0.64, 0.78), 0.14, center_z_bot=0.21, center_xy=(px, 0.0), mat="Gold_Dark", bevel=0.022, segments=1)
        pr.box((0.56, 0.64, 0.10), (px, 0.0, 0.39), mat="Charcoal", bevel=0.018, segments=1)
        # Massive chamfered timber upright pillar (Z = 0.44..4.56)
        pr.tapered_box((0.46, 0.46), (0.40, 0.40), 4.18, center_z_bot=0.40, center_xy=(px, 0.0), mat="DarkWood_V", bevel=0.04, segments=2)
        # Brass collar tie-bands
        for bz in (0.92, 3.65, 4.38):
            pr.box((0.49, 0.49, 0.09), (px, 0.0, bz), mat="Gold", bevel=0.016, segments=1)
        # Decorative red vertical medallion inlay on front & back of pillar
        for sy in (-0.215, 0.215):
            pr.box((0.18, 0.04, 2.20), (px, sy, 2.28), mat="LanternRed", bevel=0.01, segments=1)

    # Ornate stepped mortise knee braces joining pillars solidly into crossbeam soffit (Z = 4.550)
    for sx in (-1, 1):
        px = sx * 1.62
        pr.box((0.92, 0.24, 0.20), (px - sx * 0.26, 0.0, 4.30), mat="DarkWood_H", bevel=0.022, segments=1, rot=(0.0, sx * math.radians(38.0), 0.0))
        pr.box((0.36, 0.28, 0.14), (px - sx * 0.08, 0.0, 4.02), mat="Gold_Dark", bevel=0.015, segments=1)

    # Main horizontal tie crossbeam — EXACT SOFFIT at Z = 4.550!
    pr.box((4.16, 0.44, 0.28), (0.0, 0.0, 4.69), mat="DarkWood_H", bevel=0.03, segments=2)
    # Brass end-cap brackets wrapping crossbeam ends
    for sx in (-1, 1):
        pr.box((0.26, 0.50, 0.34), (sx * 2.04, 0.0, 4.69), mat="Gold", bevel=0.02, segments=1)

    # Sweeping upturned festival/torii eaves roof canopy (width EXACT 4.40, top EXACT 5.250!)
    # Built from 11 arched segments so tips sweep gracefully upward!
    n_seg = 11
    for i in range(n_seg):
        u = -1.0 + 2.0 * i / (n_seg - 1)  # -1..+1
        x = u * 1.92
        curve = (u ** 4) * 0.08
        tilt = math.atan2(4.0 * (u ** 3) * 0.08, 1.92)
        seg_w = 0.46
        pr.box((seg_w, 0.88, 0.14), (x, 0.0, 4.88 + curve), mat="LanternRed_Bright", rot=(0.0, -tilt, 0.0))
        pr.box((seg_w, 0.56, 0.11), (x, 0.0, 4.99 + curve), mat="Charcoal", rot=(0.0, -tilt, 0.0))
        pr.box((seg_w, 0.30, 0.10), (x, 0.0, 5.08 + curve), mat="Gold", rot=(0.0, -tilt, 0.0))
    for sx in (-1, 1):
        pr.box((0.24, 0.36, 0.18), (sx * 2.02, 0.0, 5.05), mat="Gold_Hammered", bevel=0.02, segments=1, rot=(0.0, -sx * 0.22, 0.0))
        pr.sphere(0.065, (sx * 2.09, 0.0, 5.09), u_segs=8, v_segs=5, mat="BulbLight")
    pr.box((0.68, 0.36, 0.12), (0.0, 0.0, 5.10), mat="Gold_Hammered", bevel=0.02, segments=1)
    # Row of subtle golden eaves studs along front & back
    for sx in (-1.4, -0.7, 0.0, 0.7, 1.4):
        for sy in (-0.43, 0.43):
            pr.sphere(0.036, (sx, sy, 4.92), u_segs=8, v_segs=6, mat="BulbLight")

    # Twin brass hanging eye-bracket lugs centered RIGHT on hinge line Z = 4.550!
    for hx in (-0.64, 0.64):
        pr.box((0.24, 0.28, 0.09), (hx, 0.0, 4.535), mat="Gold", bevel=0.015, segments=1)
        pr.torus(0.068, 0.022, major_segs=14, minor_segs=6, center=(hx, 0.0, 4.52), rot=(0.0, math.pi / 2, 0.0), mat="Gold_Dark")

    # Sub-mesh 2: NMT_StreetGoal_Gong_Cakram (swings cleanly around hinge (0, 0, 4.550)!)
    pc = nc.PartBuilder("NMT_StreetGoal_Gong_Cakram", mats)
    # Smooth 48-segment lathe-spun ceremonial bronze-gold gong (centered Z=2.60, radius=1.35 -> top=3.95, gap=0.60!)
    # Local Y is depth (rot X = pi/2 puts gong face facing -Y front & +Y back!)
    gong_prof = [
        (0.02,  0.29),  # front boss peak
        (0.24,  0.27),
        (0.38,  0.20),
        (0.45,  0.11),  # stepped boss shoulder
        (0.76,  0.09),
        (0.84,  0.12),  # inner decorative ring
        (1.00,  0.12),
        (1.06,  0.09),
        (1.24,  0.10),
        (1.31,  0.14),  # outer rolled rim bead
        (1.35,  0.08),
        (1.35, -0.18),  # flared deep bronze skirt flange
        (1.29, -0.24),
        (1.23, -0.16),
        (1.22, -0.04),
        (0.42, -0.04),
        (0.32,  0.08),
        (0.02,  0.10),
    ]
    # Rotate -90 deg about X so lathe +Z points toward Blender -Y (front)
    pc.lathe(gong_prof, segs=48, center=(0.0, 0.0, 2.60), rot=(math.pi / 2, 0.0, 0.0), mat="Gold_Hammered", smooth=True)
    # Decorative LanternRed enameled concentric ring inlaid slightly proud of gong face
    pc.torus(0.92, 0.052, major_segs=44, minor_segs=8, center=(0.0, -0.105, 2.60), rot=(math.pi / 2, 0.0, 0.0), mat="LanternRed_Bright", smooth=True)
    # Polished bright gold boss medallion highlight
    pc.sphere((0.28, 0.09, 0.28), (0.0, -0.23, 2.60), u_segs=24, v_segs=10, mat="BulbLight", smooth=True)
    # Twin gold ear lugs + braided rope hanging rods reaching EXACTLY to hinge Z = 4.550!
    for hx in (-0.64, 0.64):
        pc.box((0.20, 0.22, 0.20), (hx, 0.0, 3.88), mat="Gold", bevel=0.022, segments=1)
        pc.cylinder(0.048, 0.048, 0.56, (hx, 0.0, 4.24), segs=12, mat="Rope", bevel=0.008, smooth=True)
        # Wrapped gold ferrules at top & bottom of hanging rods
        pc.cylinder(0.068, 0.068, 0.075, (hx, 0.0, 4.00), segs=12, mat="Gold", bevel=0.01)
        pc.cylinder(0.068, 0.068, 0.075, (hx, 0.0, 4.46), segs=12, mat="Gold", bevel=0.01)
        pc.sphere(0.050, (hx, 0.0, 4.50), u_segs=10, v_segs=6, mat="Gold_Dark")

    ob_r = pr.build()
    ob_c = pc.build()

    # Hero Prop PBR bake: 1024x1024 Color + Normal + Roughness!
    nc.bake_object_atlas(ob_r, size=1024, ao_strength=0.40, ao_distance=1.1, ao_samples=24, bake_normal=True, bake_roughness=True)
    nc.bake_object_atlas(ob_c, size=1024, ao_strength=0.35, ao_distance=0.9, ao_samples=24, bake_normal=True, bake_roughness=True)

    meta = nc.save_and_export(
        "NMT_StreetGoal_Gong",
        "street_goal",
        [ob_r, ob_c],
        max_tris_per_mesh=5000,
        extra_meta={"hinge_local_roblox": [0.0, 4.55, 0.0], "hero_pbr": True},
    )
    meta["previews"] = nc.render_views("NMT_StreetGoal_Gong", [ob_r, ob_c], swing_obj=ob_c, swing_hinge=(0.0, 0.0, 4.55))
    return meta


# ---------------------------------------------------------------------------
# 7. NMT_StreetGoal_PapanSkor_A (HERO PROP — 6.40 x 5.45 x 1.10, 1024 PBR!)
# ---------------------------------------------------------------------------
def build_street_goal_board():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_StreetGoal_PapanSkor_A", mats)

    # Matching grand architectural family to NMT_StreetGoal_Gong!
    # Stepped dark-iron & gold plinth feet (depth exact 1.10, width exact 6.40 at eaves!)
    for px in (-2.94, 2.94):
        pb.tapered_box((0.52, 1.10), (0.48, 0.98), 0.22, center_z_bot=0.0, center_xy=(px, 0.0), mat="Iron_Seasoned", bevel=0.025, segments=2)
        pb.tapered_box((0.48, 0.86), (0.44, 0.76), 0.14, center_z_bot=0.21, center_xy=(px, 0.0), mat="Gold_Dark", bevel=0.02, segments=1)
        pb.box((0.44, 0.62, 0.10), (px, 0.0, 0.39), mat="Charcoal", bevel=0.015, segments=1)
        # Main chamfered upright side columns (Z = 0.44..4.88, locks solidly into eaves soffit!)
        pb.box((0.40, 0.44, 4.48), (px, 0.0, 2.68), mat="DarkWood_V", bevel=0.035, segments=2)
        for bz in (0.94, 4.55):
            pb.box((0.44, 0.48, 0.10), (px, 0.0, bz), mat="Gold", bevel=0.015, segments=1)

    # Lower structural sill trim (keeps X <= +/-3.14; pillars & feet stay inside 6.40!)
    pb.box((5.92, 0.34, 0.24), (0.0, 0.0, 0.72), mat="DarkWood_H")

    # Solid scoreboard carcass behind front face (Z = 0.76..4.76, X = -2.96..+2.96)
    pb.box((5.92, 0.36, 3.92), (0.0, 0.06, 2.75), mat="DarkWood_H", bevel=0.02, segments=1)

    # EXACT flat unobstructed WarmCream scoreboard face:
    # 5.600 x 3.600 stud at -Y front (X = [-2.80, +2.80], Z = [0.95, 4.55]) for SurfaceGui (560x360)!
    pb.box((5.60, 0.08, 3.60), (0.0, -0.14, 2.75), mat="ScorePanel", bevel=0.0, segments=1)

    # Stepped ornate marquee frame around the 5.60 x 3.60 panel (never encroaches into 5.60x3.60!)
    # Outer LanternRed bezel rails
    for fz in (0.85, 4.65):
        pb.box((6.10, 0.18, 0.20), (0.0, -0.18, fz), mat="LanternRed", bevel=0.02, segments=1)
        pb.box((5.88, 0.16, 0.08), (0.0, -0.22, fz + (-0.06 if fz > 2.75 else 0.06)), mat="Gold", bevel=0.014, segments=1)
    for fx in (-2.90, 2.90):
        pb.box((0.20, 0.18, 3.80), (fx, -0.18, 2.75), mat="LanternRed", bevel=0.02, segments=1)
        pb.box((0.08, 0.16, 3.64), (fx + (-0.06 if fx > 0 else 0.06), -0.22, 2.75), mat="Gold", bevel=0.014, segments=1)

    # Rounded perimeter marquee bulbs seated in brass bezels along top & bottom red rails
    for bi in range(9):
        bx = -2.40 + bi * 0.60
        for bz in (0.85, 4.65):
            pb.cylinder(0.058, 0.058, 0.04, (bx, -0.265, bz), segs=8, mat="Gold_Dark", rot=(math.pi / 2, 0.0, 0.0))
            pb.sphere(0.046, (bx, -0.285, bz), u_segs=6, v_segs=4, mat="BulbLight")

    # Detailed rear face (+Y): planked timber backing + diagonal X-bracing + brass gusset plate!
    for i in range(7):
        bx = -2.40 + i * 0.80
        pb.box((0.66, 0.05, 3.56), (bx, 0.26, 2.75), mat="LightWood_V")
    for sgn in (-1, 1):
        pb.box((5.70, 0.09, 0.20), (0.0, 0.31, 2.75), mat="DarkWood_H", rot=(0.0, sgn * 0.56, 0.0))
    pb.box((0.46, 0.12, 0.46), (0.0, 0.34, 2.75), mat="Gold_Dark")
    for rx in (-0.14, 0.14):
        for rz in (2.61, 2.89):
            pb.box((0.05, 0.04, 0.05), (rx, 0.41, rz), mat="Gold")

    # Solid top header timber tie beam locking columns & frame into eaves (eliminates sky gap!)
    pb.box((6.24, 0.48, 0.24), (0.0, 0.0, 4.82), mat="DarkWood_H")

    # Matching sweeping upturned festival eaves roof canopy (width EXACT 6.40, top EXACT 5.450!)
    n_seg = 11
    for i in range(n_seg):
        u = -1.0 + 2.0 * i / (n_seg - 1)
        x = u * 2.86
        curve = (u ** 4) * 0.14
        tilt = math.atan2(4.0 * (u ** 3) * 0.14, 2.86)
        seg_w = 0.66
        pb.box((seg_w, 0.90, 0.16), (x, 0.0, 4.94 + curve), mat="LanternRed_Bright", rot=(0.0, -tilt, 0.0))
        pb.box((seg_w, 0.58, 0.12), (x, 0.0, 5.08 + curve), mat="Charcoal", rot=(0.0, -tilt, 0.0))
        pb.box((seg_w, 0.32, 0.12), (x, 0.0, 5.19 + curve), mat="Gold", rot=(0.0, -tilt, 0.0))
    for sx in (-1, 1):
        pb.box((0.24, 0.38, 0.20), (sx * 3.04, 0.0, 5.24), mat="Gold_Hammered", bevel=0.02, segments=1, rot=(0.0, -sx * 0.24, 0.0))
        pb.sphere(0.072, (sx * 3.11, 0.0, 5.30), u_segs=8, v_segs=5, mat="BulbLight")
    pb.box((0.92, 0.38, 0.16), (0.0, 0.0, 5.26), mat="Gold_Hammered", bevel=0.02, segments=1)

    ob = pb.build()
    # Hero Prop PBR bake: 1024x1024 Color + Normal + Roughness! Keep AO gentle so ScorePanel stays clean cream.
    nc.bake_object_atlas(ob, size=1024, ao_strength=0.30, ao_distance=0.95, ao_samples=24, bake_normal=True, bake_roughness=True)
    meta = nc.save_and_export(
        "NMT_StreetGoal_PapanSkor_A",
        "street_goal",
        [ob],
        max_tris_per_mesh=5000,
        extra_meta={"score_panel_size_studs": [5.6, 3.6], "hero_pbr": True},
    )
    meta["previews"] = nc.render_views("NMT_StreetGoal_PapanSkor_A", [ob])
    return meta


BUILDERS = {
    "NMT_SateMalam_Grill": build_sate_malam_grill,
    "NMT_WokApiMalam_Stove": build_wok_stove,
    "NMT_KedaiBoba_Dispenser": build_boba_dispenser,
    "NMT_Lapak_Counter_A": build_lapak_counter,
    "NMT_Prop_TrashBin": build_trash_bin,
    "NMT_StreetGoal_Gong": build_street_goal_gong,
    "NMT_StreetGoal_PapanSkor_A": build_street_goal_board,
}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    args = ap.parse_args(argv)
    targets = [s.strip() for s in args.only.split(",") if s.strip()] if args.only else list(BUILDERS.keys())

    report_path = os.path.join(nc.EXPORT_DIR, "redesign_stations_hero_report.json")
    report = json.load(open(report_path)) if os.path.exists(report_path) else {}
    for name in targets:
        if name not in BUILDERS:
            print(f"[SKIP] unknown {name}")
            continue
        report[name] = BUILDERS[name]()
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"[DONE] wrote {report_path}")


if __name__ == "__main__":
    main()

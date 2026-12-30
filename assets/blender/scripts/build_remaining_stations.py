"""Build & upgrade the 6 remaining Night Market Tycoon kitchen stations (Gelombang 4A).

Follows SyphoDev-yt/roblox-ai-skills `roblox-3d-model` + NMT redesign PBR/AO pipeline:
  - bpy component modeling with bevels, closed-manifold solids (0 loose/nm/boundary)
  - Strictly derived from the 9 ReplicatedStorage/Shared/Palette hues (no bluish glass fakes, no Neon)
  - Smart UV + pack_islands + Cycles 512x512 Color+AO bake (256x256 for glass/liquid sub-meshes)
  - Single linear -> sRGB encode saved as Non-Color PNG (matches Grill/Stove/Dispenser/Counter_A)
  - FBX global_scale=0.01 (USF=1.0, raw_bbox = 1:1 exact stud) + GLB native export
  - Exact FBX axis mapping verified against Studio assets:
      (Roblox X, Roblox Y, Roblox Z) = (-Blender X, +Blender Z, +Blender Y)

Stations & Exact Dimensions (Roblox X x Y x Z stud, pivot bottom-center (0, 0, 0)):
  1. NMT_SateMalam_Prep     4.40 x 3.00 x 2.80  (single mesh)
  2. NMT_SateMalam_Drink    4.00 x ~4.60 x 2.60 (tabletop EXACT Y=3.00; 3 sub-meshes: _Meja, _Jar, _Isi)
                            Reserved flat pad for EsLimun_A (0.75x) at Roblox (+1.28, 3.00, -0.45)
                            = Blender (-1.28, -0.45, 3.00); dispenser jar placed opposite at Blender (+0.72, +0.26).
  3. NMT_WokApiMalam_Rack   5.60 x ~4.15 x 2.40 (open tiered rack, single mesh; matches CookingService height ~4.3)
  4. NMT_WokApiMalam_Sauce  4.20 x 3.00 x 2.80  (3 hero varied-height sauce bottles + flat open front deck)
  5. NMT_KedaiBoba_Pot      3.60 x ~4.02 x 2.80 (2 sub-meshes: _Panci, _Tutup seated flush on rim!)
  6. NMT_KedaiBoba_Topping  4.20 x ~3.22 x 2.40 (open brass gallery rail, 3 visible topping pans + cup sealer)

Run:
  blender --background --python build_remaining_stations.py [-- --only Name1,Name2]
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
from mathutils import Euler, Vector
import nmt_common as nc


# ---------------------------------------------------------------------------
# Extra warm ceramic/glazed materials derived strictly from the 9 NMT Palette hues
# (avoids cool bluish-grey appearance of baked alpha glass on opaque meshes!)
# ---------------------------------------------------------------------------
def make_station_materials() -> dict[str, bpy.types.Material]:
    mats = nc.make_palette_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin
    # Warm glazed ceramics / amber & dark sauce bottles (all derived from Palette hues)
    mats["Ceramic_Red"] = nc.make_organic_mat(
        "M_Ceramic_Red", lerp(H["LanternRed"], H["Charcoal"], 0.25), hx(H["LanternRed"]),
        rough_lo=0.18, rough_hi=0.34, scale=8.0, bump_strength=0.05,
    )
    mats["Ceramic_Amber"] = nc.make_organic_mat(
        "M_Ceramic_Amber", lerp(H["Gold"], H["DarkWood"], 0.28), hx(H["BulbLight"]),
        rough_lo=0.16, rough_hi=0.32, scale=7.0, bump_strength=0.04,
    )
    mats["Ceramic_Soy"] = nc.make_organic_mat(
        "M_Ceramic_Soy", lerp(H["Charcoal"], H["DarkWood"], 0.55), lerp(H["DarkWood"], H["LightWood"], 0.35),
        rough_lo=0.18, rough_hi=0.34, scale=8.0, bump_strength=0.05,
    )
    mats["Ceramic_Cream"] = nc.make_organic_mat(
        "M_Ceramic_Cream", lerp(H["WarmCream"], H["LightWood"], 0.14), hx(H["WarmCream"]),
        rough_lo=0.22, rough_hi=0.40, scale=6.0, bump_strength=0.04,
    )
    mats["Ceramic_Green"] = nc.make_organic_mat(
        "M_Ceramic_Green", lerp(H["PlantGreen"], H["Charcoal"], 0.22), lerp(H["PlantGreen"], H["BulbLight"], 0.16),
        rough_lo=0.22, rough_hi=0.38, scale=8.0, bump_strength=0.05,
    )
    mats["WarmGlass"] = nc.make_organic_mat(
        "M_WarmGlass", lerp(H["WarmCream"], "#FFFFFF", 0.58), lerp(H["BulbLight"], "#FFFFFF", 0.72),
        rough_lo=0.08, rough_hi=0.16, scale=4.0, bump_strength=0.0, alpha=0.42,
    )
    mats["BobaPearl"] = nc.make_organic_mat(
        "M_BobaPearl", lerp(H["Charcoal"], H["DarkWood"], 0.15), lerp(H["DarkWood"], H["Charcoal"], 0.45),
        rough_lo=0.14, rough_hi=0.28, scale=10.0, bump_strength=0.06,
    )
    mats["PeanutSauce"] = nc.make_organic_mat(
        "M_PeanutSauce", lerp(H["DarkWood"], H["LightWood"], 0.35), lerp(H["LightWood"], H["Gold"], 0.28),
        rough_lo=0.24, rough_hi=0.42, scale=14.0, bump_strength=0.12,
    )
    mats["MeatRaw_Warm"] = nc.make_organic_mat(
        "M_MeatRaw_Warm", lerp(H["LanternRed"], H["LightWood"], 0.42), lerp(H["WarmCream"], H["LightWood"], 0.32),
        rough_lo=0.30, rough_hi=0.52, scale=12.0, bump_strength=0.14,
    )
    mats["MeatMarinated"] = nc.make_organic_mat(
        "M_MeatMarinated", lerp(H["DarkWood"], H["LanternRed"], 0.32), lerp(H["Gold"], H["LightWood"], 0.40),
        rough_lo=0.26, rough_hi=0.48, scale=12.0, bump_strength=0.14,
    )
    return mats


# ---------------------------------------------------------------------------
# Shared family furniture details (matches Grill / Stove / Dispenser / Counter_A)
# ---------------------------------------------------------------------------
def _legs(pb, xs, ys, top_z, leg_w=0.28):
    for lx in xs:
        for ly in ys:
            pb.tapered_box((leg_w + 0.12, leg_w + 0.12), (leg_w + 0.06, leg_w + 0.06), 0.12, center_z_bot=0.0, center_xy=(lx, ly), mat="Charcoal")
            pb.box((leg_w + 0.08, leg_w + 0.08, 0.10), (lx, ly, 0.17), mat="Gold")
            h = top_z - 0.22
            pb.box((leg_w, leg_w, h), (lx, ly, 0.22 + h * 0.5), mat="DarkWood_V")


def _frieze(pb, width, y_front, z_center, height=0.24, n_diamonds=3, emblem=True):
    pb.box((width, 0.10, height), (0.0, y_front, z_center), mat="LanternRed")
    pb.box((width + 0.06, 0.11, 0.052), (0.0, y_front - 0.03, z_center - height * 0.5), mat="Gold")
    pb.box((width + 0.06, 0.11, 0.052), (0.0, y_front - 0.03, z_center + height * 0.5), mat="Gold")
    if emblem:
        pb.box((0.92, 0.06, height * 0.78), (0.0, y_front - 0.055, z_center), mat="Gold")
        pb.box((0.76, 0.05, height * 0.50), (0.0, y_front - 0.075, z_center), mat="LanternRed_Bright")
        for sx in (-0.30, 0.30):
            pb.box((0.05, 0.04, 0.05), (sx, y_front - 0.095, z_center), mat="BulbLight", rot=(0.0, math.pi * 0.25, 0.0))
    if n_diamonds == 2:
        for dx in (-width * 0.42, width * 0.42):
            pb.box((0.11, 0.05, 0.11), (dx, y_front - 0.065, z_center), mat="Gold", rot=(0.0, math.pi * 0.25, 0.0))
    elif n_diamonds >= 3:
        span = width * 0.84
        for i in range(n_diamonds):
            dx = -span * 0.5 + span * (i / max(1, n_diamonds - 1))
            if emblem and abs(dx) < 0.55:
                continue
            pb.box((0.10, 0.05, 0.10), (dx, y_front - 0.065, z_center), mat="Gold", rot=(0.0, math.pi * 0.25, 0.0))


def _slats_front(pb, n, span_w, slat_w, h, y_front, z_center):
    for i in range(n):
        sx = -span_w * 0.5 + span_w * (i / max(1, n - 1))
        mk = "LightWood_V" if i % 2 == 0 else "DarkWood_V"
        pb.box((slat_w, 0.07, h), (sx, y_front, z_center), mat=mk)


def _side_panels(pb, half_x, depth, h, z_center):
    for sgn in (-1, 1):
        pb.box((0.07, depth, h), (sgn * half_x, 0.0, z_center), mat="LightWood_V")
        pb.box((0.05, depth - 0.34, h - 0.32), (sgn * (half_x + 0.025), 0.0, z_center), mat="DarkWood_H")


def _rear_shelves(pb, width, y_back, z_bot, z_top, n_levels=2, crates=True):
    hw = width * 0.5
    h = z_top - z_bot
    for dx in (-hw + 0.08, 0.0, hw - 0.08):
        pb.box((0.12, 0.34, h), (dx, y_back, (z_bot + z_top) * 0.5), mat="DarkWood_V")
    step = h / (n_levels + 1)
    for li in range(1, n_levels + 1):
        sz = z_bot + step * li
        pb.box((width, 0.36, 0.07), (0.0, y_back, sz), mat="LightWood_H")
    if crates and n_levels >= 1:
        sz1 = z_bot + 0.035 + 0.16
        pb.box((width * 0.32, 0.28, 0.32), (-hw * 0.50, y_back + 0.02, sz1), mat="LightWood_H")
        pb.box((width * 0.26, 0.28, 0.26), (hw * 0.48, y_back + 0.02, z_bot + 0.16), mat="WarmCream")
        if n_levels >= 2:
            sz2 = z_bot + step + 0.035 + 0.14
            pb.box((width * 0.22, 0.26, 0.28), (-hw * 0.46, y_back + 0.02, sz2), mat="LanternRed")
            pb.box((width * 0.30, 0.26, 0.30), (hw * 0.48, y_back + 0.02, sz2 + 0.01), mat="DarkWood_H")


def _ceramic_bottle(pb, x, y, z_bot, r=0.11, h=0.38, body_mat="Ceramic_Red", neck_mat="Ceramic_Red", cap_mat="Gold", label_mat=None, segs=8, add_collar=True):
    # Single closed lathe body (zero internal shared cap -> 0 non-manifold edges!)
    prof = [
        (0.02, 0.0),
        (r * 0.96, 0.0),
        (r, 0.04),
        (r, h),
        (r * 0.88, h + h * 0.14),
        (r * 0.45, h + h * 0.24),
        (r * 0.42, h + h * 0.46),
        (0.02, h + h * 0.47),
    ]
    pb.lathe(prof, segs=segs, center=(x, y, z_bot), mat=body_mat, smooth=True)
    if add_collar:
        pb.torus(r * 0.46, r * 0.08, major_segs=8, minor_segs=4, center=(x, y, z_bot + h + h * 0.24), mat="Gold_Dark", smooth=True)
    pb.cylinder(r * 0.50, r * 0.46, 0.075, (x, y, z_bot + h + h * 0.485), segs=6, mat=cap_mat, smooth=True)
    if label_mat:
        pb.cylinder(r * 1.025, r * 1.025, h * 0.34, (x, y, z_bot + h * 0.48), segs=segs, mat=label_mat, smooth=True)


def _side_towel_bar(pb, side_x, z_pos=1.78, half_len=0.44):
    sgn = 1.0 if side_x > 0 else -1.0
    for hy in (-half_len, half_len):
        pb.cylinder(0.048, 0.044, 0.18, (side_x + sgn * 0.06, hy, z_pos), segs=6, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))
    pb.cylinder(0.042, 0.042, half_len * 2.25, (side_x + sgn * 0.14, 0.0, z_pos), segs=6, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))


# ---------------------------------------------------------------------------
# 1. NMT_SateMalam_Prep (4.40 x 3.00 x 2.80 Roblox, single mesh)
# ---------------------------------------------------------------------------
def build_sate_prep():
    nc.reset_scene()
    mats = make_station_materials()
    pb = nc.PartBuilder("NMT_SateMalam_Prep", mats)

    # Legs & cabinet body (footprint inside 4.40 x 2.80)
    _legs(pb, (-1.90, 1.90), (-1.06, 1.06), 2.06, leg_w=0.28)
    pb.box((3.82, 2.02, 0.22), (0.0, -0.02, 0.24), mat="Charcoal")
    pb.box((3.76, 1.96, 1.72), (0.0, -0.02, 1.18), mat="DarkWood_V")

    _slats_front(pb, 7, 2.88, 0.36, 1.28, -1.02, 1.06)
    _frieze(pb, 3.68, -1.04, 1.88, height=0.24, n_diamonds=2, emblem=True)
    _side_panels(pb, 1.89, 1.66, 1.24, 1.20)
    _rear_shelves(pb, 3.52, 1.06, 0.36, 2.04, n_levels=2, crates=True)

    # Thick oiled hardwood countertop slab — EXACT 4.40 x 2.80, top at Z = 2.240
    pb.box((4.40, 2.80, 0.18), (0.0, 0.0, 2.15), mat="CounterTop", bevel=0.032, segments=1)
    for lx in (-2.05, 2.05):
        for ly in (-1.25, 1.25):
            pb.box((0.24, 0.24, 0.07), (lx, ly, 2.08), mat="Gold_Dark")

    # Left-front: solid wood cutting board + 4 marinated raw satay skewers
    pb.box((1.38, 0.94, 0.10), (-1.06, -0.26, 2.29), mat="LightWood_H")
    rng = random.Random(7)
    for si in range(4):
        sx = -1.50 + si * 0.29
        pb.cylinder(0.022, 0.018, 0.84, (sx, -0.28, 2.362), segs=6, mat="Bamboo", rot=(math.pi / 2, 0.0, 0.0))
        for ci, cy in enumerate((-0.48, -0.26, -0.04)):
            mk = "MeatMarinated" if (si + ci) % 2 == 0 else "MeatRaw_Warm"
            pb.sphere(
                (rng.uniform(0.088, 0.108), rng.uniform(0.072, 0.088), rng.uniform(0.070, 0.085)),
                (sx, cy, 2.392),
                u_segs=6, v_segs=4, mat=mk,
                rot=(rng.uniform(-0.18, 0.18), rng.uniform(-0.22, 0.22), rng.uniform(-0.4, 0.4)),
                noise_amp=0.18, seed=si * 11 + ci, smooth=True,
            )

    # Right-front: dark cast-iron meat tray with warm raw meat chunks (clear room in front!)
    pb.box((1.08, 0.66, 0.09), (0.80, -0.46, 2.285), mat="Iron_Matte")
    k = 0
    for cx in (0.48, 0.80, 1.12):
        for cy in (-0.60, -0.32):
            mk = "MeatRaw_Warm" if k % 2 == 0 else "MeatMarinated"
            pb.sphere((0.115, 0.095, 0.082), (cx, cy, 2.365), u_segs=6, v_segs=4, mat=mk, noise_amp=0.16, seed=30 + k, smooth=True)
            k += 1

    # Back-center: glazed WarmCream marinade bowl + bumbu kacang + wooden spoon
    pb.lathe(
        [(0.16, 0.0), (0.31, 0.04), (0.37, 0.18), (0.39, 0.30), (0.35, 0.31), (0.31, 0.22)],
        segs=12, center=(-0.18, 0.68, 2.24), mat="Ceramic_Cream", smooth=True,
    )
    pb.cylinder(0.32, 0.32, 0.05, (-0.18, 0.68, 2.49), segs=12, mat="PeanutSauce", smooth=True)
    pb.cylinder(0.025, 0.022, 0.44, (-0.02, 0.64, 2.60), segs=6, mat="LightWood_H", rot=(0.24, 0.56, 0.0))

    # Back-left: 2 warm ceramic condiment bottles (NO cool grey-blue glass!)
    _ceramic_bottle(pb, -1.78, 0.72, 2.24, r=0.125, h=0.36, body_mat="Ceramic_Red", neck_mat="Ceramic_Red", cap_mat="Gold", label_mat="WarmCream", segs=8, add_collar=False)
    _ceramic_bottle(pb, -1.36, 0.88, 2.24, r=0.115, h=0.30, body_mat="Ceramic_Soy", neck_mat="Ceramic_Soy", cap_mat="WarmCream", label_mat="Gold", segs=8, add_collar=False)

    # Back-right: bamboo skewer holder canister (top EXACT Z = 3.000) + twine-tied spare skewer bundle
    pb.cylinder(0.22, 0.24, 0.54, (1.66, 0.76, 2.51), segs=10, mat="Bamboo", smooth=True)
    pb.torus(0.232, 0.018, major_segs=10, minor_segs=4, center=(1.66, 0.76, 2.68), mat="Gold_Dark")
    pb.cylinder(0.19, 0.19, 0.04, (1.66, 0.76, 2.75), segs=10, mat="DarkWood_H")
    # Uprights reaching exact Z = 3.000
    pb.cylinder(0.020, 0.018, 0.28, (1.66, 0.76, 2.86), segs=6, mat="Bamboo")
    for (ox, oy, tx, ty) in ((-0.09, 0.05, -0.14, 0.08), (0.09, 0.06, 0.14, 0.10), (0.04, -0.09, 0.07, -0.13)):
        pb.tube([(1.66 + ox, 0.76 + oy, 2.65), (1.66 + tx, 0.76 + ty, 2.95)], [0.018, 0.016], segs=5, mat="Bamboo")
    # Spare bundle beside meat tray
    for i in range(5):
        pb.cylinder(0.020, 0.020, 1.06, (1.42 + i * 0.048, 0.22, 2.262), segs=5, mat="Bamboo", rot=(math.pi / 2, 0.0, 0.0))
    pb.box((0.28, 0.07, 0.07), (1.515, 0.22, 2.275), mat="LanternRed")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.36, ao_distance=0.90, ao_samples=20)
    meta = nc.save_and_export("NMT_SateMalam_Prep", "sate_malam", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_SateMalam_Prep", [ob])
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_SateMalam_Drink (4.00 x 4.58 x 2.60 Roblox, tabletop EXACT Y=3.00!)
#    3 sub-meshes: _Meja (opaque), _Jar (glass), _Isi (golden lemonade)
#    RESERVED FLAT EMPTY PAD for EsLimun_A (0.75x) at:
#      Roblox (+1.28, 3.00, -0.45)  ==  Blender (-1.28, -0.45, 3.00)
#      Clear pad: Blender X in [-2.00, -0.40], Y in [-1.30, +0.25]
#    Dispenser jar sits opposite at Blender (+0.74, +0.26) -> Roblox (-0.74, +0.26)!
# ---------------------------------------------------------------------------
def build_sate_drink():
    nc.reset_scene()
    mats = make_station_materials()
    pm = nc.PartBuilder("NMT_SateMalam_Drink_Meja", mats)
    pj = nc.PartBuilder("NMT_SateMalam_Drink_Jar", mats)
    pi = nc.PartBuilder("NMT_SateMalam_Drink_Isi", mats)

    # Lower cabinet & legs (footprint 4.00 x 2.60)
    _legs(pm, (-1.72, 1.72), (-1.00, 1.00), 2.82, leg_w=0.24)
    pm.box((3.48, 1.94, 0.22), (0.0, -0.02, 0.24), mat="Charcoal")
    pm.box((3.42, 1.88, 2.52), (0.0, -0.02, 1.56), mat="DarkWood_V")

    # Front showcase niche (-Y): warm glazed bottles, golden lemon jars & stacked cream cups!
    for sx in (-1.62, 0.0, 1.62):
        pm.box((0.15, 0.14, 1.98), (sx, -1.01, 1.38), mat="LightWood_V")
    _frieze(pm, 3.52, -1.04, 2.60, height=0.26, n_diamonds=2, emblem=True)
    for sx in (-0.81, 0.81):
        pm.box((1.34, 0.30, 0.07), (sx, -0.92, 0.96), mat="LightWood_H")
        pm.box((1.34, 0.30, 0.07), (sx, -0.92, 1.52), mat="LightWood_H")
        pm.box((1.34, 0.30, 0.07), (sx, -0.92, 2.08), mat="LightWood_H")
        # Bottom row: 3 chunky warm ceramic syrup bottles per bay (Red / Amber / Soy)
        for bi, bmat in enumerate(("Ceramic_Red", "Ceramic_Amber", "Ceramic_Soy")):
            bx = sx - 0.38 + bi * 0.38
            _ceramic_bottle(pm, bx, -0.96, 1.00, r=0.095, h=0.26, body_mat=bmat, neck_mat=bmat, cap_mat="Gold", segs=6, add_collar=False)
        # Middle row: 3 warm lemon/cream/green tea jars
        for bi, bmat in enumerate(("Ceramic_Amber", "Ceramic_Cream", "Ceramic_Green")):
            bx = sx - 0.38 + bi * 0.38
            pm.cylinder(0.10, 0.105, 0.28, (bx, -0.96, 1.70), segs=6, mat=bmat, smooth=True)
            pm.cylinder(0.11, 0.11, 0.05, (bx, -0.96, 1.86), segs=6, mat="Gold", smooth=True)
        # Top row: 2 stacked cream cups + lemon crate
        for ci in range(2):
            cx = sx - 0.36 + ci * 0.26
            pm.cylinder(0.09, 0.075, 0.24, (cx, -0.96, 2.24), segs=6, mat="Ceramic_Cream", smooth=True)
        pm.box((0.40, 0.24, 0.14), (sx + 0.32, -0.96, 2.19), mat="LightWood_H")
        for li in range(2):
            pm.sphere((0.072, 0.065, 0.06), (sx + 0.22 + li * 0.19, -0.96, 2.30), u_segs=5, v_segs=3, mat="LemonRind")

    _side_panels(pm, 1.72, 1.62, 1.56, 1.52)
    _rear_shelves(pm, 3.30, 1.02, 0.36, 2.80, n_levels=3, crates=True)

    # EXACT 4.00 x 2.60 tabletop, 100% FLAT top at Z = 3.000!
    pm.box((4.00, 2.60, 0.20), (0.0, 0.0, 2.90), mat="CounterTop", bevel=0.032, segments=1)
    for lx in (-1.86, 1.86):
        for ly in (-1.16, 1.16):
            pm.box((0.24, 0.24, 0.08), (lx, ly, 2.79), mat="Gold_Dark")

    # HERO Es Limun Glass-and-Brass Dispenser Jar on LEFT-BACK (Blender +X/+Y -> Roblox -X/+Z!)
    jx, jy = 0.74, 0.26
    pm.lathe([(0.56, 3.00), (0.58, 3.06), (0.52, 3.16), (0.48, 3.36), (0.53, 3.42)], segs=14, center=(jx, jy, 0.0), mat="DarkWood_V", smooth=True)
    pm.torus(0.54, 0.025, major_segs=14, minor_segs=4, center=(jx, jy, 3.08), mat="Gold")
    pm.torus(0.51, 0.026, major_segs=14, minor_segs=4, center=(jx, jy, 3.41), mat="Gold")

    # Brass front spigot & curved red tap lever facing -Y Blender (-Z Roblox -> toward player!)
    pm.cylinder(0.082, 0.082, 0.14, (jx, jy - 0.50, 3.58), segs=6, mat="Charcoal", rot=(math.pi / 2, 0.0, 0.0))
    pm.tube(
        [(jx, jy - 0.52, 3.58), (jx, jy - 0.76, 3.58), (jx, jy - 0.80, 3.48)],
        [0.048, 0.044, 0.036], segs=6, mat="Gold", smooth=True,
    )
    pm.box((0.055, 0.06, 0.16), (jx, jy - 0.68, 3.70), mat="LanternRed_Bright", rot=(-0.22, 0.0, 0.0))

    # Small recessed brass drip coaster right under spigot
    pm.cylinder(0.24, 0.26, 0.04, (jx, jy - 0.78, 3.02), segs=10, mat="Iron_Matte", smooth=True)
    pm.torus(0.245, 0.016, major_segs=10, minor_segs=4, center=(jx, jy - 0.78, 3.04), mat="Gold_Dark")

    # Domed brass lid + diamond finial on top of glass jar (peaks EXACT Z = 4.60)
    pm.lathe([(0.54, 4.28), (0.56, 4.32), (0.55, 4.37), (0.44, 4.44), (0.20, 4.50), (0.06, 4.53)], segs=14, center=(jx, jy, 0.0), mat="Gold", smooth=True)
    pm.sphere(0.075, (jx, jy, 4.54), u_segs=6, v_segs=4, mat="LanternRed_Bright", smooth=True)
    pm.torus(0.515, 0.022, major_segs=14, minor_segs=4, center=(jx, jy, 4.28), mat="Gold_Dark")

    # Side cup sleeve & wooden lemon bowl tucked at far back-left (bx = +1.58, by = +0.58)
    pm.cylinder(0.16, 0.16, 0.04, (1.60, 0.66, 3.02), segs=8, mat="Gold")
    for ci in range(3):
        pm.cylinder(0.145 - ci * 0.010, 0.12 - ci * 0.008, 0.20, (1.60, 0.66, 3.13 + ci * 0.085), segs=8, mat="Ceramic_Cream")
    pm.lathe([(0.16, 3.00), (0.30, 3.04), (0.34, 3.16), (0.32, 3.17)], segs=10, center=(1.54, -0.32, 0.0), mat="LightWood_H")
    for lx, ly, lz in ((1.46, -0.36, 3.18), (1.62, -0.26, 3.18), (1.53, -0.31, 3.27)):
        pm.sphere((0.082, 0.072, 0.068), (lx, ly, lz), u_segs=6, v_segs=4, mat="LemonRind")

    # Small recessed brass coaster mark? NO — keep right-front EsLimun_A pad 100% pure flat wood!

    # _Jar: thick contoured translucent glass cylinder (NO AO darkening!)
    jar_prof = [
        (0.46, 3.41),
        (0.52, 3.48),
        (0.54, 3.68),
        (0.54, 4.10),
        (0.52, 4.26),
        (0.48, 4.30),
        (0.44, 4.28),
        (0.48, 4.10),
        (0.48, 3.68),
        (0.44, 3.49),
        (0.40, 3.44),
    ]
    pj.lathe(jar_prof, segs=24, center=(jx, jy, 0.0), mat="WarmGlass", smooth=True)

    # _Isi: bright golden citrus lemonade inside with clean 0.045-stud radial inset (0 Z-fighting!)
    isi_prof = [
        (0.02, 3.46),
        (0.39, 3.47),
        (0.45, 3.62),
        (0.46, 4.02),
        (0.44, 4.12),
        (0.02, 4.13),
    ]
    pi.lathe(isi_prof, segs=20, center=(jx, jy, 0.0), mat="Drink_Lemon", smooth=True)
    # Floating bright ice cubes & lemon wheels on top surface of lemonade
    pi.box((0.20, 0.19, 0.14), (jx - 0.14, jy - 0.10, 4.12), mat="IceCube", bevel=0.03, segments=1, rot=(0.22, -0.15, 0.4))
    pi.box((0.18, 0.17, 0.13), (jx + 0.15, jy + 0.09, 4.11), mat="IceCube", bevel=0.025, segments=1, rot=(-0.18, 0.25, -0.5))
    pi.cylinder(0.18, 0.18, 0.05, (jx + 0.08, jy - 0.14, 4.13), segs=10, mat="LemonRind", rot=(0.24, 0.18, 0.0))

    ob_m = pm.build()
    ob_j = pj.build()
    ob_i = pi.build()

    nc.bake_object_atlas(ob_m, size=512, ao_strength=0.36, ao_distance=0.90, ao_samples=20)
    nc.bake_object_atlas(ob_j, size=256, ao_strength=0.0)
    nc.bake_object_atlas(ob_i, size=256, ao_strength=0.10, ao_distance=0.45, ao_samples=12)

    meta = nc.save_and_export(
        "NMT_SateMalam_Drink",
        "sate_malam",
        [ob_m, ob_j, ob_i],
        max_tris_per_mesh=3000,
        extra_meta={"es_limun_pad_roblox": [1.28, 3.00, -0.45], "tabletop_y_roblox": 3.00},
    )
    meta["previews"] = nc.render_views(
        "NMT_SateMalam_Drink",
        [ob_m, ob_j, ob_i],
        glass_names={"NMT_SateMalam_Drink_Jar"},
    )
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_WokApiMalam_Rack (5.60 x ~4.15 x 2.40 Roblox, open tiered rack!)
#    Matches WokApiMalam_Stove family + CookingService rack height (~4.3 stud)
# ---------------------------------------------------------------------------
def build_wok_rack():
    nc.reset_scene()
    mats = make_station_materials()
    pb = nc.PartBuilder("NMT_WokApiMalam_Rack", mats)

    # Exact outer footprint 5.60 x 2.40, open shelves clearly visible from gameplay 3Q angle!
    _legs(pb, (-2.54, 2.54), (-0.96, 0.96), 3.68, leg_w=0.26)
    pb.box((5.18, 1.98, 0.22), (0.0, 0.0, 0.24), mat="Charcoal")
    pb.box((5.10, 1.92, 1.56), (0.0, 0.0, 1.12), mat="DarkWood_V")

    _slats_front(pb, 9, 4.16, 0.36, 1.06, -0.99, 0.94)
    _frieze(pb, 5.14, -1.02, 1.72, height=0.24, n_diamonds=4, emblem=False)
    _side_panels(pb, 2.56, 1.66, 1.12, 1.04)

    # Clean rear storage shelves (+Y) — flush behind back wall, zero clipping!
    for dx in (-2.28, 0.0, 2.28):
        pb.box((0.12, 0.24, 1.48), (dx, 1.06, 1.12), mat="DarkWood_V")
    pb.box((4.68, 0.26, 0.07), (0.0, 1.06, 0.86), mat="LightWood_H")
    pb.box((4.68, 0.26, 0.07), (0.0, 1.06, 1.38), mat="LightWood_H")
    for jx, jm in ((-1.70, "Ceramic_Red"), (-1.20, "Ceramic_Amber"), (1.20, "Ceramic_Soy"), (1.70, "Ceramic_Cream")):
        pb.cylinder(0.11, 0.11, 0.28, (jx, 1.07, 1.04), segs=6, mat=jm, smooth=True)
        pb.cylinder(0.12, 0.12, 0.05, (jx, 1.07, 1.20), segs=6, mat="Gold", smooth=True)

    # Main workbench shelf (Z = 1.96..2.12, exact width 5.60 x depth 2.40!)
    pb.box((5.60, 2.40, 0.16), (0.0, 0.0, 2.04), mat="CounterTop", bevel=0.032, segments=1)

    # OPEN upper rack tier (Z = 3.22..3.34) — NO heavy opaque ceiling blocking items!
    pb.box((5.28, 1.48, 0.12), (0.0, 0.36, 3.26), mat="LightWood_H")
    # Slim structural corner iron collars holding upper shelf
    for px in (-2.54, 2.54):
        pb.box((0.30, 0.30, 0.09), (px, 0.96, 3.16), mat="Gold_Dark")
        pb.box((0.30, 0.30, 0.09), (px, -0.96, 3.16), mat="Gold_Dark")
    # Slim rear & top accent crossbars (leaves front & top completely OPEN!)
    pb.box((5.26, 0.12, 0.22), (0.0, 1.04, 3.58), mat="LanternRed")
    pb.box((5.30, 0.14, 0.05), (0.0, 1.04, 3.71), mat="Gold")
    for sgn in (-1, 1):
        pb.box((0.10, 1.92, 0.10), (sgn * 2.54, 0.0, 3.60), mat="DarkWood_H")
        # Side utensil rail tucked strictly inside X = +/-2.80 (exact 5.60 width!)
        pb.cylinder(0.036, 0.036, 1.62, (sgn * 2.66, 0.0, 2.86), segs=6, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))
        pb.cylinder(0.042, 0.042, 0.16, (sgn * 2.58, -0.76, 2.86), segs=6, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))
        pb.cylinder(0.042, 0.042, 0.16, (sgn * 2.58, 0.76, 2.86), segs=6, mat="Gold_Dark", rot=(0.0, math.pi / 2, 0.0))

    # Hanging wok ladle & skimmer neatly tucked inside exact X <= 2.80 on right side rail
    for hy, um in ((-0.26, "Iron_Seasoned"), (0.26, "Gold_Dark")):
        pb.cylinder(0.025, 0.025, 0.56, (2.66, hy, 2.56), segs=6, mat="Charcoal")
        pb.lathe([(0.04, 0.0), (0.115, 0.04), (0.135, 0.10), (0.11, 0.11)], segs=8, center=(2.66, hy, 2.18), mat=um, smooth=True)

    # --- LOWER / MAIN WORKBENCH GOODS (Z top = 2.120, fully visible!) ---
    for tx in (-1.82, -0.96):
        pb.box((0.72, 0.54, 0.09), (tx, -0.18, 2.165), mat="Iron_Matte")
        pb.sphere((0.30, 0.22, 0.14), (tx, -0.18, 2.25), u_segs=6, v_segs=4, mat="WokMound", noise_amp=0.18, seed=int(abs(tx) * 17))
    pb.box((1.06, 0.62, 0.28), (0.04, -0.22, 2.26), mat="LightWood_H")
    for vi in range(4):
        pb.sphere((0.16, 0.14, 0.12), (-0.28 + vi * 0.21, -0.22 + (0.06 if vi % 2 else -0.05), 2.42), u_segs=5, v_segs=3, mat="PlantGreen" if vi % 2 == 0 else "LeafLight", noise_amp=0.20, seed=40 + vi)
    pb.sphere((0.08, 0.06, 0.055), (0.34, -0.08, 2.42), u_segs=5, v_segs=3, mat="ChiliRed")
    for bi in range(2):
        pb.lathe([(0.13, 0.0), (0.28, 0.05), (0.31, 0.16), (0.27, 0.17)], segs=10, center=(1.12, -0.16, 2.12 + bi * 0.085), mat="Ceramic_Cream", smooth=True)
    _ceramic_bottle(pb, 1.72, 0.14, 2.12, r=0.11, h=0.34, body_mat="Ceramic_Red", neck_mat="Ceramic_Red", cap_mat="Gold", segs=8, add_collar=False)
    _ceramic_bottle(pb, 2.08, 0.24, 2.12, r=0.11, h=0.30, body_mat="Ceramic_Amber", neck_mat="Ceramic_Amber", cap_mat="DarkWood_H", segs=8, add_collar=False)

    # --- UPPER OPEN SHELF GOODS (Z top = 3.320, iconic silhouette!) ---
    bowl_prof = [(0.14, 0.0), (0.31, 0.06), (0.35, 0.18), (0.31, 0.19)]
    for sx, cnt in ((-1.78, 4), (-0.98, 3)):
        for bi in range(cnt):
            bz = 3.32 + bi * 0.12
            pb.lathe(bowl_prof, segs=10, center=(sx, 0.36, bz), mat="Ceramic_Cream", smooth=True)
            pb.cylinder(0.355, 0.355, 0.032, (sx, 0.36, bz + 0.155), segs=10, mat="LanternRed", smooth=True)
    # Round stacked Bamboo dimsum steamer baskets (peaks ~4.14 stud!)
    for bi, bz in enumerate((3.32, 3.60)):
        pb.cylinder(0.42, 0.42, 0.26, (0.06, 0.36, bz + 0.13), segs=10, mat="Bamboo", smooth=True)
        pb.cylinder(0.435, 0.435, 0.04, (0.06, 0.36, bz + 0.24), segs=10, mat="DarkWood_H", smooth=True)
    pb.lathe([(0.44, 3.86), (0.43, 3.94), (0.30, 4.04), (0.08, 4.07)], segs=10, center=(0.06, 0.36, 0.0), mat="Bamboo", smooth=True)
    pb.box((0.20, 0.06, 0.07), (0.06, 0.36, 4.10), mat="Gold")
    for jx, jm in ((1.04, "Ceramic_Red"), (1.44, "Ceramic_Amber"), (1.84, "Ceramic_Soy")):
        pb.cylinder(0.14, 0.14, 0.34, (jx, 0.36, 3.49), segs=8, mat=jm, smooth=True)
        pb.cylinder(0.15, 0.15, 0.06, (jx, 0.36, 3.68), segs=8, mat="Gold", smooth=True)
    pb.box((0.46, 0.56, 0.28), (2.26, 0.36, 3.46), mat="LightWood_H")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.36, ao_distance=0.95, ao_samples=20)
    meta = nc.save_and_export("NMT_WokApiMalam_Rack", "wok_api_malam", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_WokApiMalam_Rack", [ob])
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_WokApiMalam_Sauce (4.20 x 3.00 x 2.80 Roblox, single mesh)
#    3 HERO varied-height sauce bottles (Palette colors) + wide EMPTY front plating deck!
# ---------------------------------------------------------------------------
def build_wok_sauce():
    nc.reset_scene()
    mats = make_station_materials()
    pb = nc.PartBuilder("NMT_WokApiMalam_Sauce", mats)

    _legs(pb, (-1.82, 1.82), (-1.06, 1.06), 2.06, leg_w=0.26)
    pb.box((3.64, 2.02, 0.22), (0.0, -0.02, 0.24), mat="Charcoal")
    pb.box((3.58, 1.96, 1.72), (0.0, -0.02, 1.18), mat="DarkWood_V")

    _slats_front(pb, 7, 2.72, 0.34, 1.28, -1.02, 1.06)
    _frieze(pb, 3.52, -1.04, 1.88, height=0.24, n_diamonds=2, emblem=True)
    _side_panels(pb, 1.80, 1.66, 1.24, 1.20)
    _rear_shelves(pb, 3.38, 1.06, 0.36, 2.04, n_levels=2, crates=True)

    # Thick oiled countertop slab — EXACT 4.20 x 2.80, top at Z = 2.240
    pb.box((4.20, 2.80, 0.18), (0.0, 0.0, 2.15), mat="CounterTop", bevel=0.032, segments=2)
    for lx in (-1.95, 1.95):
        for ly in (-1.25, 1.25):
            pb.box((0.24, 0.24, 0.07), (lx, ly, 2.08), mat="Gold_Dark")

    # Small recessed wooden bottle caddy bar along back-center (+Y)
    pb.box((2.32, 0.66, 0.07), (-0.08, 0.66, 2.275), mat="DarkWood_H", bevel=0.016, segments=1)
    pb.box((2.36, 0.06, 0.10), (-0.08, 0.34, 2.30), mat="Gold_Dark")

    # 3 HERO varied-height night-market sauce bottles (Palette colors, NO cool grey glass!)
    # 1. Tall Minyak Wijen / Sesame Oil (Gold amber ceramic, Red cap) — peaks EXACT Z = 3.000!
    _ceramic_bottle(pb, -0.88, 0.66, 2.31, r=0.175, h=0.43, body_mat="Ceramic_Amber", neck_mat="Ceramic_Amber", cap_mat="LanternRed_Bright", label_mat="WarmCream")
    # 2. Medium Kecap Manis / Sweet Soy (Dark wood ceramic, Gold cap)
    _ceramic_bottle(pb, -0.08, 0.66, 2.31, r=0.20, h=0.36, body_mat="Ceramic_Soy", neck_mat="Ceramic_Soy", cap_mat="Gold", label_mat="LanternRed")
    # 3. Compact Sambal Cabai / Chili Sauce (Lantern Red ceramic, WarmCream cap)
    _ceramic_bottle(pb, 0.72, 0.66, 2.31, r=0.185, h=0.28, body_mat="Ceramic_Red", neck_mat="Ceramic_Red", cap_mat="WarmCream", label_mat="Gold")

    # Small garnish ramekin tucked at back-right (chopped scallions + chili)
    pb.lathe([(0.16, 2.24), (0.28, 2.29), (0.31, 2.45), (0.27, 2.46)], segs=12, center=(1.50, 0.62, 0.0), mat="Ceramic_Cream", smooth=True)
    for gi in range(5):
        a = gi * (2.0 * math.pi / 5.0)
        mk = "LeafLight" if gi % 2 == 0 else ("ChiliRed" if gi == 1 else "PlantGreen")
        pb.sphere((0.085, 0.075, 0.062), (1.50 + 0.11 * math.cos(a), 0.62 + 0.11 * math.sin(a), 2.46), u_segs=6, v_segs=3, mat=mk)

    # Neat stack of 5 WarmCream serving plates tucked at back-left (leaves front deck 100% OPEN!)
    for pi in range(5):
        pb.cylinder(0.32, 0.36, 0.042, (-1.56, 0.56, 2.26 + pi * 0.048), segs=12, mat="Ceramic_Cream", smooth=True)

    # Wide flat EMPTY plating mat strip on front center so plating reads clearly & safely
    pb.box((2.60, 0.92, 0.02), (0.0, -0.58, 2.250), mat="LightWood_H", bevel=0.008, segments=1)
    # Slim gold end trim lines flush on wood board
    for sx in (-1.28, 1.28):
        pb.box((0.04, 0.92, 0.024), (sx, -0.58, 2.252), mat="Gold_Dark")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.36, ao_distance=0.90, ao_samples=20)
    meta = nc.save_and_export("NMT_WokApiMalam_Sauce", "wok_api_malam", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_WokApiMalam_Sauce", [ob])
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_KedaiBoba_Pot (3.60 x ~4.02 x 2.80 Roblox, 2 sub-meshes: _Panci + _Tutup)
#    Domed GOLD lid sits FLUSH on the pot rim (zero floating!) and lifts cleanly in Studio!
#    Peak ~4.02 stud — safely below both prompt Y=4.2 and Studio billboard bottom (~5.3)!
# ---------------------------------------------------------------------------
def build_boba_pot():
    nc.reset_scene()
    mats = make_station_materials()
    pp = nc.PartBuilder("NMT_KedaiBoba_Pot_Panci", mats)
    pt = nc.PartBuilder("NMT_KedaiBoba_Pot_Tutup", mats)

    # Cabinet matching KedaiBoba_Dispenser (exact 3.60 x 2.80 footprint)
    _legs(pp, (-1.52, 1.52), (-1.06, 1.06), 2.16, leg_w=0.26)
    pp.box((3.04, 2.02, 0.22), (0.0, -0.02, 0.24), mat="Charcoal")
    pp.box((2.98, 1.96, 1.82), (0.0, -0.02, 1.24), mat="DarkWood_V")

    _slats_front(pp, 5, 2.16, 0.36, 1.32, -1.02, 1.08)
    _frieze(pp, 2.96, -1.04, 1.96, height=0.24, n_diamonds=2, emblem=True)
    _side_panels(pp, 1.50, 1.66, 1.32, 1.26)
    _rear_shelves(pp, 2.82, 1.06, 0.36, 2.14, n_levels=2, crates=True)

    # Thick tabletop slab — EXACT 3.60 x 2.80, top at Z = 2.340
    pp.box((3.60, 2.80, 0.18), (0.0, 0.0, 2.25), mat="CounterTop", bevel=0.032, segments=1)

    # Compact heavy cast-iron gas burner base slightly left-center (bx = +0.26, by = +0.02)
    px, py = 0.26, 0.02
    pp.box((1.90, 1.82, 0.22), (px, py, 2.45), mat="Iron_Matte", bevel=0.024, segments=1)
    pp.box((1.94, 0.06, 0.06), (px, py - 0.90, 2.52), mat="Gold_Dark")
    # Burner front dial knobs (Gold + LanternRed pointer) facing -Y player!
    for kx in (px - 0.42, px + 0.42):
        pp.cylinder(0.11, 0.12, 0.07, (kx, py - 0.93, 2.46), segs=8, mat="Charcoal", rot=(math.pi / 2, 0.0, 0.0))
        pp.cylinder(0.075, 0.075, 0.06, (kx, py - 0.97, 2.46), segs=8, mat="Gold", rot=(math.pi / 2, 0.0, 0.0))
        pp.box((0.14, 0.04, 0.04), (kx, py - 1.00, 2.46), mat="LanternRed_Bright")
    # Subtle warm ember ring under the pot
    pp.torus(0.62, 0.055, major_segs=14, minor_segs=4, center=(px, py, 2.58), mat="Ember", smooth=True)
    # 6 brass grate lugs supporting the pot bottom cleanly
    for ci in range(6):
        ang = ci * (math.pi / 3.0)
        pp.box((0.20, 0.10, 0.12), (px + 0.72 * math.cos(ang), py + 0.72 * math.sin(ang), 2.61), mat="Gold_Dark", rot=(0.0, 0.0, ang))

    # LARGE heroic seasoned cast-iron Boba stockpot (bottom Z=2.60, rim Z=3.48)
    pot_prof = [
        (0.02, 2.60),
        (0.64, 2.60),
        (0.76, 2.68),
        (0.84, 2.86),
        (0.86, 3.24),
        (0.88, 3.42),
        (0.92, 3.46),
        (0.92, 3.50),  # rolled top rim lip at exact Z = 3.500!
        (0.84, 3.50),
        (0.80, 3.36),
        (0.76, 2.82),
        (0.02, 2.74),
    ]
    pp.lathe(pot_prof, segs=20, center=(px, py, 0.0), mat="Iron_Seasoned", smooth=True)
    pp.torus(0.868, 0.026, major_segs=20, minor_segs=4, center=(px, py, 3.24), mat="Gold", smooth=True)
    pp.torus(0.855, 0.022, major_segs=20, minor_segs=4, center=(px, py, 2.88), mat="Gold_Dark", smooth=True)
    for sgn in (-1, 1):
        pp.box((0.12, 0.36, 0.14), (px + sgn * 0.88, py, 3.26), mat="Charcoal")
        pp.tube(
            [
                (px + sgn * 0.88, py - 0.16, 3.26),
                (px + sgn * 1.07, py - 0.14, 3.30),
                (px + sgn * 1.09, py, 3.31),
                (px + sgn * 1.07, py + 0.14, 3.30),
                (px + sgn * 0.88, py + 0.16, 3.26),
            ],
            0.044, segs=6, mat="Gold", smooth=True,
        )

    pp.cylinder(0.78, 0.78, 0.06, (px, py, 3.26), segs=16, mat="Drink_Boba", smooth=True)
    rng = random.Random(41)
    for bi in range(10):
        ang = rng.uniform(0, 6.28)
        rr = rng.uniform(0.08, 0.58)
        pp.sphere((0.085, 0.085, 0.072), (px + rr * math.cos(ang), py + rr * math.sin(ang), 3.30), u_segs=5, v_segs=3, mat="BobaPearl", smooth=True)

    pp.cylinder(0.22, 0.24, 0.36, (-1.22, 0.56, 2.52), segs=10, mat="Ceramic_Cream", smooth=True)
    pp.cylinder(0.25, 0.25, 0.05, (-1.22, 0.56, 2.72), segs=10, mat="Gold", smooth=True)
    pp.sphere(0.055, (-1.22, 0.56, 2.77), u_segs=6, v_segs=3, mat="Gold")
    pp.box((0.50, 0.26, 0.05), (-1.22, -0.44, 2.365), mat="LightWood_H")
    pp.cylinder(0.028, 0.024, 0.62, (-1.20, -0.26, 2.46), segs=6, mat="DarkWood_H", rot=(math.pi * 0.44, 0.0, -0.22))
    pp.lathe([(0.04, 2.39), (0.14, 2.43), (0.16, 2.50), (0.13, 2.51)], segs=8, center=(-1.28, -0.58, 0.0), mat="Gold", smooth=True)

    lid_prof = [
        (0.02, 3.81),
        (0.24, 3.79),
        (0.56, 3.72),
        (0.78, 3.60),
        (0.88, 3.52),
        (0.935, 3.505),
        (0.935, 3.485),
        (0.86, 3.485),
        (0.78, 3.56),
        (0.52, 3.68),
        (0.02, 3.74),
    ]
    pt.lathe(lid_prof, segs=20, center=(px, py, 0.0), mat="Gold_Hammered", smooth=True)
    pt.torus(0.90, 0.026, major_segs=20, minor_segs=4, center=(px, py, 3.505), mat="Charcoal")
    pt.torus(0.60, 0.018, major_segs=16, minor_segs=4, center=(px, py, 3.71), mat="LanternRed_Bright")
    # Turned wooden knob handle on top of brass collar (peaks EXACT ~4.02!)
    pt.cylinder(0.14, 0.10, 0.10, (px, py, 3.85), segs=12, mat="Charcoal", smooth=True)
    pt.sphere((0.14, 0.14, 0.10), (px, py, 3.94), u_segs=10, v_segs=6, mat="DarkWood_V", smooth=True)
    pt.cylinder(0.07, 0.07, 0.03, (px, py, 4.005), segs=10, mat="Gold")

    ob_p = pp.build()
    ob_l = pt.build()
    nc.bake_object_atlas(ob_p, size=512, ao_strength=0.38, ao_distance=0.90, ao_samples=20)
    nc.bake_object_atlas(ob_l, size=512, ao_strength=0.30, ao_distance=0.70, ao_samples=20)
    meta = nc.save_and_export(
        "NMT_KedaiBoba_Pot",
        "kedai_boba",
        [ob_p, ob_l],
        max_tris_per_mesh=3000,
        extra_meta={"pot_center_roblox": [-px, 0.0, py], "lid_rest_y_roblox": 3.495},
    )
    meta["previews"] = nc.render_views("NMT_KedaiBoba_Pot", [ob_p, ob_l])
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_KedaiBoba_Topping (4.20 x ~3.22 x 2.40 Roblox, single mesh)
#    OPEN brass gallery rail (no opaque cream lid blocking toppings!)
#    3 topping bins at Roblox LEFT-CENTER (-1.30, -0.45, +0.40) -> Blender (+1.30, +0.45, -0.40)
#    Cup sealer machine at Roblox RIGHT (+1.42) -> Blender (-1.42)
# ---------------------------------------------------------------------------
def build_boba_topping():
    nc.reset_scene()
    mats = make_station_materials()
    pb = nc.PartBuilder("NMT_KedaiBoba_Topping", mats)

    # Matching KedaiBoba_Dispenser cabinet (exact 4.20 x 2.40 footprint)
    _legs(pb, (-1.84, 1.84), (-0.96, 0.96), 2.26, leg_w=0.26)
    pb.box((3.68, 1.98, 0.22), (0.0, 0.0, 0.24), mat="Charcoal")
    pb.box((3.62, 1.92, 1.94), (0.0, 0.0, 1.30), mat="DarkWood_V")

    _slats_front(pb, 8, 2.94, 0.32, 1.48, -0.99, 1.24)
    _frieze(pb, 3.60, -1.01, 2.08, height=0.24, n_diamonds=2, emblem=True)
    _side_panels(pb, 1.82, 1.60, 1.36, 1.34)
    _rear_shelves(pb, 3.44, 1.00, 0.36, 2.24, n_levels=2, crates=True)

    # Countertop slab — EXACT 4.20 x 2.40, flat top at Z = 2.420 (front edge comfortably clear!)
    pb.box((4.20, 2.40, 0.18), (0.0, 0.0, 2.33), mat="CounterTop", bevel=0.032, segments=2)

    # Cold topping well tray on LEFT-CENTER (bx = +0.46 -> rx = -0.46, spans bx [-0.82..+1.74]!)
    well_x, well_y = 0.46, -0.10
    pb.box((2.58, 0.96, 0.14), (well_x, well_y, 2.49), mat="Iron_Matte", bevel=0.022, segments=1)
    # 3 distinct mini topping pans (player left -> right: Boba, Krim, Irisan Lemon!)
    # Roblox left = +Blender X, Roblox right = -Blender X!
    pan_defs = [
        (well_x + 0.80, "Boba",  "LanternRed"),
        (well_x + 0.00, "Krim",  "WarmCream"),
        (well_x - 0.80, "Lemon", "Gold"),
    ]
    for px, kind, tab_mat in pan_defs:
        pb.box((0.72, 0.78, 0.12), (px, well_y, 2.60), mat="Iron_Seasoned", bevel=0.018, segments=1)
        if kind == "Boba":
            pb.box((0.62, 0.68, 0.06), (px, well_y, 2.65), mat="Drink_Boba")
            for bi in range(9):
                bx_p = px - 0.20 + (bi % 3) * 0.20
                by_p = well_y - 0.20 + (bi // 3) * 0.20
                pb.sphere((0.068, 0.068, 0.056), (bx_p, by_p, 2.695), u_segs=6, v_segs=3, mat="BobaPearl", smooth=True)
            pb.cylinder(0.022, 0.020, 0.28, (px + 0.12, well_y + 0.14, 2.75), segs=5, mat="Gold", rot=(-0.45, 0.35, 0.0))
        elif kind == "Krim":
            pb.box((0.62, 0.68, 0.07), (px, well_y, 2.655), mat="Ceramic_Cream")
            pb.sphere((0.20, 0.20, 0.11), (px, well_y, 2.71), u_segs=8, v_segs=5, mat="WarmCream", smooth=True)
            pb.sphere((0.12, 0.12, 0.09), (px + 0.02, well_y, 2.79), u_segs=8, v_segs=4, mat="CreamStripe", smooth=True)
            pb.sphere((0.05, 0.05, 0.055), (px + 0.03, well_y, 2.85), u_segs=6, v_segs=3, mat="WarmCream", smooth=True)
        else:
            pb.box((0.62, 0.68, 0.05), (px, well_y, 2.645), mat="Ceramic_Amber")
            for li, (ox, oy, tilt) in enumerate(((-0.14, -0.14, 0.18), (0.14, -0.10, -0.22), (-0.10, 0.14, 0.16), (0.12, 0.15, -0.18))):
                pb.cylinder(0.145, 0.145, 0.038, (px + ox, well_y + oy, 2.69 + (li % 2) * 0.025), segs=10, mat="LemonRind", rot=(tilt, 0.0, 0.0), smooth=True)
                pb.cylinder(0.115, 0.115, 0.044, (px + ox, well_y + oy, 2.69 + (li % 2) * 0.025), segs=10, mat="BulbLight", rot=(tilt, 0.0, 0.0), smooth=True)
        # Colored label tab on front lip of each pan
        pb.box((0.34, 0.045, 0.095), (px, well_y - 0.41, 2.61), mat=tab_mat)

    # OPEN low-profile brass gallery rail (NEVER covers toppings from above/3Q!)
    for gx in (well_x - 1.30, well_x + 1.30):
        pb.box((0.065, 0.065, 0.36), (gx, well_y + 0.48, 2.64), mat="Gold")
        pb.box((0.065, 0.065, 0.18), (gx, well_y - 0.48, 2.55), mat="Gold")
    pb.box((2.68, 0.06, 0.06), (well_x, well_y + 0.48, 2.83), mat="Gold")
    pb.box((2.68, 0.05, 0.05), (well_x, well_y - 0.48, 2.64), mat="Gold_Dark")
    for sgn in (-1, 1):
        pb.tube([(well_x + sgn * 1.30, well_y - 0.48, 2.64), (well_x + sgn * 1.30, well_y + 0.48, 2.83)], 0.028, segs=6, mat="Gold")

    # Cup stacks & straw canister tucked cleanly at back-left behind topping tray (by = +0.76)
    for sx in (1.36, 0.96):
        pb.cylinder(0.145, 0.145, 0.035, (sx, 0.78, 2.435), segs=10, mat="Gold")
        for ci in range(3):
            pb.cylinder(0.135 - ci * 0.009, 0.11 - ci * 0.008, 0.17, (sx, 0.78, 2.53 + ci * 0.075), segs=10, mat="Ceramic_Cream" if ci % 2 == 0 else "CreamStripe")
    pb.cylinder(0.125, 0.125, 0.36, (0.48, 0.78, 2.60), segs=10, mat="Iron_Matte", smooth=True)
    for si in range(4):
        a = si * (math.pi / 2) + 0.4
        pb.cylinder(0.020, 0.020, 0.36, (0.48 + 0.045 * math.cos(a), 0.78 + 0.045 * math.sin(a), 2.72), segs=5, mat="LanternRed_Bright" if si % 2 == 0 else "WarmCream", rot=(0.08 * math.sin(a), 0.08 * math.cos(a), 0.0))

    # HERO Stylized Cup Sealer Machine on RIGHT side (bx = -1.42 -> rx = +1.42!)
    sx_m, sy_m = -1.42, 0.06
    # Heavy charcoal base plate + recessed cup bay + twin side uprights
    pb.box((0.86, 0.88, 0.10), (sx_m, sy_m, 2.47), mat="Charcoal", bevel=0.018, segments=1)
    # Recessed cup inside bay (cream cup with red stripe ready to be sealed!)
    pb.cylinder(0.145, 0.115, 0.28, (sx_m, sy_m - 0.12, 2.66), segs=10, mat="Ceramic_Cream", smooth=True)
    pb.torus(0.146, 0.016, major_segs=10, minor_segs=4, center=(sx_m, sy_m - 0.12, 2.80), mat="Gold")
    # Solid rear tower housing
    pb.box((0.78, 0.44, 0.70), (sx_m, sy_m + 0.22, 2.84), mat="Charcoal", bevel=0.024, segments=1)
    # Front control strip (LanternRed accent + Gold/BulbLight power button!)
    pb.box((0.68, 0.05, 0.12), (sx_m, sy_m - 0.01, 3.06), mat="LanternRed")
    pb.sphere(0.036, (sx_m - 0.20, sy_m - 0.04, 3.06), u_segs=6, v_segs=3, mat="BulbLight")
    pb.sphere(0.036, (sx_m + 0.20, sy_m - 0.04, 3.06), u_segs=6, v_segs=3, mat="Gold")
    # Overhanging upper sealing head + brass arch arms
    pb.box((0.80, 0.62, 0.14), (sx_m, sy_m - 0.08, 3.15), mat="Iron_Seasoned", bevel=0.020, segments=1)
    # Twin visible sealing-film spools on top-sides (WarmCream + LanternRed film!)
    for sgn, fm in ((-1, "WarmCream"), (1, "LanternRed_Bright")):
        pb.cylinder(0.085, 0.085, 0.56, (sx_m + sgn * 0.24, sy_m + 0.08, 3.00), segs=10, mat=fm, rot=(0.0, math.pi / 2, 0.0))
        pb.cylinder(0.115, 0.115, 0.03, (sx_m + sgn * 0.42, sy_m + 0.08, 3.00), segs=10, mat="Gold", rot=(0.0, math.pi / 2, 0.0))
    # Side bent brass press lever handle
    pb.tube(
        [(sx_m - 0.41, sy_m + 0.06, 2.86), (sx_m - 0.54, sy_m - 0.12, 2.94), (sx_m - 0.54, sy_m - 0.34, 2.86)],
        0.030, segs=6, mat="Gold", smooth=True,
    )
    pb.sphere(0.052, (sx_m - 0.54, sy_m - 0.35, 2.85), u_segs=8, v_segs=4, mat="LanternRed_Bright")

    ob = pb.build()
    nc.bake_object_atlas(ob, size=512, ao_strength=0.36, ao_distance=0.90, ao_samples=20)
    meta = nc.save_and_export("NMT_KedaiBoba_Topping", "kedai_boba", [ob], max_tris_per_mesh=3000)
    meta["previews"] = nc.render_views("NMT_KedaiBoba_Topping", [ob])
    return meta


BUILDERS = {
    "NMT_SateMalam_Prep": build_sate_prep,
    "NMT_SateMalam_Drink": build_sate_drink,
    "NMT_WokApiMalam_Rack": build_wok_rack,
    "NMT_WokApiMalam_Sauce": build_wok_sauce,
    "NMT_KedaiBoba_Pot": build_boba_pot,
    "NMT_KedaiBoba_Topping": build_boba_topping,
}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    args = ap.parse_args(argv)
    names = [n.strip() for n in args.only.split(",") if n.strip()] or list(BUILDERS.keys())
    report_path = os.path.join(nc.EXPORT_DIR, "gelombang4a_report.json")
    report = {}
    if os.path.exists(report_path):
        try:
            report = json.load(open(report_path, "r", encoding="utf-8"))
        except Exception:
            report = {}
    for name in names:
        if name not in BUILDERS:
            print("Unknown asset:", name)
            continue
        print("=== BUILD", name)
        meta = BUILDERS[name]()
        report[name] = meta
        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
    print("[DONE] gelombang 4A report ->", report_path)


if __name__ == "__main__":
    main()

"""Build the 6 redesigned Night Market Tycoon food and drink props.

Preserves exact sub-mesh splits required by CookingService dynamic tinting:
  - NMT_Menu_BobaCup_A:   _Cup (transparent), _Isi (tint), _Tutup (100% opaque)
  - NMT_Menu_EsLimun_A:   _Gelas (transparent), _Isi (tint), _Aksen (100% opaque)
  - NMT_Menu_JagungBakar: _Bonggol (tint, sculpted kernel ridges!), _Tangkai (husks + stick)
  - NMT_Menu_Sate_A:      _Daging (tint, sculpted chunks!), _Tusuk (skewers)
  - NMT_Menu_Sate_B:      _Daging (tint, thick lamb chunks!), _Tusuk (skewers + leaf + chili)
  - NMT_Menu_Wok_A:       _Wajan (spun carbon steel + wood handle), _Isi (tint, tossed mound!)

Run:
  blender --background --python build_foods.py [-- --only Name1,Name2]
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
# 1. NMT_Menu_BobaCup_A (~0.78 x 1.403 x 0.78, 3 sub-meshes, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_boba_cup():
    nc.reset_scene()
    mats = nc.make_palette_materials()

    # _Cup: translucent tapered outer cup wall (NO AO darkening!)
    pc = nc.PartBuilder("NMT_Menu_BobaCup_A_Cup", mats)
    cup_prof = [
        (0.245, 0.068),
        (0.268, 0.14),
        (0.305, 0.48),
        (0.342, 0.84),
        (0.354, 0.905),
        (0.332, 0.905),
        (0.320, 0.84),
        (0.282, 0.48),
        (0.245, 0.14),
        (0.225, 0.095),
    ]
    pc.lathe(cup_prof, segs=28, center=(0.0, 0.0, 0.0), mat="Glass", smooth=True)

    # _Isi: inset liquid body (clean margin inside _Cup -> 0 Z-fighting!)
    pi = nc.PartBuilder("NMT_Menu_BobaCup_A_Isi", mats)
    isi_prof = [
        (0.215, 0.095),
        (0.240, 0.16),
        (0.278, 0.50),
        (0.312, 0.84),
        (0.308, 0.862),
        (0.240, 0.868),
        (0.020, 0.866),
    ]
    pi.lathe(isi_prof, segs=24, center=(0.0, 0.0, 0.0), mat="Drink_Boba", smooth=True)

    # _Tutup: 100% opaque base ring, collar rim, domed carnival seal lid, striped straw!
    pt = nc.PartBuilder("NMT_Menu_BobaCup_A_Tutup", mats)
    # Heavy stepped gold base foot ring (sits flush at Z=0.000)
    base_prof = [(0.260, 0.0), (0.270, 0.025), (0.258, 0.072), (0.02, 0.076)]
    pt.lathe(base_prof, segs=18, mat="Gold", smooth=True)
    pt.torus(0.296, 0.014, major_segs=18, minor_segs=5, center=(0.0, 0.0, 0.34), mat="Gold_Dark", smooth=True)
    lid_prof = [
        (0.360, 0.885),
        (0.390, 0.905),
        (0.390, 0.935),
        (0.365, 0.958),
        (0.315, 1.005),
        (0.180, 1.038),
        (0.078, 1.045),
        (0.020, 1.015),
    ]
    pt.lathe(lid_prof, segs=20, mat="WarmCream", smooth=True)
    pt.torus(0.362, 0.018, major_segs=20, minor_segs=5, center=(0.0, 0.0, 0.905), mat="Gold", smooth=True)
    pt.cylinder(0.072, 0.064, 0.045, (0.0, 0.0, 1.045), segs=12, mat="Gold")

    tilt = math.radians(10.0)
    straw_base = Vector((0.0, 0.0, 0.94))
    straw_dir = Vector((math.sin(tilt), -math.sin(tilt) * 0.25, math.cos(tilt))).normalized()
    n_bands = 6
    band_len = 0.455 / n_bands
    for bi in range(n_bands):
        p0 = straw_base + straw_dir * (bi * band_len)
        p1 = straw_base + straw_dir * ((bi + 1) * band_len + 0.003)
        mk = "LanternRed_Bright" if bi % 2 == 0 else "CreamStripe"
        pt.tube([tuple(p0), tuple(p1)], 0.044, segs=8, mat=mk, smooth=True)

    ob_c = pc.build()
    ob_i = pi.build()
    ob_t = pt.build()

    nc.bake_object_atlas(ob_c, size=256, ao_strength=0.0)
    nc.bake_object_atlas(ob_i, size=256, ao_strength=0.12, ao_distance=0.4, ao_samples=12)
    nc.bake_object_atlas(ob_t, size=512, ao_strength=0.28, ao_distance=0.4, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_BobaCup_A", "kedai_boba", [ob_c, ob_i, ob_t], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_BobaCup_A", [ob_c, ob_i, ob_t], glass_names={"NMT_Menu_BobaCup_A_Cup"})
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_Menu_EsLimun_A (~1.15 x 1.20 x 0.80, 3 sub-meshes, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_es_limun():
    nc.reset_scene()
    mats = nc.make_palette_materials()

    # _Gelas: classic stout night-market lemonade glass mug + ergonomic curved handle
    pg = nc.PartBuilder("NMT_Menu_EsLimun_A_Gelas", mats)
    mug_prof = [
        (0.320, 0.065),
        (0.352, 0.095),
        (0.365, 0.20),
        (0.372, 0.56),
        (0.380, 0.82),
        (0.385, 0.858),
        (0.365, 0.868),
        (0.345, 0.852),
        (0.335, 0.56),
        (0.322, 0.14),
        (0.285, 0.105),
    ]
    pg.lathe(mug_prof, segs=28, mat="Glass", smooth=True)
    # Rounded sturdy C-shaped glass handle on +X side (extends to ~+0.59)
    handle_pts = [
        (0.345, 0.0, 0.69),
        (0.49,  0.0, 0.68),
        (0.565, 0.0, 0.58),
        (0.570, 0.0, 0.42),
        (0.540, 0.0, 0.28),
        (0.460, 0.0, 0.22),
        (0.340, 0.0, 0.22),
    ]
    pg.tube(handle_pts, 0.046, segs=12, mat="Glass", smooth=True)

    # _Isi: bright golden citrus liquid body (clean inset!)
    pi = nc.PartBuilder("NMT_Menu_EsLimun_A_Isi", mats)
    isi_prof = [
        (0.275, 0.11),
        (0.312, 0.16),
        (0.328, 0.52),
        (0.330, 0.75),
        (0.295, 0.76),
        (0.020, 0.758),
    ]
    pi.lathe(isi_prof, segs=24, mat="Drink_Lemon", smooth=True)

    # _Aksen: opaque coaster, ice cubes, segmented lemon slice on rim, mint leaves, striped straw!
    pa = nc.PartBuilder("NMT_Menu_EsLimun_A_Aksen", mats)
    # Turned hardwood & brass-rimmed coaster (diameter exact 0.800 -> radius 0.400!)
    coaster_prof = [(0.388, 0.0), (0.400, 0.015), (0.400, 0.056), (0.382, 0.068), (0.02, 0.068)]
    pa.lathe(coaster_prof, segs=18, mat="DarkWood_H", smooth=True)
    pa.torus(0.394, 0.014, major_segs=18, minor_segs=5, center=(0.0, 0.0, 0.036), mat="Gold", smooth=True)

    pa.box((0.20, 0.20, 0.18), (0.09, -0.07, 0.76), mat="IceCube", bevel=0.036, segments=1, rot=(0.24, -0.18, 0.42), smooth=True)
    pa.box((0.18, 0.18, 0.16), (-0.08, 0.10, 0.73), mat="IceCube", bevel=0.034, segments=1, rot=(-0.20, 0.28, -0.55), smooth=True)

    lem_center = (-0.34, -0.02, 0.89)
    lem_rot = (0.18, math.radians(-58.0), 0.12)
    pa.cylinder(0.22, 0.22, 0.055, lem_center, segs=14, mat="LemonRind", rot=lem_rot, smooth=True)
    pa.cylinder(0.188, 0.188, 0.062, lem_center, segs=14, mat="WarmCream", rot=lem_rot, smooth=True)
    pa.cylinder(0.162, 0.162, 0.068, lem_center, segs=14, mat="BulbLight", rot=lem_rot, smooth=True)
    lem_m = Matrix.Translation(lem_center) @ Euler(lem_rot, "XYZ").to_matrix().to_4x4()
    for si in range(3):
        ang = si * math.pi / 3.0
        sub_c = (lem_m @ Vector((0.0, 0.0, 0.0))).to_tuple()
        pa.box((0.32, 0.016, 0.072), sub_c, mat="WarmCream", rot=tuple((Euler(lem_rot, "XYZ").to_matrix() @ Euler((0, 0, ang), "XYZ").to_matrix()).to_euler("XYZ")))

    for sgn, yaw, lift in ((-1, -0.35, 0.05), (1, 0.55, 0.02)):
        pts = [
            (-0.18, -0.10, 0.80),
            (-0.18 + sgn * 0.07, -0.16 - lift, 0.87),
            (-0.18 + sgn * 0.14, -0.22 - lift, 0.89),
            (-0.18 + sgn * 0.19, -0.26 - lift, 0.85),
        ]
        pa.ribbon_solid(pts, [0.02, 0.095, 0.082, 0.016], [0.010, 0.016, 0.014, 0.008], mat="LeafLight", smooth=True)

    sbase = Vector((0.06, -0.05, 0.42))
    sdir = Vector((0.20, 0.12, 0.97)).normalized()
    for bi in range(8):
        p0 = sbase + sdir * (bi * 0.10)
        p1 = sbase + sdir * ((bi + 1) * 0.10 + 0.003)
        mk = "LanternRed_Bright" if bi % 2 == 0 else "CreamStripe"
        pa.tube([tuple(p0), tuple(p1)], 0.026, segs=7, mat=mk, smooth=True)

    ob_g = pg.build()
    ob_i = pi.build()
    ob_a = pa.build()

    nc.bake_object_atlas(ob_g, size=256, ao_strength=0.0)
    nc.bake_object_atlas(ob_i, size=256, ao_strength=0.10, ao_distance=0.4, ao_samples=12)
    nc.bake_object_atlas(ob_a, size=512, ao_strength=0.28, ao_distance=0.45, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_EsLimun_A", "sate_malam", [ob_g, ob_i, ob_a], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_EsLimun_A", [ob_g, ob_i, ob_a], glass_names={"NMT_Menu_EsLimun_A_Gelas"})
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_Menu_JagungBakar (~1.40 x 0.43 x 1.52, 2 sub-meshes, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_jagung_bakar():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pb = nc.PartBuilder("NMT_Menu_JagungBakar_Bonggol", mats)
    pt = nc.PartBuilder("NMT_Menu_JagungBakar_Tangkai", mats)

    # Two plump roasted corn cobs side by side with sculpted organic kernel ridges!
    def kernel_mod(angle: float, z: float, idx: int) -> float:
        col_bump = 0.5 + 0.5 * math.cos(angle * 10.0)
        row_bump = 0.5 + 0.5 * math.sin(z * 50.0)
        return 0.91 + 0.125 * col_bump * row_bump

    cob_prof = [
        (0.02, -0.46),
        (0.16, -0.43),
        (0.20, -0.34),
        (0.21, -0.18),
        (0.21,  0.00),
        (0.205, 0.18),
        (0.188, 0.34),
        (0.150, 0.45),
        (0.092, 0.51),
        (0.02,  0.54),
    ]
    cobs = [
        (-0.34, 0.10, 0.225, -0.07),
        ( 0.34, 0.16, 0.225,  0.08),
    ]
    for cx, cy, cz, yaw in cobs:
        # Cob rotated horizontally facing forward (-Y = tip, +Y = handle? Match old: handle toward -Y front!)
        rot = (math.pi / 2, 0.0, yaw)
        pb.lathe(cob_prof, segs=20, center=(cx, cy, cz), mat="CornGolden", rot=rot, smooth=True, radial_mod=kernel_mod)

        # Transform helper aligned with cob axis (+Z local -> -Y forward!)
        m = Matrix.Translation((cx, cy, cz)) @ Euler(rot, "XYZ").to_matrix().to_4x4()

        # Bamboo stick handle poking out toward -Y (Wait: local -Z of cob = +Y after +90 X rot, check!)
        # With rot=(+pi/2, 0, 0): local (0,0,z) -> (0, -z, 0). So local z=-0.46 is at +Y, z=+0.54 is at -Y (tip).
        p0 = m @ Vector((0.0, 0.0, -0.94))
        p1 = m @ Vector((0.0, 0.0, -0.38))
        pt.tube([tuple(p0), tuple(p1)], [0.040, 0.046], segs=10, mat="Bamboo", smooth=True)
        # Rounded twine tie wrap collar right where husks peel back (snug around cob base!)
        tw = m @ Vector((0.0, 0.0, -0.44))
        pt.torus(0.112, 0.026, major_segs=16, minor_segs=6, center=tuple(tw), rot=rot, mat="Twine", smooth=True)

        # 3 layered curved peeled corn husks cradling the back of each cob smoothly!
        for hi, (ha, hlen, hw) in enumerate(((-0.75, 0.52, 0.21), (0.72, 0.50, 0.20), (3.14, 0.42, 0.21))):
            pts = []
            widths = []
            thicks = []
            sdirs = []
            for ti in range(5):
                t = ti / 4.0
                lz = -0.45 + t * hlen
                flare = 0.12 + t * 0.065 + (t ** 2) * 0.14
                lp = Vector((math.cos(ha) * flare, math.sin(ha) * flare, lz))
                wp = m @ lp
                if wp.z < 0.03:
                    wp.z = 0.03
                pts.append(tuple(wp))
                widths.append(hw * (1.0 - 0.65 * (t ** 1.4)))
                thicks.append(0.030 * (1.0 - 0.45 * t))
                sd = (m.to_3x3() @ Vector((-math.sin(ha), math.cos(ha), 0.0))).normalized()
                sdirs.append(tuple(sd))
            pt.ribbon_solid(pts, widths, thicks, side_dirs=sdirs, mat=("PlantGreen" if hi != 1 else "LeafLight"), smooth=True)

    ob_b = pb.build()
    ob_t = pt.build()

    # Lift exact min Z to 0.000
    min_z = min(min((ob.matrix_world @ Vector(c)).z for c in ob.bound_box) for ob in (ob_b, ob_t))
    for ob in (ob_b, ob_t):
        for v in ob.data.vertices:
            v.co.z -= min_z

    nc.bake_object_atlas(ob_b, size=256, ao_strength=0.22, ao_distance=0.4, ao_samples=16)
    nc.bake_object_atlas(ob_t, size=512, ao_strength=0.28, ao_distance=0.45, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_JagungBakar", "sate_malam", [ob_b, ob_t], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_JagungBakar", [ob_b, ob_t])
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Menu_Sate_A (~2.00 x 0.45 x 1.60, 2 sub-meshes, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_sate_a():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pd = nc.PartBuilder("NMT_Menu_Sate_A_Daging", mats)
    pt = nc.PartBuilder("NMT_Menu_Sate_A_Tusuk", mats)

    # 3 parallel chicken satay skewers (X = -0.68, 0.00, +0.68) sitting straight on grill grate!
    rng = random.Random(101)
    skewer_xs = (-0.68, 0.0, 0.68)
    for si, sx in enumerate(skewer_xs):
        y_shift = (si - 1) * 0.04
        # Tapered bamboo skewer with sharpened tip at -Y front & rounded paddle grip at +Y back
        pt.tube(
            [(sx, 0.76 + y_shift, 0.215), (sx, 0.10 + y_shift, 0.215), (sx, -0.64 + y_shift, 0.215), (sx, -0.76 + y_shift, 0.215)],
            [0.036, 0.032, 0.025, 0.008],
            segs=8,
            mat="Bamboo",
            smooth=True,
        )
        pt.cylinder(0.044, 0.040, 0.10, (sx, 0.65 + y_shift, 0.215), segs=8, mat="DarkWood_H", rot=(math.pi / 2, 0.0, 0.0))

        # 4 organic plump hand-cut grilled chicken chunks per skewer (varied tilts & shapes!)
        chunk_ys = (-0.42, -0.15, 0.12, 0.39)
        for ci, cy in enumerate(chunk_ys):
            rad = (
                rng.uniform(0.18, 0.225),
                rng.uniform(0.125, 0.145),
                rng.uniform(0.155, 0.195),
            )
            rot = (rng.uniform(-0.18, 0.18), rng.uniform(-0.22, 0.22), rng.uniform(-0.35, 0.35))
            pd.sphere(
                rad,
                (sx + rng.uniform(-0.02, 0.02), cy + y_shift, 0.22 + rng.uniform(-0.015, 0.015)),
                u_segs=8,
                v_segs=6,
                mat="ChickenMeat",
                rot=rot,
                noise_amp=0.22,
                seed=si * 17 + ci * 7,
                smooth=True,
            )

    ob_d = pd.build()
    ob_t = pt.build()

    # Ground exact bottom Z = 0.000
    min_z = min(min((ob.matrix_world @ Vector(c)).z for c in ob.bound_box) for ob in (ob_d, ob_t))
    for ob in (ob_d, ob_t):
        for v in ob.data.vertices:
            v.co.z -= min_z

    nc.bake_object_atlas(ob_d, size=256, ao_strength=0.20, ao_distance=0.35, ao_samples=16)
    nc.bake_object_atlas(ob_t, size=256, ao_strength=0.25, ao_distance=0.35, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_Sate_A", "sate_malam", [ob_d, ob_t], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_Sate_A", [ob_d, ob_t])
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_Menu_Sate_B (~1.72 x 0.49 x 1.65, 2 sub-meshes, <= 1500 tris)
#    Sate Kambing: bold V-formation 2 thick skewers + curved banana leaf + chilies!
# ---------------------------------------------------------------------------
def build_sate_b():
    nc.reset_scene()
    mats = nc.make_palette_materials()
    pd = nc.PartBuilder("NMT_Menu_Sate_B_Daging", mats)
    pt = nc.PartBuilder("NMT_Menu_Sate_B_Tusuk", mats)

    # Gently curved cupped banana leaf platter resting on Z = 0.00..0.11!
    leaf_pts = [
        (0.0, -0.78, 0.085),
        (0.0, -0.42, 0.042),
        (0.0,  0.00, 0.028),
        (0.0,  0.42, 0.042),
        (0.0,  0.78, 0.095),
    ]
    leaf_w = [0.68, 1.48, 1.66, 1.44, 0.56]
    leaf_t = [0.022, 0.036, 0.040, 0.036, 0.020]
    pt.ribbon_solid(leaf_pts, leaf_w, leaf_t, side_dirs=[(1, 0, 0)] * 5, mat="PlantGreen", smooth=True)
    # Central raised banana leaf vein rib
    rib_pts = [(0.0, y, z + 0.016) for (_, y, z) in leaf_pts]
    pt.tube(rib_pts, [0.018, 0.026, 0.030, 0.024, 0.014], segs=6, mat="LeafLight", smooth=True)

    # Vibrant sliced red chilies & small lime wedge accents resting on the banana leaf!
    chilies = [(-0.52, -0.34, 0.075, 0.4), (-0.42, -0.48, 0.078, -0.7), (0.50, -0.30, 0.075, 1.1)]
    for cx, cy, cz, yaw in chilies:
        pt.cylinder(0.068, 0.062, 0.045, (cx, cy, cz), segs=10, mat="ChiliRed", rot=(0.15, 0.0, yaw), bevel=0.008, smooth=True)
    # Tiny lime wedge accent
    pt.sphere((0.135, 0.09, 0.072), (0.56, -0.46, 0.088), u_segs=10, v_segs=6, mat="LeafLight", rot=(0.0, 0.0, -0.5), smooth=True)

    # 2 thick hearty lamb satay skewers fanned in unmistakable V-formation!
    rng = random.Random(202)
    for si, (base_x, yaw) in enumerate(((-0.22, math.radians(-16.0)), (0.22, math.radians(16.0)))):
        rot_z = Euler((0.0, 0.0, yaw), "XYZ").to_matrix()
        dir_v = (rot_z @ Vector((0.0, -1.0, 0.0))).normalized()
        origin = Vector((base_x, 0.56, 0.275))
        # Thick rounded bamboo skewer
        sk_pts = [
            tuple(origin - dir_v * 0.24),
            tuple(origin + dir_v * 0.72),
            tuple(origin + dir_v * 1.24),
            tuple(origin + dir_v * 1.38),
        ]
        pt.tube(sk_pts, [0.044, 0.040, 0.030, 0.010], segs=10, mat="Bamboo", smooth=True)
        # Wrapped grip handle end
        grip_c = origin - dir_v * 0.14
        pt.cylinder(0.056, 0.052, 0.14, tuple(grip_c), segs=10, mat="DarkWood_H", rot=(math.pi / 2, 0.0, yaw))

        # 3 chunky marbled lamb medallions per skewer (bigger, bolder silhouette than Sate_A!)
        for ci, dist_along in enumerate((0.26, 0.62, 0.96)):
            pos = origin + dir_v * dist_along
            rad = (
                rng.uniform(0.24, 0.285),
                rng.uniform(0.165, 0.195),
                rng.uniform(0.195, 0.225),
            )
            r_eu = (rng.uniform(-0.14, 0.14), rng.uniform(-0.18, 0.18), yaw + rng.uniform(-0.24, 0.24))
            pd.sphere(
                rad,
                (pos.x, pos.y, pos.z + rng.uniform(-0.012, 0.015)),
                u_segs=10,
                v_segs=7,
                mat="LambMeat",
                rot=r_eu,
                noise_amp=0.20,
                seed=si * 23 + ci * 11,
                smooth=True,
            )

    ob_d = pd.build()
    ob_t = pt.build()

    min_z = min(min((ob.matrix_world @ Vector(c)).z for c in ob.bound_box) for ob in (ob_d, ob_t))
    for ob in (ob_d, ob_t):
        for v in ob.data.vertices:
            v.co.z -= min_z

    nc.bake_object_atlas(ob_d, size=256, ao_strength=0.22, ao_distance=0.4, ao_samples=16)
    nc.bake_object_atlas(ob_t, size=512, ao_strength=0.28, ao_distance=0.5, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_Sate_B", "sate_malam", [ob_d, ob_t], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_Sate_B", [ob_d, ob_t])
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_Menu_Wok_A (~1.80 x 0.593 x 2.555, 2 sub-meshes, <= 1500 tris)
# ---------------------------------------------------------------------------
def build_wok_a():
    nc.reset_scene()
    mats = nc.make_palette_materials()

    # _Wajan: ultra-smooth 32-seg spun carbon-steel wok bowl + riveted helper ear + turned wood handle!
    pw = nc.PartBuilder("NMT_Menu_Wok_A_Wajan", mats)
    wok_prof = [
        (0.02, 0.00),
        (0.28, 0.012),
        (0.50, 0.068),
        (0.68, 0.165),
        (0.81, 0.300),
        (0.885, 0.425),
        (0.900, 0.458),  # exact outer lip diameter 1.800!
        (0.875, 0.476),
        (0.840, 0.452),
        (0.815, 0.415),
        (0.745, 0.305),
        (0.625, 0.185),
        (0.455, 0.098),
        (0.255, 0.056),
        (0.02,  0.048),
    ]
    pw.lathe(wok_prof, segs=22, mat="Iron_Seasoned", smooth=True)

    pw.box((0.40, 0.08, 0.09), (0.0, -0.89, 0.40), mat="Charcoal")
    ear_pts = [
        (-0.16, -0.88, 0.40),
        (-0.18, -0.99, 0.43),
        ( 0.00, -1.01, 0.45),
        ( 0.18, -0.99, 0.43),
        ( 0.16, -0.88, 0.40),
    ]
    pw.tube(ear_pts, 0.028, segs=7, mat="Gold_Dark", smooth=True)

    pw.box((0.26, 0.16, 0.11), (0.0, 0.87, 0.41), mat="Charcoal")
    for rx in (-0.07, 0.07):
        pw.box((0.04, 0.04, 0.04), (rx, 0.82, 0.42), mat="Gold")
    handle_pts = [
        (0.0, 0.90, 0.42),
        (0.0, 1.04, 0.46),
        (0.0, 1.24, 0.50),
        (0.0, 1.44, 0.535),
        (0.0, 1.48, 0.54),
    ]
    pw.tube(handle_pts, [0.056, 0.068, 0.078, 0.072, 0.058], segs=10, mat="LightWood_H", smooth=True)
    pw.tube([(0.0, 0.88, 0.415), (0.0, 0.98, 0.445)], [0.064, 0.070], segs=10, mat="Gold", smooth=True)
    pw.torus(0.044, 0.014, major_segs=12, minor_segs=5, center=(0.0, 1.495, 0.54), rot=(0.0, 0.0, 0.0), mat="Gold_Dark", smooth=True)

    # _Isi: sculpted organic tossed stir-fry mound (zero bottom poke-through!)
    pi = nc.PartBuilder("NMT_Menu_Wok_A_Isi", mats)
    # Inner nestled dome (strictly inside wok bowl floor Z=0.06..0.48!)
    mound_prof = [
        (0.02, 0.165),
        (0.32, 0.175),
        (0.56, 0.245),
        (0.66, 0.345),
        (0.61, 0.425),
        (0.45, 0.495),
        (0.24, 0.545),
        (0.02, 0.560),
    ]
    def stir_mod(ang: float, z: float, idx: int) -> float:
        if z < 0.26:
            return 1.0
        return 0.95 + 0.06 * math.sin(ang * 5.0 + z * 12.0) + 0.04 * math.cos(ang * 7.0)
    pi.lathe(mound_prof, segs=22, mat="WokMound", smooth=True, radial_mod=stir_mod)

    # Subtle sculpted tossed noodle/rice/veggie crests across top so untextured tint looks rich & appetizing!
    rng = random.Random(303)
    for k in range(10):
        ang = rng.uniform(0.0, 6.28)
        rr = rng.uniform(0.06, 0.42)
        ox = math.cos(ang) * rr
        oy = math.sin(ang) * rr
        oz = 0.53 - rr * 0.24
        pi.sphere(
            (rng.uniform(0.08, 0.15), rng.uniform(0.06, 0.11), rng.uniform(0.045, 0.07)),
            (ox, oy, oz),
            u_segs=8,
            v_segs=5,
            mat="WokMound",
            rot=(rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), rng.uniform(0, 6.28)),
            noise_amp=0.22,
            seed=k + 50,
            smooth=True,
        )

    ob_w = pw.build()
    ob_i = pi.build()

    nc.bake_object_atlas(ob_w, size=512, ao_strength=0.32, ao_distance=0.55, ao_samples=16)
    nc.bake_object_atlas(ob_i, size=256, ao_strength=0.20, ao_distance=0.35, ao_samples=16)

    meta = nc.save_and_export("NMT_Menu_Wok_A", "wok_api_malam", [ob_w, ob_i], max_tris_per_mesh=1500)
    meta["previews"] = nc.render_views("NMT_Menu_Wok_A", [ob_w, ob_i])
    return meta


BUILDERS = {
    "NMT_Menu_BobaCup_A": build_boba_cup,
    "NMT_Menu_EsLimun_A": build_es_limun,
    "NMT_Menu_JagungBakar": build_jagung_bakar,
    "NMT_Menu_Sate_A": build_sate_a,
    "NMT_Menu_Sate_B": build_sate_b,
    "NMT_Menu_Wok_A": build_wok_a,
}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    args = ap.parse_args(argv)
    targets = [s.strip() for s in args.only.split(",") if s.strip()] if args.only else list(BUILDERS.keys())

    report_path = os.path.join(nc.EXPORT_DIR, "redesign_foods_report.json")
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

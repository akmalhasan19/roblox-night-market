"""Build Gelombang 4B-2 Master Plaza Festival Environment Assets (Blender 5.3.1).

Follows `roblox-3d-model` + Wave 4A/4B-1 PBR/AO pipeline:
  - bpy component modeling, closed-manifold solids (0 loose / 0 non-manifold / 0 boundary)
  - Strictly derived from ReplicatedStorage/Shared/Palette (zero old atlas 125391751330213)
  - Smart UV + pack_islands + Cycles Color+AO bake -> single linear->sRGB encode
  - FBX global_scale=0.01 (USF=1.0, raw_bbox = 1:1 exact stud, Unit = Stud, Merge Meshes = false)
  - GLB native export (export_yup=True, 1 Blender unit = 1 stud)
  - Front faces Blender -Y (arrives facing Roblox -Z). Pivot bottom-center (0, 0, 0).

8 Assets (7 requested + 1 Env_TiangLampuTaman from /grill-me Round 2 A4):
  1. NMT_Env_GerbangFestival   (<=3,000 tris/mesh; _Struktur, _Papan, _Bohlam)
  2. NMT_Env_PosTiket          (<=1,200 tris total; _Body, _Papan)
  3. NMT_Env_PapanMenu         (<=400 tris total; _Rangka, _Papan)
  4. NMT_Env_PagarKeliling     (<=800 tris/segment; 16.0-stud modular tile)
  5. NMT_Env_PohonTengahBesar  (<=4,000 tris total; _Pot, _Daun, _Bohlam; canopy bottom >= 11 studs)
  6. NMT_Env_BangkuMelingkar   (<=250 tris/bench x6 = <=1,500 tris total; curved wooden bench module)
  7. NMT_Env_MejaMakan         (<=1,000 tris; picnic table + 2 benches + tissue box + 2 cups)
  8. NMT_Env_TiangLampuTaman   (<=400 tris; classic dark iron garden lamp post w/ 4-sided lantern)

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_wave4b2_env.py
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector
import nmt_common as nc

SIGN_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_4b2"
SIGN_GERBANG = os.path.join(SIGN_DIR, "NMT_Sign_GerbangFestival.png")
SIGN_LOKET = os.path.join(SIGN_DIR, "NMT_Sign_LoketTiket.png")
SIGN_MENU = os.path.join(SIGN_DIR, "NMT_Sign_PapanMenu.png")


def make_plaza_materials() -> dict[str, bpy.types.Material]:
    mats = nc.make_palette_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin

    mats["BrickWarm"] = nc.make_organic_mat(
        "M_BrickWarm",
        lerp(H["DarkWood"], H["LanternRed"], 0.36),
        lerp(H["LightWood"], H["LanternRed"], 0.22),
        rough_lo=0.72, rough_hi=0.92, scale=9.0, bump_strength=0.22,
    )
    mats["StoneCap"] = nc.make_organic_mat(
        "M_StoneCap",
        lerp(H["WarmAsphalt"], H["WarmCream"], 0.16),
        lerp(H["WarmAsphalt"], H["WarmCream"], 0.34),
        rough_lo=0.68, rough_hi=0.88, scale=6.0, bump_strength=0.16,
    )
    mats["TerracottaRoof"] = nc.make_organic_mat(
        "M_TerracottaRoof",
        lerp(H["LanternRed"], H["DarkWood"], 0.42),
        lerp(H["LanternRed"], H["LightWood"], 0.30),
        rough_lo=0.58, rough_hi=0.80, scale=8.5, bump_strength=0.20,
    )
    mats["IronBlack"] = nc.make_metal_mat(
        "M_IronBlack",
        H["Charcoal"],
        H["WarmAsphalt"],
        metallic=0.75, rough_lo=0.38, rough_hi=0.56,
    )
    mats["LanternGlass"] = nc.make_organic_mat(
        "M_LanternGlass",
        hx(H["BulbLight"]),
        lerp(H["BulbLight"], H["WarmCream"], 0.40),
        rough_lo=0.14, rough_hi=0.28, scale=3.0, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=1.55,
    )
    mats["StringBulbGlow"] = nc.make_organic_mat(
        "M_StringBulbGlow",
        hx(H["BulbLight"]),
        lerp(H["BulbLight"], "#FFFFFF", 0.35),
        rough_lo=0.12, rough_hi=0.25, scale=4.0, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=1.60,
    )
    mats["StanchionRed"] = nc.make_organic_mat(
        "M_StanchionRed",
        lerp(H["LanternRed"], H["DarkWood"], 0.16),
        hx(H["LanternRed"]),
        rough_lo=0.62, rough_hi=0.82, scale=5.0, bump_strength=0.08,
    )
    mats["WindowBooth"] = nc.make_organic_mat(
        "M_WindowBooth",
        lerp(H["Gold"], H["WarmAsphalt"], 0.38),
        lerp(H["BulbLight"], H["WarmCream"], 0.25),
        rough_lo=0.20, rough_hi=0.35, scale=4.0, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=0.65,
    )
    mats["BarkDark"] = nc.make_wood_mat(
        "M_BarkDark",
        H["DarkWood"], "#281E15", H["LightWood"],
        scale=4.5, axis="Z", rough_lo=0.72, rough_hi=0.92, bump_strength=0.25,
    )
    mats["SoilRich"] = nc.make_organic_mat(
        "M_SoilRich",
        lerp(H["Charcoal"], H["DarkWood"], 0.35),
        lerp(H["DarkWood"], H["Charcoal"], 0.32),
        rough_lo=0.85, rough_hi=0.97, scale=12.0, bump_strength=0.26,
    )
    mats["Foliage_Deep"] = nc.make_organic_mat(
        "M_Foliage_Deep",
        lerp(H["PlantGreen"], H["Charcoal"], 0.44),
        lerp(H["PlantGreen"], H["Charcoal"], 0.18),
        rough_lo=0.58, rough_hi=0.80, scale=7.0, bump_strength=0.16,
    )
    mats["Foliage_Mid"] = nc.make_organic_mat(
        "M_Foliage_Mid",
        lerp(H["PlantGreen"], H["Charcoal"], 0.15),
        lerp(H["PlantGreen"], H["Gold"], 0.14),
        rough_lo=0.50, rough_hi=0.74, scale=6.5, bump_strength=0.14,
    )
    mats["Foliage_Top"] = nc.make_organic_mat(
        "M_Foliage_Top",
        hx(H["PlantGreen"]),
        lerp(H["PlantGreen"], H["BulbLight"], 0.28),
        rough_lo=0.44, rough_hi=0.68, scale=6.0, bump_strength=0.12,
    )
    mats["TissueCream"] = nc.make_organic_mat(
        "M_TissueCream",
        hx(H["WarmCream"]),
        lerp(H["WarmCream"], H["LightWood"], 0.10),
        rough_lo=0.60, rough_hi=0.78, scale=3.0, bump_strength=0.04,
    )
    return mats


def make_textured_sign_plane(
    name: str,
    width: float,
    height: float,
    depth: float,
    tex_path: str,
    center: tuple[float, float, float] = (0.0, 0.0, 0.0),
    double_sided: bool = False,
) -> bpy.types.Object:
    """Create a closed rectangular signboard mesh with crisp planar UVs mapped 0..1 on the -Y (front)
    and optionally +Y (back) faces, using an embedded image texture (zero SmartUV blur!)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(width, depth, height), verts=bm.verts)
    bmesh.ops.translate(bm, vec=center, verts=bm.verts)
    uv_layer = bm.loops.layers.uv.new("UVMap")
    cx, cy, cz = center
    hw, hh = width * 0.5, height * 0.5
    for f in bm.faces:
        n = f.normal
        if n.y < -0.5:
            # Front face facing Blender -Y (Roblox -Z)
            for lp in f.loops:
                u = (lp.vert.co.x - (cx - hw)) / max(width, 1e-6)
                v = (lp.vert.co.z - (cz - hh)) / max(height, 1e-6)
                lp[uv_layer].uv = (u, v)
        elif double_sided and n.y > 0.5:
            # Back face readable from inside plaza (+Y Blender -> +Z Roblox)
            for lp in f.loops:
                u = 1.0 - (lp.vert.co.x - (cx - hw)) / max(width, 1e-6)
                v = (lp.vert.co.z - (cz - hh)) / max(height, 1e-6)
                lp[uv_layer].uv = (u, v)
        else:
            # Border edges sample clean corner border pixel
            for lp in f.loops:
                lp[uv_layer].uv = (0.02, 0.02)

    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()

    mat = bpy.data.materials.new(f"{name}_SignMat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    im = bpy.data.images.load(tex_path)
    im.colorspace_settings.name = "sRGB"
    tex.image = im
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.42
    bsdf.inputs["Metallic"].default_value = 0.05
    me.materials.append(mat)

    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def make_curved_arch_sign(
    name: str,
    span_x: float,
    arch_rise: float,
    base_z: float,
    band_h: float,
    depth_y: float,
    tex_path: str,
    segs: int = 18,
) -> bpy.types.Object:
    """Create a closed arched signboard ribbon facing both -Y and +Y with crisp curved UVs."""
    bm = bmesh.new()
    half_x = span_x * 0.5
    hy = depth_y * 0.5

    front_bot, front_top = [], []
    back_bot, back_top = [], []
    for i in range(segs + 1):
        t = i / float(segs)
        x = -half_x + span_x * t
        u_norm = (t - 0.5) * 2.0  # -1..1
        z_curve = base_z + arch_rise * (1.0 - u_norm * u_norm)
        front_bot.append(bm.verts.new((x, -hy, z_curve)))
        front_top.append(bm.verts.new((x, -hy, z_curve + band_h)))
        back_bot.append(bm.verts.new((x, hy, z_curve)))
        back_top.append(bm.verts.new((x, hy, z_curve + band_h)))

    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(segs):
        t0, t1 = i / float(segs), (i + 1) / float(segs)
        # Front (-Y)
        ff = bm.faces.new((front_bot[i], front_bot[i + 1], front_top[i + 1], front_top[i]))
        for lp, coord in zip(ff.loops, ((t0, 0.0), (t1, 0.0), (t1, 1.0), (t0, 1.0))):
            lp[uv].uv = coord
        # Back (+Y)
        fb = bm.faces.new((back_bot[i + 1], back_bot[i], back_top[i], back_top[i + 1]))
        for lp, coord in zip(fb.loops, ((1.0 - t1, 0.0), (1.0 - t0, 0.0), (1.0 - t0, 1.0), (1.0 - t1, 1.0))):
            lp[uv].uv = coord
        # Top cap
        ft = bm.faces.new((front_top[i], front_top[i + 1], back_top[i + 1], back_top[i]))
        for lp in ft.loops:
            lp[uv].uv = (0.02, 0.98)
        # Bottom cap
        fd = bm.faces.new((back_bot[i], back_bot[i + 1], front_bot[i + 1], front_bot[i]))
        for lp in fd.loops:
            lp[uv].uv = (0.02, 0.02)

    # End caps (closed manifold!)
    fl = bm.faces.new((back_bot[0], front_bot[0], front_top[0], back_top[0]))
    fr = bm.faces.new((front_bot[segs], back_bot[segs], back_top[segs], front_top[segs]))
    for f in (fl, fr):
        for lp in f.loops:
            lp[uv].uv = (0.02, 0.02)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()

    mat = bpy.data.materials.new(f"{name}_SignMat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    im = bpy.data.images.load(tex_path)
    im.colorspace_settings.name = "sRGB"
    tex.image = im
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.36
    bsdf.inputs["Metallic"].default_value = 0.08
    # Subtle warm emission feel on lit marquee banner
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 0.35
    me.materials.append(mat)

    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------------------
# 1. NMT_Env_GerbangFestival (brick pillars + arched marquee sign + stanchions)
# ---------------------------------------------------------------------------
def build_gerbang_festival() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_GerbangFestival_Struktur", mats)
    pb_b = nc.PartBuilder("NMT_Env_GerbangFestival_Bohlam", mats)

    # Pillars at X = +-11.6 (open clear driveway = 19.6 studs!)
    for sgn in (-1.0, 1.0):
        px = sgn * 11.6
        # Stepped stone plinth
        pb.tapered_box((4.6, 4.6), (4.2, 4.2), 0.90, center_z_bot=0.0, center_xy=(px, 0.0), mat="StoneCap", bevel=0.06, segments=1)
        pb.box((4.1, 4.1, 0.55), (px, 0.0, 1.18), mat="BrickWarm", bevel=0.04, segments=1)
        pb.box((4.3, 4.3, 0.25), (px, 0.0, 1.56), mat="StoneCap", bevel=0.03, segments=1)
        # Main brick pillar body
        pb.box((3.55, 3.55, 10.6), (px, 0.0, 6.95), mat="BrickWarm", bevel=0.05, segments=1)
        # Recessed decorative brick band accents
        pb.box((3.72, 3.72, 0.24), (px, 0.0, 6.80), mat="StoneCap")
        # Stone overhanging cap + subtle dark wood pyramidal hip finial
        pb.box((4.45, 4.45, 0.48), (px, 0.0, 12.48), mat="StoneCap", bevel=0.05, segments=1)
        pb.tapered_box((3.90, 3.90), (2.40, 2.40), 0.55, center_z_bot=12.72, center_xy=(px, 0.0), mat="TerracottaRoof", bevel=0.04, segments=1)
        pb.box((2.50, 2.50, 0.22), (px, 0.0, 13.38), mat="Gold")
        pb.sphere(0.32, (px, 0.0, 13.72), u_segs=8, v_segs=5, mat="Gold", smooth=False)

        # Warm wall-mounted carriage lantern on front (-Y) and back (+Y)
        for fy in (-1.0, 1.0):
            ly = fy * 2.18
            pb.box((0.28, 0.72, 0.28), (px, fy * 1.92, 8.35), mat="IronBlack")
            pb.box((0.86, 0.86, 0.16), (px, ly, 7.62), mat="IronBlack")
            pb.box((0.96, 0.96, 0.20), (px, ly, 8.95), mat="IronBlack")
            pb.tapered_box((0.92, 0.92), (0.28, 0.28), 0.42, center_z_bot=9.05, center_xy=(px, ly), mat="IronBlack")
            pb_b.box((0.68, 0.68, 1.15), (px, ly, 8.28), mat="LanternGlass")

        # Interior red stanchion velvet rope barrier posts (Y = +3.2 inside gate)
        for rx_off in (2.3, 4.4):
            sx = px - sgn * rx_off
            pb.cylinder(0.38, 0.34, 0.18, (sx, 3.1, 0.09), segs=10, mat="Gold", smooth=False)
            pb.cylinder(0.11, 0.10, 3.05, (sx, 3.1, 1.62), segs=8, mat="Gold", smooth=False)
            pb.sphere(0.19, (sx, 3.1, 3.22), u_segs=8, v_segs=5, mat="Gold", smooth=False)
        # Draped velvet red rope sagging smoothly between stanchion pair
        rope_pts = []
        p0 = px - sgn * 2.3
        p1 = px - sgn * 4.4
        for i in range(9):
            t = i / 8.0
            rx = p0 + (p1 - p0) * t
            rz = 2.95 - 0.58 * math.sin(math.pi * t)
            rope_pts.append((rx, 3.1, rz))
        pb.tube(rope_pts, 0.085, segs=6, mat="StanchionRed", smooth=True)

    # Structural curved darkwood arch backing frame (sits right behind _Papan curves!)
    segs = 16
    span_x = 22.8
    arch_rise = 4.6
    base_z = 11.4
    band_h = 3.8
    frame_pts_bot, frame_pts_top = [], []
    for i in range(segs + 1):
        t = i / float(segs)
        x = -span_x * 0.5 + span_x * t
        un = (t - 0.5) * 2.0
        zc = base_z + arch_rise * (1.0 - un * un)
        frame_pts_bot.append((x, 0.0, zc - 0.18))
        frame_pts_top.append((x, 0.0, zc + band_h + 0.18))
    pb.tube(frame_pts_bot, 0.34, segs=6, mat="DarkWood_H", smooth=False)
    pb.tube(frame_pts_top, 0.38, segs=6, mat="DarkWood_H", smooth=False)
    # Center roof crest cap on top edge of arch
    crest_z = base_z + arch_rise + band_h + 0.38
    pb.box((4.8, 1.35, 0.42), (0.0, 0.0, crest_z), mat="Gold")
    pb.sphere(0.38, (0.0, 0.0, crest_z + 0.38), u_segs=8, v_segs=5, mat="Gold", smooth=False)

    # Marquee bulbs lining BOTH front & back lower and upper arch curves!
    for i in range(15):
        t = 0.06 + 0.88 * (i / 14.0)
        x = -span_x * 0.5 + span_x * t
        un = (t - 0.5) * 2.0
        zc = base_z + arch_rise * (1.0 - un * un)
        for fy in (-0.56, 0.56):
            pb_b.sphere(0.20, (x, fy, zc - 0.14), u_segs=6, v_segs=4, mat="StringBulbGlow", smooth=False)
            pb_b.sphere(0.20, (x, fy, zc + band_h + 0.12), u_segs=6, v_segs=4, mat="StringBulbGlow", smooth=False)

    ob_str = pb.build()
    ob_bulb = pb_b.build()
    nc.decimate_if_over(ob_str, 2600)
    nc.decimate_if_over(ob_bulb, 1200)
    print("[BAKE] NMT_Env_GerbangFestival_Struktur ...")
    nc.bake_object_atlas(ob_str, size=1024, ao_strength=0.35, ao_distance=1.4, ao_samples=16)
    print("[BAKE] NMT_Env_GerbangFestival_Bohlam ...")
    nc.bake_object_atlas(ob_bulb, size=256, ao_strength=0.0, ao_samples=1)

    ob_sign = make_curved_arch_sign(
        "NMT_Env_GerbangFestival_Papan",
        span_x=22.4, arch_rise=4.6, base_z=11.4, band_h=3.8, depth_y=0.92,
        tex_path=SIGN_GERBANG, segs=18,
    )

    objs = [ob_str, ob_sign, ob_bulb]
    meta = nc.save_and_export(
        "NMT_Env_GerbangFestival",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={"inner_clearance_x": 19.6, "inner_clearance_y": 11.4, "sign_2d": "NMT_Sign_GerbangFestival.png"},
    )
    meta["previews"] = nc.render_views("NMT_Env_GerbangFestival", objs)
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_Env_PosTiket (<=1,200 tris; modular ticket booth w/ pyramid terracotta roof)
# ---------------------------------------------------------------------------
def build_pos_tiket() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_PosTiket_Body", mats)

    # Stone base plinth + warm wood counter booth (5.4 x 4.8 x 8.6)
    pb.box((5.6, 5.0, 0.55), (0.0, 0.0, 0.275), mat="StoneCap", bevel=0.04, segments=1)
    pb.box((5.0, 4.4, 3.30), (0.0, 0.0, 2.20), mat="DarkWood_V", bevel=0.04, segments=1)
    # Lighter wood vertical wainscot slats on all 4 sides
    for sx in (-1.6, -0.8, 0.0, 0.8, 1.6):
        pb.box((0.54, 0.14, 2.85), (sx, -2.22, 2.15), mat="LightWood_H")
        pb.box((0.54, 0.14, 2.85), (sx, 2.22, 2.15), mat="LightWood_H")
    # Counter ledge protruding forward (-Y)
    pb.box((5.45, 0.92, 0.28), (0.0, -2.35, 3.88), mat="LightWood_H", bevel=0.03, segments=1)
    pb.box((5.18, 4.58, 0.26), (0.0, 0.0, 3.88), mat="DarkWood_H")

    # 4 corner posts framing upper glass ticket window
    for sx in (-2.28, 2.28):
        for sy in (-1.98, 1.98):
            pb.box((0.46, 0.46, 2.95), (sx, sy, 5.42), mat="DarkWood_V")
    # Back & side lower-to-upper wood walls, front recessed warm window glass!
    pb.box((4.40, 0.28, 2.90), (0.0, 1.98, 5.42), mat="DarkWood_H")
    for sx in (-2.28, 2.28):
        pb.box((0.28, 3.80, 2.90), (sx, 0.0, 5.42), mat="LightWood_H")
    # Glowing ticket glass + thin cross mullion
    pb.box((4.16, 0.16, 2.55), (0.0, -1.86, 5.38), mat="WindowBooth")
    pb.box((0.18, 0.22, 2.55), (-0.8, -1.96, 5.38), mat="DarkWood_V")
    pb.box((0.18, 0.22, 2.55), (0.8, -1.96, 5.38), mat="DarkWood_V")
    pb.box((4.16, 0.22, 0.16), (0.0, -1.96, 5.95), mat="DarkWood_H")
    # Roof eave fascia & pyramid terracotta roof
    pb.box((5.95, 5.35, 0.42), (0.0, 0.0, 6.96), mat="DarkWood_H", bevel=0.03, segments=1)
    pb.box((6.10, 5.50, 0.14), (0.0, 0.0, 6.72), mat="Gold")
    pb.tapered_box((6.30, 5.70), (0.45, 0.45), 2.15, center_z_bot=7.16, center_xy=(0.0, 0.0), mat="TerracottaRoof", bevel=0.05, segments=1)
    pb.sphere(0.28, (0.0, 0.0, 9.52), u_segs=8, v_segs=5, mat="Gold", smooth=False)

    ob_body = pb.build()
    nc.decimate_if_over(ob_body, 1100)
    print("[BAKE] NMT_Env_PosTiket_Body ...")
    nc.bake_object_atlas(ob_body, size=512, ao_strength=0.36, ao_distance=1.0, ao_samples=16)

    ob_sign = make_textured_sign_plane(
        "NMT_Env_PosTiket_Papan",
        width=3.85, height=1.18, depth=0.18,
        tex_path=SIGN_LOKET, center=(0.0, -3.06, 6.72), double_sided=False,
    )
    objs = [ob_body, ob_sign]
    meta = nc.save_and_export(
        "NMT_Env_PosTiket",
        "environment",
        objs,
        max_tris_per_mesh=1200,
        extra_meta={"total_budget": 1200, "sign_2d": "NMT_Sign_LoketTiket.png"},
    )
    assert meta["total_tris"] <= 1200, f"PosTiket total tris {meta['total_tris']} > 1200"
    meta["previews"] = nc.render_views("NMT_Env_PosTiket", objs)
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_Env_PapanMenu (<=400 tris; standing wooden chalkboard A-frame sign)
# ---------------------------------------------------------------------------
def build_papan_menu() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_PapanMenu_Rangka", mats)

    # Sturdy two-post wooden easel/menu board standing upright (3.4 x 5.4 x 1.5)
    for sx in (-1.45, 1.45):
        pb.box((0.28, 0.28, 5.25), (sx, 0.0, 2.625), mat="DarkWood_V")
        pb.box((0.36, 1.55, 0.24), (sx, 0.0, 0.12), mat="DarkWood_H")
        pb.box((0.22, 0.22, 1.55), (sx, -0.42, 0.80), mat="DarkWood_V", rot=(math.radians(-32), 0.0, 0.0))
        pb.box((0.22, 0.22, 1.55), (sx, 0.42, 0.80), mat="DarkWood_V", rot=(math.radians(32), 0.0, 0.0))
    # Horizontal frame rails & small overhanging rain cap
    pb.box((3.30, 0.34, 0.28), (0.0, 0.0, 1.15), mat="DarkWood_H")
    pb.box((3.30, 0.34, 0.28), (0.0, 0.0, 5.18), mat="DarkWood_H")
    pb.box((3.72, 0.86, 0.22), (0.0, 0.0, 5.40), mat="TerracottaRoof")

    ob_frame = pb.build()
    nc.decimate_if_over(ob_frame, 340)
    print("[BAKE] NMT_Env_PapanMenu_Rangka ...")
    nc.bake_object_atlas(ob_frame, size=256, ao_strength=0.32, ao_distance=0.6, ao_samples=12)

    ob_sign = make_textured_sign_plane(
        "NMT_Env_PapanMenu_Papan",
        width=2.72, height=3.85, depth=0.14,
        tex_path=SIGN_MENU, center=(0.0, -0.02, 3.16), double_sided=True,
    )
    objs = [ob_frame, ob_sign]
    meta = nc.save_and_export(
        "NMT_Env_PapanMenu",
        "environment",
        objs,
        max_tris_per_mesh=400,
        extra_meta={"total_budget": 400, "sign_2d": "NMT_Sign_PapanMenu.png"},
    )
    assert meta["total_tris"] <= 400, f"PapanMenu total tris {meta['total_tris']} > 400"
    meta["previews"] = nc.render_views("NMT_Env_PapanMenu", objs)
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Env_PagarKeliling (<=800 tris/segment; 16.0-stud modular brick + iron fence)
# ---------------------------------------------------------------------------
def build_pagar_keliling() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_PagarKeliling_Segmen", mats)

    # 16.0-stud segment: 1 left brick pillar at X=-8.0 + 14.2 brick low wall + iron fence bars
    # Tiles seamlessly edge-to-edge along X every 16.0 studs!
    pb.box((1.95, 1.95, 0.42), (-8.0, 0.0, 0.21), mat="StoneCap")
    pb.box((1.65, 1.65, 4.95), (-8.0, 0.0, 2.89), mat="BrickWarm")
    pb.box((2.05, 2.05, 0.36), (-8.0, 0.0, 5.54), mat="StoneCap")

    # Continuous low brick base wall spanning X = -7.2 .. +8.0 (center X = +0.4)
    pb.box((15.20, 1.15, 0.32), (0.40, 0.0, 0.16), mat="StoneCap")
    pb.box((15.20, 0.96, 1.55), (0.40, 0.0, 1.095), mat="BrickWarm")
    pb.box((15.20, 1.16, 0.24), (0.40, 0.0, 1.99), mat="StoneCap")

    # Black iron horizontal rails
    pb.box((15.20, 0.14, 0.14), (0.40, 0.0, 2.45), mat="IronBlack")
    pb.box((15.20, 0.16, 0.16), (0.40, 0.0, 4.78), mat="IronBlack")

    # 11 slender vertical iron pickets with gold/iron cap accents
    for i in range(11):
        px = -6.2 + i * 1.32
        pb.box((0.12, 0.12, 3.05), (px, 0.0, 3.63), mat="IronBlack")
        pb.tapered_box((0.18, 0.18), (0.04, 0.04), 0.22, center_z_bot=5.15, center_xy=(px, 0.0), mat="IronBlack")

    ob = pb.build()
    nc.decimate_if_over(ob, 760)
    print("[BAKE] NMT_Env_PagarKeliling_Segmen ...")
    nc.bake_object_atlas(ob, size=512, ao_strength=0.35, ao_distance=0.9, ao_samples=16)
    meta = nc.save_and_export(
        "NMT_Env_PagarKeliling",
        "environment",
        [ob],
        max_tris_per_mesh=800,
        extra_meta={"tile_width_studs": 16.0},
    )
    meta["previews"] = nc.render_views("NMT_Env_PagarKeliling", [ob])
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_Env_PohonTengahBesar (<=4,000 tris total; hero umbrella banyan w/ fairy bulbs!)
#    Branches/canopy bottom >= 11.0 studs -> clear sightline to Pad_Panggung!
# ---------------------------------------------------------------------------
def build_pohon_tengah_besar() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb_pot = nc.PartBuilder("NMT_Env_PohonTengahBesar_Pot", mats)
    pb_leaf = nc.PartBuilder("NMT_Env_PohonTengahBesar_Daun", mats)
    pb_bulb = nc.PartBuilder("NMT_Env_PohonTengahBesar_Bohlam", mats)

    # Low octagonal stone planter ring (r ~ 5.5 studs, height = 1.6 studs)
    segs = 8
    r_out, r_in = 5.65, 4.65
    for i in range(segs):
        a = (2.0 * math.pi * i / segs) + math.pi / segs
        cx = 5.15 * math.cos(a)
        cy = 5.15 * math.sin(a)
        seg_len = 2.0 * 5.65 * math.tan(math.pi / segs) + 0.12
        pb_pot.box((seg_len, 1.08, 1.35), (cx, cy, 0.675), mat="StoneCap", rot=(0.0, 0.0, a + math.pi * 0.5))
        pb_pot.box((seg_len + 0.10, 1.28, 0.28), (cx, cy, 1.49), mat="BrickWarm", rot=(0.0, 0.0, a + math.pi * 0.5))
    # Soil mound inside planter
    pb_pot.cylinder(4.78, 4.20, 1.10, (0.0, 0.0, 0.55), segs=8, mat="SoilRich", smooth=False)

    # Thick rooted trunk rising straight to Z=10.5 before branching outward!
    trunk_pts = [
        (0.0, 0.0, 0.90),
        (0.18, -0.10, 3.60),
        (0.12, 0.14, 6.80),
        (-0.08, 0.06, 9.60),
        (0.0, 0.0, 12.20),
    ]
    trunk_r = [2.05, 1.52, 1.28, 1.15, 0.92]
    pb_pot.tube(trunk_pts, trunk_r, segs=10, mat="BarkDark", smooth=False)

    # Buttress roots hugging soil mound
    for i in range(5):
        ang = i * (2.0 * math.pi / 5.0) + 0.25
        ca, sa = math.cos(ang), math.sin(ang)
        rpts = [(ca * 1.4, sa * 1.4, 2.7), (ca * 2.5, sa * 2.5, 1.45), (ca * 3.7, sa * 3.7, 0.95)]
        pb_pot.tube(rpts, [0.62, 0.44, 0.26], segs=6, mat="BarkDark", smooth=False)

    # 6 spreading banyan limbs starting high (Z >= 9.6 -> bottom canopy clear >= 11.2!)
    branch_defs = [
        ([(0.0, 0.0, 10.6), (3.6, 0.4, 12.6), (7.6, 0.8, 14.0)], [0.76, 0.52, 0.30]),
        ([(0.0, 0.0, 10.8), (-3.7, 0.8, 12.8), (-7.8, 1.5, 14.2)], [0.74, 0.50, 0.28]),
        ([(0.0, 0.0, 11.0), (1.8, 3.6, 13.0), (3.9, 7.2, 14.6)], [0.72, 0.48, 0.28]),
        ([(0.0, 0.0, 11.0), (-2.0, -3.5, 12.9), (-4.4, -7.0, 14.3)], [0.72, 0.48, 0.28]),
        ([(0.0, 0.0, 11.2), (2.2, -3.2, 13.2), (5.0, -6.2, 14.8)], [0.68, 0.45, 0.26]),
        ([(0.0, 0.0, 11.3), (-1.8, 3.4, 13.4), (-4.2, 6.8, 15.0)], [0.68, 0.45, 0.26]),
    ]
    for pts, rs in branch_defs:
        pb_pot.tube(pts, rs, segs=7, mat="BarkDark", smooth=False)

    # 6-layer umbrella canopy (low-poly faceted spheres, 3 PlantGreen-derived shades, bottom >= 11.2)
    clusters = [
        # Deep underside dome
        ((0.0, 0.0, 14.2), (6.8, 6.4, 2.8), "Foliage_Deep", 101),
        ((6.8, 0.6, 14.4), (4.6, 4.4, 2.6), "Foliage_Deep", 102),
        ((-7.0, 1.2, 14.6), (4.7, 4.4, 2.7), "Foliage_Deep", 103),
        ((3.6, 6.6, 15.0), (4.6, 4.5, 2.6), "Foliage_Deep", 104),
        ((-4.0, -6.2, 14.7), (4.6, 4.3, 2.6), "Foliage_Deep", 105),
        ((4.6, -5.6, 15.2), (4.4, 4.2, 2.5), "Foliage_Deep", 106),
        ((-3.8, 6.2, 15.3), (4.5, 4.2, 2.5), "Foliage_Deep", 107),
        # Lush mid canopy ring
        ((0.0, 0.0, 17.5), (7.6, 7.2, 3.6), "Foliage_Mid", 201),
        ((5.8, -1.8, 16.8), (4.8, 4.6, 3.1), "Foliage_Mid", 202),
        ((-5.9, -1.4, 17.0), (4.9, 4.6, 3.0), "Foliage_Mid", 203),
        ((1.8, 5.4, 17.4), (4.8, 4.7, 3.2), "Foliage_Mid", 204),
        ((-1.6, -5.2, 17.2), (4.9, 4.6, 3.0), "Foliage_Mid", 205),
        # Top warm crown tufts catching night sky light
        ((0.0, 0.0, 21.4), (6.0, 5.8, 3.2), "Foliage_Top", 301),
        ((3.2, 2.2, 20.6), (4.1, 3.8, 2.8), "Foliage_Top", 302),
        ((-3.4, 1.8, 20.8), (4.0, 3.9, 2.7), "Foliage_Top", 303),
        ((0.2, -3.2, 20.4), (3.8, 3.6, 2.6), "Foliage_Top", 304),
        ((0.0, 0.0, 23.6), (3.9, 3.7, 2.5), "Foliage_Top", 305),
    ]
    for c, rad, mk, sd in clusters:
        pb_leaf.sphere(rad, c, u_segs=8, v_segs=5, mat=mk, noise_amp=0.20, seed=sd, smooth=False)

    # Outer fairy bulb garlands wrapping softly outside the canopy!
    for ring_idx, (rr, zz, count) in enumerate(((10.6, 15.2, 14), (9.4, 18.0, 12), (6.6, 21.0, 8))):
        for k in range(count):
            a = 2.0 * math.pi * (k / float(count)) + ring_idx * 0.28
            sag = 0.75 * math.sin(a * 4.0)
            bx = rr * math.cos(a)
            by = rr * math.sin(a)
            bz = zz + sag
            pb_bulb.sphere(0.26, (bx, by, bz), u_segs=5, v_segs=4, mat="StringBulbGlow", smooth=False)

    ob_pot = pb_pot.build()
    ob_leaf = pb_leaf.build()
    ob_bulb = pb_bulb.build()
    nc.decimate_if_over(ob_pot, 1400)
    nc.decimate_if_over(ob_leaf, 1650)
    nc.decimate_if_over(ob_bulb, 850)

    print("[BAKE] NMT_Env_PohonTengahBesar_Pot ...")
    nc.bake_object_atlas(ob_pot, size=512, ao_strength=0.38, ao_distance=1.4, ao_samples=16)
    print("[BAKE] NMT_Env_PohonTengahBesar_Daun ...")
    nc.bake_object_atlas(ob_leaf, size=512, ao_strength=0.30, ao_distance=1.8, ao_samples=16)
    print("[BAKE] NMT_Env_PohonTengahBesar_Bohlam ...")
    nc.bake_object_atlas(ob_bulb, size=256, ao_strength=0.0, ao_samples=1)

    objs = [ob_pot, ob_leaf, ob_bulb]
    meta = nc.save_and_export(
        "NMT_Env_PohonTengahBesar",
        "environment",
        objs,
        max_tris_per_mesh=2000,
        extra_meta={"total_budget": 4000, "canopy_bottom_y_approx": 11.4},
    )
    assert meta["total_tris"] <= 4000, f"PohonTengahBesar total tris {meta['total_tris']} > 4000"
    meta["previews"] = nc.render_views("NMT_Env_PohonTengahBesar", objs)
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_Env_BangkuMelingkar (<=250 tris/unit; placed x6 around Pohon Tengah!)
# ---------------------------------------------------------------------------
def build_bangku_melingkar() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_BangkuMelingkar_Unit", mats)

    # Curved 3-slat bench seat + angled backrest + 2 cast-iron leg frames (front faces -Y)
    width = 6.4
    for sy in (-0.52, -0.02, 0.48):
        pb.box((width, 0.40, 0.16), (0.0, sy, 1.56), mat="LightWood_H")
    # Angled backrest slats facing center tree (+Y behind bench)
    for sz, sy in ((2.32, 0.72), (2.88, 0.86)):
        pb.box((width, 0.16, 0.40), (0.0, sy, sz), mat="LightWood_H", rot=(math.radians(-14), 0.0, 0.0))
    # Iron legs & armrests
    for sx in (-2.55, 2.55):
        pb.box((0.24, 1.38, 1.50), (sx, 0.02, 0.75), mat="IronBlack")
        pb.box((0.22, 0.22, 1.72), (sx, 0.78, 2.24), mat="IronBlack", rot=(math.radians(-14), 0.0, 0.0))
        pb.box((0.22, 1.18, 0.16), (sx, 0.02, 2.18), mat="DarkWood_H")

    ob = pb.build()
    nc.decimate_if_over(ob, 240)
    print("[BAKE] NMT_Env_BangkuMelingkar_Unit ...")
    nc.bake_object_atlas(ob, size=256, ao_strength=0.32, ao_distance=0.6, ao_samples=12)
    meta = nc.save_and_export(
        "NMT_Env_BangkuMelingkar",
        "environment",
        [ob],
        max_tris_per_mesh=250,
        extra_meta={"total_budget_6x": 1500, "note": "Placed 6x radially around Pohon Tengah at r=9.2"},
    )
    meta["previews"] = nc.render_views("NMT_Env_BangkuMelingkar", [ob])
    return meta


# ---------------------------------------------------------------------------
# 7. NMT_Env_MejaMakan (<=1,000 tris; picnic table + 2 benches + tissue box + 2 cups!)
# ---------------------------------------------------------------------------
def build_meja_makan() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_MejaMakan_Unit", mats)

    # Picnic table top planks (6.8 x 3.2 at Z=2.65)
    for py in (-1.05, -0.35, 0.35, 1.05):
        pb.box((6.80, 0.62, 0.20), (0.0, py, 2.65), mat="LightWood_H")
    # Two attached side bench planks (Z=1.50, Y=+-2.45)
    for by in (-2.45, 2.45):
        pb.box((6.60, 0.92, 0.18), (0.0, by, 1.50), mat="LightWood_H")
    # A-frame cross supports at X=+-2.25
    for sx in (-2.25, 2.25):
        pb.box((0.28, 3.30, 0.26), (sx, 0.0, 2.42), mat="DarkWood_H")
        pb.box((0.28, 5.80, 0.26), (sx, 0.0, 1.28), mat="DarkWood_H")
        pb.box((0.28, 0.28, 2.75), (sx, -0.98, 1.38), mat="DarkWood_V", rot=(math.radians(22), 0.0, 0.0))
        pb.box((0.28, 0.28, 2.75), (sx, 0.98, 1.38), mat="DarkWood_V", rot=(math.radians(-22), 0.0, 0.0))
    # Light tabletop dressing props (tissue holder + 2 warm drink cups!)
    pb.box((0.72, 0.44, 0.42), (0.15, 0.05, 2.96), mat="LanternRed")
    pb.box((0.40, 0.22, 0.22), (0.15, 0.05, 3.24), mat="TissueCream")
    pb.cylinder(0.16, 0.20, 0.46, (-1.15, 0.45, 2.98), segs=8, mat="TissueCream", smooth=False)
    pb.cylinder(0.16, 0.20, 0.46, (1.25, -0.40, 2.98), segs=8, mat="Gold", smooth=False)

    ob = pb.build()
    nc.decimate_if_over(ob, 960)
    print("[BAKE] NMT_Env_MejaMakan_Unit ...")
    nc.bake_object_atlas(ob, size=512, ao_strength=0.34, ao_distance=0.8, ao_samples=16)
    meta = nc.save_and_export(
        "NMT_Env_MejaMakan",
        "environment",
        [ob],
        max_tris_per_mesh=1000,
        extra_meta={"total_budget": 1000, "props": "tissue box + 2 drink cups"},
    )
    meta["previews"] = nc.render_views("NMT_Env_MejaMakan", [ob])
    return meta


# ---------------------------------------------------------------------------
# 8. NMT_Env_TiangLampuTaman (<=400 tris; classic dark iron garden lantern post)
# ---------------------------------------------------------------------------
def build_tiang_lampu_taman() -> dict:
    nc.reset_scene()
    mats = make_plaza_materials()
    pb = nc.PartBuilder("NMT_Env_TiangLampuTaman_Post", mats)
    pb_g = nc.PartBuilder("NMT_Env_TiangLampuTaman_Lentera", mats)

    # Classic tapered black-iron plinth + pole + collar + 4-sided lantern cage (total height 12.6 studs!)
    pb.cylinder(0.76, 0.56, 0.48, (0.0, 0.0, 0.24), segs=8, mat="StoneCap", smooth=False)
    pb.cylinder(0.46, 0.28, 1.85, (0.0, 0.0, 1.40), segs=8, mat="IronBlack", smooth=False)
    pb.cylinder(0.20, 0.14, 8.60, (0.0, 0.0, 6.50), segs=8, mat="IronBlack", smooth=False)
    pb.cylinder(0.28, 0.28, 0.22, (0.0, 0.0, 10.65), segs=8, mat="Gold", smooth=False)
    # Lantern cage base + cap + spire finial
    pb.tapered_box((1.10, 1.10), (1.30, 1.30), 0.24, center_z_bot=10.76, center_xy=(0.0, 0.0), mat="IronBlack")
    pb.box((1.42, 1.42, 0.18), (0.0, 0.0, 12.16), mat="IronBlack")
    pb.tapered_box((1.38, 1.38), (0.28, 0.28), 0.56, center_z_bot=12.25, center_xy=(0.0, 0.0), mat="IronBlack")
    pb.sphere(0.16, (0.0, 0.0, 12.92), u_segs=6, v_segs=4, mat="Gold", smooth=False)
    # Warm glowing glass core
    pb_g.tapered_box((0.86, 0.86), (1.02, 1.02), 1.08, center_z_bot=11.00, center_xy=(0.0, 0.0), mat="LanternGlass")

    ob_p = pb.build()
    ob_g = pb_g.build()
    nc.decimate_if_over(ob_p, 360)
    nc.decimate_if_over(ob_g, 40)
    print("[BAKE] NMT_Env_TiangLampuTaman_Post ...")
    nc.bake_object_atlas(ob_p, size=256, ao_strength=0.30, ao_distance=0.6, ao_samples=12)
    print("[BAKE] NMT_Env_TiangLampuTaman_Lentera ...")
    nc.bake_object_atlas(ob_g, size=128, ao_strength=0.0, ao_samples=1)

    objs = [ob_p, ob_g]
    meta = nc.save_and_export(
        "NMT_Env_TiangLampuTaman",
        "environment",
        objs,
        max_tris_per_mesh=400,
        extra_meta={"total_budget": 400, "cable_anchor_y": 10.65},
    )
    assert meta["total_tris"] <= 400, f"TiangLampuTaman total tris {meta['total_tris']} > 400"
    meta["previews"] = nc.render_views("NMT_Env_TiangLampuTaman", objs)
    return meta


def main() -> None:
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="Comma-separated asset names to build")
    args = ap.parse_args(extra)
    only = {x.strip() for x in args.only.split(",") if x.strip()}

    builders = [
        ("NMT_Env_GerbangFestival",  build_gerbang_festival),
        ("NMT_Env_PosTiket",         build_pos_tiket),
        ("NMT_Env_PapanMenu",        build_papan_menu),
        ("NMT_Env_PagarKeliling",    build_pagar_keliling),
        ("NMT_Env_PohonTengahBesar", build_pohon_tengah_besar),
        ("NMT_Env_BangkuMelingkar",  build_bangku_melingkar),
        ("NMT_Env_MejaMakan",        build_meja_makan),
        ("NMT_Env_TiangLampuTaman",  build_tiang_lampu_taman),
    ]

    report_path = os.path.join(nc.EXPORT_DIR, "wave4b2_report.json")
    report = {}
    if only and os.path.exists(report_path):
        try:
            with open(report_path, "r", encoding="utf-8") as f:
                report = json.load(f)
        except Exception:
            report = {}

    for name, fn in builders:
        if only and name not in only:
            continue
        print(f"\n=== BUILDING {name} ===")
        report[name] = fn()

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\n[DONE] Saved report -> {report_path}")


if __name__ == "__main__":
    main()

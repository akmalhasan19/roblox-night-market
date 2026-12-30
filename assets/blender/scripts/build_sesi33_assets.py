"""Build Sesi 33 3D Assets in Blender 5.3.1 (roblox-3d-model pipeline).

Assets rebuilt / newly created for Gambar 2 dense night market & interactive R15 scale (5.40 stud):
  1. NMT_Env_KanopiLapak       (<=700 tris; 24x16 booth canopy shell, clear valance >=10.4 stud,
                                scalloped valance, 2 mini hanging lanterns, marquee signboard + bulbs;
                                _Rangka, _Atap, _Valance, _Lampion, _Bohlam, _Papan)
  2. NMT_Env_SemakOrganik      (<=250 tris; smooth low-poly organic bush cluster + warm gold blossoms)
  3. NMT_Env_Panggung          (grand interactive R15 concert stage: 52x28 deck, elev 3.6, 24 headroom,
                                12-wide front stairs + 8-wide left/right side stairs, speakers, bunting,
                                marquee PANGGUNG + concert backdrop)
  4. NMT_Env_Bianglala_Base    (54x32 deck, boarding platform Z=5.15 -> world 6.23 FLUSH w/ lowest gondola floor!,
                                12-wide gentle 6-step front staircase, perimeter fence + BIANGLALA arch sign)
  5. NMT_Env_Bianglala_AFrame  (HubPivot = (0, 0, 46.2) Blender -> (0, 46.2, 0) Roblox, AFRAME_LEG_Y = 7.6)
  6. NMT_Env_Bianglala_Wheel   (70.4-stud outer diameter, WHEEL_OUTER_R=35.2, WHEEL_INNER_R=25.6,
                                GONDOLA_ATTACH_R=33.4, WHEEL_RIM_HALF_Y=4.4, vivid LEDs, <=3,000/sub-mesh!)
  7. NMT_Env_Bianglala_Gondola (interactive R15 4-seat cabin: outer 7.8x6.6, interior 7.2x6.0x6.8 clear headroom!,
                                open panoramic windows, waist-high tub + grab rails, 2 benches @ +1.75 above floor,
                                exact hanger pin pivot at (0,0,0)!)

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_sesi33_assets.py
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
from mathutils import Vector
import nmt_common as nc

TEX_S33 = r"C:\Users\yourlilsan\roblox-night-market\assets\textures\sesi33"
SIGN_S33 = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_s33"
SIGN_4B3 = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_4b3"

STRIPE_MERAH = os.path.join(TEX_S33, "NMT_Kanopi_Stripe_Merah.png")
SIGN_SATE = os.path.join(SIGN_S33, "NMT_Sign_SateMalam.png")
SIGN_PANGGUNG = os.path.join(SIGN_4B3, "NMT_Sign_Panggung.png")
BACKDROP_PANGGUNG = os.path.join(SIGN_4B3, "NMT_Backdrop_Panggung.png")
SIGN_BIANGLALA = os.path.join(SIGN_4B3, "NMT_Sign_Bianglala.png")

# Single-source-of-truth Sesi 33 Giant Interactive Bianglala constants (R15 = 5.40 stud!)
PAD_TOP_Y = 1.08
HUB_HEIGHT = 46.2           # Above pad topY (world hub Y = 47.28; wheel peak world Y = 83.0!)
WHEEL_OUTER_R = 35.2        # Outer diameter = 70.4 studs!
WHEEL_INNER_R = 25.6
GONDOLA_ATTACH_R = 33.4     # Lowest pin = 47.28 - 33.40 = 13.88
GONDOLA_FLOOR_FROM_PIN = -7.65  # Floor top at -7.65 -> world 13.88 - 7.65 = 6.23!
BASE_DECK_H = 5.15          # Pad top 1.08 + 5.15 = 6.23 -> 0.00 stud flush boarding!
WHEEL_RIM_HALF_Y = 4.4      # Parallel rim planes at +-4.4 (8.8 wide -> 1.1 clear per side of 6.6-deep gondola!)
AFRAME_LEG_Y = 7.6          # A-frame legs at +-7.6 (3.2 clear outside rims!)
GONDOLA_COUNT = 12


def beam_between(pb: nc.PartBuilder, p1, p2, thickness: float, mat: str, depth: float | None = None, cyl: bool = False, segs: int = 6) -> None:
    v1, v2 = Vector(p1), Vector(p2)
    diff = v2 - v1
    length = diff.length
    if length < 1e-4:
        return
    mid = (v1 + v2) * 0.5
    rot = Vector((0.0, 0.0, 1.0)).rotation_difference(diff.normalized()).to_euler("XYZ")
    if cyl:
        pb.cylinder(thickness * 0.5, thickness * 0.5, length, tuple(mid), segs=segs, mat=mat, rot=tuple(rot), smooth=False)
    else:
        pb.box((thickness, depth or thickness, length), tuple(mid), mat=mat, rot=tuple(rot))


def tri_flag(pb: nc.PartBuilder, tl, tr, tip, thickness: float, mat: str) -> None:
    a, b, c = Vector(tl), Vector(tr), Vector(tip)
    n = (b - a).cross(c - a)
    if n.length < 1e-5:
        return
    n.normalize()
    off = n * (thickness * 0.5)
    sub = bmesh.new()
    v0, v1, v2 = sub.verts.new(a - off), sub.verts.new(b - off), sub.verts.new(c - off)
    v3, v4, v5 = sub.verts.new(a + off), sub.verts.new(b + off), sub.verts.new(c + off)
    sub.faces.new((v0, v2, v1))
    sub.faces.new((v3, v4, v5))
    sub.faces.new((v0, v1, v4, v3))
    sub.faces.new((v1, v2, v5, v4))
    sub.faces.new((v2, v0, v3, v5))
    pb._add_sub(sub, mat, smooth=False)


def build_clean(pb: nc.PartBuilder) -> bpy.types.Object:
    ob = pb.build()
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def make_s33_materials() -> dict[str, bpy.types.Material]:
    mats = nc.make_palette_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin

    mats["StageDeck"] = nc.make_wood_mat("M_StageDeck", "#947049", H["DarkWood"], "#B38E64", scale=3.2, axis="X", rough_lo=0.46, rough_hi=0.68, bump_strength=0.14)
    mats["StageSkirt"] = nc.make_wood_mat("M_StageSkirt", H["DarkWood"], "#2C2017", H["LightWood"], scale=3.8, axis="Z", rough_lo=0.58, rough_hi=0.82, bump_strength=0.16)
    mats["TrussSteel"] = nc.make_metal_mat("M_TrussSteel", "#2F2B28", "#1B1816", metallic=0.72, rough_lo=0.42, rough_hi=0.64)
    mats["RoofSheet"] = nc.make_organic_mat("M_RoofSheet", lerp(H["Charcoal"], H["WarmAsphalt"], 0.35), hx("#3E3936"), rough_lo=0.56, rough_hi=0.78, scale=8.0, bump_strength=0.10)
    mats["SpeakerCab"] = nc.make_organic_mat("M_SpeakerCab", hx("#1D1A18"), hx("#2C2724"), rough_lo=0.66, rough_hi=0.84, scale=12.0, bump_strength=0.16)
    mats["SpeakerCone"] = nc.make_organic_mat("M_SpeakerCone", hx("#3A3531"), lerp(H["WarmAsphalt"], H["Gold"], 0.14), rough_lo=0.42, rough_hi=0.64, scale=10.0, bump_strength=0.12)
    mats["CurtainRed"] = nc.make_organic_mat("M_CurtainRed", lerp(H["LanternRed"], H["DarkWood"], 0.36), lerp(H["LanternRed"], H["DarkWood"], 0.08), rough_lo=0.68, rough_hi=0.88, scale=6.0, bump_strength=0.16)
    mats["TerracottaFrame"] = nc.make_organic_mat("M_TerracottaFrame", lerp(H["LanternRed"], H["DarkWood"], 0.24), lerp(H["LanternRed"], H["Gold"], 0.20), rough_lo=0.38, rough_hi=0.60, scale=6.0, bump_strength=0.10)
    mats["BrickWarm"] = nc.make_organic_mat("M_BrickWarm", lerp(H["DarkWood"], H["LanternRed"], 0.36), lerp(H["LightWood"], H["LanternRed"], 0.22), rough_lo=0.72, rough_hi=0.92, scale=9.0, bump_strength=0.22)
    mats["StoneCap"] = nc.make_organic_mat("M_StoneCap", lerp(H["WarmAsphalt"], H["WarmCream"], 0.18), lerp(H["WarmAsphalt"], H["WarmCream"], 0.36), rough_lo=0.68, rough_hi=0.86, scale=6.0, bump_strength=0.14)
    mats["TeakWarm"] = nc.make_wood_mat("M_TeakWarm", "#926B45", H["DarkWood"], "#B89060", scale=3.6, axis="X", rough_lo=0.45, rough_hi=0.68, bump_strength=0.14)
    mats["BuntingGold"] = nc.make_organic_mat("M_BuntingGold", lerp(H["Gold"], H["DarkWood"], 0.10), hx(H["BulbLight"]), rough_lo=0.52, rough_hi=0.72, scale=4.0)
    mats["BuntingCream"] = nc.make_organic_mat("M_BuntingCream", lerp(H["WarmCream"], H["LightWood"], 0.10), hx(H["WarmCream"]), rough_lo=0.56, rough_hi=0.76, scale=4.0)
    mats["BuntingCoral"] = nc.make_organic_mat("M_BuntingCoral", lerp(H["LanternRed"], H["Gold"], 0.34), hx(H["LanternRed"]), rough_lo=0.52, rough_hi=0.72, scale=4.0)
    mats["BulbGlow"] = nc.make_organic_mat("M_BulbGlow", hx(H["BulbLight"]), lerp(H["BulbLight"], "#FFFFFF", 0.35), rough_lo=0.12, rough_hi=0.25, scale=4.0, bump_strength=0.0, emission_col=hx(H["BulbLight"]), emission_strength=1.65)
    mats["WhiteTint"] = nc.make_organic_mat("M_WhiteTint", hx("#EAE6E0"), hx("#FFFFFF"), rough_lo=0.34, rough_hi=0.52, scale=5.0, bump_strength=0.04)
    mats["LanternWarm"] = nc.make_organic_mat("M_LanternWarm", lerp(H["LanternRed"], H["Gold"], 0.35), hx(H["BulbLight"]), rough_lo=0.35, rough_hi=0.55, scale=4.0, bump_strength=0.0, emission_col=hx("#FFAE5C"), emission_strength=1.35)
    mats["BushDeep"] = nc.make_organic_mat("M_BushDeep", lerp(H["PlantGreen"], H["Charcoal"], 0.42), lerp(H["PlantGreen"], H["Charcoal"], 0.15), rough_lo=0.62, rough_hi=0.84, scale=6.0, bump_strength=0.16)
    mats["BushMid"] = nc.make_organic_mat("M_BushMid", lerp(H["PlantGreen"], H["Charcoal"], 0.12), lerp(H["PlantGreen"], H["Gold"], 0.16), rough_lo=0.56, rough_hi=0.78, scale=6.0, bump_strength=0.14)
    mats["BushFlower"] = nc.make_organic_mat("M_BushFlower", hx(H["Gold"]), hx(H["BulbLight"]), rough_lo=0.45, rough_hi=0.68, scale=4.0, bump_strength=0.05)

    led_specs = {
        "LED_Magenta": "#FF4AC2",
        "LED_Cyan":    "#3CE8FF",
        "LED_Gold":    "#FFD84A",
        "LED_Biru":    "#4C8CFF",
        "LED_Hijau":   "#4EFF8C",
        "LED_Oranye":  "#FF8B3A",
    }
    for k, hxcol in led_specs.items():
        mats[k] = nc.make_organic_mat(f"M_{k}", hx(hxcol), lerp(hxcol, "#FFFFFF", 0.30), rough_lo=0.14, rough_hi=0.25, scale=4.0, bump_strength=0.0, emission_col=hx(hxcol), emission_strength=1.80)
    return mats


def make_textured_sign_plane(name: str, width: float, height: float, depth: float, tex_path: str, center, double_sided: bool = False, emit: float = 0.25) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(width, depth, height), verts=bm.verts)
    bmesh.ops.translate(bm, vec=center, verts=bm.verts)
    uv = bm.loops.layers.uv.new("UVMap")
    cx, cy, cz = center
    hw, hh = width * 0.5, height * 0.5
    for f in bm.faces:
        n = f.normal
        if n.y < -0.5:
            for lp in f.loops:
                lp[uv].uv = ((lp.vert.co.x - (cx - hw)) / max(width, 1e-6), (lp.vert.co.z - (cz - hh)) / max(height, 1e-6))
        elif double_sided and n.y > 0.5:
            for lp in f.loops:
                lp[uv].uv = (1.0 - (lp.vert.co.x - (cx - hw)) / max(width, 1e-6), (lp.vert.co.z - (cz - hh)) / max(height, 1e-6))
        else:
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
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = emit
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def make_striped_awning_slab(name: str, width: float, y_front: float, y_back: float, z_front: float, z_back: float, thickness: float, tex_path: str) -> bpy.types.Object:
    """Closed sloped roof slab with crisp planar stripe UVs mapped across X so stripes run front->back!"""
    bm = bmesh.new()
    hw = width * 0.5
    ht = thickness * 0.5
    verts = [
        bm.verts.new((-hw, y_front, z_front - ht)),  # 0
        bm.verts.new((hw,  y_front, z_front - ht)),  # 1
        bm.verts.new((hw,  y_back,  z_back - ht)),   # 2
        bm.verts.new((-hw, y_back,  z_back - ht)),   # 3
        bm.verts.new((-hw, y_front, z_front + ht)),  # 4
        bm.verts.new((hw,  y_front, z_front + ht)),  # 5
        bm.verts.new((hw,  y_back,  z_back + ht)),   # 6
        bm.verts.new((-hw, y_back,  z_back + ht)),   # 7
    ]
    bm.faces.new((verts[0], verts[3], verts[2], verts[1]))  # bottom
    bm.faces.new((verts[4], verts[5], verts[6], verts[7]))  # top
    bm.faces.new((verts[0], verts[1], verts[5], verts[4]))  # front
    bm.faces.new((verts[2], verts[3], verts[7], verts[6]))  # back
    bm.faces.new((verts[3], verts[0], verts[4], verts[7]))  # left
    bm.faces.new((verts[1], verts[2], verts[6], verts[5]))  # right

    uv = bm.loops.layers.uv.new("UVMap")
    dy = max(y_back - y_front, 1e-5)
    for f in bm.faces:
        for lp in f.loops:
            u = (lp.vert.co.x + hw) / max(width, 1e-5)
            v = (lp.vert.co.y - y_front) / dy
            lp[uv].uv = (u, v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()

    mat = bpy.data.materials.new(f"{name}_StripeMat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    im = bpy.data.images.load(tex_path)
    im.colorspace_settings.name = "sRGB"
    tex.image = im
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.72
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def make_striped_valance(name: str, width: float, y_pos: float, z_top: float, drop_base: float, scallops: int, thickness: float, tex_path: str) -> bpy.types.Object:
    """Closed scalloped valance strip across front fascia (-Y) with matching stripe UVs."""
    bm = bmesh.new()
    segs = scallops * 2
    hw = width * 0.5
    hy = thickness * 0.5
    fb, ft, bb, bt = [], [], [], []
    for i in range(segs + 1):
        t = i / float(segs)
        x = -hw + width * t
        # Scallop wave: dips at mid-scallop, slightly shorter at junctions
        dip = 0.42 * abs(math.sin(t * scallops * math.pi))
        zb = z_top - (drop_base + dip)
        fb.append(bm.verts.new((x, y_pos - hy, zb)))
        ft.append(bm.verts.new((x, y_pos - hy, z_top)))
        bb.append(bm.verts.new((x, y_pos + hy, zb)))
        bt.append(bm.verts.new((x, y_pos + hy, z_top)))
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(segs):
        u0, u1 = i / float(segs), (i + 1) / float(segs)
        ff = bm.faces.new((fb[i], fb[i + 1], ft[i + 1], ft[i]))
        for lp, c in zip(ff.loops, ((u0, 0.0), (u1, 0.0), (u1, 1.0), (u0, 1.0))): lp[uv].uv = c
        bk = bm.faces.new((bb[i + 1], bb[i], bt[i], bt[i + 1]))
        for lp, c in zip(bk.loops, ((u1, 0.0), (u0, 0.0), (u0, 1.0), (u1, 1.0))): lp[uv].uv = c
        tp = bm.faces.new((ft[i], ft[i + 1], bt[i + 1], bt[i]))
        for lp in tp.loops: lp[uv].uv = (u0, 0.95)
        dn = bm.faces.new((bb[i], bb[i + 1], fb[i + 1], fb[i]))
        for lp in dn.loops: lp[uv].uv = (u0, 0.05)
    for f in (
        bm.faces.new((bb[0], fb[0], ft[0], bt[0])),
        bm.faces.new((fb[segs], bb[segs], bt[segs], ft[segs])),
    ):
        for lp in f.loops: lp[uv].uv = (0.02, 0.5)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()

    mat = bpy.data.materials.new(f"{name}_ValanceMat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    im = bpy.data.images.load(tex_path)
    im.colorspace_settings.name = "sRGB"
    tex.image = im
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.72
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------------------
# 1. NMT_Env_KanopiLapak (<=700 tris; 24x16 booth shell, valance bottom >=10.4 stud!)
# ---------------------------------------------------------------------------
def build_kanopi_lapak() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb_fr = nc.PartBuilder("NMT_Env_KanopiLapak_Rangka", mats)
    pb_la = nc.PartBuilder("NMT_Env_KanopiLapak_Lampion", mats)
    pb_bu = nc.PartBuilder("NMT_Env_KanopiLapak_Bohlam", mats)

    # 4 slender dark-wood corner posts OUTSIDE all booth stations & counters (plot is 24x16 -> +-11.4, +-7.4)
    z_eave_f = 11.2
    z_eave_b = 13.8
    for sx in (-11.3, 11.3):
        pb_fr.box((0.46, 0.46, z_eave_f), (sx, -7.35, z_eave_f * 0.5), mat="DarkWood_V")
        pb_fr.box((0.46, 0.46, z_eave_b), (sx,  7.35, z_eave_b * 0.5), mat="DarkWood_V")
        # Side diagonal eaves rafter connecting front & back post
        beam_between(pb_fr, (sx, -8.3, z_eave_f - 0.1), (sx, 7.8, z_eave_b - 0.1), 0.34, "DarkWood_H", depth=0.34)
    # Front & rear header beams
    pb_fr.box((23.4, 0.38, 0.42), (0.0, -7.35, z_eave_f - 0.15), mat="DarkWood_H")
    pb_fr.box((23.4, 0.38, 0.42), (0.0,  7.35, z_eave_b - 0.15), mat="DarkWood_H")

    # Marquee frame backing sitting neatly above front eave (Z = 11.55..14.45 -> bottom CLEAR above valance!)
    pb_fr.box((12.4, 0.42, 3.05), (0.0, -8.05, 13.0), mat="StageSkirt")
    pb_fr.box((12.7, 0.52, 0.22), (0.0, -8.05, 14.52), mat="Gold")
    pb_fr.box((12.7, 0.52, 0.22), (0.0, -8.05, 11.48), mat="Gold")
    # Small support struts holding marquee frame
    for sx in (-4.8, 4.8):
        pb_fr.box((0.26, 0.72, 1.35), (sx, -7.75, 11.75), mat="DarkWood_V")

    # 2 hanging mini warm glowing paper lanterns at outer front corners (bottom Z = 9.55 >= R15 + FPV!)
    for sx in (-9.6, 9.6):
        pb_fr.box((0.10, 0.10, 0.58), (sx, -8.1, 10.85), mat="Charcoal")
        pb_la.sphere((0.68, 0.68, 0.78), (sx, -8.1, 10.12), u_segs=6, v_segs=4, mat="LanternWarm", smooth=False)
        pb_fr.cylinder(0.32, 0.32, 0.12, (sx, -8.1, 10.56), segs=6, mat="Gold", smooth=False)
        pb_fr.cylinder(0.28, 0.28, 0.12, (sx, -8.1, 9.66), segs=6, mat="Gold", smooth=False)

    # 7 tiny warm fairy marquee bulbs across front fascia under awning eave
    for bx in (-9.0, -6.0, -3.0, 0.0, 3.0, 6.0, 9.0):
        pb_bu.sphere(0.18, (bx, -8.45, 11.15), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)

    ob_fr = build_clean(pb_fr)
    ob_la = build_clean(pb_la)
    ob_bu = build_clean(pb_bu)

    ob_atap = make_striped_awning_slab(
        "NMT_Env_KanopiLapak_Atap",
        width=24.2, y_front=-8.55, y_back=8.05,
        z_front=z_eave_f + 0.05, z_back=z_eave_b + 0.08,
        thickness=0.28, tex_path=STRIPE_MERAH,
    )
    ob_val = make_striped_valance(
        "NMT_Env_KanopiLapak_Valance",
        width=24.2, y_pos=-8.48, z_top=z_eave_f + 0.02,
        drop_base=0.45, scallops=10, thickness=0.14, tex_path=STRIPE_MERAH,
    )
    ob_papan = make_textured_sign_plane(
        "NMT_Env_KanopiLapak_Papan",
        width=11.6, height=2.75, depth=0.16,
        tex_path=SIGN_SATE, center=(0.0, -8.36, 13.0),
        double_sided=False, emit=0.42,
    )

    nc.decimate_if_over(ob_fr, 280)
    nc.bake_object_atlas(ob_fr, size=256, ao_strength=0.25, ao_distance=0.6, ao_samples=8)
    nc.bake_object_atlas(ob_la, size=128, ao_strength=0.0, ao_samples=1)
    nc.bake_object_atlas(ob_bu, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_fr, ob_atap, ob_val, ob_la, ob_bu, ob_papan]
    meta = nc.save_and_export(
        "NMT_Env_KanopiLapak", "environment", objs, max_tris_per_mesh=700,
        extra_meta={"total_budget": 750, "clear_valance_y": z_eave_f - 0.87},
    )
    meta["previews"] = nc.render_views("NMT_Env_KanopiLapak", objs)
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_Env_SemakOrganik (<=250 tris; rounded low-poly organic shrub + gold blossoms)
# ---------------------------------------------------------------------------
def build_semak_organik() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb_d = nc.PartBuilder("NMT_Env_SemakOrganik_Daun", mats)
    pb_f = nc.PartBuilder("NMT_Env_SemakOrganik_Bunga", mats)

    # Smooth rounded organic bush cluster (subdivided low-poly icosphere look, NOT boxy prisms!)
    lobes = [
        ((0.0, 0.0, 1.15), (1.75, 1.55, 1.25), "BushMid", 21),
        ((-1.25, 0.30, 0.85), (1.20, 1.10, 0.90), "BushDeep", 22),
        ((1.22, -0.28, 0.88), (1.25, 1.12, 0.92), "BushDeep", 23),
        ((0.25, 0.90, 0.78), (1.10, 1.02, 0.82), "BushMid", 24),
        ((-0.35, -0.88, 0.74), (1.05, 0.96, 0.78), "BushDeep", 25),
    ]
    for c, rad, mk, sd in lobes:
        pb_d.sphere(rad, c, u_segs=8, v_segs=5, mat=mk, noise_amp=0.10, seed=sd, smooth=True)

    # Visible warm gold blossoms sitting ON the outer surface of the bush lobes
    for fx, fy, fz in ((0.65, -1.22, 1.62), (-0.95, -0.82, 1.48), (1.15, 0.65, 1.42), (-0.35, 1.25, 1.38), (0.12, -0.25, 2.28), (-1.45, 0.55, 1.42), (1.58, -0.45, 1.40)):
        pb_f.sphere(0.18, (fx, fy, fz), u_segs=6, v_segs=4, mat="BushFlower", smooth=True)

    ob_d = build_clean(pb_d)
    ob_f = build_clean(pb_f)
    nc.decimate_if_over(ob_d, 180)
    nc.decimate_if_over(ob_f, 65)
    nc.bake_object_atlas(ob_d, size=256, ao_strength=0.28, ao_distance=0.6, ao_samples=8)
    nc.bake_object_atlas(ob_f, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_d, ob_f]
    meta = nc.save_and_export("NMT_Env_SemakOrganik", "environment", objs, max_tris_per_mesh=250, extra_meta={"total_budget": 250})
    meta["previews"] = nc.render_views("NMT_Env_SemakOrganik", objs)
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_Env_Panggung (grand R15 concert scale: 52x28 deck, elev 3.6, headroom 24!)
# ---------------------------------------------------------------------------
def build_panggung_s33() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb_deck = nc.PartBuilder("NMT_Env_Panggung_Deck", mats)
    pb_truss = nc.PartBuilder("NMT_Env_Panggung_Truss", mats)
    pb_bunt = nc.PartBuilder("NMT_Env_Panggung_Bunting", mats)
    pb_bulb = nc.PartBuilder("NMT_Env_Panggung_Bohlam", mats)

    deck_w, deck_d, deck_h = 52.0, 28.0, 3.60
    deck_cy = 0.0
    deck_yf = -deck_d * 0.5  # -14.0
    deck_yb = deck_d * 0.5   # +14.0

    # Skirt & plank deck
    pb_deck.box((deck_w, deck_d, deck_h - 0.36), (0.0, deck_cy, (deck_h - 0.36) * 0.5), mat="StageSkirt")
    pb_deck.box((deck_w + 0.6, deck_d + 0.6, 0.36), (0.0, deck_cy, deck_h - 0.18), mat="StageDeck", bevel=0.04, segments=1)
    for sx in (-24.4, -17.0, -9.0, 9.0, 17.0, 24.4):
        pb_deck.box((0.62, 0.28, deck_h - 0.36), (sx, deck_yf - 0.10, (deck_h - 0.36) * 0.5), mat="Gold_Dark")
    pb_deck.box((deck_w + 0.3, 0.28, 0.40), (0.0, deck_yf - 0.08, 0.20), mat="Charcoal")

    # Wide front center stairs: 12.0 wide, 4 gentle steps (0.90 rise x 1.35 run = 5.40 deep -> walk up smoothly!)
    # Slight overlap (+0.08 depth, +0.02 width offset) prevents coplanar vertex-weld non-manifold edges!
    for i in range(4):
        sh = (4 - i) * 0.90
        sy_depth = 1.35
        sy_center = deck_yf - (i + 0.5) * sy_depth + 0.08
        pb_deck.box((12.0 - i * 0.02, sy_depth + 0.16, sh), (0.0, sy_center, sh * 0.5 + 0.01 * i), mat="StageDeck" if i > 0 else "TeakWarm")
        pb_deck.box((12.1 - i * 0.02, 0.18, 0.14), (0.0, sy_center - sy_depth * 0.5 + 0.02, sh - 0.04 + 0.01 * i), mat="Gold_Dark")
    for sgn in (-1.0, 1.0):
        rx = sgn * 6.32
        pb_deck.box((0.50, 5.55, 1.05), (rx, deck_yf - 2.75, 0.525), mat="StageSkirt")
        beam_between(pb_deck, (rx, deck_yf + 0.12, deck_h + 1.0), (rx, deck_yf - 5.3, 1.0), 0.28, "Gold_Dark")
        pb_deck.box((0.36, 0.36, 1.25), (rx, deck_yf - 5.25, 0.625), mat="Charcoal")

    # Side access stairs (8.0 wide left & right at Y=+2.5, 4 gentle steps of 0.90 rise!)
    for sgn in (-1.0, 1.0):
        for i in range(4):
            sh = (4 - i) * 0.90
            sx_depth = 1.25
            sx_center = sgn * (deck_w * 0.5 + (i + 0.5) * sx_depth - 0.08)
            pb_deck.box((sx_depth + 0.16, 8.0 - i * 0.02, sh), (sx_center, 2.5, sh * 0.5 + 0.01 * i), mat="StageDeck" if i > 0 else "TeakWarm")

    # Truss towers (headroom = 24.0 above deck -> front top Z = 27.6, rear top Z = 24.8!)
    ty_f, ty_b = -12.0, 12.2
    tf_top, tb_top = deck_h + 24.0, deck_h + 21.2
    for sgn in (-1.0, 1.0):
        tx = sgn * 24.0
        for cy, h_top in ((ty_f, tf_top), (ty_b, tb_top)):
            pb_truss.box((2.6, 2.6, 0.40), (tx, cy, deck_h + 0.20), mat="Charcoal")
            for ox in (-0.75, 0.75):
                for oy in (-0.75, 0.75):
                    pb_truss.box((0.32, 0.32, h_top - deck_h), (tx + ox, cy + oy, (h_top + deck_h) * 0.5), mat="TrussSteel")
            for t in range(4):
                z0 = deck_h + t * ((h_top - deck_h) / 4.0)
                z1 = z0 + ((h_top - deck_h) / 4.0)
                pb_truss.box((1.75, 0.24, 0.24), (tx, cy - 0.75, z1), mat="TrussSteel")
                pb_truss.box((1.75, 0.24, 0.24), (tx, cy + 0.75, z1), mat="TrussSteel")
                beam_between(pb_truss, (tx - 0.75, cy - 0.75, z0), (tx + 0.75, cy - 0.75, z1), 0.18, "TrussSteel")
                beam_between(pb_truss, (tx + 0.75, cy - 0.75, z0), (tx - 0.75, cy - 0.75, z1), 0.18, "TrussSteel")
        beam_between(pb_truss, (tx, ty_f, tf_top - 0.5), (tx, ty_b, tb_top - 0.5), 0.78, "TrussSteel", depth=0.78)
        # Side pleated terracotta curtains framing wings
        for ci in range(3):
            cy_c = ty_f + 3.8 + ci * 4.5
            h_cur = 18.0 - ci * 0.65
            pb_truss.box((0.62, 3.0, h_cur), (sgn * 22.0, cy_c, deck_h + h_cur * 0.5 + 0.2), mat="CurtainRed")
        # Dual-stack speaker towers proportional to R15 (height ~7.8 studs above deck!)
        sx, sy_sp = sgn * 19.2, -9.2
        pb_truss.box((4.0, 3.2, 4.4), (sx, sy_sp, deck_h + 2.2), mat="SpeakerCab")
        pb_truss.cylinder(1.12, 1.12, 0.22, (sx, sy_sp - 1.62, deck_h + 1.3), segs=8, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_truss.cylinder(1.12, 1.12, 0.22, (sx, sy_sp - 1.62, deck_h + 3.1), segs=8, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_truss.box((3.4, 2.7, 3.2), (sx, sy_sp, deck_h + 6.0), mat="SpeakerCab")
        pb_truss.cylinder(0.84, 0.84, 0.18, (sx, sy_sp - 1.38, deck_h + 5.7), segs=8, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Overhead header truss + sloped concert roof + rear wall
    pb_truss.box((49.8, 1.55, 1.55), (0.0, ty_f, tf_top - 0.75), mat="TrussSteel")
    pb_truss.box((49.8, 1.35, 1.35), (0.0, ty_b, tb_top - 0.65), mat="TrussSteel")
    roof_len_y = math.hypot((ty_b + 1.8) - (ty_f - 2.2), (tb_top + 0.6) - (tf_top + 0.6))
    roof_angle = math.atan2((tf_top + 0.6) - (tb_top + 0.6), (ty_b + 1.8) - (ty_f - 2.2))
    pb_truss.box((54.6, roof_len_y, 0.55), (0.0, ((ty_f - 2.2) + (ty_b + 1.8)) * 0.5, ((tf_top + 0.6) + (tb_top + 0.6)) * 0.5 + 0.28), mat="RoofSheet", rot=(roof_angle, 0.0, 0.0))
    pb_truss.box((54.8, 0.72, 0.88), (0.0, ty_f - 2.05, tf_top + 0.48), mat="CurtainRed")
    pb_truss.box((54.8, 0.34, 0.32), (0.0, ty_f - 2.32, tf_top + 0.14), mat="Gold")
    for rx in (-15.0, -7.5, 0.0, 7.5, 15.0):
        beam_between(pb_truss, (rx, ty_f - 1.0, tf_top + 0.05), (rx, ty_b + 1.0, tb_top + 0.05), 0.42, "TrussSteel", depth=0.42)
    pb_truss.box((42.4, 0.60, 19.6), (0.0, 12.15, deck_h + 9.8), mat="Charcoal")

    # PANGGUNG marquee frame above front roof (Z = 27.9..33.6 -> total peak ~34.0 studs!)
    pb_truss.box((24.6, 0.82, 5.8), (0.0, ty_f - 1.15, 30.8), mat="StageSkirt")
    pb_truss.box((25.1, 0.98, 0.36), (0.0, ty_f - 1.15, 33.7), mat="Gold")
    pb_truss.box((25.1, 0.98, 0.36), (0.0, ty_f - 1.15, 27.9), mat="Gold")

    ob_papan = make_textured_sign_plane("NMT_Env_Panggung_Papan", width=23.6, height=5.3, depth=0.34, tex_path=SIGN_PANGGUNG, center=(0.0, ty_f - 1.68, 30.8), double_sided=True, emit=0.38)
    ob_backdrop = make_textured_sign_plane("NMT_Env_Panggung_Backdrop", width=41.0, height=16.8, depth=0.24, tex_path=BACKDROP_PANGGUNG, center=(0.0, 11.72, deck_h + 9.4), double_sided=False, emit=0.35)

    # Bunting pennants along front eave & front skirt (skip stair opening X=-6.5..6.5)
    bunt_mats = ("BuntingGold", "BuntingCream", "BuntingCoral")
    for idx in range(20):
        x0 = -24.0 + idx * 2.4
        tri_flag(pb_bunt, (x0, ty_f - 1.9, tf_top - 0.1), (x0 + 2.2, ty_f - 1.9, tf_top - 0.1), (x0 + 1.1, ty_f - 1.9, tf_top - 2.3), 0.16, bunt_mats[idx % 3])
    for sx_start in (-24.6, 7.6):
        for idx in range(7):
            x0 = sx_start + idx * 2.4
            tri_flag(pb_bunt, (x0, deck_yf - 0.35, deck_h - 0.25), (x0 + 2.1, deck_yf - 0.35, deck_h - 0.25), (x0 + 1.05, deck_yf - 0.35, deck_h - 2.15), 0.12, bunt_mats[idx % 3])

    # Marquee bulbs around PANGGUNG sign & front eave
    for bx in range(-11, 12, 2):
        pb_bulb.sphere(0.22, (float(bx), ty_f - 1.85, 33.7), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)
        pb_bulb.sphere(0.22, (float(bx), ty_f - 1.85, 27.9), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)
    for bx in range(-22, 23, 4):
        pb_bulb.sphere(0.22, (float(bx), ty_f - 2.3, tf_top - 0.35), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)

    ob_deck = build_clean(pb_deck)
    ob_truss = build_clean(pb_truss)
    ob_bunt = build_clean(pb_bunt)
    ob_bulb = build_clean(pb_bulb)
    nc.decimate_if_over(ob_deck, 1100)
    nc.decimate_if_over(ob_truss, 2900)
    nc.decimate_if_over(ob_bunt, 600)
    nc.decimate_if_over(ob_bulb, 750)

    nc.bake_object_atlas(ob_deck, size=512, ao_strength=0.30, ao_distance=0.9, ao_samples=12)
    nc.bake_object_atlas(ob_truss, size=512, ao_strength=0.28, ao_distance=0.9, ao_samples=12)
    nc.bake_object_atlas(ob_bunt, size=256, ao_strength=0.16, ao_distance=0.5, ao_samples=8)
    nc.bake_object_atlas(ob_bulb, size=128, ao_strength=0.0, ao_samples=1)

    objs = [ob_deck, ob_truss, ob_bunt, ob_bulb, ob_papan, ob_backdrop]
    meta = nc.save_and_export(
        "NMT_Env_Panggung", "environment", objs, max_tris_per_mesh=3000,
        extra_meta={"total_budget": 5500, "deck_size": [deck_w, deck_d, deck_h], "headroom": 24.0, "total_height": 34.0},
    )
    meta["previews"] = nc.render_views("NMT_Env_Panggung", objs)
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Env_Bianglala_Base (54x32 deck @ Z=5.15 -> world 6.23 FLUSH w/ gondola!)
# ---------------------------------------------------------------------------
def build_bianglala_base_s33() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb = nc.PartBuilder("NMT_Env_Bianglala_Base_Platform", mats)
    pb_b = nc.PartBuilder("NMT_Env_Bianglala_Base_Bohlam", mats)

    pw, pd, ph = 54.0, 32.0, BASE_DECK_H  # 5.15 above pad -> 6.23 world Y!
    pb.box((pw, pd, ph - 0.35), (0.0, 0.0, (ph - 0.35) * 0.5), mat="BrickWarm")
    pb.box((pw + 0.6, pd + 0.6, 0.35), (0.0, 0.0, ph - 0.175), mat="StoneCap")

    # Gentle wide front staircase: 12.0 wide, 6 steps (0.858 rise x 1.25 run = 7.50 deep -> smooth R15 walk-up!)
    steps = 6
    s_run = 1.25
    for i in range(steps):
        sh = (steps - i) * (ph / steps)
        pb.box((12.0 - i * 0.02, s_run + 0.16, sh), (0.0, -pd * 0.5 - (i + 0.5) * s_run + 0.08, sh * 0.5 + 0.005 * i), mat="StoneCap")
    # Stair cheek walls
    for sgn in (-1.0, 1.0):
        pb.box((0.55, steps * s_run, 1.2), (sgn * 6.3, -pd * 0.5 - steps * s_run * 0.5, 0.6), mat="TerracottaFrame")

    # Perimeter iron fence (leaving front central boarding doorway X=-6.5..+6.5 open!)
    fh = 3.4
    fz_top = ph + fh
    for x in (-26.2, -17.5, -8.8, 0.0, 8.8, 17.5, 26.2):
        pb.box((1.2, 1.2, fh + 0.4), (x, pd * 0.5 - 0.65, ph + (fh + 0.4) * 0.5), mat="TerracottaFrame")
    pb.box((52.6, 0.36, 0.32), (0.0, pd * 0.5 - 0.65, fz_top), mat="TrussSteel")
    pb.box((52.6, 0.30, 0.26), (0.0, pd * 0.5 - 0.65, ph + 1.6), mat="TrussSteel")

    for sgn in (-1.0, 1.0):
        sx = sgn * 26.2
        pb.box((1.2, 1.2, fh + 0.4), (sx, -pd * 0.5 + 0.65, ph + (fh + 0.4) * 0.5), mat="TerracottaFrame")
        pb.box((0.36, pd - 1.3, 0.32), (sx, 0.0, fz_top), mat="TrussSteel")
        pb.box((0.30, pd - 1.3, 0.26), (sx, 0.0, ph + 1.6), mat="TrussSteel")
        # Front flanking fences
        pb.box((1.3, 1.3, fh + 0.5), (sgn * 7.2, -pd * 0.5 + 0.65, ph + (fh + 0.5) * 0.5), mat="TerracottaFrame")
        pb.box((18.6, 0.36, 0.32), (sgn * 16.9, -pd * 0.5 + 0.65, fz_top), mat="TrussSteel")
        pb.box((18.6, 0.30, 0.26), (sgn * 16.9, -pd * 0.5 + 0.65, ph + 1.6), mat="TrussSteel")
        # Twin signposts for BIANGLALA archway (clear headroom above deck = 7.4 stud!)
        pb.box((0.90, 0.90, 11.4), (sgn * 7.2, -pd * 0.5 + 0.65, ph + 5.7), mat="TerracottaFrame")
        pb.box((1.15, 1.15, 0.34), (sgn * 7.2, -pd * 0.5 + 0.65, ph + 11.55), mat="Gold")

    # BIANGLALA overhead sign backing (Z = ph+7.4..ph+11.4 -> 12.55..16.55)
    pb.box((16.2, 0.68, 4.15), (0.0, -pd * 0.5 + 0.65, ph + 9.4), mat="Charcoal")
    pb.box((16.6, 0.84, 0.32), (0.0, -pd * 0.5 + 0.65, ph + 11.55), mat="Gold")
    pb.box((16.6, 0.84, 0.32), (0.0, -pd * 0.5 + 0.65, ph + 7.25), mat="Gold")

    ob_papan = make_textured_sign_plane("NMT_Env_Bianglala_Base_Papan", width=15.4, height=3.8, depth=0.26, tex_path=SIGN_BIANGLALA, center=(0.0, -pd * 0.5 + 0.20, ph + 9.4), double_sided=True, emit=0.38)
    for bx in range(-7, 8, 2):
        pb_b.sphere(0.20, (float(bx), -pd * 0.5 + 0.08, ph + 11.45), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)
        pb_b.sphere(0.20, (float(bx), -pd * 0.5 + 0.08, ph + 7.35), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)

    ob_plat = build_clean(pb)
    ob_bulb = build_clean(pb_b)
    nc.decimate_if_over(ob_plat, 1550)
    nc.bake_object_atlas(ob_plat, size=512, ao_strength=0.30, ao_distance=0.9, ao_samples=12)
    nc.bake_object_atlas(ob_bulb, size=128, ao_strength=0.0, ao_samples=1)

    objs = [ob_plat, ob_bulb, ob_papan]
    meta = nc.save_and_export("NMT_Env_Bianglala_Base", "environment", objs, max_tris_per_mesh=1800, extra_meta={"deck_h": ph, "stair_depth": steps * s_run})
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Base", objs)
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_Env_Bianglala_AFrame (HubPivot = (0, 0, 46.2) -> (0, 46.2, 0) Roblox)
# ---------------------------------------------------------------------------
def build_bianglala_aframe_s33() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb = nc.PartBuilder("NMT_Env_Bianglala_AFrame_Rangka", mats)

    foot_x = 20.5
    for fy in (-AFRAME_LEG_Y, AFRAME_LEG_Y):
        for sx in (-foot_x, foot_x):
            pb.box((3.8, 3.2, BASE_DECK_H + 0.6), (sx, fy, (BASE_DECK_H + 0.6) * 0.5), mat="StoneCap")
            pb.box((2.8, 2.4, 0.55), (sx, fy, BASE_DECK_H + 0.85), mat="TrussSteel")
            beam_between(pb, (sx, fy, BASE_DECK_H + 0.85), (0.0, fy, HUB_HEIGHT), 1.85, "TerracottaFrame", depth=1.75)
        for frac in (0.28, 0.54, 0.78):
            rx = foot_x * (1.0 - frac)
            rz = (BASE_DECK_H + 0.85) + (HUB_HEIGHT - (BASE_DECK_H + 0.85)) * frac
            beam_between(pb, (-rx, fy, rz), (rx, fy, rz), 0.90, "Gold", depth=0.88)
        pb.cylinder(2.65, 2.65, 2.30, (0.0, fy, HUB_HEIGHT), segs=12, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb.cylinder(1.40, 1.40, 2.95, (0.0, fy, HUB_HEIGHT), segs=10, mat="Gold", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Bottom tie beams below wheel clearance
    for sx in (-foot_x, foot_x):
        beam_between(pb, (sx, -AFRAME_LEG_Y, BASE_DECK_H + 0.85), (sx, AFRAME_LEG_Y, BASE_DECK_H + 0.85), 1.05, "TrussSteel", depth=1.05)

    ob = build_clean(pb)
    nc.decimate_if_over(ob, 1200)
    nc.bake_object_atlas(ob, size=512, ao_strength=0.30, ao_distance=0.9, ao_samples=12)
    meta = nc.save_and_export("NMT_Env_Bianglala_AFrame", "environment", [ob], max_tris_per_mesh=1500, extra_meta={"hub_pivot_roblox": [0.0, HUB_HEIGHT, 0.0], "leg_y": AFRAME_LEG_Y})
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_AFrame", [ob])
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_Env_Bianglala_Wheel (70.4-stud outer diameter, HubPivot=(0,0,0)!)
# ---------------------------------------------------------------------------
def build_bianglala_wheel_s33() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()

    pb_rim = nc.PartBuilder("NMT_Env_Bianglala_Wheel_Rim", mats)
    pb_hub = nc.PartBuilder("NMT_Env_Bianglala_Wheel_Hub", mats)
    led_keys = ["LED_Magenta", "LED_Cyan", "LED_Gold", "LED_Biru", "LED_Hijau", "LED_Oranye"]
    pb_leds = {k: nc.PartBuilder(f"NMT_Env_Bianglala_Wheel_{k}", mats) for k in led_keys}

    # Central steel axle (spans +-8.4 between A-frame bearings at +-7.6)
    pb_rim.cylinder(1.10, 1.10, 16.8, (0.0, 0.0, 0.0), segs=10, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Golden sunburst medallion on both rim faces
    for hy in (-WHEEL_RIM_HALF_Y - 0.35, WHEEL_RIM_HALF_Y + 0.35):
        pb_hub.cylinder(5.8, 5.8, 0.85, (0.0, hy, 0.0), segs=12, mat="Gold", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_hub.cylinder(3.4, 3.4, 1.25, (0.0, hy, 0.0), segs=12, mat="BulbGlow", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
    pb_hub.cylinder(4.6, 4.6, WHEEL_RIM_HALF_Y * 2.0, (0.0, 0.0, 0.0), segs=12, mat="TerracottaFrame", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Double parallel rings (Y = +-4.4) with 24 chords (low-poly box chords keep Rim <= 2,700 tris!)
    n_seg = 24
    for ry in (-WHEEL_RIM_HALF_Y, WHEEL_RIM_HALF_Y):
        for i in range(n_seg):
            a0 = 2.0 * math.pi * i / n_seg
            a1 = 2.0 * math.pi * (i + 1) / n_seg
            po0 = (WHEEL_OUTER_R * math.cos(a0), ry, WHEEL_OUTER_R * math.sin(a0))
            po1 = (WHEEL_OUTER_R * math.cos(a1), ry, WHEEL_OUTER_R * math.sin(a1))
            beam_between(pb_rim, po0, po1, 0.88, "WarmCream", depth=0.80)
            pi0 = (WHEEL_INNER_R * math.cos(a0), ry, WHEEL_INNER_R * math.sin(a0))
            pi1 = (WHEEL_INNER_R * math.cos(a1), ry, WHEEL_INNER_R * math.sin(a1))
            beam_between(pb_rim, pi0, pi1, 0.70, "TerracottaFrame", depth=0.64)
            beam_between(pb_rim, pi0, po1, 0.34, "Gold", depth=0.30)

    # 12 radial spoke pairs + hanger pin cross-bars at R = GONDOLA_ATTACH_R (33.4)
    for i in range(GONDOLA_COUNT):
        ang = 2.0 * math.pi * i / GONDOLA_COUNT
        ca, sa = math.cos(ang), math.sin(ang)
        for ry in (-WHEEL_RIM_HALF_Y, WHEEL_RIM_HALF_Y):
            beam_between(pb_rim, (3.8 * ca, ry, 3.8 * sa), (WHEEL_OUTER_R * ca, ry, WHEEL_OUTER_R * sa), 0.58, "WarmCream", depth=0.52)
        hx, hz = GONDOLA_ATTACH_R * ca, GONDOLA_ATTACH_R * sa
        beam_between(pb_rim, (hx, -WHEEL_RIM_HALF_Y, hz), (hx, WHEEL_RIM_HALF_Y, hz), 0.48, "TrussSteel", depth=0.48)
        lkey = led_keys[i % len(led_keys)]
        for ry in (-WHEEL_RIM_HALF_Y - 0.5, WHEEL_RIM_HALF_Y + 0.5):
            beam_between(pb_leds[lkey], (6.8 * ca, ry, 6.8 * sa), ((WHEEL_INNER_R - 0.7) * ca, ry, (WHEEL_INNER_R - 0.7) * sa), 0.38, lkey, depth=0.32)

    # Vivid outer LED neon ring segments + inner ring glowing nodes
    for i in range(n_seg):
        a0 = 2.0 * math.pi * i / n_seg
        a1 = 2.0 * math.pi * (i + 1) / n_seg
        lkey_out = led_keys[i % len(led_keys)]
        lkey_in = led_keys[(i + 3) % len(led_keys)]
        r_out_led = WHEEL_OUTER_R + 0.58
        r_in_led = WHEEL_INNER_R - 0.25
        for ry in (-WHEEL_RIM_HALF_Y - 0.56, WHEEL_RIM_HALF_Y + 0.56):
            beam_between(pb_leds[lkey_out], (r_out_led * math.cos(a0), ry, r_out_led * math.sin(a0)), (r_out_led * math.cos(a1), ry, r_out_led * math.sin(a1)), 0.48, lkey_out, depth=0.34)
            am = (a0 + a1) * 0.5
            pb_leds[lkey_in].box((0.68, 0.46, 0.68), (r_in_led * math.cos(am), ry, r_in_led * math.sin(am)), mat=lkey_in)

    ob_rim = build_clean(pb_rim)
    ob_hub = build_clean(pb_hub)
    ob_leds = [build_clean(pb_leds[k]) for k in led_keys]
    nc.decimate_if_over(ob_rim, 2750)
    nc.decimate_if_over(ob_hub, 400)
    nc.bake_object_atlas(ob_rim, size=512, ao_strength=0.26, ao_distance=0.8, ao_samples=10)
    nc.bake_object_atlas(ob_hub, size=256, ao_strength=0.0, ao_samples=1)
    for ob_l in ob_leds:
        nc.bake_object_atlas(ob_l, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_rim, ob_hub] + ob_leds
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_Wheel", "environment", objs, max_tris_per_mesh=3000,
        extra_meta={"total_budget": 4500, "outer_diameter": WHEEL_OUTER_R * 2.0, "attach_r": GONDOLA_ATTACH_R, "rim_half_y": WHEEL_RIM_HALF_Y},
    )
    assert meta["total_tris"] <= 4600, f"Wheel tris {meta['total_tris']}"
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Wheel", objs)
    return meta


# ---------------------------------------------------------------------------
# 7. NMT_Env_Bianglala_Gondola (interactive R15 cabin: inner 7.2x6.0x6.8!)
# ---------------------------------------------------------------------------
def build_bianglala_gondola_s33() -> dict:
    nc.reset_scene()
    mats = make_s33_materials()
    pb_fr = nc.PartBuilder("NMT_Env_Bianglala_Gondola_Frame", mats)
    pb_sh = nc.PartBuilder("NMT_Env_Bianglala_Gondola_Shell", mats)

    # Dimensions relative to top hanger pin (0, 0, 0):
    #   Roof ceiling Z = -0.85, roof top Z = -0.45
    #   Floor top Z = -7.65, floor bottom Z = -8.00
    #   => CLEAR INTERIOR HEADROOM = 6.80 stud! (R15 avatar = 5.40 stud -> +1.40 margin!)
    #   Outer shell 7.80 wide (X: +-3.90) x 6.60 deep (Y: +-3.30), wall 0.30 -> interior 7.20 x 6.00!
    z_floor_top = GONDOLA_FLOOR_FROM_PIN  # -7.65
    z_floor_bot = z_floor_top - 0.35      # -8.00
    z_ceil = -0.85

    # Top hanger axle bar spanning between rim pins (length 8.2 spans comfortably around wheel pins +-4.4?
    # Note: pin rides inside axle yoke; wheel bar stays stationary relative to pin!)
    pb_fr.cylinder(0.32, 0.32, 7.6, (0.0, 0.0, 0.0), segs=6, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
    # 4 corner suspension rods (outer X=+-3.75, Y=+-3.15) down to roof & floor frame (open panorama windows!)
    for sx in (-3.72, 3.72):
        for sy in (-3.12, 3.12):
            beam_between(pb_fr, (0.0, sy * 0.85, 0.0), (sx, sy, -0.72), 0.22, "TrussSteel", depth=0.22)
            pb_fr.box((0.26, 0.26, z_ceil - z_floor_top), (sx, sy, (z_ceil + z_floor_top) * 0.5), mat="TrussSteel")

    # Actual floor slab + low grab rail along open front/back doorway
    pb_fr.box((7.80, 6.60, 0.35), (0.0, 0.0, z_floor_bot + 0.175), mat="DarkWood_H")
    # Two interior facing teak benches (height 1.75 above floor top = Z=-5.90, plenty of knee room!)
    for by in (-2.05, 2.05):
        pb_fr.box((6.90, 1.35, 0.22), (0.0, by, z_floor_top + 1.70), mat="TeakWarm")
        for lx in (-2.4, 2.4):
            pb_fr.box((0.24, 1.15, 1.60), (lx, by, z_floor_top + 0.80), mat="TrussSteel")
    # Interior horizontal safety grab rail spanning across side walls (Z = -4.95 -> waist-high 2.70 above floor)
    for sx in (-3.72, 3.72):
        pb_fr.box((0.18, 6.10, 0.18), (sx, 0.0, z_floor_top + 2.70), mat="Gold")

    # TINTABLE SHELL (roof canopy + waist-high lower perimeter walls, OPEN panoramic windows + front entry!)
    # Gently pitched roof canopy (Z = -0.85..-0.40)
    pb_sh.tapered_box((8.20, 7.00), (6.60, 5.40), 0.45, center_z_bot=z_ceil, center_xy=(0.0, 0.0), mat="WhiteTint")
    # Lower perimeter waist-high walls (height 2.50 above floor top -> Z=-7.65..-5.15, leaving wide panoramic view!)
    # Back (+Y) & Front (-Y) walls behind benches; side walls (-X, +X) have crisp low entry rail!
    wh = 2.55
    for sy in (-3.15, 3.15):
        pb_sh.box((7.92, 0.30, wh), (0.0, sy, z_floor_top + wh * 0.5 + 0.02), mat="WhiteTint")
    # Side walls (X=+-3.75): leave middle 3.2-stud doorway open? Make half-height safety gate on right (+X) and open entry gap on left (-X)
    for sgn in (-1.0, 1.0):
        # Corner side panels flanking center entry gap (center gap = 3.6 studs wide for R15!)
        for py in (-2.30, 2.30):
            pb_sh.box((0.30, 1.62, wh - 0.06), (sgn * 3.76, py, z_floor_top + wh * 0.5 + 0.02), mat="WhiteTint")
        # Low safety sill bar across entry
        pb_sh.box((0.24, 3.24, 0.90), (sgn * 3.76, 0.0, z_floor_top + 0.48), mat="WhiteTint")

    ob_fr = build_clean(pb_fr)
    ob_sh = build_clean(pb_sh)
    nc.decimate_if_over(ob_fr, 200)
    nc.decimate_if_over(ob_sh, 150)
    nc.bake_object_atlas(ob_fr, size=128, ao_strength=0.22, ao_distance=0.4, ao_samples=8)
    nc.bake_object_atlas(ob_sh, size=256, ao_strength=0.18, ao_distance=0.6, ao_samples=8)

    objs = [ob_fr, ob_sh]
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_Gondola", "environment", objs, max_tris_per_mesh=350,
        extra_meta={"total_budget": 350, "interior_clear": [7.2, 6.0, 6.8], "floor_from_pin_y": z_floor_top},
    )
    assert meta["total_tris"] <= 350, f"Gondola tris {meta['total_tris']} > 350"
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Gondola", objs)
    return meta


def main() -> None:
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="Comma-separated asset names")
    args = ap.parse_args(extra)
    only = {x.strip() for x in args.only.split(",") if x.strip()}

    builders = [
        ("NMT_Env_KanopiLapak",       build_kanopi_lapak),
        ("NMT_Env_SemakOrganik",      build_semak_organik),
        ("NMT_Env_Panggung",          build_panggung_s33),
        ("NMT_Env_Bianglala_Base",    build_bianglala_base_s33),
        ("NMT_Env_Bianglala_AFrame",  build_bianglala_aframe_s33),
        ("NMT_Env_Bianglala_Wheel",   build_bianglala_wheel_s33),
        ("NMT_Env_Bianglala_Gondola", build_bianglala_gondola_s33),
    ]
    report_path = os.path.join(nc.EXPORT_DIR, "sesi33_report.json")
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

"""Build Gelombang 4B-3 Hero Attractions & Seating for Night Market Tycoon (Blender 5.3.1).

Follows `roblox-3d-model` + Wave 4A/4B-1/4B-2 PBR/AO pipeline:
  - bpy component modeling, closed-manifold solids (0 loose / 0 non-manifold / 0 boundary)
  - Strictly derived from ReplicatedStorage/Shared/Palette for base architecture,
    plus explicit Sesi 32 festival carnival attraction accent hues for Bianglala LED & gondolas.
  - Smart UV + pack_islands + Cycles Color+AO bake -> single linear->sRGB encode
  - Planar 0..1 UVs + embedded PNG texture for _Papan and _Backdrop (zero SmartUV blur!)
  - FBX global_scale=0.01 (USF=1.0, raw_bbox = 1:1 exact stud, Unit = Stud, Merge Meshes = false)
  - GLB native export (export_yup=True, 1 Blender unit = 1 stud)
  - Front faces Blender -Y (arrives facing Roblox -Z).

6 Asset Packages:
  1. NMT_Env_Panggung            (<=6,000 total, <=3,000/mesh; _Deck, _Truss, _Bunting, _Bohlam, _Papan, _Backdrop)
  2. NMT_Env_BangkuPenonton      (<=400/unit modular wooden slatted bench w/ dark iron legs)
  3. NMT_Env_Bianglala_Base      (<=2,000 total; _Platform, _Papan, _Bohlam)
  4. NMT_Env_Bianglala_AFrame    (<=1,800 total; _Rangka; HubPivot at Blender (0, 0, 31.5) -> Roblox (0, 31.5, 0))
  5. NMT_Env_Bianglala_Wheel     (<=4,500 total, <=3,000/mesh; origin = EXACT HubPivot (0,0,0)!
                                  _Rim, _Hub, _LED_Magenta, _LED_Cyan, _LED_Gold, _LED_Biru, _LED_Hijau, _LED_Oranye)
  6. NMT_Env_Bianglala_Gondola   (<=250/unit; origin = EXACT top hanger pin (0,0,0)! hangs DOWN Z=0..-4.3;
                                  _Frame [iron yoke/rods/seat], _Shell [bright white AO tub+roof for Color tinting])

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_wave4b3_env.py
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

SIGN_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_4b3"
SIGN_PANGGUNG = os.path.join(SIGN_DIR, "NMT_Sign_Panggung.png")
BACKDROP_PANGGUNG = os.path.join(SIGN_DIR, "NMT_Backdrop_Panggung.png")
SIGN_BIANGLALA = os.path.join(SIGN_DIR, "NMT_Sign_Bianglala.png")

# Shared Bianglala engineering constants (guaranteed single source of truth!)
HUB_HEIGHT = 31.5          # Above pad topY (1.08 -> world Y 32.58)
WHEEL_INNER_R = 16.5       # Inner ring radius
WHEEL_OUTER_R = 23.2       # Outer truss ring radius
WHEEL_RIM_HALF_Y = 2.6     # Parallel rim planes at Y = +-2.6 (width 5.2 studs)
AFRAME_LEG_Y = 5.0         # A-frame planes at Y = +-5.0 (2.4 stud clearance per side!)
GONDOLA_COUNT = 12         # 12 gondolas every 30 deg
GONDOLA_ATTACH_R = 21.6    # Hanger pin radius on wheel rim plane


# ---------------------------------------------------------------------------
# Geometry & material helpers
# ---------------------------------------------------------------------------
def beam_between(
    pb: nc.PartBuilder,
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
    thickness: float,
    mat: str,
    depth: float | None = None,
    cyl: bool = False,
    segs: int = 6,
) -> None:
    """Create a closed box or cylinder beam strictly connecting 3D points p1 -> p2."""
    v1 = Vector(p1)
    v2 = Vector(p2)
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


def tri_flag(
    pb: nc.PartBuilder,
    top_left: tuple[float, float, float],
    top_right: tuple[float, float, float],
    tip: tuple[float, float, float],
    thickness: float,
    mat: str,
) -> None:
    """Create a closed triangular prism bunting pennant (0 boundary edges!)."""
    a, b, c = Vector(top_left), Vector(top_right), Vector(tip)
    n = (b - a).cross(c - a)
    if n.length < 1e-5:
        return
    n.normalize()
    off = n * (thickness * 0.5)
    sub = bmesh.new()
    v0 = sub.verts.new(a - off)
    v1 = sub.verts.new(b - off)
    v2 = sub.verts.new(c - off)
    v3 = sub.verts.new(a + off)
    v4 = sub.verts.new(b + off)
    v5 = sub.verts.new(c + off)
    sub.faces.new((v0, v2, v1))
    sub.faces.new((v3, v4, v5))
    sub.faces.new((v0, v1, v4, v3))
    sub.faces.new((v1, v2, v5, v4))
    sub.faces.new((v2, v0, v3, v5))
    pb._add_sub(sub, mat, smooth=False)


def make_4b3_materials() -> dict[str, bpy.types.Material]:
    mats = nc.make_palette_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin

    mats["StageDeck"] = nc.make_wood_mat(
        "M_StageDeck",
        "#947049", H["DarkWood"], "#B38E64",
        scale=3.2, axis="X", rough_lo=0.46, rough_hi=0.68, bump_strength=0.14,
    )
    mats["StageSkirt"] = nc.make_wood_mat(
        "M_StageSkirt",
        H["DarkWood"], "#2C2017", H["LightWood"],
        scale=3.8, axis="Z", rough_lo=0.58, rough_hi=0.82, bump_strength=0.16,
    )
    mats["TrussSteel"] = nc.make_metal_mat(
        "M_TrussSteel",
        "#2F2B28", "#1B1816",
        metallic=0.72, rough_lo=0.42, rough_hi=0.64,
    )
    mats["RoofSheet"] = nc.make_organic_mat(
        "M_RoofSheet",
        lerp(H["Charcoal"], H["WarmAsphalt"], 0.35),
        hex_col := hx("#3E3936"),
        rough_lo=0.56, rough_hi=0.78, scale=8.0, bump_strength=0.10,
    )
    mats["SpeakerCab"] = nc.make_organic_mat(
        "M_SpeakerCab",
        hx("#1D1A18"), hx("#2C2724"),
        rough_lo=0.66, rough_hi=0.84, scale=12.0, bump_strength=0.16,
    )
    mats["SpeakerCone"] = nc.make_organic_mat(
        "M_SpeakerCone",
        hx("#3A3531"), lerp(H["WarmAsphalt"], H["Gold"], 0.14),
        rough_lo=0.42, rough_hi=0.64, scale=10.0, bump_strength=0.12,
    )
    mats["CurtainRed"] = nc.make_organic_mat(
        "M_CurtainRed",
        lerp(H["LanternRed"], H["DarkWood"], 0.36),
        lerp(H["LanternRed"], H["DarkWood"], 0.08),
        rough_lo=0.68, rough_hi=0.88, scale=6.0, bump_strength=0.16,
    )
    mats["TerracottaFrame"] = nc.make_organic_mat(
        "M_TerracottaFrame",
        lerp(H["LanternRed"], H["DarkWood"], 0.24),
        lerp(H["LanternRed"], H["Gold"], 0.20),
        rough_lo=0.38, rough_hi=0.60, scale=6.0, bump_strength=0.10,
    )
    mats["BrickWarm"] = nc.make_organic_mat(
        "M_BrickWarm",
        lerp(H["DarkWood"], H["LanternRed"], 0.36),
        lerp(H["LightWood"], H["LanternRed"], 0.22),
        rough_lo=0.72, rough_hi=0.92, scale=9.0, bump_strength=0.22,
    )
    mats["StoneCap"] = nc.make_organic_mat(
        "M_StoneCap",
        lerp(H["WarmAsphalt"], H["WarmCream"], 0.18),
        lerp(H["WarmAsphalt"], H["WarmCream"], 0.36),
        rough_lo=0.68, rough_hi=0.86, scale=6.0, bump_strength=0.14,
    )
    mats["TeakWarm"] = nc.make_wood_mat(
        "M_TeakWarm",
        "#926B45", H["DarkWood"], "#B89060",
        scale=3.6, axis="X", rough_lo=0.45, rough_hi=0.68, bump_strength=0.14,
    )
    mats["BuntingGold"] = nc.make_organic_mat(
        "M_BuntingGold", lerp(H["Gold"], H["DarkWood"], 0.10), hx(H["BulbLight"]), rough_lo=0.52, rough_hi=0.72, scale=4.0
    )
    mats["BuntingCream"] = nc.make_organic_mat(
        "M_BuntingCream", lerp(H["WarmCream"], H["LightWood"], 0.10), hx(H["WarmCream"]), rough_lo=0.56, rough_hi=0.76, scale=4.0
    )
    mats["BuntingCoral"] = nc.make_organic_mat(
        "M_BuntingCoral", lerp(H["LanternRed"], H["Gold"], 0.34), hx(H["LanternRed"]), rough_lo=0.52, rough_hi=0.72, scale=4.0
    )
    mats["BulbGlow"] = nc.make_organic_mat(
        "M_BulbGlow", hx(H["BulbLight"]), lerp(H["BulbLight"], "#FFFFFF", 0.35),
        rough_lo=0.12, rough_hi=0.25, scale=4.0, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=1.65,
    )
    # Neutral bright white for tintable gondola shell (multiplied by MeshPart.Color in Studio!)
    mats["WhiteTint"] = nc.make_organic_mat(
        "M_WhiteTint", hx("#EAE6E0"), hx("#FFFFFF"), rough_lo=0.34, rough_hi=0.52, scale=5.0, bump_strength=0.04
    )
    # Explicit Sesi 32 Bianglala LED neon accent colors (re-applied cleanly as Neon in Luau!)
    led_specs = {
        "LED_Magenta": "#FF4AC2",
        "LED_Cyan":    "#3CE8FF",
        "LED_Gold":    "#FFD84A",
        "LED_Biru":    "#4C8CFF",
        "LED_Hijau":   "#4EFF8C",
        "LED_Oranye":  "#FF8B3A",
    }
    for k, hxcol in led_specs.items():
        mats[k] = nc.make_organic_mat(
            f"M_{k}", hx(hxcol), lerp(hxcol, "#FFFFFF", 0.30),
            rough_lo=0.14, rough_hi=0.25, scale=4.0, bump_strength=0.0,
            emission_col=hx(hxcol), emission_strength=1.80,
        )
    return mats


def make_textured_sign_plane(
    name: str,
    width: float,
    height: float,
    depth: float,
    tex_path: str,
    center: tuple[float, float, float],
    double_sided: bool = False,
    emit: float = 0.25,
) -> bpy.types.Object:
    """Create a closed rectangular signboard mesh with crisp planar 0..1 UVs facing Blender -Y
    (and optionally +Y). Zero SmartUV blur."""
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
            for lp in f.loops:
                u = (lp.vert.co.x - (cx - hw)) / max(width, 1e-6)
                v = (lp.vert.co.z - (cz - hh)) / max(height, 1e-6)
                lp[uv_layer].uv = (u, v)
        elif double_sided and n.y > 0.5:
            for lp in f.loops:
                u = 1.0 - (lp.vert.co.x - (cx - hw)) / max(width, 1e-6)
                v = (lp.vert.co.z - (cz - hh)) / max(height, 1e-6)
                lp[uv_layer].uv = (u, v)
        else:
            for lp in f.loops:
                lp[uv_layer].uv = (0.02, 0.02)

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
    bsdf.inputs["Metallic"].default_value = 0.05
    if emit > 0.0:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emit
    me.materials.append(mat)

    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def build_clean(pb: nc.PartBuilder) -> bpy.types.Object:
    """Build mesh WITHOUT welding vertices across touching separate closed solids
    (prevents spurious non-manifold shared edges where trim meets frame!)."""
    bmesh.ops.recalc_face_normals(pb.bm, faces=pb.bm.faces)
    me = bpy.data.meshes.new(pb.name)
    pb.bm.to_mesh(me)
    pb.bm.free()
    for mk in pb.mat_order:
        me.materials.append(pb.mats[mk])
    ob = bpy.data.objects.new(pb.name, me)
    bpy.context.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------------------
# 1. NMT_Env_Panggung (front at Blender -Y -> placed yaw=180 to face Roblox +Z)
# ---------------------------------------------------------------------------
def build_panggung() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()

    pb_deck = nc.PartBuilder("NMT_Env_Panggung_Deck", mats)
    pb_truss = nc.PartBuilder("NMT_Env_Panggung_Truss", mats)
    pb_bunt = nc.PartBuilder("NMT_Env_Panggung_Bunting", mats)
    pb_bulb = nc.PartBuilder("NMT_Env_Panggung_Bohlam", mats)

    # Deck: 42 x 20, height 3.2 (Z = 0..3.2, Y = -9.5..+10.5)
    deck_w, deck_d, deck_h = 42.0, 20.0, 3.2
    deck_cy = 0.5
    deck_yf, deck_yb = deck_cy - deck_d * 0.5, deck_cy + deck_d * 0.5  # -9.5, +10.5

    pb_deck.box((deck_w, deck_d, deck_h - 0.34), (0.0, deck_cy, (deck_h - 0.34) * 0.5), mat="StageSkirt")
    # Plank top deck w/ subtle front lip overhang
    pb_deck.box((deck_w + 0.6, deck_d + 0.6, 0.34), (0.0, deck_cy, deck_h - 0.17), mat="StageDeck", bevel=0.04, segments=1)
    # Decorative vertical pilaster trims on front skirt
    for sx in (-20.4, -14.0, -7.0, 7.0, 14.0, 20.4):
        pb_deck.box((0.55, 0.25, deck_h - 0.34), (sx, deck_yf - 0.10, (deck_h - 0.34) * 0.5), mat="Gold_Dark")
    # Front bottom kick trim
    pb_deck.box((deck_w + 0.3, 0.25, 0.36), (0.0, deck_yf - 0.08, 0.18), mat="Charcoal")

    # Center front stairs: 4 steps, width 8.0, extending -9.5..-13.9 (depth 4.4, rise 0.8 each)
    for i in range(4):
        sh = (4 - i) * 0.80
        sy_depth = 1.10
        sy_center = deck_yf - (i + 0.5) * sy_depth
        pb_deck.box((8.0, sy_depth, sh), (0.0, sy_center, sh * 0.5), mat="StageDeck" if i > 0 else "TeakWarm")
        # Step nosing strip
        pb_deck.box((8.1, 0.16, 0.14), (0.0, sy_center - sy_depth * 0.5 + 0.08, sh - 0.06), mat="Gold_Dark")
    # Low stair cheek rails
    for sgn in (-1.0, 1.0):
        rx = sgn * 4.25
        pb_deck.box((0.46, 4.55, 0.90), (rx, deck_yf - 2.25, 0.45), mat="StageSkirt")
        beam_between(pb_deck, (rx, deck_yf + 0.1, deck_h + 0.95), (rx, deck_yf - 4.4, 0.95), 0.26, "Gold_Dark")
        pb_deck.box((0.32, 0.32, 1.15), (rx, deck_yf - 4.35, 0.58), mat="Charcoal")

    # Truss Towers (left & right braced steel columns at X = +-19.5, front Y=-8.0, back Y=+8.4)
    ty_f, ty_b = -8.0, 8.4
    tf_top, tb_top = 20.6, 18.0
    for sgn in (-1.0, 1.0):
        tx = sgn * 19.6
        # Heavy base plates
        pb_truss.box((2.4, 2.4, 0.35), (tx, ty_f, deck_h + 0.175), mat="Charcoal")
        pb_truss.box((2.4, 2.4, 0.35), (tx, ty_b, deck_h + 0.175), mat="Charcoal")
        # Quad vertical corner chords for front & back main columns (classic concert truss!)
        for cy, h_top in ((ty_f, tf_top), (ty_b, tb_top)):
            for ox in (-0.65, 0.65):
                for oy in (-0.65, 0.65):
                    pb_truss.box((0.28, 0.28, h_top - deck_h), (tx + ox, cy + oy, (h_top + deck_h) * 0.5), mat="TrussSteel")
            # Horizontal & diagonal braces in tiers
            n_tiers = 4
            dz = (h_top - deck_h) / n_tiers
            for t in range(n_tiers):
                z0 = deck_h + t * dz
                z1 = z0 + dz
                # Horizontal ring
                pb_truss.box((1.55, 0.20, 0.20), (tx, cy - 0.65, z1), mat="TrussSteel")
                pb_truss.box((1.55, 0.20, 0.20), (tx, cy + 0.65, z1), mat="TrussSteel")
                pb_truss.box((0.20, 1.55, 0.20), (tx - 0.65, cy, z1), mat="TrussSteel")
                pb_truss.box((0.20, 1.55, 0.20), (tx + 0.65, cy, z1), mat="TrussSteel")
                # X cross brace on front & outer face
                beam_between(pb_truss, (tx - 0.65, cy - 0.65, z0), (tx + 0.65, cy - 0.65, z1), 0.16, "TrussSteel")
                beam_between(pb_truss, (tx + 0.65, cy - 0.65, z0), (tx - 0.65, cy - 0.65, z1), 0.16, "TrussSteel")
                beam_between(pb_truss, (tx + sgn * 0.65, cy - 0.65, z0), (tx + sgn * 0.65, cy + 0.65, z1), 0.16, "TrussSteel")

        # Side upper horizontal truss connecting front & back towers
        beam_between(pb_truss, (tx, ty_f, tf_top - 0.4), (tx, ty_b, tb_top - 0.4), 0.65, "TrussSteel", depth=0.65)
        beam_between(pb_truss, (tx, ty_f, tf_top - 2.0), (tx, ty_b, tb_top - 2.0), 0.36, "TrussSteel", depth=0.36)
        # Side pleated terracotta wing curtains framing stage sides
        for ci in range(4):
            cy_c = ty_f + 2.4 + ci * 3.1
            h_cur = 12.6 - ci * 0.55
            pb_truss.box((0.55, 2.2, h_cur), (sgn * 17.8, cy_c, deck_h + h_cur * 0.5 + 0.2), mat="CurtainRed", bevel=0.08, segments=1)
        # Speaker stack on front wing corners (X = +-15.8, Y = -6.0)
        sx = sgn * 15.6
        sy_sp = -5.8
        # Lower double subwoofer cab
        pb_truss.box((3.2, 2.6, 3.4), (sx, sy_sp, deck_h + 1.70), mat="SpeakerCab", bevel=0.06, segments=1)
        pb_truss.cylinder(0.92, 0.92, 0.18, (sx, sy_sp - 1.28, deck_h + 1.05), segs=10, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_truss.cylinder(0.92, 0.92, 0.18, (sx, sy_sp - 1.28, deck_h + 2.45), segs=10, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        # Upper mid/high speaker cab
        pb_truss.box((2.7, 2.1, 2.6), (sx, sy_sp, deck_h + 4.75), mat="SpeakerCab", bevel=0.06, segments=1)
        pb_truss.cylinder(0.68, 0.68, 0.16, (sx, sy_sp - 1.04, deck_h + 4.45), segs=10, mat="SpeakerCone", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_truss.box((1.35, 0.18, 0.62), (sx, sy_sp - 1.04, deck_h + 5.50), mat="Gold_Dark")

    # Overhead front & rear horizontal header truss beams
    pb_truss.box((40.8, 1.35, 1.35), (0.0, ty_f, tf_top - 0.65), mat="TrussSteel")
    pb_truss.box((40.8, 1.15, 1.15), (0.0, ty_b, tb_top - 0.55), mat="TrussSteel")
    # Sloped canopy roof sheet + purlin ribs (tilted downward toward rear)
    roof_len_y = math.hypot((ty_b + 1.4) - (ty_f - 1.8), (tb_top + 0.5) - (tf_top + 0.5))
    roof_angle = math.atan2((tf_top + 0.5) - (tb_top + 0.5), (ty_b + 1.4) - (ty_f - 1.8))
    roof_mid_y = ((ty_f - 1.8) + (ty_b + 1.4)) * 0.5
    roof_mid_z = ((tf_top + 0.5) + (tb_top + 0.5)) * 0.5 + 0.25
    pb_truss.box((44.6, roof_len_y, 0.45), (0.0, roof_mid_y, roof_mid_z), mat="RoofSheet", rot=(roof_angle, 0.0, 0.0))
    # Roof side fascia & front gold valance lip
    pb_truss.box((44.8, 0.65, 0.72), (0.0, ty_f - 1.65, tf_top + 0.42), mat="CurtainRed")
    pb_truss.box((44.8, 0.30, 0.26), (0.0, ty_f - 1.88, tf_top + 0.12), mat="Gold")
    for rx in (-13.0, -6.5, 0.0, 6.5, 13.0):
        beam_between(pb_truss, (rx, ty_f - 0.8, tf_top + 0.05), (rx, ty_b + 0.8, tb_top + 0.05), 0.38, "TrussSteel", depth=0.38)

    # Backdrop solid rear backing wall behind graphic plane
    pb_truss.box((35.4, 0.55, 13.8), (0.0, 8.35, deck_h + 7.1), mat="Charcoal")

    # Signboard frame backing above front header truss (Z = 20.6..25.4)
    pb_truss.box((20.8, 0.72, 4.95), (0.0, ty_f - 0.75, 22.85), mat="StageSkirt", bevel=0.06, segments=1)
    pb_truss.box((21.2, 0.88, 0.32), (0.0, ty_f - 0.75, 25.35), mat="Gold")
    pb_truss.box((21.2, 0.88, 0.32), (0.0, ty_f - 0.75, 20.38), mat="Gold")
    pb_truss.box((0.36, 0.88, 5.20), (-10.45, ty_f - 0.75, 22.85), mat="Gold")
    pb_truss.box((0.36, 0.88, 5.20), (10.45, ty_f - 0.75, 22.85), mat="Gold")

    # Stage Front Signboard (_Papan) + Stage Backdrop (_Backdrop) — crisp planar UVs!
    ob_papan = make_textured_sign_plane(
        "NMT_Env_Panggung_Papan",
        width=19.8, height=4.4, depth=0.30,
        tex_path=SIGN_PANGGUNG,
        center=(0.0, ty_f - 1.18, 22.85),
        double_sided=True,
        emit=0.35,
    )
    ob_backdrop = make_textured_sign_plane(
        "NMT_Env_Panggung_Backdrop",
        width=34.2, height=12.8, depth=0.22,
        tex_path=BACKDROP_PANGGUNG,
        center=(0.0, 7.95, deck_h + 7.1),
        double_sided=False,
        emit=0.28,
    )

    # Bunting pennants along front deck skirt (flanking stairs!) + overhead front arch
    flag_mats = ("BuntingCoral", "BuntingGold", "BuntingCream")
    idx_f = 0
    for x0, x1 in ((-20.0, -4.8), (4.8, 20.0)):
        segs = 8
        for i in range(segs):
            xa = x0 + (x1 - x0) * (i / segs)
            xb = x0 + (x1 - x0) * ((i + 1) / segs)
            xm = (xa + xb) * 0.5
            sag = 0.55 * math.sin(((i + 0.5) / segs) * math.pi)
            tri_flag(pb_bunt, (xa + 0.12, deck_yf - 0.24, deck_h - 0.25), (xb - 0.12, deck_yf - 0.24, deck_h - 0.25), (xm, deck_yf - 0.30, deck_h - 1.55 - sag), 0.10, flag_mats[idx_f % 3])
            idx_f += 1
    # Overhead corner buntings (strictly inside X = +-20, Y = -9.6!)
    for side in (-1.0, 1.0):
        segs = 5
        x0, x1 = side * 10.6, side * 19.6
        if x0 > x1:
            x0, x1 = x1, x0
        for i in range(segs):
            xa = x0 + (x1 - x0) * (i / segs)
            xb = x0 + (x1 - x0) * ((i + 1) / segs)
            xm = (xa + xb) * 0.5
            t = (i + 0.5) / segs
            z_top = 19.4 - 0.9 * math.sin(t * math.pi)
            tri_flag(pb_bunt, (xa + 0.10, ty_f - 1.15, z_top), (xb - 0.10, ty_f - 1.15, z_top), (xm, ty_f - 1.22, z_top - 1.55), 0.12, flag_mats[idx_f % 3])
            idx_f += 1

    # Marquee bulbs around PANGGUNG sign + front deck footlights + roof overhang string
    for bx in range(-9, 10, 2):
        for bz in (20.55, 25.15):
            pb_bulb.sphere(0.18, (float(bx), ty_f - 1.32, bz), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)
    for bz in (21.7, 22.85, 24.0):
        for bx in (-10.1, 10.1):
            pb_bulb.sphere(0.18, (bx, ty_f - 1.32, bz), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)
    # Front roof eaves warm bulbs
    for bx in range(-20, 21, 4):
        pb_bulb.sphere(0.20, (float(bx), ty_f - 1.85, tf_top - 0.05), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)
    # Stage deck lip footlights
    for bx in (-14.0, -9.5, -5.5, 5.5, 9.5, 14.0):
        pb_bulb.sphere(0.16, (bx, deck_yf - 0.25, deck_h + 0.08), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)

    ob_deck = build_clean(pb_deck)
    ob_truss = build_clean(pb_truss)
    ob_bunt = build_clean(pb_bunt)
    ob_bulb = build_clean(pb_bulb)

    nc.decimate_if_over(ob_deck, 900)
    nc.decimate_if_over(ob_truss, 2850)
    nc.decimate_if_over(ob_bunt, 700)
    nc.decimate_if_over(ob_bulb, 800)

    print("[BAKE] NMT_Env_Panggung sub-meshes ...")
    nc.bake_object_atlas(ob_deck, size=512, ao_strength=0.32, ao_distance=0.9, ao_samples=14)
    nc.bake_object_atlas(ob_truss, size=512, ao_strength=0.30, ao_distance=0.9, ao_samples=14)
    nc.bake_object_atlas(ob_bunt, size=256, ao_strength=0.18, ao_distance=0.5, ao_samples=8)
    nc.bake_object_atlas(ob_bulb, size=128, ao_strength=0.0, ao_samples=1)

    objs = [ob_deck, ob_truss, ob_bunt, ob_bulb, ob_papan, ob_backdrop]
    meta = nc.save_and_export(
        "NMT_Env_Panggung",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={"total_budget": 6000, "sign_2d": "NMT_Sign_Panggung.png", "backdrop_2d": "NMT_Backdrop_Panggung.png", "yaw_to_face_plaza": 180},
    )
    assert meta["total_tris"] <= 6000, f"Panggung total tris {meta['total_tris']} > 6000"
    meta["previews"] = nc.render_views("NMT_Env_Panggung", objs)
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_Env_BangkuPenonton (<=400 tris/unit; front -Y faces stage)
# ---------------------------------------------------------------------------
def build_bangku_penonton() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()
    pb = nc.PartBuilder("NMT_Env_BangkuPenonton_Unit", mats)

    # 11.4 wide x 2.1 deep x 1.72 high classic festival slatted wooden bench
    bw = 11.4
    # 3 warm teak seat slats (Z = 1.62)
    for sy in (-0.64, 0.0, 0.64):
        pb.box((bw, 0.50, 0.20), (0.0, sy, 1.62), mat="TeakWarm")
    # 3 sturdy dark cast-iron A-frame legs (left, center, right)
    for lx in (-4.7, 0.0, 4.7):
        pb.box((0.28, 1.75, 0.18), (lx, 0.0, 1.44), mat="TrussSteel")
        beam_between(pb, (lx, -0.78, 1.44), (lx, -0.92, 0.0), 0.24, "TrussSteel", depth=0.22)
        beam_between(pb, (lx, 0.78, 1.44), (lx, 0.92, 0.0), 0.24, "TrussSteel", depth=0.22)
        pb.box((0.24, 1.85, 0.16), (lx, 0.0, 0.52), mat="TrussSteel")
        # Wide flat foot pads resting cleanly at Z=0
        pb.box((0.46, 0.42, 0.12), (lx, -0.92, 0.06), mat="Charcoal")
        pb.box((0.46, 0.42, 0.12), (lx, 0.92, 0.06), mat="Charcoal")
    # Central longitudinal tie bar underneath seat
    pb.box((9.6, 0.22, 0.18), (0.0, 0.0, 0.52), mat="TrussSteel")

    ob = build_clean(pb)
    nc.decimate_if_over(ob, 390)
    print("[BAKE] NMT_Env_BangkuPenonton_Unit ...")
    nc.bake_object_atlas(ob, size=256, ao_strength=0.32, ao_distance=0.6, ao_samples=12)
    meta = nc.save_and_export(
        "NMT_Env_BangkuPenonton",
        "environment",
        [ob],
        max_tris_per_mesh=400,
        extra_meta={"total_budget": 400, "rows_x_cols": "5x2=10 units, 8-stud center aisle"},
    )
    meta["previews"] = nc.render_views("NMT_Env_BangkuPenonton", [ob])
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_Env_Bianglala_Base (static platform + fence + BIANGLALA entrance sign)
# ---------------------------------------------------------------------------
def build_bianglala_base() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()
    pb = nc.PartBuilder("NMT_Env_Bianglala_Base_Platform", mats)
    pb_b = nc.PartBuilder("NMT_Env_Bianglala_Base_Bohlam", mats)

    # Deck: 50 x 26, height 1.80 (Z = 0..1.80)
    pw, pd, ph = 50.0, 26.0, 1.80
    pb.box((pw, pd, ph - 0.30), (0.0, 0.0, (ph - 0.30) * 0.5), mat="BrickWarm")
    pb.box((pw + 0.5, pd + 0.5, 0.30), (0.0, 0.0, ph - 0.15), mat="StoneCap")
    # Front central entry stairs/ramp (width 10, depth 2.6, Z=0..1.8)
    for i in range(3):
        sh = (3 - i) * 0.60
        pb.box((10.0, 0.90, sh), (0.0, -pd * 0.5 - 0.45 - i * 0.90, sh * 0.5), mat="StoneCap")
    # Corner stone plinth piers + iron fence rails along perimeter (leaving front opening X=-5.5..5.5!)
    fence_h = 3.2
    fz_top = ph + fence_h
    post_xs_back = [-24.2, -16.0, -8.0, 0.0, 8.0, 16.0, 24.2]
    for x in post_xs_back:
        pb.box((1.1, 1.1, fence_h + 0.4), (x, pd * 0.5 - 0.65, ph + (fence_h + 0.4) * 0.5), mat="TerracottaFrame")
        pb.box((1.35, 1.35, 0.25), (x, pd * 0.5 - 0.65, fz_top + 0.45), mat="Gold_Dark")
    pb.box((48.6, 0.34, 0.30), (0.0, pd * 0.5 - 0.65, fz_top), mat="TrussSteel")
    pb.box((48.6, 0.28, 0.24), (0.0, pd * 0.5 - 0.65, ph + 1.5), mat="TrussSteel")
    # Back vertical iron pickets
    for px in range(-22, 23, 2):
        pb.box((0.18, 0.18, fence_h), (float(px), pd * 0.5 - 0.65, ph + fence_h * 0.5), mat="TrussSteel")

    # Side fences (X = +-24.2)
    for sgn in (-1.0, 1.0):
        sx = sgn * 24.2
        pb.box((1.1, 1.1, fence_h + 0.4), (sx, -pd * 0.5 + 0.65, ph + (fence_h + 0.4) * 0.5), mat="TerracottaFrame")
        pb.box((1.35, 1.35, 0.25), (sx, -pd * 0.5 + 0.65, fz_top + 0.45), mat="Gold_Dark")
        pb.box((1.1, 1.1, fence_h + 0.4), (sx, 0.0, ph + (fence_h + 0.4) * 0.5), mat="TerracottaFrame")
        pb.box((0.34, pd - 1.3, 0.30), (sx, 0.0, fz_top), mat="TrussSteel")
        pb.box((0.28, pd - 1.3, 0.24), (sx, 0.0, ph + 1.5), mat="TrussSteel")
        for py in range(-10, 11, 4):
            pb.box((0.18, 0.18, fence_h), (sx, float(py), ph + fence_h * 0.5), mat="TrussSteel")

    # Front fence segments flanking central opening (-24.2..-7.2 and +7.2..+24.2)
    for sgn in (-1.0, 1.0):
        pb.box((1.2, 1.2, fence_h + 0.5), (sgn * 7.2, -pd * 0.5 + 0.65, ph + (fence_h + 0.5) * 0.5), mat="TerracottaFrame")
        pb.box((1.45, 1.45, 0.26), (sgn * 7.2, -pd * 0.5 + 0.65, fz_top + 0.55), mat="Gold")
        mid_x = sgn * 15.7
        pb.box((17.0, 0.34, 0.30), (mid_x, -pd * 0.5 + 0.65, fz_top), mat="TrussSteel")
        pb.box((17.0, 0.28, 0.24), (mid_x, -pd * 0.5 + 0.65, ph + 1.5), mat="TrussSteel")
        for px in (sgn * 10.0, sgn * 13.0, sgn * 16.0, sgn * 19.0, sgn * 22.0):
            pb.box((0.18, 0.18, fence_h), (px, -pd * 0.5 + 0.65, ph + fence_h * 0.5), mat="TrussSteel")

    # Twin signposts & marquee backing for "BIANGLALA" sign at front (-Y = -12.35, Z = 7.4..10.9)
    # High enough to walk right beneath (clearance = 5.6 studs above deck, 7.4 above ground!)
    for sgn in (-1.0, 1.0):
        pb.box((0.80, 0.80, 9.6), (sgn * 6.8, -pd * 0.5 + 0.65, ph + 4.8), mat="TerracottaFrame")
        pb.box((1.05, 1.05, 0.30), (sgn * 6.8, -pd * 0.5 + 0.65, ph + 9.7), mat="Gold")
    pb.box((14.6, 0.62, 3.85), (0.0, -pd * 0.5 + 0.65, 9.45), mat="Charcoal")
    pb.box((15.0, 0.78, 0.28), (0.0, -pd * 0.5 + 0.65, 11.40), mat="Gold")
    pb.box((15.0, 0.78, 0.28), (0.0, -pd * 0.5 + 0.65, 7.50), mat="Gold")

    ob_papan = make_textured_sign_plane(
        "NMT_Env_Bianglala_Base_Papan",
        width=13.8, height=3.45, depth=0.22,
        tex_path=SIGN_BIANGLALA,
        center=(0.0, -pd * 0.5 + 0.26, 9.45),
        double_sided=True,
        emit=0.35,
    )

    # Marquee bulbs flanking BIANGLALA sign
    for bx in range(-6, 7, 2):
        for bz in (7.65, 11.25):
            pb_b.sphere(0.18, (float(bx), -pd * 0.5 + 0.14, bz), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)
    for sgn in (-1.0, 1.0):
        pb_b.sphere(0.26, (sgn * 6.8, -pd * 0.5 + 0.65, ph + 10.1), u_segs=6, v_segs=4, mat="BulbGlow", smooth=False)

    ob_plat = build_clean(pb)
    ob_bulb = build_clean(pb_b)
    nc.decimate_if_over(ob_plat, 1650)
    nc.decimate_if_over(ob_bulb, 260)

    print("[BAKE] NMT_Env_Bianglala_Base ...")
    nc.bake_object_atlas(ob_plat, size=512, ao_strength=0.32, ao_distance=0.9, ao_samples=14)
    nc.bake_object_atlas(ob_bulb, size=128, ao_strength=0.0, ao_samples=1)

    objs = [ob_plat, ob_bulb, ob_papan]
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_Base",
        "environment",
        objs,
        max_tris_per_mesh=2000,
        extra_meta={"total_budget": 2000, "sign_2d": "NMT_Sign_Bianglala.png"},
    )
    assert meta["total_tris"] <= 2000
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Base", objs)
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Env_Bianglala_AFrame (static legs + bearings; HubPivot = (0,0,31.5))
# ---------------------------------------------------------------------------
def build_bianglala_aframe() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()
    pb = nc.PartBuilder("NMT_Env_Bianglala_AFrame_Rangka", mats)

    foot_x = 14.2
    base_z = 1.60  # seats cleanly inside the 1.80 deck top! (pad anchors base at Z=0)
    for fy in (-AFRAME_LEG_Y, AFRAME_LEG_Y):
        # Foot anchor pedestals resting solidly at Z=0 (pass through platform top 1.80)
        for sx in (-foot_x, foot_x):
            pb.box((3.2, 2.8, 2.15), (sx, fy, 1.075), mat="StoneCap")
            pb.box((2.4, 2.0, 0.45), (sx, fy, 2.35), mat="TrussSteel")
            # Main inclined A-frame steel legs up to HubPivot (0, fy, HUB_HEIGHT)
            beam_between(pb, (sx, fy, 2.35), (0.0, fy, HUB_HEIGHT), 1.45, "TerracottaFrame", depth=1.35)
        # Gold horizontal cross-bracing rungs between A-frame legs!
        for frac in (0.28, 0.54, 0.78):
            rx = foot_x * (1.0 - frac)
            rz = 2.35 + (HUB_HEIGHT - 2.35) * frac
            beam_between(pb, (-rx, fy, rz), (rx, fy, rz), 0.72, "Gold", depth=0.72)
            # X diagonal tie below upper rung
            if frac == 0.28:
                rx2 = foot_x * (1.0 - 0.54)
                rz2 = 2.35 + (HUB_HEIGHT - 2.35) * 0.54
                beam_between(pb, (-rx, fy, rz), (rx2, fy, rz2), 0.36, "Gold_Dark", depth=0.36)
                beam_between(pb, (rx, fy, rz), (-rx2, fy, rz2), 0.36, "Gold_Dark", depth=0.36)
        # Heavy dark iron hub bearing pillow block
        pb.cylinder(2.05, 2.05, 1.85, (0.0, fy, HUB_HEIGHT), segs=12, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb.cylinder(1.10, 1.10, 2.40, (0.0, fy, HUB_HEIGHT), segs=10, mat="Gold", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Transverse tie beams connecting front & back A-frames at bottom base only (below wheel clearance Z=5.5!)
    for sx in (-foot_x, foot_x):
        beam_between(pb, (sx, -AFRAME_LEG_Y, 2.35), (sx, AFRAME_LEG_Y, 2.35), 0.90, "TrussSteel", depth=0.90)

    ob = build_clean(pb)
    nc.decimate_if_over(ob, 1750)
    print("[BAKE] NMT_Env_Bianglala_AFrame_Rangka ...")
    nc.bake_object_atlas(ob, size=512, ao_strength=0.32, ao_distance=0.9, ao_samples=14)
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_AFrame",
        "environment",
        [ob],
        max_tris_per_mesh=1800,
        extra_meta={"total_budget": 1800, "hub_pivot_blender": [0.0, 0.0, HUB_HEIGHT], "hub_pivot_roblox": [0.0, HUB_HEIGHT, 0.0]},
    )
    assert meta["total_tris"] <= 1800
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_AFrame", [ob])
    return meta


# ---------------------------------------------------------------------------
# 5. NMT_Env_Bianglala_Wheel (origin = EXACT HubPivot (0,0,0)!)
# ---------------------------------------------------------------------------
def build_bianglala_wheel() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()

    pb_rim = nc.PartBuilder("NMT_Env_Bianglala_Wheel_Rim", mats)
    pb_hub = nc.PartBuilder("NMT_Env_Bianglala_Wheel_Hub", mats)
    led_keys = ["LED_Magenta", "LED_Cyan", "LED_Gold", "LED_Biru", "LED_Hijau", "LED_Oranye"]
    pb_leds = {k: nc.PartBuilder(f"NMT_Env_Bianglala_Wheel_{k}", mats) for k in led_keys}

    # Central steel axle connecting front & back A-frame bearings (Y = -5.6..+5.6)
    pb_rim.cylinder(0.85, 0.85, 11.4, (0.0, 0.0, 0.0), segs=10, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Golden sunburst hub medallion on both faces (around origin)
    for hy in (-WHEEL_RIM_HALF_Y - 0.3, WHEEL_RIM_HALF_Y + 0.3):
        pb_hub.cylinder(4.2, 4.2, 0.72, (0.0, hy, 0.0), segs=12, mat="Gold", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
        pb_hub.cylinder(2.6, 2.6, 1.05, (0.0, hy, 0.0), segs=12, mat="BulbGlow", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
    pb_hub.cylinder(3.4, 3.4, WHEEL_RIM_HALF_Y * 2.0, (0.0, 0.0, 0.0), segs=12, mat="TerracottaFrame", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)

    # Double parallel rings (Y = +-2.6) with 24 chord segments + 12 double spokes + truss web!
    n_seg = 24
    for ry in (-WHEEL_RIM_HALF_Y, WHEEL_RIM_HALF_Y):
        for i in range(n_seg):
            a0 = 2.0 * math.pi * i / n_seg
            a1 = 2.0 * math.pi * (i + 1) / n_seg
            # Outer rim segment
            po0 = (WHEEL_OUTER_R * math.cos(a0), ry, WHEEL_OUTER_R * math.sin(a0))
            po1 = (WHEEL_OUTER_R * math.cos(a1), ry, WHEEL_OUTER_R * math.sin(a1))
            beam_between(pb_rim, po0, po1, 0.62, "WarmCream", depth=0.58)
            # Inner ring segment
            pi0 = (WHEEL_INNER_R * math.cos(a0), ry, WHEEL_INNER_R * math.sin(a0))
            pi1 = (WHEEL_INNER_R * math.cos(a1), ry, WHEEL_INNER_R * math.sin(a1))
            beam_between(pb_rim, pi0, pi1, 0.50, "TerracottaFrame", depth=0.46)
            # Diagonal truss brace between inner & outer ring
            beam_between(pb_rim, pi0, po1, 0.24, "Gold", depth=0.22)

    # 12 radial spoke pairs + cross bars for gondola hanger pins!
    for i in range(GONDOLA_COUNT):
        ang = 2.0 * math.pi * i / GONDOLA_COUNT
        ca, sa = math.cos(ang), math.sin(ang)
        for ry in (-WHEEL_RIM_HALF_Y, WHEEL_RIM_HALF_Y):
            beam_between(pb_rim, (2.8 * ca, ry, 2.8 * sa), (WHEEL_OUTER_R * ca, ry, WHEEL_OUTER_R * sa), 0.42, "WarmCream", depth=0.36)
        # Gondola pivot axle bar at R = GONDOLA_ATTACH_R spanning between front & back rims
        hx, hz = GONDOLA_ATTACH_R * ca, GONDOLA_ATTACH_R * sa
        beam_between(pb_rim, (hx, -WHEEL_RIM_HALF_Y, hz), (hx, WHEEL_RIM_HALF_Y, hz), 0.34, "TrussSteel", depth=0.34)
        # Rim tie bar at outer edge
        ox, oz = WHEEL_OUTER_R * ca, WHEEL_OUTER_R * sa
        beam_between(pb_rim, (ox, -WHEEL_RIM_HALF_Y, oz), (ox, WHEEL_RIM_HALF_Y, oz), 0.36, "TerracottaFrame", depth=0.36)

        # Vibrant LED spoke strips (every 2nd spoke alternates color pair!)
        lkey = led_keys[i % len(led_keys)]
        for ry in (-WHEEL_RIM_HALF_Y - 0.36, WHEEL_RIM_HALF_Y + 0.36):
            beam_between(pb_leds[lkey], (5.2 * ca, ry, 5.2 * sa), ((WHEEL_INNER_R - 0.5) * ca, ry, (WHEEL_INNER_R - 0.5) * sa), 0.26, lkey, depth=0.22)

    # Vibrant multi-color LED ring bars + outer glowing nodes around BOTH wheel faces!
    for i in range(n_seg):
        a0 = 2.0 * math.pi * i / n_seg
        a1 = 2.0 * math.pi * (i + 1) / n_seg
        lkey_out = led_keys[i % len(led_keys)]
        lkey_in = led_keys[(i + 3) % len(led_keys)]
        r_out_led = WHEEL_OUTER_R + 0.42
        r_in_led = WHEEL_INNER_R - 0.15
        for ry in (-WHEEL_RIM_HALF_Y - 0.42, WHEEL_RIM_HALF_Y + 0.42):
            beam_between(pb_leds[lkey_out], (r_out_led * math.cos(a0), ry, r_out_led * math.sin(a0)), (r_out_led * math.cos(a1), ry, r_out_led * math.sin(a1)), 0.34, lkey_out, depth=0.24)
            # Inner ring LED node bead
            am = (a0 + a1) * 0.5
            pb_leds[lkey_in].box((0.46, 0.34, 0.46), (r_in_led * math.cos(am), ry, r_in_led * math.sin(am)), mat=lkey_in)

    ob_rim = build_clean(pb_rim)
    ob_hub = build_clean(pb_hub)
    ob_leds = [build_clean(pb_leds[k]) for k in led_keys]

    nc.decimate_if_over(ob_rim, 2700)
    nc.decimate_if_over(ob_hub, 400)

    print("[BAKE] NMT_Env_Bianglala_Wheel sub-meshes ...")
    nc.bake_object_atlas(ob_rim, size=512, ao_strength=0.26, ao_distance=0.8, ao_samples=12)
    nc.bake_object_atlas(ob_hub, size=256, ao_strength=0.0, ao_samples=1)
    for ob_l in ob_leds:
        nc.bake_object_atlas(ob_l, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_rim, ob_hub] + ob_leds
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_Wheel",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={
            "total_budget": 4500,
            "pivot_meaning": "EXACT rotation HubPivot (0,0,0) - rotate around Roblox Z axis!",
            "gondola_count": GONDOLA_COUNT,
            "gondola_attach_r": GONDOLA_ATTACH_R,
        },
    )
    assert meta["total_tris"] <= 4500, f"Wheel total tris {meta['total_tris']} > 4500"
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Wheel", objs)
    return meta


# ---------------------------------------------------------------------------
# 6. NMT_Env_Bianglala_Gondola (origin = EXACT top hanger pin (0,0,0)!)
# ---------------------------------------------------------------------------
def build_bianglala_gondola() -> dict:
    nc.reset_scene()
    mats = make_4b3_materials()
    pb_fr = nc.PartBuilder("NMT_Env_Bianglala_Gondola_Frame", mats)
    pb_sh = nc.PartBuilder("NMT_Env_Bianglala_Gondola_Shell", mats)

    # Top hanger pin yoke centered strictly at (0, 0, 0) — counter-rotates upright around this pin!
    pb_fr.cylinder(0.28, 0.28, 2.20, (0.0, 0.0, 0.0), segs=6, mat="TrussSteel", rot=(math.pi * 0.5, 0.0, 0.0), smooth=False)
    # 4 corner suspension rods going down to canopy roof (Z = -1.05) & cabin top corners (Z = -2.35)
    for sx in (-1.35, 1.35):
        for sy in (-0.95, 0.95):
            beam_between(pb_fr, (0.0, sy * 0.85, 0.0), (sx, sy, -1.15), 0.14, "TrussSteel", depth=0.14)
            pb_fr.box((0.14, 0.14, 1.45), (sx, sy, -1.85), mat="TrussSteel")
    # Bench seat inside cabin (Z = -3.35)
    pb_fr.box((2.80, 0.72, 0.18), (0.0, -0.58, -3.32), mat="TeakWarm")
    pb_fr.box((2.80, 0.72, 0.18), (0.0, 0.58, -3.32), mat="TeakWarm")

    # TINTABLE SHELL (clean bright white AO -> tinted into 6 vivid hues in Studio!)
    # Gently pitched canopy roof (Z = -1.05..-1.45)
    pb_sh.tapered_box((3.50, 2.90), (2.70, 2.15), 0.45, center_z_bot=-1.45, center_xy=(0.0, 0.0), mat="WhiteTint")
    # Lower paneled passenger tub (Z = -2.45..-4.15, open mid-section so riders visible!)
    pb_sh.tapered_box((2.75, 2.25), (3.15, 2.60), 1.65, center_z_bot=-4.15, center_xy=(0.0, 0.0), mat="WhiteTint")
    # Upper rail band on tub rim
    pb_sh.box((3.25, 2.70, 0.22), (0.0, 0.0, -2.46), mat="WhiteTint")

    ob_fr = build_clean(pb_fr)
    ob_sh = build_clean(pb_sh)
    nc.decimate_if_over(ob_fr, 140)
    nc.decimate_if_over(ob_sh, 100)

    print("[BAKE] NMT_Env_Bianglala_Gondola sub-meshes ...")
    nc.bake_object_atlas(ob_fr, size=128, ao_strength=0.25, ao_distance=0.4, ao_samples=8)
    nc.bake_object_atlas(ob_sh, size=256, ao_strength=0.18, ao_distance=0.5, ao_samples=8)

    objs = [ob_fr, ob_sh]
    meta = nc.save_and_export(
        "NMT_Env_Bianglala_Gondola",
        "environment",
        objs,
        max_tris_per_mesh=250,
        extra_meta={"total_budget": 250, "pivot_meaning": "EXACT top hanger pin (0,0,0) - hangs down Z=0..-4.15"},
    )
    assert meta["total_tris"] <= 250, f"Gondola total tris {meta['total_tris']} > 250"
    meta["previews"] = nc.render_views("NMT_Env_Bianglala_Gondola", objs)
    return meta


def main() -> None:
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="Comma-separated asset names to build")
    args = ap.parse_args(extra)
    only = {x.strip() for x in args.only.split(",") if x.strip()}

    builders = [
        ("NMT_Env_Panggung",          build_panggung),
        ("NMT_Env_BangkuPenonton",    build_bangku_penonton),
        ("NMT_Env_Bianglala_Base",    build_bianglala_base),
        ("NMT_Env_Bianglala_AFrame",  build_bianglala_aframe),
        ("NMT_Env_Bianglala_Wheel",   build_bianglala_wheel),
        ("NMT_Env_Bianglala_Gondola", build_bianglala_gondola),
    ]

    report_path = os.path.join(nc.EXPORT_DIR, "wave4b3_report.json")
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

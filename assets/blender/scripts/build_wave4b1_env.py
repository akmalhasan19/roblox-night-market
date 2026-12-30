"""Build Gelombang 4B-1 Environment Assets for Night Market Tycoon (Blender 5.3.1).

Follows SyphoDev-yt/roblox-ai-skills `roblox-3d-model` + Wave 4A PBR/AO pipeline:
  - bpy component modeling with bevels, closed-manifold solids (0 loose/nm/boundary)
  - Strictly derived from the 9 ReplicatedStorage/Shared/Palette hues (zero new hues, no old atlas)
  - Smart UV + pack_islands + Cycles Color+AO bake -> single linear->sRGB encode
  - FBX global_scale=0.01 (USF=1.0, raw_bbox = 1:1 exact stud, Scale Unit=Stud, Scale Factor=1)
  - Native GLB export (1 Blender unit = 1 stud, export_yup=True)
  - Front faces Blender -Y (arrives facing Roblox -Z). Pivot bottom-center (0, 0, 0).
  - Strict budget: <= 3,000 tris PER MESH!

Assets:
  1. NMT_Env_GerbangPasar     (3 sub-meshes: _Struktur, _Lampion, _Papan)
  2. NMT_Env_TiangLampuTali   (3 sub-meshes: _Pole, _Kabel, _Bohlam)  -- 17.1-stud street arch span
  3. NMT_Env_RukoFasad_01     (1 mesh: 16 x 20 x 8 stud tileable Nusantara shophouse)
  4. NMT_Env_PohonPasar_01    (2 sub-meshes: _Pot [planter+trunk], _Daun [stylized canopy])

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_wave4b1_env.py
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

import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector
import nmt_common as nc


# ---------------------------------------------------------------------------
# Environment Materials (strictly derived from the 9 NMT Palette hues!)
# ---------------------------------------------------------------------------
def make_env_materials() -> dict[str, bpy.types.Material]:
    mats = nc.make_palette_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin

    # Warm stone plinth (derived from WarmAsphalt + WarmCream)
    mats["StonePlinth"] = nc.make_organic_mat(
        "M_StonePlinth",
        lerp(H["WarmAsphalt"], H["Charcoal"], 0.25),
        lerp(H["WarmAsphalt"], H["WarmCream"], 0.20),
        rough_lo=0.72, rough_hi=0.92, scale=6.5, bump_strength=0.18,
    )
    # Stucco plaster wall for Ruko (derived from WarmCream + LightWood)
    mats["StuccoWall"] = nc.make_organic_mat(
        "M_StuccoWall",
        lerp(H["WarmCream"], H["LightWood"], 0.28),
        lerp(H["WarmCream"], H["LightWood"], 0.08),
        rough_lo=0.68, rough_hi=0.88, scale=4.5, bump_strength=0.10,
    )
    # Warm-lit interior window glow (NO dynamic PointLight needed!)
    mats["WindowGlow"] = nc.make_organic_mat(
        "M_WindowGlow",
        lerp(H["Gold"], H["LightWood"], 0.20),
        hx(H["BulbLight"]),
        rough_lo=0.18, rough_hi=0.35, scale=3.5, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=0.95,
    )
    # Dim secondary window (subtle lived-in warmth variation)
    mats["WindowWarmDim"] = nc.make_organic_mat(
        "M_WindowWarmDim",
        lerp(H["DarkWood"], H["Gold"], 0.35),
        lerp(H["Gold"], H["WarmCream"], 0.35),
        rough_lo=0.22, rough_hi=0.40, scale=4.0, bump_strength=0.0,
        emission_col=hx(H["Gold"]), emission_strength=0.40,
    )
    # Dark roof tile (derived from Charcoal + LanternRed subtle warmth)
    mats["RoofTile"] = nc.make_organic_mat(
        "M_RoofTile",
        lerp(H["Charcoal"], H["DarkWood"], 0.30),
        lerp(H["DarkWood"], H["LanternRed"], 0.22),
        rough_lo=0.48, rough_hi=0.72, scale=9.0, bump_strength=0.18,
    )
    # Warm glowing lantern core (rich red-gold gradient paper feel)
    mats["LanternPaperGlow"] = nc.make_organic_mat(
        "M_LanternPaperGlow",
        lerp(H["LanternRed"], H["Gold"], 0.32),
        lerp(H["BulbLight"], H["Gold"], 0.35),
        rough_lo=0.30, rough_hi=0.48, scale=5.0, bump_strength=0.05,
        emission_col=lerp(H["BulbLight"], H["LanternRed"], 0.25), emission_strength=1.25,
    )
    # Super-warm string bulb
    mats["StringBulbGlow"] = nc.make_organic_mat(
        "M_StringBulbGlow",
        hx(H["BulbLight"]),
        lerp(H["BulbLight"], "#FFFFFF", 0.35),
        rough_lo=0.12, rough_hi=0.25, scale=4.0, bump_strength=0.0,
        emission_col=hx(H["BulbLight"]), emission_strength=1.60,
    )
    # Rolling shutter cream-wood
    mats["ShutterPanel"] = nc.make_wood_mat(
        "M_ShutterPanel",
        "#B69A72", H["DarkWood"], H["WarmCream"],
        scale=3.8, axis="X", rough_lo=0.48, rough_hi=0.70, bump_strength=0.16,
    )
    # Bark (darker rich warm wood)
    mats["Bark"] = nc.make_wood_mat(
        "M_Bark",
        H["DarkWood"], "#2E2319", H["LightWood"],
        scale=4.8, axis="Z", rough_lo=0.68, rough_hi=0.90, bump_strength=0.24,
    )
    # Soil mound
    mats["Soil"] = nc.make_organic_mat(
        "M_Soil",
        lerp(H["Charcoal"], H["DarkWood"], 0.35),
        lerp(H["DarkWood"], H["Charcoal"], 0.30),
        rough_lo=0.82, rough_hi=0.96, scale=14.0, bump_strength=0.26,
    )
    # Foliage shades strictly derived from PlantGreen (#4E7A3A) + Charcoal / BulbLight
    mats["Foliage_Deep"] = nc.make_organic_mat(
        "M_Foliage_Deep",
        lerp(H["PlantGreen"], H["Charcoal"], 0.42),
        lerp(H["PlantGreen"], H["Charcoal"], 0.14),
        rough_lo=0.56, rough_hi=0.78, scale=7.0, bump_strength=0.16,
    )
    mats["Foliage_Mid"] = nc.make_organic_mat(
        "M_Foliage_Mid",
        lerp(H["PlantGreen"], H["Charcoal"], 0.16),
        lerp(H["PlantGreen"], H["Gold"], 0.16),
        rough_lo=0.48, rough_hi=0.72, scale=6.5, bump_strength=0.14,
    )
    mats["Foliage_Top"] = nc.make_organic_mat(
        "M_Foliage_Top",
        hx(H["PlantGreen"]),
        lerp(H["PlantGreen"], H["BulbLight"], 0.30),
        rough_lo=0.42, rough_hi=0.66, scale=6.0, bump_strength=0.12,
    )
    return mats


# ---------------------------------------------------------------------------
# Crisp Signboard texture painter (pure numpy + PIL bitmap font / fallback)
# ---------------------------------------------------------------------------
def generate_gate_sign_texture(out_path: str, width: int = 1024, height: int = 256) -> str:
    """Paint a crisp high-contrast 'PASAR MALAM' WarmCream signboard with red-gold NMT border."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        # Fallback inside Blender Python if Pillow is absent: write clean canvas directly via bpy
        img = bpy.data.images.new("_SignTmp", width, height, alpha=False)
        arr = np.zeros((height, width, 4), dtype=np.float32)
        arr[..., 0] = 0xF5 / 255.0
        arr[..., 1] = 0xE6 / 255.0
        arr[..., 2] = 0xC8 / 255.0
        arr[..., 3] = 1.0
        # Red outer border + gold inner trim
        arr[:18, :, :3] = [0xE2/255, 0x3B/255, 0x3B/255]
        arr[-18:, :, :3] = [0xE2/255, 0x3B/255, 0x3B/255]
        arr[:, :24, :3] = [0xE2/255, 0x3B/255, 0x3B/255]
        arr[:, -24:, :3] = [0xE2/255, 0x3B/255, 0x3B/255]
        img.pixels.foreach_set(arr.ravel())
        img.filepath_raw = out_path
        img.file_format = "PNG"
        img.save()
        bpy.data.images.remove(img)
        return out_path

    # Warm cream base (#F5E6C8) with subtle horizontal parchment tone variation
    im = Image.new("RGB", (width, height), (0xF5, 0xE6, 0xC8))
    draw = ImageDraw.Draw(im)
    # Border: dark wood outer, red lacquer main, gold inner pinstripe
    draw.rectangle([0, 0, width - 1, height - 1], outline=(0x3D, 0x2E, 0x20), width=10)
    draw.rectangle([10, 10, width - 11, height - 11], outline=(0xE2, 0x3B, 0x3B), width=14)
    draw.rectangle([28, 28, width - 29, height - 29], outline=(0xF2, 0xB3, 0x3D), width=5)
    # Corner gold diamond studs
    for cx, cy in ((50, 50), (width - 50, 50), (50, height - 50), (width - 50, height - 50)):
        draw.polygon([(cx, cy - 11), (cx + 11, cy), (cx, cy + 11), (cx - 11, cy)], fill=(0xE2, 0x3B, 0x3B), outline=(0x5A, 0x46, 0x32))

    # Load bold system font if available on Windows
    font_paths = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\georgiab.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ]
    font_main = None
    for fp in font_paths:
        if os.path.exists(fp):
            font_main = ImageFont.truetype(fp, 118)
            break
    if font_main is None:
        font_main = ImageFont.load_default()

    text = "PASAR MALAM"
    bbox = draw.textbbox((0, 0), text, font=font_main)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (width - tw) // 2 - bbox[0]
    ty = (height - th) // 2 - bbox[1] - 4
    # Subtle warm gold drop shadow + rich dark wood fill
    draw.text((tx + 4, ty + 5), text, font=font_main, fill=(0xF2, 0xB3, 0x3D))
    draw.text((tx, ty), text, font=font_main, fill=(0x42, 0x24, 0x18))
    im.save(out_path)
    return out_path


# ---------------------------------------------------------------------------
# 1. NMT_Env_GerbangPasar (Landmark Gate at Z=0, pillars at X=+-11.0, base Z=0)
#    Inner clearance: 19.2 wide x 17.6 tall! Zero blocking spawn/camera!
# ---------------------------------------------------------------------------
def build_gerbang_pasar(mats: dict[str, bpy.types.Material]) -> dict:
    nc.reset_scene()
    mats = make_env_materials()
    pb = nc.PartBuilder("NMT_Env_GerbangPasar_Struktur", mats)

    # Pillars centered at X = +-11.0 (matches greybox PilarKiri/Kanan on KakiLima!)
    for sgn in (-1.0, 1.0):
        px = sgn * 11.0
        # Stepped stone plinth (ground contact Z=0.0 -> flush on KakiLima topY=1.00)
        pb.tapered_box((4.2, 4.2), (3.8, 3.8), 1.0, center_z_bot=0.0, center_xy=(px, 0.0), mat="StonePlinth", bevel=0.08, segments=1)
        pb.box((3.5, 3.5, 0.8), (px, 0.0, 1.4), mat="Charcoal", bevel=0.06, segments=1)
        pb.box((3.7, 3.7, 0.30), (px, 0.0, 1.95), mat="Gold", bevel=0.04, segments=1)
        pb.box((3.1, 3.1, 0.55), (px, 0.0, 2.38), mat="LanternRed", bevel=0.04, segments=1)
        pb.box((3.3, 3.3, 0.22), (px, 0.0, 2.76), mat="Gold", bevel=0.03, segments=1)

        # Twin-step main dark wood pillar shaft (Z=2.87 -> 18.80)
        pb.tapered_box((2.55, 2.55), (2.25, 2.25), 15.93, center_z_bot=2.87, center_xy=(px, 0.0), mat="DarkWood_V", bevel=0.06, segments=1)
        # Decorative red vertical face strips (front -Y & back +Y)
        for fy in (-1.22, 1.22):
            pb.box((0.90, 0.14, 13.6), (px, fy, 10.2), mat="LanternRed")
        # Gold collar bands at mid heights
        for bz in (7.8, 13.0, 16.8):
            pb.box((2.82, 2.82, 0.34), (px, 0.0, bz), mat="Gold", bevel=0.03, segments=1)
        # Corner iron/gold base-top finials above main roof
    # Lower pillar height cap trims aligned cleanly beneath lintel (16.8) and wing walls (18.4..21.0)
        pb.box((2.85, 2.85, 0.45), (px, 0.0, 18.10), mat="DarkWood_H")
        pb.box((3.10, 3.10, 0.28), (px, 0.0, 21.12), mat="Gold")

        # Sculpted diagonal knee braces supporting main lintel beam
        inner_x = px - sgn * 2.55
        pb.box((0.68, 0.72, 4.4), (inner_x, 0.0, 16.0), mat="DarkWood_V", rot=(0.0, sgn * math.radians(46), 0.0))
        pb.box((0.76, 0.80, 0.30), (px - sgn * 1.45, 0.0, 14.7), mat="Gold")

        # Inner hanging lantern bracket arms (high up at Z=16.65 so clearance under lantern >= 12.4!)
        arm_x = px - sgn * 3.15
        pb.box((2.3, 0.30, 0.30), (arm_x, 0.0, 16.65), mat="Charcoal")
        pb.box((0.40, 0.40, 0.40), (px - sgn * 4.25, 0.0, 16.65), mat="Gold")
        # Hanging lantern chain/rod + dark wood top & bottom caps + red tassel
        lx = px - sgn * 4.05  # X = +-6.95!
        pb.cylinder(0.06, 0.06, 0.65, (lx, 0.0, 16.30), segs=6, mat="Charcoal", smooth=False)
        pb.cylinder(0.62, 0.46, 0.24, (lx, 0.0, 15.88), segs=10, mat="Gold", smooth=False)
        pb.cylinder(0.46, 0.62, 0.22, (lx, 0.0, 13.28), segs=10, mat="Gold", smooth=False)
        pb.cylinder(0.16, 0.04, 1.00, (lx, 0.0, 12.68), segs=8, mat="LanternRed", smooth=False)
        pb.sphere(0.20, (lx, 0.0, 13.08), u_segs=8, v_segs=6, mat="Gold", smooth=False)

    # Lower lintel beam spanning pillars (Z=16.8..18.2, span 27.6) — clear opening >= 15.8 studs!
    pb.box((27.6, 2.20, 1.40), (0.0, 0.0, 17.50), mat="DarkWood_H", bevel=0.05, segments=1)
    # Red lacquer frieze band & gold rails front/back
    for fy in (-1.12, 1.12):
        pb.box((27.8, 0.16, 0.88), (0.0, fy, 17.50), mat="LanternRed")
        pb.box((28.0, 0.22, 0.14), (0.0, fy, 18.00), mat="Gold")
        pb.box((28.0, 0.22, 0.14), (0.0, fy, 17.00), mat="Gold")
        for dx in (-12.0, -9.2, -7.8, 7.8, 9.2, 12.0):
            pb.box((0.36, 0.12, 0.36), (dx, fy + (-0.09 if fy < 0 else 0.09), 17.50), mat="Gold", rot=(0.0, math.pi * 0.25, 0.0))

    # Grand UNOBSTRUCTED Signboard Tier sitting cleanly between lintel (18.2) and lower roof (22.0)!
    pb.box((15.2, 2.45, 3.60), (0.0, 0.0, 20.05), mat="DarkWood_H", bevel=0.05, segments=1)
    # Flanking side lattice wing walls so the signboard tier feels architecturally anchored to both pillars
    for sgn in (-1.0, 1.0):
        pb.box((4.8, 1.50, 2.60), (sgn * 10.0, 0.0, 19.70), mat="DarkWood_H")
        for fy in (-0.80, 0.80):
            pb.box((4.4, 0.14, 1.85), (sgn * 10.0, fy, 19.70), mat="LanternRed")
            pb.box((4.6, 0.18, 0.16), (sgn * 10.0, fy, 20.72), mat="Gold")
            pb.box((4.6, 0.18, 0.16), (sgn * 10.0, fy, 18.68), mat="Gold")
            pb.box((0.46, 0.16, 0.46), (sgn * 10.0, fy + (-0.08 if fy < 0 else 0.08), 19.70), mat="Gold", rot=(0.0, math.pi * 0.25, 0.0))
    for fy in (-1.28, 1.28):
        # Gold signboard outer frame moldings
        pb.box((15.4, 0.24, 0.30), (0.0, fy, 21.75), mat="Gold")
        pb.box((15.4, 0.24, 0.30), (0.0, fy, 18.35), mat="Gold")
        pb.box((0.32, 0.24, 3.70), (-7.58, fy, 20.05), mat="Gold")
        pb.box((0.32, 0.24, 3.70), ( 7.58, fy, 20.05), mat="Gold")

    # Striped red-and-cream lower market awning skirt directly under main pagoda eave (Z=21.75..22.40)
    n_stripes = 16
    span_w = 27.2
    sw = span_w / n_stripes
    for i in range(n_stripes):
        sx = -span_w * 0.5 + sw * (i + 0.5)
        mk = "LanternRed" if i % 2 == 0 else "CreamStripe"
        for fy in (-2.05, 2.05):
            pb.box((sw - 0.04, 0.18, 0.62), (sx, fy, 22.05), mat=mk)

    # Lower pagoda roof slab (Z=22.35..23.85, sweeping overhang clearly ABOVE the signboard!)
    pb.tapered_box((30.8, 5.4), (26.2, 3.6), 1.50, center_z_bot=22.35, center_xy=(0.0, 0.0), mat="RoofTile", bevel=0.06, segments=1)
    # Anchored upturned corner finials (overlap cleanly INSIDE roof ends X=+-15.4!)
    for sgn in (-1.0, 1.0):
        pb.box((2.5, 4.7, 0.48), (sgn * 14.55, 0.0, 22.90), mat="RoofTile", rot=(0.0, -sgn * math.radians(22), 0.0))
        pb.box((2.6, 0.40, 0.26), (sgn * 14.55, -2.20, 23.08), mat="Gold", rot=(0.0, -sgn * math.radians(22), 0.0))
        pb.box((2.6, 0.40, 0.26), (sgn * 14.55,  2.20, 23.08), mat="Gold", rot=(0.0, -sgn * math.radians(22), 0.0))
        pb.sphere(0.36, (sgn * 15.65, 0.0, 23.58), u_segs=8, v_segs=6, mat="Gold", smooth=False)

    # Upper crown pavilion roof (Z=23.85..26.05)
    pb.box((17.8, 3.0, 0.60), (0.0, 0.0, 24.10), mat="LanternRed")
    pb.box((18.2, 3.2, 0.18), (0.0, 0.0, 23.88), mat="Gold")
    pb.tapered_box((21.6, 4.6), (17.0, 2.4), 1.55, center_z_bot=24.38, center_xy=(0.0, 0.0), mat="RoofTile", bevel=0.06, segments=1)
    # Central gold ridge crest & anchored twin finials + center orb
    pb.box((17.4, 0.56, 0.46), (0.0, 0.0, 26.10), mat="Gold", bevel=0.04, segments=1)
    for sgn in (-1.0, 1.0):
        pb.box((2.1, 3.6, 0.42), (sgn * 9.85, 0.0, 24.92), mat="RoofTile", rot=(0.0, -sgn * math.radians(24), 0.0))
        pb.box((2.2, 0.34, 0.22), (sgn * 9.85, -1.68, 25.06), mat="Gold", rot=(0.0, -sgn * math.radians(24), 0.0))
        pb.box((2.2, 0.34, 0.22), (sgn * 9.85,  1.68, 25.06), mat="Gold", rot=(0.0, -sgn * math.radians(24), 0.0))
        pb.sphere(0.34, (sgn * 10.75, 0.0, 25.55), u_segs=8, v_segs=6, mat="Gold", smooth=False)
    # Center lotus finial orb
    pb.cylinder(0.65, 0.35, 0.42, (0.0, 0.0, 26.52), segs=10, mat="LanternRed", smooth=False)
    pb.sphere(0.55, (0.0, 0.0, 27.12), u_segs=10, v_segs=8, mat="Gold", smooth=True)

    ob_struct = pb.build()
    nc.decimate_if_over(ob_struct, 2850)

    # Sub-mesh 2: 2 Glowing Lantern Bodies (Material=Neon friendly!)
    # Use smooth scaled oval spheres + flat-capped torus-style gold rib cylinders (guaranteed 0 non-manifold!)
    pb_l = nc.PartBuilder("NMT_Env_GerbangPasar_Lampion", mats)
    for sgn in (-1.0, 1.0):
        lx = sgn * 6.95
        pb_l.sphere((1.16, 1.16, 1.24), (lx, 0.0, 14.58), u_segs=14, v_segs=10, mat="LanternPaperGlow", smooth=True)
        for rz, rr in ((13.94, 1.06), (14.58, 1.21), (15.22, 1.06)):
            pb_l.cylinder(rr, rr, 0.08, (lx, 0.0, rz), segs=14, mat="Gold", bevel=0.015, smooth=True)
    # Small glowing accent orbs under lintel (5 small warm marquee bulbs front & back!)
    for bx in (-4.8, -2.4, 0.0, 2.4, 4.8):
        pb_l.sphere(0.24, (bx, -1.28, 17.50), u_segs=8, v_segs=6, mat="StringBulbGlow", smooth=True)
        pb_l.sphere(0.24, (bx,  1.28, 17.50), u_segs=8, v_segs=6, mat="StringBulbGlow", smooth=True)
    ob_lamp = pb_l.build()
    nc.decimate_if_over(ob_lamp, 900)

    # Sub-mesh 3: Crisp "PASAR MALAM" signboard plate (front -Y & back +Y readable!)
    sign_tex_path = os.path.join(nc.TEX_DIR, "NMT_Env_GerbangPasar_Papan_color.png")
    if not os.path.exists(sign_tex_path):
        generate_gate_sign_texture(sign_tex_path, 1024, 256)

    # Build a clean thin double-sided signboard box with exact upright planar UVs on front & back!
    bm = bmesh.new()
    hw, hd, hh = 7.20, 0.08, 1.56
    cy_f, cy_b, cz = -1.36, 1.36, 20.05

    def _add_sign_plate(y_center: float, flip_x: bool):
        sub = bmesh.new()
        v0 = sub.verts.new((-hw, y_center - hd, cz - hh))
        v1 = sub.verts.new(( hw, y_center - hd, cz - hh))
        v2 = sub.verts.new(( hw, y_center - hd, cz + hh))
        v3 = sub.verts.new((-hw, y_center - hd, cz + hh))
        v4 = sub.verts.new((-hw, y_center + hd, cz - hh))
        v5 = sub.verts.new(( hw, y_center + hd, cz - hh))
        v6 = sub.verts.new(( hw, y_center + hd, cz + hh))
        v7 = sub.verts.new((-hw, y_center + hd, cz + hh))
        f_front = sub.faces.new((v0, v1, v2, v3))   # normal -Y
        f_back  = sub.faces.new((v5, v4, v7, v6))   # normal +Y
        sub.faces.new((v4, v0, v3, v7))
        sub.faces.new((v1, v5, v6, v2))
        sub.faces.new((v3, v2, v6, v7))
        sub.faces.new((v4, v5, v1, v0))
        uv_l = sub.loops.layers.uv.new("atlas")
        # Assign exact UVs on front (-Y) and back (+Y) so text reads left-to-right from BOTH sides!
        for f in sub.faces:
            for loop in f.loops:
                loop[uv_l].uv = (0.02, 0.02)
        f_front.loops[0][uv_l].uv = (0.0, 0.0)
        f_front.loops[1][uv_l].uv = (1.0, 0.0)
        f_front.loops[2][uv_l].uv = (1.0, 1.0)
        f_front.loops[3][uv_l].uv = (0.0, 1.0)
        # Back (+Y) viewed from +Y looking toward -Y has +X on viewer's LEFT!
        f_back.loops[0][uv_l].uv = (0.0, 0.0)
        f_back.loops[1][uv_l].uv = (1.0, 0.0)
        f_back.loops[2][uv_l].uv = (1.0, 1.0)
        f_back.loops[3][uv_l].uv = (0.0, 1.0)
        bmesh.ops.recalc_face_normals(sub, faces=sub.faces)
        bmesh.ops.triangulate(sub, faces=sub.faces)
        uv_dst = bm.loops.layers.uv.verify()
        vmap = {v.index: bm.verts.new(v.co) for v in sub.verts}
        for f in sub.faces:
            nf = bm.faces.new([vmap[v.index] for v in f.verts])
            for src_l, dst_l in zip(f.loops, nf.loops):
                dst_l[uv_dst].uv = src_l[uv_l].uv
        sub.free()

    _add_sign_plate(cy_f, False)
    _add_sign_plate(cy_b, True)
    me_p = bpy.data.meshes.new("NMT_Env_GerbangPasar_Papan")
    bm.to_mesh(me_p)
    bm.free()
    # Attach sign texture material directly (already sRGB crisp artwork!)
    m_sign = bpy.data.materials.new("NMT_Env_GerbangPasar_Papan_Mat")
    m_sign.use_nodes = True
    nt = m_sign.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    im_s = bpy.data.images.load(sign_tex_path)
    im_s.colorspace_settings.name = "sRGB"
    tex.image = im_s
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.55
    bsdf.inputs["Metallic"].default_value = 0.0
    me_p.materials.append(m_sign)
    ob_papan = bpy.data.objects.new("NMT_Env_GerbangPasar_Papan", me_p)
    bpy.context.collection.objects.link(ob_papan)

    # Bake Struktur (1024 for landmark sharpness!) & Lampion (256)
    print("[BAKE] NMT_Env_GerbangPasar_Struktur ...")
    nc.bake_object_atlas(ob_struct, size=1024, ao_strength=0.34, ao_distance=1.8, ao_samples=16)
    print("[BAKE] NMT_Env_GerbangPasar_Lampion ...")
    nc.bake_object_atlas(ob_lamp, size=256, ao_strength=0.0, ao_samples=1)

    objs = [ob_struct, ob_lamp, ob_papan]
    meta = nc.save_and_export(
        "NMT_Env_GerbangPasar",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={"note": "Landmark gate spanning JalanUtama; pillars centered at X=+-11.0, base Y=0->1.00"},
    )
    meta["previews"] = nc.render_views("NMT_Env_GerbangPasar", objs)
    return meta


# ---------------------------------------------------------------------------
# 2. NMT_Env_TiangLampuTali (Overhead Festive Street Span: twin poles at X=+-8.55,
#    base flush Z=0 -> KakiLima topY=1.00, catenary string + 9 warm #FFD98A bulbs!)
# ---------------------------------------------------------------------------
def build_tiang_lampu_tali(mats: dict[str, bpy.types.Material]) -> dict:
    nc.reset_scene()
    mats = make_env_materials()
    pole_x = 8.55  # 17.10 stud span; poles sit cleanly on KakiLima edge [8.0, 14.0]
    pole_h = 13.4

    pb_p = nc.PartBuilder("NMT_Env_TiangLampuTali_Pole", mats)
    pb_k = nc.PartBuilder("NMT_Env_TiangLampuTali_Kabel", mats)
    pb_b = nc.PartBuilder("NMT_Env_TiangLampuTali_Bohlam", mats)

    for sgn in (-1.0, 1.0):
        px = sgn * pole_x
        # Compact stepped stone & charcoal base (0.96x0.96 footprint stays inside KakiLima!)
        pb_p.tapered_box((0.96, 0.96), (0.82, 0.82), 0.75, center_z_bot=0.0, center_xy=(px, 0.0), mat="StonePlinth", bevel=0.04, segments=1)
        pb_p.box((0.76, 0.76, 0.22), (px, 0.0, 0.86), mat="Charcoal")
        pb_p.box((0.82, 0.82, 0.16), (px, 0.0, 1.05), mat="Gold")
        # Tapered dark wood pole shaft
        pb_p.tapered_box((0.54, 0.54), (0.40, 0.40), pole_h - 1.35, center_z_bot=1.13, center_xy=(px, 0.0), mat="DarkWood_V", bevel=0.03, segments=1)
        # Decorative red lacquer wrap & gold rings
        pb_p.box((0.50, 0.50, 0.90), (px, 0.0, 6.2), mat="LanternRed")
        for rz in (5.72, 6.68, 12.15, 13.10):
            pb_p.box((0.56, 0.56, 0.14), (px, 0.0, rz), mat="Gold")
        # Slanted mini eaves cap + gold finial orb
        pb_p.tapered_box((1.15, 1.15), (0.45, 0.45), 0.42, center_z_bot=pole_h - 0.18, center_xy=(px, 0.0), mat="RoofTile")
        pb_p.sphere(0.18, (px, 0.0, pole_h + 0.42), u_segs=8, v_segs=6, mat="Gold", smooth=False)
        # Inward wrought-iron cable arm & brace
        pb_p.box((1.15, 0.16, 0.16), (px - sgn * 0.62, 0.0, 12.60), mat="Charcoal")
        pb_p.box((0.82, 0.14, 0.14), (px - sgn * 0.36, 0.0, 12.22), mat="Charcoal", rot=(0.0, sgn * math.radians(40), 0.0))
        # Hanging mini-lantern cap at arm tip
        lx = px - sgn * 1.05
        pb_p.cylinder(0.035, 0.035, 0.38, (lx, 0.0, 12.34), segs=6, mat="Charcoal", smooth=False)
        pb_p.cylinder(0.26, 0.18, 0.10, (lx, 0.0, 12.12), segs=8, mat="Gold", smooth=False)
        pb_p.cylinder(0.18, 0.24, 0.10, (lx, 0.0, 11.12), segs=8, mat="Gold", smooth=False)
        # Mini side lantern glow core on _Bohlam so Neon glow works cleanly!
        pb_b.sphere((0.36, 0.36, 0.48), (lx, 0.0, 11.62), u_segs=10, v_segs=8, mat="LanternPaperGlow", smooth=True)

    # Graceful catenary cable across JalanUtama (X = -7.50 .. +7.50, sag 1.9 studs -> lowest bulb ~10.2!)
    n_pts = 17
    span_x = pole_x - 1.05  # 7.50
    cable_pts = []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        x = -span_x + 2.0 * span_x * t
        u = 2.0 * t - 1.0  # -1..1
        z = 12.50 - 1.95 * (1.0 - u * u)
        cable_pts.append((x, 0.0, z))
    pb_k.tube(cable_pts, 0.055, segs=6, mat="Charcoal", smooth=False)

    # 9 warm festoon bulbs + sockets + alternating subtle festive pennant flags
    n_bulbs = 9
    for i in range(n_bulbs):
        t = (i + 0.5) / n_bulbs
        x = -span_x + 2.0 * span_x * t
        u = 2.0 * t - 1.0
        cz = 12.50 - 1.95 * (1.0 - u * u)
        # Short drop wire + dark socket
        pb_k.cylinder(0.025, 0.025, 0.30, (x, 0.0, cz - 0.15), segs=5, mat="Charcoal", smooth=False)
        pb_k.cylinder(0.085, 0.075, 0.14, (x, 0.0, cz - 0.34), segs=6, mat="Gold", smooth=False)
        # Glowing pear bulb (size 0.24 radius -> readable from 45+ studs without blinding!)
        pb_b.sphere((0.23, 0.23, 0.28), (x, 0.0, cz - 0.60), u_segs=8, v_segs=6, mat="StringBulbGlow", smooth=True)

        # Tiny pennant bunting between bulbs (8 thin triangular pennants)
        if i < n_bulbs - 1:
            tm = (i + 1.0) / n_bulbs
            xm = -span_x + 2.0 * span_x * tm
            um = 2.0 * tm - 1.0
            zm = 12.50 - 1.95 * (1.0 - um * um)
            mk = "LanternRed" if i % 2 == 0 else "CreamStripe"
            # Downward-pointing closed festive pennant attached flush under the cable!
            pb_k.tapered_box((0.06, 0.04), (0.52, 0.06), 0.56, center_z_bot=zm - 0.58, center_xy=(xm, 0.0), mat=mk)

    ob_p = pb_p.build()
    ob_k = pb_k.build()
    ob_b = pb_b.build()
    nc.decimate_if_over(ob_p, 2000)
    nc.decimate_if_over(ob_k, 1200)
    nc.decimate_if_over(ob_b, 900)

    print("[BAKE] NMT_Env_TiangLampuTali_Pole ...")
    nc.bake_object_atlas(ob_p, size=512, ao_strength=0.34, ao_distance=0.9, ao_samples=16)
    print("[BAKE] NMT_Env_TiangLampuTali_Kabel ...")
    nc.bake_object_atlas(ob_k, size=256, ao_strength=0.22, ao_distance=0.6, ao_samples=8)
    print("[BAKE] NMT_Env_TiangLampuTali_Bohlam ...")
    nc.bake_object_atlas(ob_b, size=256, ao_strength=0.0, ao_samples=1)

    objs = [ob_p, ob_k, ob_b]
    meta = nc.save_and_export(
        "NMT_Env_TiangLampuTali",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={"span_poles_x": pole_x * 2.0, "lowest_bulb_y_approx": 9.65, "suggested_light_offset_y": 10.6},
    )
    meta["previews"] = nc.render_views("NMT_Env_TiangLampuTali", objs)
    return meta


# ---------------------------------------------------------------------------
# 3. NMT_Env_RukoFasad_01 (16 x 20 x 8 stud tileable Nusantara shophouse!)
#    Single mesh <= 3,000 tris, baked warm interior window glow (0 dynamic lights!)
# ---------------------------------------------------------------------------
def build_ruko_fasad(mats: dict[str, bpy.types.Material]) -> dict:
    nc.reset_scene()
    mats = make_env_materials()
    pb = nc.PartBuilder("NMT_Env_RukoFasad_01", mats)

    w, d = 16.0, 8.0
    # Main building body shell (recessed slightly from front edge Y=-4.0 for architectural depth!)
    pb.box((w - 0.10, d - 0.60, 17.2), (0.0, 0.30, 8.60), mat="StuccoWall")
    # Ground floor stone plinth
    pb.box((w, d + 0.10, 1.35), (0.0, 0.15, 0.675), mat="StonePlinth", bevel=0.04, segments=1)
    # Left & right flush tileable pilaster piers (seamlessly repeat every 16.0 studs!)
    for sgn in (-1.0, 1.0):
        px = sgn * (w * 0.5 - 0.72)
        pb.box((1.44, d, 17.4), (px, 0.0, 8.70), mat="DarkWood_V", bevel=0.03, segments=1)
        # Gold trim capitals on pilasters
        pb.box((1.62, d + 0.16, 0.35), (px, 0.0, 9.15), mat="Gold")
        pb.box((1.62, d + 0.16, 0.35), (px, 0.0, 16.85), mat="Gold")

    # Ground floor recessed rolling shutter / folding wooden shopfront (center X=0, width 11.4, height 6.6)
    shutter_y = -3.60
    pb.box((11.6, 0.40, 6.75), (0.0, shutter_y + 0.25, 4.10), mat="DarkWood_H")
    # Horizontal slatted rolling shutter panels (varied light/dark warmth)
    for i in range(9):
        sz = 1.45 + i * 0.66
        mk = "ShutterPanel" if i % 2 == 0 else "LightWood_H"
        pb.box((10.8, 0.22, 0.52), (0.0, shutter_y + 0.04, sz), mat=mk)
    # Center wooden shutter frame & gold lock handles
    pb.box((0.26, 0.30, 6.10), (-1.8, shutter_y - 0.02, 4.15), mat="DarkWood_V")
    pb.box((0.26, 0.30, 6.10), ( 1.8, shutter_y - 0.02, 4.15), mat="DarkWood_V")
    for hx in (-0.35, 0.35):
        pb.box((0.22, 0.16, 0.42), (hx, shutter_y - 0.12, 3.05), mat="Gold")
    # Small warm transom window above shutter (glows softly right in front of wall!)
    for tx in (-3.6, 0.0, 3.6):
        pb.box((2.9, 0.12, 0.90), (tx, -3.90, 7.65), mat="WindowWarmDim")

    # Ground floor striped red-cream shop awning canopy (sloped out to Y=-5.2 -> trim front depth)
    # Keep total depth compact inside footprint: front face at Y=-4.0, awning projects to Y=-5.6!
    n_stripes = 10
    awn_w = 13.4
    sw = awn_w / n_stripes
    for i in range(n_stripes):
        sx = -awn_w * 0.5 + sw * (i + 0.5)
        mk = "LanternRed" if i % 2 == 0 else "CreamStripe"
        pb.box((sw - 0.03, 2.25, 0.22), (sx, -4.40, 8.65), mat=mk, rot=(math.radians(24), 0.0, 0.0))
        # Short scalloped front valance drop
        pb.box((sw - 0.03, 0.14, 0.52), (sx, -5.42, 7.98), mat=mk)
    # Gold side awning brackets & shop fascia board
    for sgn in (-1.0, 1.0):
        pb.box((0.22, 1.80, 0.22), (sgn * 6.55, -4.25, 7.75), mat="Charcoal", rot=(-math.radians(28), 0.0, 0.0))
    # Small neutral wooden hanging signboard on right edge
    pb.box((2.6, 0.22, 0.95), (0.0, -4.22, 9.72), mat="DarkWood_H")
    pb.box((2.3, 0.14, 0.68), (0.0, -4.34, 9.72), mat="WarmCream")
    pb.box((2.7, 0.24, 0.10), (0.0, -4.24, 10.22), mat="Gold")

    # Second floor cornice & red frieze belt
    pb.box((w + 0.10, d + 0.50, 0.55), (0.0, -0.15, 9.25), mat="DarkWood_H")
    pb.box((w + 0.10, 0.18, 0.42), (0.0, -4.16, 9.10), mat="LanternRed")

    # Two recessed upper-story windows with hollow frames, grilles, shutters, WARM GLOWING INTERIORS & flower boxes!
    for idx, wx in enumerate((-3.85, 3.85)):
        # 4 separate outer perimeter wooden frame bars (NOT a solid blocking box!)
        pb.box((3.80, 0.42, 0.34), (wx, -3.96, 15.08), mat="DarkWood_H")  # top lintel
        pb.box((3.80, 0.42, 0.30), (wx, -3.96, 11.02), mat="DarkWood_H")  # bottom sill bar
        pb.box((0.36, 0.42, 4.30), (wx - 1.72, -3.96, 13.05), mat="DarkWood_V")  # left jamb
        pb.box((0.36, 0.42, 4.30), (wx + 1.72, -3.96, 13.05), mat="DarkWood_V")  # right jamb
        # Glowing interior glass plane sitting cleanly IN FRONT of stucco wall (Y=-3.84 -> fully visible!)
        glow_mat = "WindowGlow" if idx == 0 else "WindowWarmDim"
        pb.box((3.12, 0.12, 3.76), (wx, -3.86, 13.05), mat=glow_mat)
        # Wooden grille cross-bars cleanly IN FRONT of glass (Y=-4.00)
        pb.box((0.18, 0.16, 3.76), (wx, -4.00, 13.05), mat="DarkWood_V")
        pb.box((3.12, 0.16, 0.18), (wx, -4.00, 13.05), mat="DarkWood_H")
        pb.box((3.12, 0.16, 0.15), (wx, -4.00, 14.10), mat="DarkWood_H")
        # Side wooden shutters hinged open
        for ss in (-1.0, 1.0):
            pb.box((0.92, 0.18, 4.10), (wx + ss * 2.24, -4.02, 13.05), mat="LanternRed")
        # Window sill + wooden planter box with foliage
        pb.box((4.15, 0.90, 0.26), (wx, -4.16, 10.78), mat="Gold")
        pb.box((3.40, 0.72, 0.62), (wx, -4.22, 11.20), mat="LightWood_H")
        for fx in (-1.05, 0.0, 1.05):
            pb.sphere((0.55, 0.42, 0.48), (wx + fx, -4.22, 11.68), u_segs=7, v_segs=5, mat="Foliage_Mid", noise_amp=0.18, seed=idx * 10 + int(fx * 5), smooth=False)

    # Roofline overhanging dark tiled eaves + red/gold frieze + proud stepped gable parapet!
    pb.box((w + 0.10, d + 0.30, 0.60), (0.0, -0.05, 16.95), mat="LanternRed")
    pb.tapered_box((w + 0.20, d + 2.40), (w - 0.60, d - 1.20), 2.15, center_z_bot=17.20, center_xy=(0.0, -0.15), mat="RoofTile", bevel=0.06, segments=1)
    # Ridge beam & proud central gable pediment clearly outside roof slope!
    pb.box((w, 0.72, 0.55), (0.0, 0.0, 19.55), mat="Gold")
    pb.box((5.4, 1.10, 1.45), (0.0, -4.45, 17.85), mat="DarkWood_H")
    pb.box((4.6, 0.22, 0.85), (0.0, -5.00, 17.85), mat="LanternRed")
    pb.box((5.6, 0.30, 0.16), (0.0, -4.98, 18.62), mat="Gold")
    pb.sphere(0.36, (0.0, -5.02, 19.04), u_segs=8, v_segs=6, mat="Gold", smooth=False)

    ob = pb.build()
    nc.decimate_if_over(ob, 2900)
    print("[BAKE] NMT_Env_RukoFasad_01 ...")
    nc.bake_object_atlas(ob, size=1024, ao_strength=0.35, ao_distance=1.5, ao_samples=16)

    meta = nc.save_and_export(
        "NMT_Env_RukoFasad_01",
        "environment",
        [ob],
        max_tris_per_mesh=3000,
        extra_meta={"tile_width_studs": 16.0, "note": "Zero dynamic lights; warm window glow baked into ColorMap"},
    )
    meta["previews"] = nc.render_views("NMT_Env_RukoFasad_01", [ob])
    return meta


# ---------------------------------------------------------------------------
# 4. NMT_Env_PohonPasar_01 (Stylized Low-Poly Tree in NMT Planter Box!)
#    Split cleanly into _Pot (planter+trunk, Box collision) & _Daun (canopy, non-colliding!)
# ---------------------------------------------------------------------------
def build_pohon_pasar(mats: dict[str, bpy.types.Material]) -> dict:
    nc.reset_scene()
    mats = make_env_materials()
    pb_pot = nc.PartBuilder("NMT_Env_PohonPasar_01_Pot", mats)
    pb_leaf = nc.PartBuilder("NMT_Env_PohonPasar_01_Daun", mats)

    # Low wooden & charcoal planter box matching Wave 4A furniture style (3.8 x 3.8 x 1.35)
    pb_pot.tapered_box((3.95, 3.95), (3.70, 3.70), 0.30, center_z_bot=0.0, center_xy=(0.0, 0.0), mat="StonePlinth", bevel=0.04, segments=1)
    pb_pot.box((3.55, 3.55, 0.85), (0.0, 0.0, 0.72), mat="DarkWood_H", bevel=0.04, segments=1)
    # Alternating lighter wood horizontal slats around planter
    for sgn in (-1.0, 1.0):
        pb_pot.box((3.20, 0.14, 0.24), (0.0, sgn * 1.76, 0.56), mat="LightWood_H")
        pb_pot.box((3.20, 0.14, 0.24), (0.0, sgn * 1.76, 0.90), mat="LightWood_H")
        pb_pot.box((0.14, 3.20, 0.24), (sgn * 1.76, 0.0, 0.56), mat="LightWood_H")
        pb_pot.box((0.14, 3.20, 0.24), (sgn * 1.76, 0.0, 0.90), mat="LightWood_H")
    # Corner darkwood posts + gold studs
    for sx in (-1.72, 1.72):
        for sy in (-1.72, 1.72):
            pb_pot.box((0.40, 0.40, 1.15), (sx, sy, 0.76), mat="Charcoal")
            pb_pot.box((0.44, 0.44, 0.16), (sx, sy, 1.32), mat="Gold")
    # Planter top rim + soil mound
    pb_pot.box((3.82, 3.82, 0.20), (0.0, 0.0, 1.25), mat="DarkWood_H")
    pb_pot.sphere((1.55, 1.55, 0.35), (0.0, 0.0, 1.24), u_segs=10, v_segs=5, mat="Soil", smooth=False)

    # Organic gently curved trunk (rises ABOVE Z=6.8 so canopy NEVER blocks player/billboard!)
    trunk_pts = [
        (0.0,   0.0,   1.15),
        (0.16, -0.10,  2.80),
        (0.32,  0.08,  4.65),
        (0.12,  0.14,  6.50),
        (-0.08, 0.02,  8.15),
    ]
    trunk_r = [0.68, 0.54, 0.46, 0.38, 0.30]
    pb_pot.tube(trunk_pts, trunk_r, segs=9, mat="Bark", smooth=False)

    # 4 asymmetric branches reaching into stylized canopy clusters
    branches = [
        ([(0.12, 0.14, 6.20), (-1.45, -1.05, 7.65), (-2.35, -1.55, 8.85)], [0.28, 0.21, 0.15]),
        ([(0.10, 0.12, 6.45), (1.55, -0.95, 7.80),  (2.55, -1.25, 8.95)], [0.28, 0.20, 0.14]),
        ([(0.02, 0.08, 6.85), (0.95,  1.40, 8.35),  (1.55,  2.25, 9.60)], [0.26, 0.19, 0.13]),
        ([(-0.04, 0.05, 7.10), (-1.20, 1.25, 8.55), (-1.95, 2.05, 9.75)], [0.25, 0.18, 0.12]),
    ]
    for pts, rs in branches:
        pb_pot.tube(pts, rs, segs=7, mat="Bark", smooth=False)

    # Layered stylized low-poly canopy clusters (zero alpha cards -> ultra fast mobile!)
    clusters = [
        # (center, radii, mat, seed)
        # Underside darker shade
        (( 0.00,  0.00,  9.30), (2.40, 2.25, 1.45), "Foliage_Deep", 1),
        ((-2.25, -1.45,  8.95), (1.75, 1.60, 1.18), "Foliage_Deep", 2),
        (( 2.45, -1.15,  9.05), (1.70, 1.55, 1.15), "Foliage_Deep", 3),
        (( 1.50,  2.10,  9.55), (1.65, 1.55, 1.18), "Foliage_Deep", 4),
        ((-1.85,  1.95,  9.70), (1.62, 1.58, 1.12), "Foliage_Deep", 5),
        # Mid lush canopy ring
        ((-1.75,  0.30, 10.25), (1.95, 1.75, 1.32), "Foliage_Mid", 6),
        (( 1.85,  0.55, 10.35), (1.90, 1.70, 1.30), "Foliage_Mid", 7),
        (( 0.05, -2.05,  9.95), (1.95, 1.60, 1.28), "Foliage_Mid", 8),
        ((-0.25,  2.15, 10.65), (1.85, 1.65, 1.25), "Foliage_Mid", 9),
        (( 0.00,  0.00, 11.20), (2.55, 2.35, 1.55), "Foliage_Mid", 10),
        # Top warm-kissed crown tufts (read warmly under #FFD98A street bulbs!)
        ((-1.05, -0.55, 12.10), (1.55, 1.40, 1.15), "Foliage_Top", 11),
        (( 1.15, -0.35, 12.20), (1.48, 1.38, 1.12), "Foliage_Top", 12),
        (( 0.05,  0.95, 12.45), (1.55, 1.45, 1.15), "Foliage_Top", 13),
        (( 0.00, -0.10, 13.05), (1.42, 1.35, 1.05), "Foliage_Top", 14),
    ]
    for c, rad, mk, sd in clusters:
        pb_leaf.sphere(rad, c, u_segs=8, v_segs=6, mat=mk, noise_amp=0.22, seed=sd, smooth=False)

    ob_pot = pb_pot.build()
    ob_leaf = pb_leaf.build()
    nc.decimate_if_over(ob_pot, 1800)
    nc.decimate_if_over(ob_leaf, 2000)

    print("[BAKE] NMT_Env_PohonPasar_01_Pot ...")
    nc.bake_object_atlas(ob_pot, size=512, ao_strength=0.36, ao_distance=0.9, ao_samples=16)
    print("[BAKE] NMT_Env_PohonPasar_01_Daun ...")
    nc.bake_object_atlas(ob_leaf, size=512, ao_strength=0.28, ao_distance=1.2, ao_samples=16)

    objs = [ob_pot, ob_leaf]
    meta = nc.save_and_export(
        "NMT_Env_PohonPasar_01",
        "environment",
        objs,
        max_tris_per_mesh=3000,
        extra_meta={"canopy_bottom_y_approx": 7.7, "note": "Zero alpha cards; _Pot solid collision Box, _Daun CanCollide=false CastShadow=false"},
    )
    meta["previews"] = nc.render_views("NMT_Env_PohonPasar_01", objs)
    return meta


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------
def main() -> None:
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="Comma-separated asset names to build")
    args = ap.parse_args(extra)
    only = {x.strip() for x in args.only.split(",") if x.strip()}

    builders = [
        ("NMT_Env_GerbangPasar",   build_gerbang_pasar),
        ("NMT_Env_TiangLampuTali", build_tiang_lampu_tali),
        ("NMT_Env_RukoFasad_01",   build_ruko_fasad),
        ("NMT_Env_PohonPasar_01",  build_pohon_pasar),
    ]

    report_path = os.path.join(nc.EXPORT_DIR, "wave4b1_report.json")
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
        report[name] = fn({})

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\n[DONE] Saved report -> {report_path}")


if __name__ == "__main__":
    main()

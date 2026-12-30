"""Shared geometry, procedural Cycles PBR/atlas baking, export, and preview utilities
for Night Market Tycoon 3D assets (Blender 5.3.1, roblox-3d-model pipeline).

All colours strictly derive from ReplicatedStorage/Shared/Palette (9 NMT Lampion hues).
FBX exports are standardized to global_scale=0.01 (USF=1.0, raw_bbox = 1:1 exact stud,
Roblox Import 3D Scale Unit = Stud, Scale Factor = 1).
GLB exports follow roblox-3d-model defaults (export_yup=True, 1 Blender unit = 1 stud).
Front faces Blender -Y (arrives facing Roblox -Z). Pivot sits at (0, 0, 0) bottom-center.
"""
from __future__ import annotations

import json
import math
import os
import random
import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

ROOT_DIR = r"c:\Users\yourlilsan\roblox-night-market\assets\blender"
EXPORT_DIR = os.path.join(ROOT_DIR, "exports")
TEX_DIR = os.path.join(EXPORT_DIR, "textures")
GLB_DIR = os.path.join(EXPORT_DIR, "glb")
PREVIEW_DIR = os.path.join(ROOT_DIR, "previews")

for _d in (EXPORT_DIR, TEX_DIR, GLB_DIR, PREVIEW_DIR):
    os.makedirs(_d, exist_ok=True)


# ---------------------------------------------------------------------------
# Strict NMT Palette (source: ReplicatedStorage/Shared/Palette)
# ---------------------------------------------------------------------------
HEX = {
    "WarmCream":   "#F5E6C8",
    "LanternRed":  "#E23B3B",
    "DarkWood":    "#5A4632",
    "Gold":        "#F2B33D",
    "LightWood":   "#8A6F4D",
    "Charcoal":    "#2E2A26",
    "WarmAsphalt": "#3B3835",
    "BulbLight":   "#FFD98A",
    "PlantGreen":  "#4E7A3A",
}


def srgb_to_linear_channel(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_lin(h: str, scale: float = 1.0, alpha: float = 1.0) -> tuple[float, float, float, float]:
    h = h.lstrip("#")
    r = srgb_to_linear_channel(int(h[0:2], 16) / 255.0) * scale
    g = srgb_to_linear_channel(int(h[2:4], 16) / 255.0) * scale
    b = srgb_to_linear_channel(int(h[4:6], 16) / 255.0) * scale
    return (max(0.0, min(1.0, r)), max(0.0, min(1.0, g)), max(0.0, min(1.0, b)), alpha)


def lerp_hex_lin(h1: str, h2: str, t: float) -> tuple[float, float, float, float]:
    c1 = hex_lin(h1)
    c2 = hex_lin(h2)
    return tuple(c1[i] * (1.0 - t) + c2[i] * t for i in range(4))  # type: ignore


def lin2srgb(x: np.ndarray) -> np.ndarray:
    x = np.clip(x, 0.0, 1.0)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1.0 / 2.4) - 0.055)


# ---------------------------------------------------------------------------
# Scene reset & material helpers
# ---------------------------------------------------------------------------
def reset_scene() -> None:
    bpy.ops.wm.read_homefile(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "NONE"
    sc.unit_settings.scale_length = 1.0


def _new_mat(name: str):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (600, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (280, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_wood_mat(
    name: str,
    base_hex: str,
    grain_hex: str,
    highlight_hex: str | None = None,
    scale: float = 4.0,
    axis: str = "Z",
    rough_lo: float = 0.50,
    rough_hi: float = 0.78,
    bump_strength: float = 0.14,
) -> bpy.types.Material:
    mat = _new_mat(name)
    nt = mat.node_tree
    n, l = nt.nodes, nt.links
    bsdf = n["Principled BSDF"]

    tc = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping")
    if axis == "X":
        mp.inputs["Scale"].default_value = (scale * 0.25, scale * 3.2, scale * 3.2)
    elif axis == "Y":
        mp.inputs["Scale"].default_value = (scale * 3.2, scale * 0.25, scale * 3.2)
    else:
        mp.inputs["Scale"].default_value = (scale * 3.2, scale * 3.2, scale * 0.25)
    l.new(tc.outputs["Object"], mp.inputs["Vector"])

    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.6
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.62
    noise.inputs["Distortion"].default_value = 0.85
    l.new(mp.outputs["Vector"], noise.inputs["Vector"])

    wave = n.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "X" if axis != "X" else "Z"
    wave.inputs["Scale"].default_value = 2.4
    wave.inputs["Distortion"].default_value = 4.2
    wave.inputs["Detail"].default_value = 4.0
    l.new(mp.outputs["Vector"], wave.inputs["Vector"])

    mix_f = n.new("ShaderNodeMix")
    mix_f.data_type = "FLOAT"
    mix_f.inputs["Factor"].default_value = 0.55
    l.new(noise.outputs["Fac"], mix_f.inputs["A"])
    l.new(wave.outputs["Fac"], mix_f.inputs["B"])

    ramp = n.new("ShaderNodeValToRGB")
    elems = ramp.color_ramp.elements
    elems[0].position = 0.22
    elems[0].color = hex_lin(grain_hex)
    elems[1].position = 0.72
    elems[1].color = hex_lin(base_hex)
    if highlight_hex:
        e2 = ramp.color_ramp.elements.new(0.92)
        e2.color = hex_lin(highlight_hex)
    l.new(mix_f.outputs["Result"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    mr = n.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = rough_lo
    mr.inputs["To Max"].default_value = rough_hi
    l.new(mix_f.outputs["Result"], mr.inputs["Value"])
    l.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.018
    l.new(mix_f.outputs["Result"], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_metal_mat(
    name: str,
    base_hex: str,
    alt_hex: str,
    metallic: float = 0.85,
    rough_lo: float = 0.26,
    rough_hi: float = 0.52,
    scale: float = 10.0,
    bump_strength: float = 0.12,
    hammered: bool = False,
) -> bpy.types.Material:
    mat = _new_mat(name)
    nt = mat.node_tree
    n, l = nt.nodes, nt.links
    bsdf = n["Principled BSDF"]
    bsdf.inputs["Metallic"].default_value = metallic

    tc = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 7.0
    noise.inputs["Roughness"].default_value = 0.58
    l.new(tc.outputs["Object"], noise.inputs["Vector"])

    fac_out = noise.outputs["Fac"]
    if hammered:
        vor = n.new("ShaderNodeTexVoronoi")
        vor.feature = "SMOOTH_F1"
        vor.inputs["Scale"].default_value = scale * 1.4
        l.new(tc.outputs["Object"], vor.inputs["Vector"])
        mix_f = n.new("ShaderNodeMix")
        mix_f.data_type = "FLOAT"
        mix_f.inputs["Factor"].default_value = 0.55
        l.new(noise.outputs["Fac"], mix_f.inputs["A"])
        l.new(vor.outputs["Distance"], mix_f.inputs["B"])
        fac_out = mix_f.outputs["Result"]

    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = hex_lin(alt_hex)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = hex_lin(base_hex)
    l.new(fac_out, ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    mr = n.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = rough_lo
    mr.inputs["To Max"].default_value = rough_hi
    l.new(fac_out, mr.inputs["Value"])
    l.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.015
    l.new(fac_out, bump.inputs["Height"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_organic_mat(
    name: str,
    col_a: tuple[float, float, float, float],
    col_b: tuple[float, float, float, float],
    rough_lo: float = 0.42,
    rough_hi: float = 0.72,
    scale: float = 9.0,
    bump_strength: float = 0.14,
    emission_col: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
    alpha: float = 1.0,
) -> bpy.types.Material:
    mat = _new_mat(name)
    nt = mat.node_tree
    n, l = nt.nodes, nt.links
    bsdf = n["Principled BSDF"]
    bsdf.inputs["Alpha"].default_value = alpha

    tc = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.60
    l.new(tc.outputs["Object"], noise.inputs["Vector"])

    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.28
    ramp.color_ramp.elements[0].color = col_a
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = col_b
    l.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    mr = n.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = rough_lo
    mr.inputs["To Max"].default_value = rough_hi
    l.new(noise.outputs["Fac"], mr.inputs["Value"])
    l.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    if bump_strength > 0.0:
        bump = n.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.014
        l.new(noise.outputs["Fac"], bump.inputs["Height"])
        l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    if emission_col is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = emission_col
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def make_palette_materials() -> dict[str, bpy.types.Material]:
    """Rich procedural Cycles materials strictly derived from the 9 NMT Palette hues."""
    return {
        # Woods
        "DarkWood_V": make_wood_mat("M_DarkWood_V", HEX["DarkWood"], "#3D2E20", HEX["LightWood"], scale=3.2, axis="Z", rough_lo=0.48, rough_hi=0.76, bump_strength=0.16),
        "DarkWood_H": make_wood_mat("M_DarkWood_H", HEX["DarkWood"], "#3D2E20", HEX["LightWood"], scale=3.2, axis="X", rough_lo=0.48, rough_hi=0.76, bump_strength=0.16),
        "LightWood_V": make_wood_mat("M_LightWood_V", HEX["LightWood"], HEX["DarkWood"], "#A88B63", scale=3.5, axis="Z", rough_lo=0.46, rough_hi=0.72, bump_strength=0.14),
        "LightWood_H": make_wood_mat("M_LightWood_H", HEX["LightWood"], HEX["DarkWood"], "#A88B63", scale=3.5, axis="X", rough_lo=0.46, rough_hi=0.72, bump_strength=0.14),
        "Bamboo": make_wood_mat("M_Bamboo", "#BA9B6E", HEX["LightWood"], HEX["WarmCream"], scale=7.0, axis="Y", rough_lo=0.40, rough_hi=0.64, bump_strength=0.10),
        "CounterTop": make_wood_mat("M_CounterTop", "#9B7F58", HEX["DarkWood"], "#B79B70", scale=2.6, axis="X", rough_lo=0.38, rough_hi=0.58, bump_strength=0.11),
        # Lacquers / paints
        "LanternRed": make_organic_mat("M_LanternRed", lerp_hex_lin(HEX["LanternRed"], HEX["Charcoal"], 0.28), hex_lin(HEX["LanternRed"]), rough_lo=0.28, rough_hi=0.48, scale=6.0, bump_strength=0.06),
        "LanternRed_Bright": make_organic_mat("M_LanternRed_Bright", lerp_hex_lin(HEX["LanternRed"], HEX["DarkWood"], 0.14), lerp_hex_lin(HEX["LanternRed"], HEX["Gold"], 0.16), rough_lo=0.22, rough_hi=0.40, scale=8.0, bump_strength=0.04),
        "WarmCream": make_organic_mat("M_WarmCream", lerp_hex_lin(HEX["WarmCream"], HEX["LightWood"], 0.14), hex_lin(HEX["WarmCream"]), rough_lo=0.52, rough_hi=0.72, scale=5.0, bump_strength=0.05),
        "ScorePanel": make_organic_mat("M_ScorePanel", lerp_hex_lin(HEX["WarmCream"], HEX["LightWood"], 0.06), hex_lin(HEX["WarmCream"]), rough_lo=0.62, rough_hi=0.78, scale=3.5, bump_strength=0.02),
        # Metals
        "Gold": make_metal_mat("M_Gold", HEX["Gold"], "#B88122", metallic=0.88, rough_lo=0.20, rough_hi=0.40, scale=8.0, bump_strength=0.08, hammered=False),
        "Gold_Hammered": make_metal_mat("M_Gold_Hammered", "#F8C354", "#9E6C1C", metallic=0.92, rough_lo=0.18, rough_hi=0.42, scale=6.5, bump_strength=0.28, hammered=True),
        "Gold_Dark": make_metal_mat("M_Gold_Dark", "#C98D26", HEX["DarkWood"], metallic=0.82, rough_lo=0.28, rough_hi=0.50, scale=10.0, bump_strength=0.12, hammered=False),
        "Charcoal": make_metal_mat("M_Charcoal", "#3D3833", "#221E1B", metallic=0.68, rough_lo=0.38, rough_hi=0.68, scale=9.0, bump_strength=0.14, hammered=False),
        "Iron_Seasoned": make_metal_mat("M_Iron_Seasoned", "#46413C", "#25211E", metallic=0.78, rough_lo=0.30, rough_hi=0.58, scale=12.0, bump_strength=0.12, hammered=False),
        "Iron_Matte": make_metal_mat("M_Iron_Matte", "#36322E", "#1E1B18", metallic=0.42, rough_lo=0.55, rough_hi=0.82, scale=14.0, bump_strength=0.18, hammered=False),
        "WarmAsphalt": make_organic_mat("M_WarmAsphalt", hex_lin("#2D2926"), hex_lin(HEX["WarmAsphalt"]), rough_lo=0.72, rough_hi=0.92, scale=11.0, bump_strength=0.16),
        "AshBed": make_organic_mat("M_AshBed", hex_lin("#26221F"), lerp_hex_lin(HEX["WarmAsphalt"], HEX["WarmCream"], 0.14), rough_lo=0.85, rough_hi=0.96, scale=18.0, bump_strength=0.24),
        # Lights & embers (strictly palette-derived)
        "BulbLight": make_organic_mat("M_BulbLight", hex_lin(HEX["Gold"]), hex_lin(HEX["BulbLight"]), rough_lo=0.18, rough_hi=0.32, scale=6.0, bump_strength=0.0, emission_col=hex_lin(HEX["BulbLight"]), emission_strength=0.35),
        "Ember": make_organic_mat("M_Ember", hex_lin(HEX["LanternRed"]), lerp_hex_lin(HEX["LanternRed"], HEX["BulbLight"], 0.55), rough_lo=0.55, rough_hi=0.82, scale=16.0, bump_strength=0.20, emission_col=lerp_hex_lin(HEX["LanternRed"], HEX["Gold"], 0.45), emission_strength=0.45),
        "EmberHot": make_organic_mat("M_EmberHot", lerp_hex_lin(HEX["Gold"], HEX["LanternRed"], 0.30), hex_lin(HEX["BulbLight"]), rough_lo=0.45, rough_hi=0.70, scale=16.0, bump_strength=0.12, emission_col=hex_lin(HEX["BulbLight"]), emission_strength=0.55),
        # Glass & liquids (drinks)
        "Glass": make_organic_mat("M_Glass", lerp_hex_lin(HEX["WarmCream"], "#FFFFFF", 0.72), hex_lin("#FFFFFF"), rough_lo=0.06, rough_hi=0.14, scale=4.0, bump_strength=0.0, alpha=0.38),
        "IceCube": make_organic_mat("M_IceCube", lerp_hex_lin(HEX["WarmCream"], "#FFFFFF", 0.45), lerp_hex_lin(HEX["WarmCream"], "#FFFFFF", 0.85), rough_lo=0.10, rough_hi=0.22, scale=8.0, bump_strength=0.05),
        "Drink_Lemon": make_organic_mat("M_Drink_Lemon", hex_lin(HEX["Gold"]), hex_lin(HEX["BulbLight"]), rough_lo=0.16, rough_hi=0.30, scale=5.0, bump_strength=0.02),
        "Drink_Boba": make_organic_mat("M_Drink_Boba", lerp_hex_lin(HEX["DarkWood"], HEX["LightWood"], 0.25), lerp_hex_lin(HEX["LightWood"], HEX["WarmCream"], 0.28), rough_lo=0.20, rough_hi=0.36, scale=5.0, bump_strength=0.02),
        "Drink_Berry": make_organic_mat("M_Drink_Berry", lerp_hex_lin(HEX["LanternRed"], HEX["DarkWood"], 0.22), lerp_hex_lin(HEX["LanternRed"], HEX["WarmCream"], 0.14), rough_lo=0.18, rough_hi=0.32, scale=5.0, bump_strength=0.02),
        # Botanical / foods
        "PlantGreen": make_organic_mat("M_PlantGreen", lerp_hex_lin(HEX["PlantGreen"], HEX["Charcoal"], 0.28), lerp_hex_lin(HEX["PlantGreen"], HEX["Gold"], 0.18), rough_lo=0.45, rough_hi=0.68, scale=8.0, bump_strength=0.14),
        "LeafLight": make_organic_mat("M_LeafLight", hex_lin(HEX["PlantGreen"]), lerp_hex_lin(HEX["PlantGreen"], HEX["WarmCream"], 0.28), rough_lo=0.38, rough_hi=0.60, scale=10.0, bump_strength=0.12),
        "LemonRind": make_organic_mat("M_LemonRind", hex_lin(HEX["Gold"]), lerp_hex_lin(HEX["Gold"], HEX["BulbLight"], 0.35), rough_lo=0.38, rough_hi=0.58, scale=18.0, bump_strength=0.18),
        "ChickenMeat": make_organic_mat("M_ChickenMeat", lerp_hex_lin(HEX["LightWood"], HEX["DarkWood"], 0.20), lerp_hex_lin(HEX["Gold"], HEX["WarmCream"], 0.25), rough_lo=0.32, rough_hi=0.56, scale=12.0, bump_strength=0.18),
        "LambMeat": make_organic_mat("M_LambMeat", lerp_hex_lin(HEX["DarkWood"], HEX["LanternRed"], 0.20), lerp_hex_lin(HEX["LightWood"], HEX["WarmCream"], 0.30), rough_lo=0.36, rough_hi=0.60, scale=12.0, bump_strength=0.18),
        "CornGolden": make_organic_mat("M_CornGolden", lerp_hex_lin(HEX["Gold"], HEX["DarkWood"], 0.16), hex_lin(HEX["BulbLight"]), rough_lo=0.32, rough_hi=0.56, scale=18.0, bump_strength=0.22),
        "WokMound": make_organic_mat("M_WokMound", lerp_hex_lin(HEX["DarkWood"], HEX["LightWood"], 0.45), lerp_hex_lin(HEX["Gold"], HEX["WarmCream"], 0.30), rough_lo=0.36, rough_hi=0.60, scale=15.0, bump_strength=0.24),
        "Rope": make_organic_mat("M_Rope", hex_lin("#2E2A26"), lerp_hex_lin(HEX["DarkWood"], HEX["Charcoal"], 0.45), rough_lo=0.78, rough_hi=0.92, scale=28.0, bump_strength=0.26),
        "Twine": make_organic_mat("M_Twine", hex_lin(HEX["LightWood"]), hex_lin(HEX["WarmCream"]), rough_lo=0.78, rough_hi=0.92, scale=24.0, bump_strength=0.24),
        "CharcoalLump": make_organic_mat("M_CharcoalLump", hex_lin("#1D1A18"), hex_lin("#38322E"), rough_lo=0.80, rough_hi=0.96, scale=18.0, bump_strength=0.26),
        "ChiliRed": make_organic_mat("M_ChiliRed", lerp_hex_lin(HEX["LanternRed"], HEX["Charcoal"], 0.18), lerp_hex_lin(HEX["LanternRed"], HEX["Gold"], 0.10), rough_lo=0.20, rough_hi=0.36, scale=12.0, bump_strength=0.06),
        "CreamStripe": make_organic_mat("M_CreamStripe", lerp_hex_lin(HEX["WarmCream"], HEX["LightWood"], 0.10), hex_lin(HEX["WarmCream"]), rough_lo=0.40, rough_hi=0.58, scale=8.0, bump_strength=0.04),
    }


# ---------------------------------------------------------------------------
# bmesh geometry builders (all produce closed, outward-facing solids)
# ---------------------------------------------------------------------------
class PartBuilder:
    """Collects multiple closed sub-parts into one object with per-part material assignment."""

    def __init__(self, name: str, mats: dict[str, bpy.types.Material]):
        self.name = name
        self.mats = mats
        self.mat_order: list[str] = []
        self.mat_idx: dict[str, int] = {}
        self.bm = bmesh.new()

    def _get_mat_index(self, mat_key: str) -> int:
        if mat_key not in self.mat_idx:
            self.mat_idx[mat_key] = len(self.mat_order)
            self.mat_order.append(mat_key)
        return self.mat_idx[mat_key]

    def _add_sub(self, sub: bmesh.types.BMesh, mat_key: str, matrix: Matrix | None = None, smooth: bool = False) -> None:
        if matrix is not None:
            bmesh.ops.transform(sub, matrix=matrix, verts=sub.verts)
        bmesh.ops.recalc_face_normals(sub, faces=sub.faces)
        mi = self._get_mat_index(mat_key)
        vmap = {}
        for v in sub.verts:
            vmap[v.index] = self.bm.verts.new(v.co)
        for f in sub.faces:
            try:
                nf = self.bm.faces.new([vmap[v.index] for v in f.verts])
                nf.material_index = mi
                nf.smooth = smooth
            except ValueError:
                pass
        sub.free()

    def box(
        self,
        size: tuple[float, float, float],
        center: tuple[float, float, float] = (0.0, 0.0, 0.0),
        mat: str = "DarkWood_V",
        bevel: float = 0.0,
        segments: int = 2,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        smooth: bool = False,
    ) -> None:
        sx, sy, sz = size
        sub = bmesh.new()
        bmesh.ops.create_cube(sub, size=1.0)
        bmesh.ops.scale(sub, vec=(sx, sy, sz), verts=sub.verts)
        if bevel > 0.0:
            max_b = min(sx, sy, sz) * 0.42
            b = min(bevel, max_b)
            bmesh.ops.bevel(
                sub,
                geom=list(sub.edges),
                offset=b,
                segments=segments,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
        m = Matrix.Translation(center) @ Euler(rot, "XYZ").to_matrix().to_4x4()
        self._add_sub(sub, mat, m, smooth=smooth)

    def tapered_box(
        self,
        bot_xy: tuple[float, float],
        top_xy: tuple[float, float],
        height: float,
        center_z_bot: float = 0.0,
        center_xy: tuple[float, float] = (0.0, 0.0),
        mat: str = "DarkWood_V",
        bevel: float = 0.0,
        segments: int = 2,
        smooth: bool = False,
    ) -> None:
        bx, by = bot_xy[0] * 0.5, bot_xy[1] * 0.5
        tx, ty = top_xy[0] * 0.5, top_xy[1] * 0.5
        sub = bmesh.new()
        vs = [
            sub.verts.new((-bx, -by, 0.0)),
            sub.verts.new((bx, -by, 0.0)),
            sub.verts.new((bx, by, 0.0)),
            sub.verts.new((-bx, by, 0.0)),
            sub.verts.new((-tx, -ty, height)),
            sub.verts.new((tx, -ty, height)),
            sub.verts.new((tx, ty, height)),
            sub.verts.new((-tx, ty, height)),
        ]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        for fi in faces:
            sub.faces.new([vs[i] for i in fi])
        if bevel > 0.0:
            bmesh.ops.bevel(
                sub,
                geom=list(sub.edges),
                offset=bevel,
                segments=segments,
                profile=0.5,
                affect="EDGES",
                clamp_overlap=True,
            )
        m = Matrix.Translation((center_xy[0], center_xy[1], center_z_bot))
        self._add_sub(sub, mat, m, smooth=smooth)

    def cylinder(
        self,
        radius1: float,
        radius2: float,
        depth: float,
        center: tuple[float, float, float] = (0.0, 0.0, 0.0),
        segs: int = 24,
        mat: str = "Charcoal",
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        bevel: float = 0.0,
        smooth: bool = True,
    ) -> None:
        sub = bmesh.new()
        bmesh.ops.create_cone(
            sub,
            cap_ends=True,
            cap_tris=False,
            segments=segs,
            radius1=radius1,
            radius2=radius2,
            depth=depth,
        )
        if bevel > 0.0:
            cap_edges = [e for e in sub.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-4]
            if cap_edges:
                bmesh.ops.bevel(
                    sub,
                    geom=cap_edges,
                    offset=min(bevel, depth * 0.35, min(radius1, radius2) * 0.35),
                    segments=2,
                    profile=0.5,
                    affect="EDGES",
                    clamp_overlap=True,
                )
        m = Matrix.Translation(center) @ Euler(rot, "XYZ").to_matrix().to_4x4()
        self._add_sub(sub, mat, m, smooth=smooth)

    def sphere(
        self,
        radius: float | tuple[float, float, float],
        center: tuple[float, float, float] = (0.0, 0.0, 0.0),
        u_segs: int = 16,
        v_segs: int = 10,
        mat: str = "Gold",
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        noise_amp: float = 0.0,
        seed: int = 0,
        smooth: bool = True,
    ) -> None:
        sub = bmesh.new()
        bmesh.ops.create_uvsphere(sub, u_segments=u_segs, v_segments=v_segs, radius=1.0)
        if noise_amp > 0.0:
            rng = random.Random(seed)
            ph1, ph2, ph3 = rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
            for v in sub.verts:
                d = (
                    math.sin(v.co.x * 3.1 + ph1)
                    * math.cos(v.co.y * 2.7 + ph2)
                    + 0.6 * math.sin(v.co.z * 4.3 + ph3)
                )
                s = 1.0 + noise_amp * d * 0.55
                v.co *= s
        if isinstance(radius, tuple):
            bmesh.ops.scale(sub, vec=radius, verts=sub.verts)
        else:
            bmesh.ops.scale(sub, vec=(radius, radius, radius), verts=sub.verts)
        m = Matrix.Translation(center) @ Euler(rot, "XYZ").to_matrix().to_4x4()
        self._add_sub(sub, mat, m, smooth=smooth)

    def lathe(
        self,
        profile_rz: list[tuple[float, float]],
        segs: int = 32,
        center: tuple[float, float, float] = (0.0, 0.0, 0.0),
        mat: str = "Gold",
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        closed_loop: bool = False,
        cap_bottom: bool = True,
        cap_top: bool = True,
        smooth: bool = True,
        radial_mod=None,
    ) -> None:
        """Revolve a list of (radius, z) points around the local Z axis into a closed solid."""
        sub = bmesh.new()
        rings: list[list[bmesh.types.BMVert]] = []
        for idx, (r, z) in enumerate(profile_rz):
            ring = []
            for s in range(segs):
                a = 2.0 * math.pi * s / segs
                rr = max(0.0005, r)
                if radial_mod is not None:
                    rr = max(0.0005, rr * radial_mod(a, z, idx))
                ring.append(sub.verts.new((rr * math.cos(a), rr * math.sin(a), z)))
            rings.append(ring)
        n_rings = len(rings)
        stop = n_rings if closed_loop else n_rings - 1
        for i in range(stop):
            r0 = rings[i]
            r1 = rings[(i + 1) % n_rings]
            for s in range(segs):
                sn = (s + 1) % segs
                sub.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
        if not closed_loop:
            if cap_bottom and profile_rz[0][0] > 1e-4:
                c = sub.verts.new((0.0, 0.0, profile_rz[0][1]))
                for s in range(segs):
                    sn = (s + 1) % segs
                    sub.faces.new((rings[0][sn], rings[0][s], c))
            if cap_top and profile_rz[-1][0] > 1e-4:
                c = sub.verts.new((0.0, 0.0, profile_rz[-1][1]))
                for s in range(segs):
                    sn = (s + 1) % segs
                    sub.faces.new((rings[-1][s], rings[-1][sn], c))
        bmesh.ops.remove_doubles(sub, verts=sub.verts, dist=1e-5)
        m = Matrix.Translation(center) @ Euler(rot, "XYZ").to_matrix().to_4x4()
        self._add_sub(sub, mat, m, smooth=smooth)

    def tube(
        self,
        points: list[tuple[float, float, float]],
        radii: float | list[float],
        segs: int = 12,
        mat: str = "Charcoal",
        cap_ends: bool = True,
        closed_loop: bool = False,
        smooth: bool = True,
    ) -> None:
        """Sweep a circular cross-section along a polyline into a closed solid."""
        pts = [Vector(p) for p in points]
        n = len(pts)
        r_list = [radii] * n if isinstance(radii, (int, float)) else radii
        sub = bmesh.new()
        rings = []
        up_ref = Vector((0.0, 0.0, 1.0))
        prev_nrm = None
        for i, p in enumerate(pts):
            if closed_loop:
                t = (pts[(i + 1) % n] - pts[(i - 1) % n]).normalized()
            elif i == 0:
                t = (pts[1] - pts[0]).normalized()
            elif i == n - 1:
                t = (pts[-1] - pts[-2]).normalized()
            else:
                t = (pts[i + 1] - pts[i - 1]).normalized()
            if prev_nrm is None:
                ref = up_ref if abs(t.dot(up_ref)) < 0.92 else Vector((1.0, 0.0, 0.0))
                nrm = (ref - t * ref.dot(t)).normalized()
            else:
                nrm = prev_nrm - t * prev_nrm.dot(t)
                if nrm.length < 1e-5:
                    ref = up_ref if abs(t.dot(up_ref)) < 0.92 else Vector((1.0, 0.0, 0.0))
                    nrm = (ref - t * ref.dot(t)).normalized()
                else:
                    nrm.normalize()
            prev_nrm = nrm
            binrm = t.cross(nrm).normalized()
            ring = []
            r = r_list[i]
            for s in range(segs):
                a = 2.0 * math.pi * s / segs
                ring.append(sub.verts.new(p + (nrm * math.cos(a) + binrm * math.sin(a)) * r))
            rings.append(ring)

        stop = n if closed_loop else n - 1
        for i in range(stop):
            r0 = rings[i]
            r1 = rings[(i + 1) % n]
            for s in range(segs):
                sn = (s + 1) % segs
                sub.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
        if cap_ends and not closed_loop:
            sub.faces.new(list(reversed(rings[0])))
            sub.faces.new(rings[-1])
        m = Matrix.Identity(4)
        self._add_sub(sub, mat, m, smooth=smooth)

    def torus(
        self,
        major_r: float,
        minor_r: float,
        major_segs: int = 32,
        minor_segs: int = 12,
        center: tuple[float, float, float] = (0.0, 0.0, 0.0),
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        mat: str = "Gold",
        smooth: bool = True,
    ) -> None:
        pts = []
        for s in range(major_segs):
            a = 2.0 * math.pi * s / major_segs
            pts.append((major_r * math.cos(a), major_r * math.sin(a), 0.0))
        sub_bm = bmesh.new()
        rings = []
        for s in range(major_segs):
            a = 2.0 * math.pi * s / major_segs
            ca, sa = math.cos(a), math.sin(a)
            ring = []
            for ms in range(minor_segs):
                b = 2.0 * math.pi * ms / minor_segs
                rr = major_r + minor_r * math.cos(b)
                zz = minor_r * math.sin(b)
                ring.append(sub_bm.verts.new((rr * ca, rr * sa, zz)))
            rings.append(ring)
        for i in range(major_segs):
            r0 = rings[i]
            r1 = rings[(i + 1) % major_segs]
            for j in range(minor_segs):
                jn = (j + 1) % minor_segs
                sub_bm.faces.new((r0[j], r1[j], r1[jn], r0[jn]))
        m = Matrix.Translation(center) @ Euler(rot, "XYZ").to_matrix().to_4x4()
        self._add_sub(sub_bm, mat, m, smooth=smooth)

    def ribbon_solid(
        self,
        centerline: list[tuple[float, float, float]],
        widths: list[float],
        thicknesses: list[float],
        side_dirs: list[tuple[float, float, float]] | None = None,
        mat: str = "PlantGreen",
        smooth: bool = True,
    ) -> None:
        """Build a closed curved leaf/husk/plank strip with tapered width & thickness."""
        sub = bmesh.new()
        pts = [Vector(p) for p in centerline]
        n = len(pts)
        rings = []
        for i in range(n):
            if i == 0:
                tang = (pts[1] - pts[0]).normalized()
            elif i == n - 1:
                tang = (pts[-1] - pts[-2]).normalized()
            else:
                tang = (pts[i + 1] - pts[i - 1]).normalized()
            if side_dirs is not None:
                side = Vector(side_dirs[i]).normalized()
                nrm = side.cross(tang).normalized()
                side = tang.cross(nrm).normalized()
            else:
                ref = Vector((0.0, 0.0, 1.0)) if abs(tang.z) < 0.9 else Vector((1.0, 0.0, 0.0))
                side = tang.cross(ref).normalized()
                nrm = side.cross(tang).normalized()
            hw = max(0.002, widths[i] * 0.5)
            ht = max(0.002, thicknesses[i] * 0.5)
            # 6-point curved leaf cross-section (slightly cupped!)
            cup = ht * 0.95
            ring_pts = [
                pts[i] - side * hw + nrm * cup,
                pts[i] + nrm * (ht * 0.35),
                pts[i] + side * hw + nrm * cup,
                pts[i] + side * hw - nrm * (ht * 0.6),
                pts[i] - nrm * (ht * 1.15),
                pts[i] - side * hw - nrm * (ht * 0.6),
            ]
            rings.append([sub.verts.new(p) for p in ring_pts])
        for i in range(n - 1):
            r0, r1 = rings[i], rings[i + 1]
            for s in range(6):
                sn = (s + 1) % 6
                sub.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
        sub.faces.new(list(reversed(rings[0])))
        sub.faces.new(rings[-1])
        self._add_sub(sub, mat, None, smooth=smooth)

    def build(self) -> bpy.types.Object:
        bmesh.ops.remove_doubles(self.bm, verts=self.bm.verts, dist=1e-6)
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        me = bpy.data.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        for mk in self.mat_order:
            me.materials.append(self.mats[mk])
        ob = bpy.data.objects.new(self.name, me)
        bpy.context.collection.objects.link(ob)
        return ob


# ---------------------------------------------------------------------------
# Geometry audit & cleanup (roblox-3d-model traps.md #26)
# ---------------------------------------------------------------------------
def select_only(ob: bpy.types.Object) -> None:
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def audit_mesh(ob: bpy.types.Object) -> dict:
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    loose_v = sum(1 for v in bm.verts if not v.link_edges)
    loose_e = sum(1 for e in bm.edges if not e.link_faces)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    boundary = sum(1 for e in bm.edges if e.is_boundary)
    tris = sum(max(0, len(f.verts) - 2) for f in bm.faces)
    verts = len(bm.verts)
    faces = len(bm.faces)
    bm.free()
    bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn = [round(min(v[i] for v in bb), 4) for i in range(3)]
    mx = [round(max(v[i] for v in bb), 4) for i in range(3)]
    sz = [round(mx[i] - mn[i], 4) for i in range(3)]
    return {
        "name": ob.name,
        "verts": verts,
        "faces": faces,
        "tris": tris,
        "loose_verts": loose_v,
        "loose_edges": loose_e,
        "non_manifold": non_manifold,
        "boundary": boundary,
        "bbox_blender_min": mn,
        "bbox_blender_max": mx,
        "size_blender": sz,
        "size_roblox": [sz[0], sz[2], sz[1]],
    }


def decimate_if_over(ob: bpy.types.Object, max_tris: int) -> None:
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    tris = sum(max(0, len(f.verts) - 2) for f in bm.faces)
    bm.free()
    if tris <= max_tris:
        return
    ratio = max(0.25, (max_tris - 20) / float(tris))
    select_only(ob)
    mod = ob.modifiers.new("Dec", "DECIMATE")
    mod.ratio = ratio
    bpy.ops.object.modifier_apply(modifier=mod.name)


# ---------------------------------------------------------------------------
# Cycles procedural PBR + AO atlas baking (derived from bake_parts_atlas.py)
# ---------------------------------------------------------------------------
def bake_object_atlas(
    ob: bpy.types.Object,
    size: int = 512,
    ao_strength: float = 0.36,
    ao_distance: float = 0.85,
    ao_samples: int = 20,
    bake_normal: bool = False,
    bake_roughness: bool = False,
    out_prefix: str | None = None,
    margin: float = 0.006,
    keep_smooth_normals: bool = True,
) -> dict:
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.use_denoising = False
    if sc.world is None:
        sc.world = bpy.data.worlds.new("W")
    sc.world.light_settings.distance = ao_distance

    me = ob.data
    # Remove any old UV layers cleanly and create fresh Smart-UV atlas
    for l in list(me.uv_layers):
        me.uv_layers.remove(l)
    atlas = me.uv_layers.new(name="atlas")
    me.uv_layers.active = atlas
    atlas.active_render = True

    select_only(ob)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=margin, scale_to_bounds=False)
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.pack_islands(rotate=True, margin=margin)
    bpy.ops.object.mode_set(mode="OBJECT")

    # Save unique copy of materials so multiple objects don't collide during baking
    orig_mats = []
    for slot in ob.material_slots:
        if slot.material is not None:
            cp = slot.material.copy()
            slot.material = cp
            orig_mats.append(cp)

    def _run_bake(kind: str, samples: int, is_data: bool = False) -> np.ndarray:
        img = bpy.data.images.new(f"{ob.name}_{kind}", size, size, alpha=False, float_buffer=True)
        for slot in ob.material_slots:
            nt = slot.material.node_tree
            node = nt.nodes.get("_bake_target") or nt.nodes.new("ShaderNodeTexImage")
            node.name = "_bake_target"
            node.image = img
            nt.nodes.active = node
        sc.cycles.samples = samples
        select_only(ob)
        if kind == "COLOR":
            bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=6, use_clear=True)
        elif kind == "AO":
            bpy.ops.object.bake(type="AO", margin=6, use_clear=True)
        elif kind == "EMIT":
            bpy.ops.object.bake(type="EMIT", margin=6, use_clear=True)
        elif kind == "NORMAL":
            bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", margin=6, use_clear=True)
        elif kind == "ROUGHNESS":
            bpy.ops.object.bake(type="ROUGHNESS", margin=6, use_clear=True)
        px = np.array(img.pixels[:], dtype=np.float32).reshape(size, size, 4)
        bpy.data.images.remove(img)
        return px

    def _save_png(arr_rgb: np.ndarray, path: str) -> None:
        rgba = np.concatenate([np.clip(arr_rgb, 0.0, 1.0), np.ones((size, size, 1), dtype=np.float32)], axis=2)
        im = bpy.data.images.new("_save_tmp", size, size, alpha=False)
        im.colorspace_settings.name = "Non-Color"
        im.pixels.foreach_set(rgba.astype(np.float32).ravel())
        im.filepath_raw = path
        im.file_format = "PNG"
        im.save()
        bpy.data.images.remove(im)

    prefix = out_prefix or os.path.join(TEX_DIR, ob.name)

    # Temporarily zero Metallic during DIFFUSE COLOR bake!
    # In Cycles, DIFFUSE COLOR pass outputs BLACK for Metallic=1.0 surfaces!
    saved_metallic = []
    for slot in ob.material_slots:
        bsdf = slot.material.node_tree.nodes.get("Principled BSDF")
        if bsdf is not None:
            saved_metallic.append((bsdf, bsdf.inputs["Metallic"].default_value))
            bsdf.inputs["Metallic"].default_value = 0.0

    col = _run_bake("COLOR", 2)

    # Add subtle emission contribution (for embers / bulbs) into albedo so they glow warmly even unlit
    has_emit = any(
        (slot.material.node_tree.nodes.get("Principled BSDF") is not None
         and slot.material.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"].default_value > 0.01)
        for slot in ob.material_slots
    )
    if has_emit:
        em = _run_bake("EMIT", 1)
        col[..., :3] = np.clip(col[..., :3] + em[..., :3] * 0.65, 0.0, 1.0)

    # Restore metallic for roughness/normal passes
    for bsdf, mv in saved_metallic:
        bsdf.inputs["Metallic"].default_value = mv

    if ao_strength > 0.001:
        ao = _run_bake("AO", ao_samples)
        ao_f = ao[..., :1]
        out_lin = col[..., :3] * (1.0 - ao_strength * (1.0 - ao_f))
    else:
        out_lin = col[..., :3]

    # Single linear -> sRGB encode saved as Non-Color PNG (avoids double-encoding / half-brightness)
    color_path = f"{prefix}_color.png"
    _save_png(lin2srgb(out_lin), color_path)

    normal_path = None
    if bake_normal:
        nrm = _run_bake("NORMAL", 1, is_data=True)
        normal_path = f"{prefix}_normal.png"
        _save_png(nrm[..., :3], normal_path)

    rough_path = None
    if bake_roughness:
        rgh = _run_bake("ROUGHNESS", 1, is_data=True)
        rough_path = f"{prefix}_roughness.png"
        _save_png(rgh[..., :3], rough_path)

    # Clean up temporary material copies
    for cp in orig_mats:
        bpy.data.materials.remove(cp, do_unlink=True)

    # Compute rough average metallic for preview material
    avg_metal = float(np.mean([mv for _, mv in saved_metallic])) if saved_metallic else 0.0

    # Replace with single clean baked material
    fm = bpy.data.materials.new(f"{ob.name}_BakedMat")
    fm.use_nodes = True
    nt = fm.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    tim = bpy.data.images.load(color_path)
    tim.colorspace_settings.name = "sRGB"
    tex.image = tim
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.56 if not bake_roughness else 0.5
    bsdf.inputs["Metallic"].default_value = min(0.35, avg_metal * 0.4) if not bake_roughness else avg_metal

    if normal_path:
        nt_img = nt.nodes.new("ShaderNodeTexImage")
        nim = bpy.data.images.load(normal_path)
        nim.colorspace_settings.name = "Non-Color"
        nt_img.image = nim
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nm.inputs["Strength"].default_value = 0.85
        nt.links.new(nt_img.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])

    if rough_path:
        rt_img = nt.nodes.new("ShaderNodeTexImage")
        rim = bpy.data.images.load(rough_path)
        rim.colorspace_settings.name = "Non-Color"
        rt_img.image = rim
        nt.links.new(rt_img.outputs["Color"], bsdf.inputs["Roughness"])

    me.materials.clear()
    me.materials.append(fm)
    for p in me.polygons:
        p.material_index = 0

    # Triangulate for exact shipped triangle count
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()

    cov = float((col[..., :3].sum(-1) > 0.001).mean())
    return {
        "color": color_path,
        "normal": normal_path,
        "roughness": rough_path,
        "size": size,
        "uv_written_fraction": round(cov, 3),
    }


def bake_shared_atlas(
    objs: list[bpy.types.Object],
    atlas_name: str,
    size: int = 512,
    ao_strength: float = 0.34,
    ao_distance: float = 0.6,
    ao_samples: int = 16,
    skip_ao_names: set[str] | None = None,
) -> dict:
    """Bake multiple sub-mesh objects into ONE clean shared texture atlas for crisp low-draw-call FBX/GLB,
    or per-object when separate TextureID control is better."""
    skip_ao_names = skip_ao_names or set()
    # In this pipeline, per-object bake gives cleaner individual control & zero cross-object UV bleed,
    # especially when CookingService clears TextureID="" on tintable sub-meshes.
    results = {}
    for ob in objs:
        is_glass = ob.name.endswith("_Cup") or ob.name.endswith("_Gelas")
        ao_s = 0.0 if (is_glass or ob.name in skip_ao_names) else ao_strength
        results[ob.name] = bake_object_atlas(
            ob,
            size=size,
            ao_strength=ao_s,
            ao_distance=ao_distance,
            ao_samples=ao_samples,
        )
    return results


# ---------------------------------------------------------------------------
# Export (.blend + .fbx standardized at global_scale=0.01 + .glb)
# ---------------------------------------------------------------------------
def save_and_export(
    asset_name: str,
    blend_subdir: str,
    objs: list[bpy.types.Object],
    max_tris_per_mesh: int,
    extra_meta: dict | None = None,
) -> dict:
    os.makedirs(os.path.join(ROOT_DIR, blend_subdir), exist_ok=True)
    audits = []
    for ob in objs:
        a = audit_mesh(ob)
        print(f"  [AUDIT] {ob.name}: tris={a['tris']} (max {max_tris_per_mesh}) verts={a['verts']} loose=({a['loose_verts']},{a['loose_edges']}) nm={a['non_manifold']} bnd={a['boundary']} size_roblox={a['size_roblox']}")
        assert a["loose_verts"] == 0, f"{ob.name}: loose verts {a['loose_verts']}"
        assert a["loose_edges"] == 0, f"{ob.name}: loose edges {a['loose_edges']}"
        assert a["non_manifold"] == 0, f"{ob.name}: non-manifold edges {a['non_manifold']}"
        assert a["boundary"] == 0, f"{ob.name}: open boundary edges {a['boundary']}"
        assert a["tris"] <= max_tris_per_mesh, f"{ob.name}: {a['tris']} tris exceeds {max_tris_per_mesh}"
        audits.append(a)

    blend_path = os.path.join(ROOT_DIR, blend_subdir, f"{asset_name}.blend")
    fbx_path = os.path.join(EXPORT_DIR, f"{asset_name}.fbx")
    glb_path = os.path.join(GLB_DIR, f"{asset_name}.glb")

    # Pack images inside .blend so reopening anywhere works cleanly
    try:
        bpy.ops.file.pack_all()
    except Exception:
        pass
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    # Export FBX: standardized global_scale=0.01 -> USF=1.0, raw_bbox = exact 1:1 stud
    bpy.ops.export_scene.fbx(
        filepath=fbx_path,
        use_selection=False,
        global_scale=0.01,
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_NONE",
        bake_space_transform=True,
        axis_forward="-Z",
        axis_up="Y",
        path_mode="COPY",
        embed_textures=True,
    )

    # Export GLB (roblox-3d-model native format, 1 Blender unit = 1 stud)
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        export_format="GLB",
        use_selection=False,
        export_yup=True,
        export_apply=True,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        export_image_format="AUTO",
    )

    total_tris = sum(a["tris"] for a in audits)
    all_min = [min(a["bbox_blender_min"][i] for a in audits) for i in range(3)]
    all_max = [max(a["bbox_blender_max"][i] for a in audits) for i in range(3)]
    all_sz = [round(all_max[i] - all_min[i], 4) for i in range(3)]
    res = {
        "asset": asset_name,
        "blend": blend_path,
        "fbx": fbx_path,
        "fbx_bytes": os.path.getsize(fbx_path),
        "glb": glb_path,
        "glb_bytes": os.path.getsize(glb_path),
        "total_tris": total_tris,
        "submeshes": audits,
        "bbox_blender_min": [round(x, 4) for x in all_min],
        "bbox_blender_max": [round(x, 4) for x in all_max],
        "size_roblox": [all_sz[0], all_sz[2], all_sz[1]],
    }
    if extra_meta:
        res.update(extra_meta)
    print(f"[EXPORTED] {asset_name} | tris={total_tris} | size_roblox={res['size_roblox']} | fbx={res['fbx_bytes']}B | glb={res['glb_bytes']}B")
    return res


# ---------------------------------------------------------------------------
# Blender 5.3 EEVEE showcase renderer (warm studio + crisp bevel readability)
# ---------------------------------------------------------------------------
def _setup_preview_scene(objs: list[bpy.types.Object], bg_color=(0.065, 0.062, 0.078, 1.0)) -> tuple[Vector, float]:
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = 960
    sc.render.resolution_y = 720
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.25

    world = bpy.data.worlds.new("PreviewW")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = bg_color
    bg.inputs["Strength"].default_value = 1.15

    # Compute combined bounds
    pts = []
    for ob in objs:
        pts.extend(ob.matrix_world @ Vector(c) for c in ob.bound_box)
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (mn + mx) * 0.5
    radius = max((mx - mn).length * 0.5, 0.35)

    # Clean matte studio ground plane slightly below object bottom
    floor_bm = bmesh.new()
    bmesh.ops.create_grid(floor_bm, x_segments=1, y_segments=1, size=radius * 8.0)
    floor_me = bpy.data.meshes.new("_PreviewFloor")
    floor_bm.to_mesh(floor_me)
    floor_bm.free()
    floor_ob = bpy.data.objects.new("_PreviewFloor", floor_me)
    floor_ob.location = (center.x, center.y, mn.z - 0.002)
    fmat = bpy.data.materials.new("_FloorMat")
    fmat.use_nodes = True
    fbsdf = fmat.node_tree.nodes["Principled BSDF"]
    fbsdf.inputs["Base Color"].default_value = (0.09, 0.085, 0.082, 1.0)
    fbsdf.inputs["Roughness"].default_value = 0.85
    floor_me.materials.append(fmat)
    bpy.context.collection.objects.link(floor_ob)

    # 3-point warm night-market lighting
    lights = [
        ("_Key",  Vector((0.9, -1.5, 1.3)),  (1.0, 0.90, 0.74), 4.6, 2.2),
        ("_Fill", Vector((-1.7, -0.7, 0.8)), (0.76, 0.84, 1.0), 2.1, 3.2),
        ("_Rim",  Vector((-0.3, 1.6, 1.2)),  (1.0, 0.76, 0.48), 2.8, 2.0),
    ]
    for name, dir_v, col, energy, sz_f in lights:
        ld = bpy.data.lights.new(name, type="AREA")
        ld.color = col
        ld.energy = energy * ((radius * 4.2) ** 2)
        ld.size = radius * sz_f
        lo = bpy.data.objects.new(name, ld)
        lo.location = center + dir_v.normalized() * radius * 3.4
        lo.rotation_euler = (center - lo.location).normalized().to_track_quat("-Z", "Y").to_euler()
        bpy.context.collection.objects.link(lo)
    return center, radius


def render_views(
    asset_name: str,
    objs: list[bpy.types.Object],
    glass_names: set[str] | None = None,
    swing_obj: bpy.types.Object | None = None,
    swing_hinge: tuple[float, float, float] | None = None,
) -> list[str]:
    glass_names = glass_names or set()
    sc = bpy.context.scene
    center, radius = _setup_preview_scene(objs)

    cam_d = bpy.data.cameras.new("_PreviewCam")
    cam_d.lens = 50.0
    cam = bpy.data.objects.new("_PreviewCam", cam_d)
    bpy.context.collection.objects.link(cam)
    sc.camera = cam

    dist = radius * 3.35
    views = [
        ("Front", Vector((0.0, -1.0, 0.24)).normalized()),
        ("Back",  Vector((0.0,  1.0, 0.26)).normalized()),
        ("3Q",    Vector((-0.68, -0.82, 0.46)).normalized()),
    ]
    outputs = []
    for label, dvec in views:
        cam.location = center + dvec * dist
        cam.rotation_euler = (center - cam.location).normalized().to_track_quat("-Z", "Y").to_euler()
        out = os.path.join(PREVIEW_DIR, f"{asset_name}_{label}.png")
        sc.render.filepath = out
        bpy.ops.render.render(write_still=True)
        outputs.append(out)

    # Optional AlphaTest preview for glass drinks
    if glass_names:
        saved = []
        for ob in objs:
            if ob.name in glass_names and ob.data.materials:
                mat = ob.data.materials[0]
                bsdf = mat.node_tree.nodes.get("Principled BSDF")
                if bsdf is not None:
                    saved.append((mat, bsdf, bsdf.inputs["Alpha"].default_value))
                    bsdf.inputs["Alpha"].default_value = 0.36
                    bsdf.inputs["Roughness"].default_value = 0.14
                    if hasattr(mat, "blend_method"):
                        try:
                            mat.blend_method = "BLEND"
                        except Exception:
                            pass
        cam.location = center + Vector((-0.68, -0.82, 0.34)).normalized() * dist
        cam.rotation_euler = (center - cam.location).normalized().to_track_quat("-Z", "Y").to_euler()
        out = os.path.join(PREVIEW_DIR, f"{asset_name}_3Q_AlphaTest.png")
        sc.render.filepath = out
        bpy.ops.render.render(write_still=True)
        outputs.append(out)
        for mat, bsdf, a in saved:
            bsdf.inputs["Alpha"].default_value = a

    # Optional Gong hinge swing verification (+10 deg / -10 deg)
    if swing_obj is not None and swing_hinge is not None:
        h = Vector(swing_hinge)
        orig_mat = swing_obj.matrix_world.copy()
        swing_views = [
            ("3Q_Swing10", math.radians(10.0), Vector((-0.68, -0.82, 0.30)).normalized()),
            ("Side_SwingPos10", math.radians(10.0), Vector((1.0, -0.08, 0.12)).normalized()),
            ("Side_SwingNeg10", math.radians(-10.0), Vector((1.0, -0.08, 0.12)).normalized()),
        ]
        for label, ang, dvec in swing_views:
            rot_m = Matrix.Translation(h) @ Euler((ang, 0.0, 0.0), "XYZ").to_matrix().to_4x4() @ Matrix.Translation(-h)
            swing_obj.matrix_world = rot_m @ orig_mat
            cam.location = center + dvec * dist
            cam.rotation_euler = (center - cam.location).normalized().to_track_quat("-Z", "Y").to_euler()
            out = os.path.join(PREVIEW_DIR, f"{asset_name}_{label}.png")
            sc.render.filepath = out
            bpy.ops.render.render(write_still=True)
            outputs.append(out)
        swing_obj.matrix_world = orig_mat

    # Clean up preview helper objects
    for n in ("_PreviewFloor", "_Key", "_Fill", "_Rim", "_PreviewCam"):
        o = bpy.data.objects.get(n)
        if o is not None:
            bpy.data.objects.remove(o, do_unlink=True)
    return outputs

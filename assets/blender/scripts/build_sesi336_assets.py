"""Build Sesi 33.6 ultra-lean 3D assets in Blender 5.3.1 (roblox-3d-model pipeline).

1. NMT_Env_LapakBazar  (<=1,150 tris total across sub-meshes; 14.0x9.5 modular decorative bazaar stall
                        matching NMT_Env_KanopiLapak style: wood deck, 4 posts, half rear wall,
                        front service counter, rear work table + shelf, sloped striped awning,
                        scalloped valance, 2 hanging warm lanterns, marquee signboard + fairy bulbs,
                        low-poly culinary counter props + translucent display glass _Kaca!)
   Front faces Blender -Y (Roblox -Z). Bottom-center pivot at (0, 0, 0).
2. NMT_Env_PlanterBox  (<=200 tris; low warm wood planter trough + calm olive-green shrubs for
                        dressing the exposed backs of Plot_01..03 cleanly without blocking prompts/FPV).

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_sesi336_assets.py
"""
from __future__ import annotations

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
import build_sesi33_assets as s33

TEX_S33 = r"C:\Users\yourlilsan\roblox-night-market\assets\textures\sesi33"
SIGN_S336 = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_s336"

STRIPE_MERAH = os.path.join(TEX_S33, "NMT_Kanopi_Stripe_Merah.png")
SIGN_MARTABAK = os.path.join(SIGN_S336, "NMT_Sign_MartabakManis.png")


def make_s336_materials() -> dict[str, bpy.types.Material]:
    mats = s33.make_s33_materials()
    H = nc.HEX
    lerp = nc.lerp_hex_lin
    hx = nc.hex_lin

    mats["CopperWarm"] = nc.make_metal_mat("M_CopperWarm", "#B66A36", "#78411D", metallic=0.65, rough_lo=0.32, rough_hi=0.52)
    mats["IronDark"] = nc.make_metal_mat("M_IronDark", "#332E2B", "#1F1B19", metallic=0.70, rough_lo=0.45, rough_hi=0.68)
    mats["SauceRed"] = nc.make_organic_mat("M_SauceRed", lerp(H["LanternRed"], H["DarkWood"], 0.14), hx(H["LanternRed"]), rough_lo=0.28, rough_hi=0.44, scale=5.0)
    mats["SauceGold"] = nc.make_organic_mat("M_SauceGold", hx(H["Gold"]), hx(H["BulbLight"]), rough_lo=0.28, rough_hi=0.46, scale=5.0)
    mats["CeramicCream"] = nc.make_organic_mat("M_CeramicCream", hx(H["WarmCream"]), lerp(H["WarmCream"], "#FFFFFF", 0.25), rough_lo=0.22, rough_hi=0.36, scale=4.0)
    mats["DisplayGlass"] = nc.make_organic_mat("M_DisplayGlass", hx("#CFE5EE"), hx("#EAF6FA"), rough_lo=0.08, rough_hi=0.16, scale=3.0, bump_strength=0.0)
    mats["SoilDark"] = nc.make_organic_mat("M_SoilDark", hx("#362A20"), hx("#261D16"), rough_lo=0.88, rough_hi=0.96, scale=9.0, bump_strength=0.18)
    # Slightly calmer olive-muted bush hues matching Sesi 33.6 night palette
    mats["OliveDeep"] = nc.make_organic_mat("M_OliveDeep", lerp("#344D27", H["Charcoal"], 0.30), hx("#344D27"), rough_lo=0.68, rough_hi=0.86, scale=6.0, bump_strength=0.14)
    mats["OliveMid"] = nc.make_organic_mat("M_OliveMid", lerp("#466335", H["Charcoal"], 0.14), lerp("#466335", H["Gold"], 0.08), rough_lo=0.64, rough_hi=0.84, scale=6.0, bump_strength=0.14)
    return mats


def build_lapak_bazar() -> dict:
    """Ultra-lean modular 14.0 x 9.5 night-market bazaar stall (<=1,150 tris total)."""
    nc.reset_scene()
    mats = make_s336_materials()

    pb_fr = nc.PartBuilder("NMT_Env_LapakBazar_Rangka", mats)
    pb_pr = nc.PartBuilder("NMT_Env_LapakBazar_Props", mats)
    pb_ka = nc.PartBuilder("NMT_Env_LapakBazar_Kaca", mats)
    pb_la = nc.PartBuilder("NMT_Env_LapakBazar_Lampion", mats)
    pb_bu = nc.PartBuilder("NMT_Env_LapakBazar_Bohlam", mats)

    # Outer footprint: X=[-7.0..+7.0] (14.0 wide), Y=[-4.65..+4.65] (9.3 deep), roof Y=[-5.15..+4.95] (10.1)
    deck_h = 0.36
    z_eave_f = 9.20
    z_eave_b = 11.20

    # 1. Wood deck floor (bottom exactly Z=0.0!)
    pb_fr.box((13.8, 9.1, deck_h), (0.0, 0.0, deck_h * 0.5), mat="StageDeck")

    # 2. 4 slender dark-wood corner posts + perimeter headers + side rafters
    for sx in (-6.50, 6.50):
        pb_fr.box((0.40, 0.40, z_eave_f - deck_h), (sx, -4.15, deck_h + (z_eave_f - deck_h) * 0.5), mat="DarkWood_V")
        pb_fr.box((0.40, 0.40, z_eave_b - deck_h), (sx,  4.15, deck_h + (z_eave_b - deck_h) * 0.5), mat="DarkWood_V")
        s33.beam_between(pb_fr, (sx, -4.95, z_eave_f - 0.08), (sx, 4.65, z_eave_b - 0.08), 0.28, "DarkWood_H", depth=0.28)
    pb_fr.box((13.6, 0.34, 0.34), (0.0, -4.15, z_eave_f - 0.14), mat="DarkWood_H")
    pb_fr.box((13.6, 0.34, 0.34), (0.0,  4.15, z_eave_b - 0.14), mat="DarkWood_H")

    # 3. Rear half-wall + cream wainscoting accent + upper shelf (cozy enclosed bazaar look!)
    pb_fr.box((12.7, 0.28, 4.30), (0.0, 4.22, deck_h + 2.15), mat="StageSkirt")
    pb_fr.box((12.7, 0.36, 0.22), (0.0, 4.22, deck_h + 4.30), mat="LightWood_H")
    pb_fr.box((12.4, 0.16, 1.30), (0.0, 4.02, deck_h + 2.65), mat="WarmCream")
    # Upper display shelf on rear wall
    pb_fr.box((11.4, 1.10, 0.18), (0.0, 3.55, deck_h + 5.15), mat="TeakWarm")
    for bx in (-4.4, 0.0, 4.4):
        pb_fr.box((0.20, 0.90, 0.55), (bx, 3.72, deck_h + 4.82), mat="DarkWood_V")

    # 4. Rear work table inside stall
    pb_fr.box((11.8, 1.65, 2.55), (0.0, 3.15, deck_h + 1.275), mat="StageSkirt")
    pb_fr.box((12.2, 1.90, 0.20), (0.0, 3.15, deck_h + 2.65), mat="TeakWarm")

    # 5. Front service counter (facing -Y toward seating court!)
    cnt_y = -3.45
    cnt_h = 2.85
    pb_fr.box((12.4, 1.95, cnt_h), (0.0, cnt_y, deck_h + cnt_h * 0.5), mat="StageSkirt")
    # Front warm cream decorative panel + subtle gold frame trim
    pb_fr.box((11.4, 0.12, 1.55), (0.0, cnt_y - 0.98, deck_h + 1.55), mat="WarmCream")
    pb_fr.box((12.0, 0.16, 0.16), (0.0, cnt_y - 0.98, deck_h + 2.40), mat="Gold")
    pb_fr.box((12.0, 0.16, 0.16), (0.0, cnt_y - 0.98, deck_h + 0.70), mat="Gold")
    # Overhanging tabletop
    z_top = deck_h + cnt_h + 0.22  # 3.43 above ground!
    pb_fr.box((12.9, 2.35, 0.22), (0.0, cnt_y - 0.05, deck_h + cnt_h + 0.11), mat="TeakWarm")

    # 6. Marquee frame backing sitting cleanly above front eave (Z = 9.45..11.65)
    pb_fr.box((9.65, 0.34, 2.15), (0.0, -4.68, 10.52), mat="StageSkirt")
    pb_fr.box((9.90, 0.44, 0.18), (0.0, -4.68, 11.64), mat="Gold")
    pb_fr.box((9.90, 0.44, 0.18), (0.0, -4.68, 9.40), mat="Gold")
    for sx in (-3.6, 3.6):
        pb_fr.box((0.22, 0.58, 0.95), (sx, -4.44, 9.52), mat="DarkWood_V")

    # 7. Culinary Counter Props (_Props) & Translucent Glass Showcase (_Kaca)
    # Left: low display showcase frame
    dx, dy = -3.3, cnt_y - 0.10
    dw, dd, dh = 3.5, 1.35, 1.45
    pb_pr.box((dw + 0.14, dd + 0.14, 0.12), (dx, dy, z_top + 0.06), mat="IronDark")
    pb_pr.box((dw + 0.14, dd + 0.14, 0.10), (dx, dy, z_top + dh - 0.05), mat="IronDark")
    for sx in (-dw * 0.5, dw * 0.5):
        for sy in (-dd * 0.5, dd * 0.5):
            pb_pr.box((0.10, 0.10, dh - 0.10), (dx + sx, dy + sy, z_top + dh * 0.5), mat="IronDark")
    # Small warm food tray inside glass showcase
    pb_pr.box((2.8, 0.95, 0.14), (dx, dy, z_top + 0.24), mat="Gold")
    pb_pr.box((1.1, 0.70, 0.34), (dx - 0.7, dy, z_top + 0.48), mat="SauceGold")
    pb_pr.box((1.1, 0.70, 0.28), (dx + 0.7, dy, z_top + 0.45), mat="StageDeck")
    # Glass box (separate mesh so Studio sets Transparency=0.62, SmoothPlastic)
    pb_ka.box((dw - 0.04, dd - 0.04, dh - 0.18), (dx, dy, z_top + 0.12 + (dh - 0.18) * 0.5), mat="DisplayGlass")

    # Center: round copper cooking pot / steamer with domed gold lid
    pb_pr.cylinder(0.92, 0.78, 0.62, (0.55, cnt_y + 0.05, z_top + 0.31), segs=8, mat="CopperWarm", smooth=False)
    pb_pr.cylinder(0.96, 0.28, 0.34, (0.55, cnt_y + 0.05, z_top + 0.79), segs=8, mat="Gold", smooth=False)
    pb_pr.sphere(0.14, (0.55, cnt_y + 0.05, z_top + 1.02), u_segs=5, v_segs=3, mat="IronDark", smooth=False)

    # Right: stack of 3 ceramic bowls + 3 warm sauce bottles
    for bi in range(3):
        pb_pr.cylinder(0.46, 0.30, 0.24, (3.2, cnt_y + 0.15, z_top + 0.12 + bi * 0.20), segs=7, mat="CeramicCream", smooth=False)
    for bx, bmat, bh in ((4.55, "SauceRed", 0.92), (5.10, "SauceGold", 0.84), (5.60, "CeramicCream", 0.76)):
        pb_pr.cylinder(0.16, 0.16, bh * 0.68, (bx, cnt_y - 0.20, z_top + bh * 0.34), segs=6, mat=bmat, smooth=False)
        pb_pr.cylinder(0.08, 0.15, bh * 0.32, (bx, cnt_y - 0.20, z_top + bh * 0.84), segs=6, mat=bmat, smooth=False)

    # Rear shelf props (2 ceramic jars + 2 warm crates)
    z_sh = deck_h + 5.24
    for jx, jmat in ((-3.4, "CeramicCream"), (-1.9, "CopperWarm")):
        pb_pr.cylinder(0.40, 0.34, 0.86, (jx, 3.55, z_sh + 0.43), segs=6, mat=jmat, smooth=False)
        pb_pr.cylinder(0.28, 0.36, 0.18, (jx, 3.55, z_sh + 0.92), segs=6, mat="Gold", smooth=False)
    pb_pr.box((1.55, 0.95, 0.75), (2.4, 3.55, z_sh + 0.375), mat="LightWood_H")
    pb_pr.box((1.35, 0.90, 0.65), (4.2, 3.55, z_sh + 0.325), mat="DarkWood_H")

    # 8. Two hanging warm glowing paper lanterns at front outer corners (bottom ~7.45 >> R15!)
    for sx in (-5.30, 5.30):
        pb_fr.box((0.08, 0.08, 0.56), (sx, -4.65, 8.85), mat="Charcoal")
        pb_la.sphere((0.56, 0.56, 0.64), (sx, -4.65, 8.15), u_segs=6, v_segs=4, mat="LanternWarm", smooth=False)
        pb_fr.cylinder(0.26, 0.26, 0.10, (sx, -4.65, 8.52), segs=6, mat="Gold", smooth=False)
        pb_fr.cylinder(0.24, 0.24, 0.10, (sx, -4.65, 7.78), segs=6, mat="Gold", smooth=False)

    # 9. Five fairy marquee bulbs across front eave + 4 accent bulbs flanking marquee
    for bx in (-5.0, -2.5, 0.0, 2.5, 5.0):
        pb_bu.sphere(0.15, (bx, -5.06, 9.10), u_segs=5, v_segs=3, mat="BulbGlow", smooth=False)
    for bx in (-4.4, 4.4):
        for bz in (9.65, 11.40):
            pb_bu.sphere(0.12, (bx, -4.92, bz), u_segs=4, v_segs=3, mat="BulbGlow", smooth=False)

    ob_fr = s33.build_clean(pb_fr)
    ob_pr = s33.build_clean(pb_pr)
    ob_ka = s33.build_clean(pb_ka)
    ob_la = s33.build_clean(pb_la)
    ob_bu = s33.build_clean(pb_bu)

    ob_atap = s33.make_striped_awning_slab(
        "NMT_Env_LapakBazar_Atap",
        width=14.2, y_front=-5.15, y_back=4.95,
        z_front=z_eave_f + 0.04, z_back=z_eave_b + 0.08,
        thickness=0.26, tex_path=STRIPE_MERAH,
    )
    ob_val = s33.make_striped_valance(
        "NMT_Env_LapakBazar_Valance",
        width=14.2, y_pos=-5.08, z_top=z_eave_f + 0.02,
        drop_base=0.40, scallops=7, thickness=0.14, tex_path=STRIPE_MERAH,
    )
    ob_papan = s33.make_textured_sign_plane(
        "NMT_Env_LapakBazar_Papan",
        width=9.15, height=1.85, depth=0.14,
        tex_path=SIGN_MARTABAK, center=(0.0, -4.92, 10.52),
        double_sided=False, emit=0.42,
    )

    nc.decimate_if_over(ob_fr, 440)
    nc.decimate_if_over(ob_pr, 380)
    nc.bake_object_atlas(ob_fr, size=256, ao_strength=0.24, ao_distance=0.5, ao_samples=8)
    nc.bake_object_atlas(ob_pr, size=256, ao_strength=0.20, ao_distance=0.4, ao_samples=8)
    nc.bake_object_atlas(ob_ka, size=64, ao_strength=0.0, ao_samples=1)
    nc.bake_object_atlas(ob_la, size=64, ao_strength=0.0, ao_samples=1)
    nc.bake_object_atlas(ob_bu, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_fr, ob_pr, ob_ka, ob_la, ob_bu, ob_atap, ob_val, ob_papan]
    meta = nc.save_and_export(
        "NMT_Env_LapakBazar", "environment", objs, max_tris_per_mesh=600,
        extra_meta={"total_budget": 1200, "clear_valance_y": z_eave_f - 0.80, "counter_top_y": z_top},
    )
    assert meta["total_tris"] <= 1200, f"LapakBazar tris {meta['total_tris']} > 1200"
    meta["previews"] = nc.render_views("NMT_Env_LapakBazar", objs, glass_names={"NMT_Env_LapakBazar_Kaca"})
    return meta


def build_planter_box() -> dict:
    """Ultra-lean wooden planter trough + low calm olive shrub (<=220 tris) for backs of Plot_01..03."""
    nc.reset_scene()
    mats = make_s336_materials()
    pb_box = nc.PartBuilder("NMT_Env_PlanterBox_Kayu", mats)
    pb_d = nc.PartBuilder("NMT_Env_PlanterBox_Daun", mats)

    # 8.0 wide x 2.0 deep x 1.35 high wooden planter box (bottom Z=0)
    pb_box.box((8.0, 2.0, 1.25), (0.0, 0.0, 0.625), mat="StageSkirt")
    pb_box.box((8.28, 2.28, 0.16), (0.0, 0.0, 1.33), mat="LightWood_H")
    pb_box.box((7.50, 1.50, 0.10), (0.0, 0.0, 1.36), mat="SoilDark")
    for sx in (-3.96, 3.96):
        for sy in (-0.96, 0.96):
            pb_box.box((0.20, 0.20, 1.28), (sx, sy, 0.64), mat="Gold_Dark")

    # 3 low rounded olive-green shrub mounds (peak Z ~2.75 -> never blocks Plot_01..03 stations!)
    for cx, cy, cz, rad, mk, sd in (
        (-2.35, 0.05, 1.80, (1.40, 0.85, 0.82), "OliveDeep", 41),
        (0.05, -0.05, 1.98, (1.68, 0.95, 0.96), "OliveMid", 42),
        (2.40, 0.04, 1.76, (1.36, 0.84, 0.78), "OliveDeep", 43),
    ):
        pb_d.sphere(rad, (cx, cy, cz), u_segs=7, v_segs=4, mat=mk, noise_amp=0.09, seed=sd, smooth=True)

    ob_box = s33.build_clean(pb_box)
    ob_d = s33.build_clean(pb_d)
    nc.decimate_if_over(ob_box, 100)
    nc.decimate_if_over(ob_d, 130)
    nc.bake_object_atlas(ob_box, size=128, ao_strength=0.22, ao_distance=0.4, ao_samples=6)
    nc.bake_object_atlas(ob_d, size=128, ao_strength=0.24, ao_distance=0.5, ao_samples=6)

    objs = [ob_box, ob_d]
    meta = nc.save_and_export(
        "NMT_Env_PlanterBox", "environment", objs, max_tris_per_mesh=200,
        extra_meta={"total_budget": 250},
    )
    meta["previews"] = nc.render_views("NMT_Env_PlanterBox", objs)
    return meta


def main() -> None:
    report = {
        "NMT_Env_LapakBazar": build_lapak_bazar(),
        "NMT_Env_PlanterBox": build_planter_box(),
    }
    report_path = os.path.join(nc.EXPORT_DIR, "sesi336_report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\n[DONE] Saved report -> {report_path}")


if __name__ == "__main__":
    main()

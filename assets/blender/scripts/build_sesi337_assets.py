"""Build the Sesi 33.7 compact active-booth shell in Blender 5.3.1.

NMT_Env_LapakAktif_Shell is a clean modular shell derived from NMT_Env_LapakBazar.
It deliberately contains NO counter, props, pots, shelves, display glass, rear wall,
or rear work table so real station meshes can occupy the interior.

Coordinate contract:
  * 1 Blender unit = 1 Roblox stud.
  * Front faces Blender -Y (Roblox -Z); Blender -Y maps to plot F.
  * Blender X maps to plot R.
  * Walk/working surface is Z=0; the deck occupies Z=-0.30..0.
  * Overall Roblox bbox: W=16.5 (X), H=12.0 (Z), D=12.5 (Y).

Run:
  "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" --background --python build_sesi337_assets.py
"""
from __future__ import annotations

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import bpy
import nmt_common as nc
import build_sesi33_assets as s33

ROOT_DIR = r"C:\Users\yourlilsan\roblox-night-market"
ASSET_NAME = "NMT_Env_LapakAktif_Shell"

STRIPE_MERAH = os.path.join(ROOT_DIR, "assets", "textures", "sesi33", "NMT_Kanopi_Stripe_Merah.png")
SIGN_SATE = os.path.join(ROOT_DIR, "assets", "ui", "signage_s33", "NMT_Sign_SateMalam.png")

# Overall envelope and plot placement from the approved Sesi 33.7 design.
WIDTH = 16.5
DEPTH = 12.5
HEIGHT = 12.0
X_MIN, X_MAX = -WIDTH * 0.5, WIDTH * 0.5
Y_MIN, Y_MAX = -DEPTH * 0.5, DEPTH * 0.5
Z_MIN, Z_MAX = -0.30, 11.70
SHELL_CENTER_R = -0.25
SHELL_CENTER_F = -0.05

# Deck and structural frame. Posts are kept just inside the awning edge; the
# rear-left post position also preserves the BACK grill entry clearance.
DECK_W = 16.40
DECK_D = 12.10
DECK_H = 0.30
POST_X = 8.02
POST_T = 0.30
POST_Y_F = -5.70
POST_Y_B = 5.70
Z_EAVE_F = 9.00
Z_EAVE_B = 10.40
HEADER_W = 2.0 * (POST_X + POST_T * 0.5)
BACK_GRILL_W = 7.2


def _clearances() -> dict[str, float]:
    """Return entry clearances in plot-R coordinates, including the BACK grill."""
    rear_left_post_inner_world = -POST_X + POST_T * 0.5 + SHELL_CENTER_R
    back_grill_left_world = -BACK_GRILL_W * 0.5
    rear_left_clear = back_grill_left_world - rear_left_post_inner_world
    between_posts = 2.0 * (POST_X - POST_T * 0.5)
    return {
        "rear_left_opening_clear": round(rear_left_clear, 4),
        "front_entry_clear_between_posts": round(between_posts, 4),
        "rear_entry_clear_between_posts": round(between_posts, 4),
    }


def build_lapak_aktif_shell() -> dict:
    """Build, audit, export, and render the empty compact active-booth shell."""
    nc.reset_scene()
    mats = s33.make_s33_materials()

    pb_fr = nc.PartBuilder(f"{ASSET_NAME}_Rangka", mats)
    pb_la = nc.PartBuilder(f"{ASSET_NAME}_Lampion", mats)
    pb_bu = nc.PartBuilder(f"{ASSET_NAME}_Bohlam", mats)

    # 1. Deck: top is the Z=0 work surface; underside is the bbox minimum Z=-0.30.
    pb_fr.box(
        (DECK_W, DECK_D, DECK_H),
        (0.0, 0.0, -DECK_H * 0.5),
        mat="StageDeck",
    )

    # 2. Exactly four structural corner posts; both front and rear remain open.
    for sx in (-POST_X, POST_X):
        pb_fr.box(
            (POST_T, POST_T, Z_EAVE_F),
            (sx, POST_Y_F, Z_EAVE_F * 0.5),
            mat="DarkWood_V",
        )
        pb_fr.box(
            (POST_T, POST_T, Z_EAVE_B),
            (sx, POST_Y_B, Z_EAVE_B * 0.5),
            mat="DarkWood_V",
        )
        # Side rafters stay inside the awning envelope.
        s33.beam_between(
            pb_fr,
            (sx, -6.05, Z_EAVE_F),
            (sx, 6.05, Z_EAVE_B),
            0.24,
            "DarkWood_H",
            depth=0.24,
        )

    # Front/rear headers are high enough to leave the entries and BACK slot clear.
    pb_fr.box(
        (HEADER_W, 0.30, 0.30),
        (0.0, POST_Y_F, Z_EAVE_F - 0.10),
        mat="DarkWood_H",
    )
    pb_fr.box(
        (HEADER_W, 0.30, 0.30),
        (0.0, POST_Y_B, Z_EAVE_B - 0.10),
        mat="DarkWood_H",
    )

    # 3. Marquee backing and trim in _Rangka. The top trim sets Z=+11.70.
    pb_fr.box((11.20, 0.30, 2.10), (0.0, -5.90, 10.35), mat="StageSkirt")
    pb_fr.box((11.50, 0.40, 0.30), (0.0, -5.90, 11.55), mat="Gold")
    pb_fr.box((11.50, 0.40, 0.20), (0.0, -5.90, 9.30), mat="Gold")
    for sx in (-4.80, 4.80):
        pb_fr.box((0.22, 0.50, 1.10), (sx, -5.65, 9.35), mat="DarkWood_V")

    # 4. Two complete warm hanging lantern assemblies in _Lampion, including
    # cords and caps so decorative lantern parts share the non-collidable suffix.
    for sx in (-6.40, 6.40):
        pb_la.box((0.08, 0.08, 0.56), (sx, -5.55, 8.72), mat="Charcoal")
        pb_la.sphere(
            (0.52, 0.52, 0.60),
            (sx, -5.55, 7.90),
            u_segs=6,
            v_segs=4,
            mat="LanternWarm",
            smooth=False,
        )
        pb_la.cylinder(0.26, 0.26, 0.10, (sx, -5.55, 8.48), segs=6, mat="Gold", smooth=False)
        pb_la.cylinder(0.24, 0.24, 0.10, (sx, -5.55, 7.32), segs=6, mat="Gold", smooth=False)

    # 5. Fairy bulbs: seven along the front valance and four marquee accents.
    for bx in (-6.60, -4.40, -2.20, 0.0, 2.20, 4.40, 6.60):
        pb_bu.sphere(0.12, (bx, -6.12, 8.90), u_segs=4, v_segs=3, mat="BulbGlow", smooth=False)
    for bx in (-5.42, 5.42):
        for bz in (9.65, 11.30):
            pb_bu.sphere(0.10, (bx, -6.12, bz), u_segs=4, v_segs=3, mat="BulbGlow", smooth=False)

    ob_fr = s33.build_clean(pb_fr)
    ob_la = s33.build_clean(pb_la)
    ob_bu = s33.build_clean(pb_bu)

    # 6. Existing Sesi 33 stripe texture; awning alone defines the exact X/Y envelope.
    ob_atap = s33.make_striped_awning_slab(
        f"{ASSET_NAME}_Atap",
        width=WIDTH,
        y_front=Y_MIN,
        y_back=Y_MAX,
        z_front=Z_EAVE_F,
        z_back=Z_EAVE_B,
        thickness=0.20,
        tex_path=STRIPE_MERAH,
    )
    ob_val = s33.make_striped_valance(
        f"{ASSET_NAME}_Valance",
        width=WIDTH,
        y_pos=-6.10,
        z_top=Z_EAVE_F + 0.02,
        drop_base=0.40,
        scallops=7,
        thickness=0.12,
        tex_path=STRIPE_MERAH,
    )

    # 7. Existing Sesi 33 Sate Malam sign texture on a closed textured _Papan mesh.
    ob_papan = s33.make_textured_sign_plane(
        f"{ASSET_NAME}_Papan",
        width=10.60,
        height=1.85,
        depth=0.12,
        tex_path=SIGN_SATE,
        center=(0.0, -6.08, 10.35),
        double_sided=False,
        emit=0.42,
    )

    # The designed counts are already below these caps; these are safety limits only.
    nc.decimate_if_over(ob_fr, 300)
    nc.decimate_if_over(ob_la, 200)
    nc.decimate_if_over(ob_bu, 200)

    # Bake only procedural frame/lantern/bulb materials. Stripe and sign textures
    # remain the original approved PNGs and are packed into the BLEND/FBX/GLB.
    nc.bake_object_atlas(ob_fr, size=256, ao_strength=0.24, ao_distance=0.5, ao_samples=8)
    nc.bake_object_atlas(ob_la, size=64, ao_strength=0.0, ao_samples=1)
    nc.bake_object_atlas(ob_bu, size=64, ao_strength=0.0, ao_samples=1)

    objs = [ob_fr, ob_atap, ob_val, ob_la, ob_bu, ob_papan]
    clear = _clearances()
    assert clear["rear_left_opening_clear"] >= 4.5, clear

    meta = nc.save_and_export(
        ASSET_NAME,
        "environment",
        objs,
        max_tris_per_mesh=600,
        extra_meta={
            "total_budget": 900,
            "max_tris_per_mesh": 600,
            "units": "1 Blender unit = 1 Roblox stud",
            "coordinate_contract": {
                "front_blender": "-Y",
                "front_roblox": "-Z",
                "blender_x_to_plot": "R",
                "blender_minus_y_to_plot": "F",
            },
            "pivot_blender": [0.0, 0.0, 0.0],
            "pivot_note": "Bottom-center at plot floor / Z=0 work surface; deck extends to Z=-0.30",
            "walk_surface_z": 0.0,
            "deck_z": [-0.30, 0.0],
            "target_bbox_blender_min": [X_MIN, Y_MIN, Z_MIN],
            "target_bbox_blender_max": [X_MAX, Y_MAX, Z_MAX],
            "target_size_roblox": [WIDTH, HEIGHT, DEPTH],
            "shell_center_plot": {"R": SHELL_CENTER_R, "F": SHELL_CENTER_F},
            "shell_edges_plot": {"R": [-8.5, 8.0], "F": [-6.3, 6.2]},
            **clear,
            "rear_left_clearance_basis": "Inner rear-left post face to left edge of the 7.2-stud BACK grill, including shell R offset",
            "back_station_slot": {"R": 0.0, "max_depth": 2.8, "rear_wall": False},
            "interior": "clean; no counter, props, pots, shelves, display glass, rear wall, or rear work table",
            "textures": {"stripe": STRIPE_MERAH, "sign": SIGN_SATE},
            "legacy_atlas_used": False,
            "decorative_suffixes": ["_Atap", "_Valance", "_Lampion", "_Bohlam", "_Papan"],
        },
    )

    assert meta["total_tris"] <= 900, meta["total_tris"]
    assert all(a["tris"] <= 600 for a in meta["submeshes"])
    assert all(
        a["loose_verts"] == 0
        and a["loose_edges"] == 0
        and a["non_manifold"] == 0
        and a["boundary"] == 0
        for a in meta["submeshes"]
    )

    expected_min = [X_MIN, Y_MIN, Z_MIN]
    expected_max = [X_MAX, Y_MAX, Z_MAX]
    for actual, expected in zip(meta["bbox_blender_min"], expected_min):
        assert abs(actual - expected) <= 0.0001, (meta["bbox_blender_min"], expected_min)
    for actual, expected in zip(meta["bbox_blender_max"], expected_max):
        assert abs(actual - expected) <= 0.0001, (meta["bbox_blender_max"], expected_max)
    for actual, expected in zip(meta["size_roblox"], [WIDTH, HEIGHT, DEPTH]):
        assert abs(actual - expected) <= 0.0001, (meta["size_roblox"], [WIDTH, HEIGHT, DEPTH])

    meta["all_meshes_manifold"] = True
    meta["bbox_target_met"] = True
    meta["previews"] = nc.render_views(ASSET_NAME, objs)
    return meta


def main() -> None:
    report = {ASSET_NAME: build_lapak_aktif_shell()}
    report_path = os.path.join(nc.EXPORT_DIR, "sesi337_report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\n[DONE] Saved report -> {report_path}")


if __name__ == "__main__":
    main()

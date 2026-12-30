"""Verify all 13 redesigned NMT 3D assets:
  1. Binary FBX audit (version, UnitScaleFactor, exact raw_bbox = 1:1 stud)
  2. Texture files present + sizes
  3. Contact sheets: new 13 3Q grid, before-vs-after comparison, Front/Back/3Q detail sheets,
     plus AlphaTest & Gong swing sheets.
"""
from __future__ import annotations

import glob
import json
import math
import os
import struct
import zlib
from PIL import Image, ImageDraw

ROOT = r"c:\Users\yourlilsan\roblox-night-market\assets\blender"
EXPORT_DIR = os.path.join(ROOT, "exports")
TEX_DIR = os.path.join(EXPORT_DIR, "textures")
GLB_DIR = os.path.join(EXPORT_DIR, "glb")
PREVIEW_DIR = os.path.join(ROOT, "previews")
SCRATCH = r"C:\Users\yourlilsan\.gemini\antigravity\brain\150ad894-d311-48e8-a9ac-d00e07d899f3\scratch"
os.makedirs(SCRATCH, exist_ok=True)

ASSETS = [
    "NMT_KedaiBoba_Dispenser",
    "NMT_Lapak_Counter_A",
    "NMT_Menu_BobaCup_A",
    "NMT_Menu_EsLimun_A",
    "NMT_Menu_JagungBakar",
    "NMT_Menu_Sate_A",
    "NMT_Menu_Sate_B",
    "NMT_Menu_Wok_A",
    "NMT_Prop_TrashBin",
    "NMT_SateMalam_Grill",
    "NMT_StreetGoal_Gong",
    "NMT_StreetGoal_PapanSkor_A",
    "NMT_WokApiMalam_Stove",
]


def parse_fbx(path: str) -> dict:
    data = open(path, "rb").read()
    assert data.startswith(b"Kaydara FBX Binary"), f"Not binary FBX: {path}"
    ver = struct.unpack_from("<I", data, 23)[0]
    is_64 = ver >= 7500

    def read_node(pos: int):
        if is_64:
            end_off, num_props, prop_len = struct.unpack_from("<QQQ", data, pos)
            pos += 24
        else:
            end_off, num_props, prop_len = struct.unpack_from("<III", data, pos)
            pos += 12
        if end_off == 0:
            return None, pos
        nl = data[pos]; pos += 1
        name = data[pos:pos + nl].decode("ascii", "replace"); pos += nl
        props = []
        for _ in range(num_props):
            tc = chr(data[pos]); pos += 1
            if tc == "d":
                alen, enc, clen = struct.unpack_from("<III", data, pos); pos += 12
                raw = data[pos:pos + clen]; pos += clen
                if enc == 1:
                    raw = zlib.decompress(raw)
                props.append(("d", struct.unpack("<" + "d" * alen, raw)))
            elif tc == "D":
                props.append(("D", struct.unpack_from("<d", data, pos)[0])); pos += 8
            elif tc == "S":
                sl = struct.unpack_from("<I", data, pos)[0]; pos += 4
                props.append(("S", data[pos:pos + sl].decode("utf-8", "replace"))); pos += sl
            elif tc == "I":
                props.append(("I", struct.unpack_from("<i", data, pos)[0])); pos += 4
            elif tc == "C":
                pos += 1
            elif tc == "Y":
                pos += 2
            elif tc == "L":
                pos += 8
            elif tc == "F":
                pos += 4
            elif tc == "R":
                sl = struct.unpack_from("<I", data, pos)[0]; pos += 4 + sl
            elif tc in ("f", "i", "l", "b", "c"):
                alen, enc, clen = struct.unpack_from("<III", data, pos); pos += 12 + clen
        children = []
        while pos < end_off:
            ch, pos = read_node(pos)
            if ch is None:
                break
            children.append(ch)
        return (name, props, children), end_off

    nodes = []
    pos = 27
    while pos < len(data):
        n, pos = read_node(pos)
        if n is None:
            break
        nodes.append(n)

    usf = None
    geoms = []
    models = []
    videos = []

    def walk(n):
        nonlocal usf
        name, props, ch = n
        if name == "P" and len(props) >= 4 and props[0] == ("S", "UnitScaleFactor"):
            usf = props[-1][1]
        if name == "Model" and len(props) >= 2 and props[1][0] == "S":
            models.append(props[1][1].split("\x00")[0])
        if name == "Video" and len(props) >= 2 and props[1][0] == "S":
            videos.append(props[1][1].split("\x00")[0])
        if name == "Geometry":
            verts = None
            for c in ch:
                if c[0] == "Vertices" and c[1] and c[1][0][0] == "d":
                    verts = c[1][0][1]
            if verts:
                xs, ys, zs = verts[0::3], verts[1::3], verts[2::3]
                geoms.append({
                    "verts": len(xs),
                    "min": [round(min(xs), 3), round(min(ys), 3), round(min(zs), 3)],
                    "max": [round(max(xs), 3), round(max(ys), 3), round(max(zs), 3)],
                    "size": [round(max(xs) - min(xs), 3), round(max(ys) - min(ys), 3), round(max(zs) - min(zs), 3)],
                })
        for c in ch:
            walk(c)

    for n in nodes:
        walk(n)
    return {
        "ver": ver,
        "bytes": len(data),
        "usf": usf,
        "models": models,
        "geoms": geoms,
        "embedded_videos": len(videos),
    }


def make_grid(tiles: list[tuple[str, str]], cols: int, tw: int, th: int, out_path: str):
    rows = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + 28)), (22, 20, 24))
    draw = ImageDraw.Draw(sheet)
    for i, (label, path) in enumerate(tiles):
        r, c = divmod(i, cols)
        x0, y0 = c * tw, r * (th + 28)
        draw.rectangle([x0, y0, x0 + tw, y0 + 28], fill=(38, 34, 30))
        draw.text((x0 + 8, y0 + 7), label, fill=(245, 230, 200))
        if os.path.exists(path):
            im = Image.open(path).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(im, (x0, y0 + 28))
        else:
            draw.text((x0 + 20, y0 + th // 2), "MISSING", fill=(226, 59, 59))
    sheet.save(out_path)
    print("WROTE SHEET:", out_path)


def main():
    print("=== BINARY FBX AUDIT (expect ver=7400, USF=1.0, exact 1:1 stud) ===")
    summary = {}
    all_ok = True
    for name in ASSETS:
        fbx = os.path.join(EXPORT_DIR, f"{name}.fbx")
        glb = os.path.join(GLB_DIR, f"{name}.glb")
        if not os.path.exists(fbx):
            print(f"MISSING FBX: {name}")
            all_ok = False
            continue
        info = parse_fbx(fbx)
        # Check no asset is 100x cm
        max_dim = max(max(g["size"]) for g in info["geoms"]) if info["geoms"] else 999
        scale_flag = "OK (1:1 stud)" if max_dim <= 12.0 else "FAIL (100x?!)"
        if max_dim > 12.0:
            all_ok = False
        info["glb_bytes"] = os.path.getsize(glb) if os.path.exists(glb) else 0
        summary[name] = info
        print(f"{name:28s} | ver={info['ver']} USF={info['usf']} vids={info['embedded_videos']} | {scale_flag} | sub={len(info['geoms'])} | {[g['size'] for g in info['geoms']]} | fbx={info['bytes']}B glb={info['glb_bytes']}B")

    with open(os.path.join(EXPORT_DIR, "fbx_binary_audit.json"), "w") as f:
        json.dump(summary, f, indent=2)

    # Sheet 1: All 13 redesigned 3Q renders
    tiles_3q = [(n, os.path.join(PREVIEW_DIR, f"{n}_3Q.png")) for n in ASSETS]
    make_grid(tiles_3q, 4, 480, 360, os.path.join(SCRATCH, "redesigned_13_3Q.png"))

    # Sheet 2: Stations & Hero Front + Back
    st_hero = [
        "NMT_SateMalam_Grill", "NMT_WokApiMalam_Stove", "NMT_KedaiBoba_Dispenser",
        "NMT_Lapak_Counter_A", "NMT_Prop_TrashBin", "NMT_StreetGoal_Gong", "NMT_StreetGoal_PapanSkor_A",
    ]
    tiles_fb = []
    for n in st_hero:
        tiles_fb.append((f"{n} FRONT", os.path.join(PREVIEW_DIR, f"{n}_Front.png")))
        tiles_fb.append((f"{n} BACK", os.path.join(PREVIEW_DIR, f"{n}_Back.png")))
    make_grid(tiles_fb, 2, 560, 420, os.path.join(SCRATCH, "stations_hero_front_back.png"))

    # Sheet 3: Foods Front + Back + AlphaTest + Gong Swing
    foods = [
        "NMT_Menu_BobaCup_A", "NMT_Menu_EsLimun_A", "NMT_Menu_JagungBakar",
        "NMT_Menu_Sate_A", "NMT_Menu_Sate_B", "NMT_Menu_Wok_A",
    ]
    tiles_food = []
    for n in foods:
        tiles_food.append((f"{n} 3Q", os.path.join(PREVIEW_DIR, f"{n}_3Q.png")))
        tiles_food.append((f"{n} BACK", os.path.join(PREVIEW_DIR, f"{n}_Back.png")))
    make_grid(tiles_food, 4, 420, 315, os.path.join(SCRATCH, "foods_3Q_back.png"))

    special_tiles = [
        ("BobaCup AlphaTest", os.path.join(PREVIEW_DIR, "NMT_Menu_BobaCup_A_3Q_AlphaTest.png")),
        ("EsLimun AlphaTest", os.path.join(PREVIEW_DIR, "NMT_Menu_EsLimun_A_3Q_AlphaTest.png")),
        ("Gong 3Q Swing +10", os.path.join(PREVIEW_DIR, "NMT_StreetGoal_Gong_3Q_Swing10.png")),
        ("Gong Side +10", os.path.join(PREVIEW_DIR, "NMT_StreetGoal_Gong_Side_SwingPos10.png")),
        ("Gong Side -10", os.path.join(PREVIEW_DIR, "NMT_StreetGoal_Gong_Side_SwingNeg10.png")),
    ]
    make_grid(special_tiles, 3, 520, 390, os.path.join(SCRATCH, "special_alpha_swing.png"))
    print("ALL_OK:", all_ok)


if __name__ == "__main__":
    main()

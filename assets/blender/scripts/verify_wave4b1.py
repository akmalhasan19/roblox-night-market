"""Binary FBX audit + GLB composition lineup render for Gelombang 4B-1."""
from __future__ import annotations

import json
import os
import struct
import zlib

ROOT = r"c:\Users\yourlilsan\roblox-night-market\assets\blender"
EXPORT_DIR = os.path.join(ROOT, "exports")
GLB_DIR = os.path.join(EXPORT_DIR, "glb")
PREVIEW_DIR = os.path.join(ROOT, "previews")

ASSETS_4B1 = [
    "NMT_Env_GerbangPasar",
    "NMT_Env_TiangLampuTali",
    "NMT_Env_RukoFasad_01",
    "NMT_Env_PohonPasar_01",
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
        nl = data[pos]
        pos += 1
        name = data[pos:pos + nl].decode("ascii", "replace")
        pos += nl
        props = []
        for _ in range(num_props):
            tc = chr(data[pos])
            pos += 1
            if tc == "d":
                alen, enc, clen = struct.unpack_from("<III", data, pos)
                pos += 12
                raw = data[pos:pos + clen]
                pos += clen
                if enc == 1:
                    raw = zlib.decompress(raw)
                props.append(("d", struct.unpack("<" + "d" * alen, raw)))
            elif tc == "D":
                props.append(("D", struct.unpack_from("<d", data, pos)[0]))
                pos += 8
            elif tc == "S":
                sl = struct.unpack_from("<I", data, pos)[0]
                pos += 4
                props.append(("S", data[pos:pos + sl].decode("utf-8", "replace")))
                pos += sl
            elif tc == "I":
                props.append(("I", struct.unpack_from("<i", data, pos)[0]))
                pos += 4
            elif tc == "C":
                pos += 1
            elif tc == "Y":
                pos += 2
            elif tc == "L":
                pos += 8
            elif tc == "F":
                pos += 4
            elif tc == "R":
                sl = struct.unpack_from("<I", data, pos)[0]
                pos += 4 + sl
            elif tc in ("f", "i", "l", "b", "c"):
                alen, enc, clen = struct.unpack_from("<III", data, pos)
                pos += 12 + clen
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


def main():
    summary = {}
    for name in ASSETS_4B1:
        fbx = os.path.join(EXPORT_DIR, f"{name}.fbx")
        glb = os.path.join(GLB_DIR, f"{name}.glb")
        info = parse_fbx(fbx)
        info["glb_bytes"] = os.path.getsize(glb) if os.path.exists(glb) else 0
        summary[name] = info
        print(
            f"FBX {name:24s} | ver={info['ver']} USF={info['usf']} vids={info['embedded_videos']} "
            f"sub={len(info['geoms'])} sizes={[g['size'] for g in info['geoms']]} min={[g['min'] for g in info['geoms']]} "
            f"fbx={info['bytes']}B glb={info['glb_bytes']}B"
        )
    out = os.path.join(EXPORT_DIR, "wave4b1_fbx_audit.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("WROTE:", out)


if __name__ == "__main__":
    main()

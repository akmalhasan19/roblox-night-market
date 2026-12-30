"""Render special Wave 4A verification views & perform binary FBX audit.

Special Blender renders:
  1. NMT_KedaiBoba_Pot_3Q_LidOpen.png   (_Tutup lifted & tilted to verify boba broth/pearls inside!)
  2. FamilyLineup_SateMalam.png         (Prep + Grill + Drink + EsLimun_A @ 0.75x at Roblox (+1.28, 3.00, -0.45))
  3. FamilyLineup_Drink_EsLimun.png     (close-up of Drink + EsLimun_A @ 0.75x + AlphaTest glass jar!)
  4. FamilyLineup_Boba_Pot_Dispenser.png (Boba Pot + Dispenser + Topping side-by-side scale check)
  5. FamilyLineup_Wok_Rack_Stove_Sauce.png (Rack + Stove + Sauce side-by-side scale check)

Also runs binary FBX audit on all 6 Wave 4A FBX files and writes gelombang4a_fbx_audit.json.

Run Blender stage:
  blender --background --python verify_gelombang4a.py
"""
from __future__ import annotations

import json
import math
import os
import struct
import sys
import zlib

import bpy
from mathutils import Euler, Matrix, Vector

ROOT = r"c:\Users\yourlilsan\roblox-night-market\assets\blender"
EXPORT_DIR = os.path.join(ROOT, "exports")
GLB_DIR = os.path.join(EXPORT_DIR, "glb")
PREVIEW_DIR = os.path.join(ROOT, "previews")
os.makedirs(PREVIEW_DIR, exist_ok=True)

ASSETS_4A = [
    "NMT_SateMalam_Prep",
    "NMT_SateMalam_Drink",
    "NMT_WokApiMalam_Rack",
    "NMT_WokApiMalam_Sauce",
    "NMT_KedaiBoba_Pot",
    "NMT_KedaiBoba_Topping",
]


def _reset():
    bpy.ops.wm.read_homefile(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "NONE"
    sc.unit_settings.scale_length = 1.0


def _import_glb(name: str, loc=(0.0, 0.0, 0.0), scale=1.0, glass_names=()):
    path = os.path.join(GLB_DIR, f"{name}.glb")
    before = set(bpy.data.objects.keys())
    bpy.ops.import_scene.gltf(filepath=path)
    objs = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before and bpy.data.objects[k].type == "MESH"]
    # Parent-free move: shift all imported root objects (handles multi-mesh cleanly)
    roots = [o for o in objs if o.parent is None or o.parent.name not in [x.name for x in objs]]
    all_new = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before]
    top_roots = [o for o in all_new if o.parent is None]
    for r in top_roots:
        r.location = Vector(r.location) + Vector(loc)
        r.scale = Vector(r.scale) * scale
    for o in objs:
        if o.name in glass_names and o.data.materials:
            mat = o.data.materials[0]
            bsdf = mat.node_tree.nodes.get("Principled BSDF")
            if bsdf is not None:
                bsdf.inputs["Alpha"].default_value = 0.36
                bsdf.inputs["Roughness"].default_value = 0.14
    return objs


def _setup_cam_and_lights(objs, cam_dir, dist_mult=3.2, lens=50.0, target_offset=(0, 0, 0)):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = 1280
    sc.render.resolution_y = 720
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.28

    world = bpy.data.worlds.new("LineupW")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.065, 0.062, 0.078, 1.0)
    bg.inputs["Strength"].default_value = 1.15

    bpy.context.view_layer.update()
    pts = []
    for ob in objs:
        pts.extend(ob.matrix_world @ Vector(c) for c in ob.bound_box)
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (mn + mx) * 0.5 + Vector(target_offset)
    radius = max((mx - mn).length * 0.5, 0.5)

    # Studio matte floor
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=radius * 8.0)
    me = bpy.data.meshes.new("_Floor")
    bm.to_mesh(me)
    bm.free()
    fob = bpy.data.objects.new("_Floor", me)
    fob.location = (center.x, center.y, mn.z - 0.002)
    fm = bpy.data.materials.new("_FloorMat")
    fm.use_nodes = True
    bsdf = fm.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.09, 0.085, 0.082, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.85
    me.materials.append(fm)
    sc.collection.objects.link(fob)

    for nm, dv, col, eng, sz in (
        ("_K", Vector((0.9, -1.5, 1.3)), (1.0, 0.90, 0.74), 4.6, 2.2),
        ("_F", Vector((-1.7, -0.7, 0.8)), (0.76, 0.84, 1.0), 2.1, 3.2),
        ("_R", Vector((-0.3, 1.6, 1.2)), (1.0, 0.76, 0.48), 2.8, 2.0),
    ):
        ld = bpy.data.lights.new(nm, type="AREA")
        ld.color = col
        ld.energy = eng * ((radius * 4.2) ** 2)
        ld.size = radius * sz
        lo = bpy.data.objects.new(nm, ld)
        lo.location = center + dv.normalized() * radius * 3.4
        lo.rotation_euler = (center - lo.location).normalized().to_track_quat("-Z", "Y").to_euler()
        sc.collection.objects.link(lo)

    cd = bpy.data.cameras.new("_Cam")
    cd.lens = lens
    cam = bpy.data.objects.new("_Cam", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.location = center + Vector(cam_dir).normalized() * (radius * dist_mult)
    cam.rotation_euler = (center - cam.location).normalized().to_track_quat("-Z", "Y").to_euler()


def _render(fname: str):
    out = os.path.join(PREVIEW_DIR, fname)
    bpy.context.scene.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print("RENDERED:", out)


def render_specials():
    # 1. Boba Pot Lid Open (lift _Tutup slightly up & tilt backward)
    _reset()
    objs = _import_glb("NMT_KedaiBoba_Pot")
    for o in objs:
        if o.name.startswith("NMT_KedaiBoba_Pot_Tutup"):
            o.location = o.location + Vector((0.0, 0.48, 0.86))
            o.rotation_euler = Euler((math.radians(-38.0), 0.0, 0.0), "XYZ")
    _setup_cam_and_lights(objs, (-0.62, -0.82, 0.56), dist_mult=3.1)
    _render("NMT_KedaiBoba_Pot_3Q_LidOpen.png")

    # 2. Drink + EsLimun_A (0.75x) EXACT Studio offset close-up!
    # Roblox local (+1.28, 3.00, -0.45) == Blender (-1.28, -0.45, 3.00)
    _reset()
    d_objs = _import_glb("NMT_SateMalam_Drink", loc=(0, 0, 0), glass_names={"NMT_SateMalam_Drink_Jar"})
    e_objs = _import_glb("NMT_Menu_EsLimun_A", loc=(-1.28, -0.45, 3.00), scale=0.75, glass_names={"NMT_Menu_EsLimun_A_Gelas"})
    _setup_cam_and_lights(d_objs + e_objs, (-0.68, -0.84, 0.42), dist_mult=2.85)
    _render("FamilyLineup_Drink_EsLimun.png")

    # 3. Sate Malam family lineup: Prep | Grill | Drink + EsLimun_A
    _reset()
    o1 = _import_glb("NMT_SateMalam_Prep", loc=(-6.5, 0, 0))
    o2 = _import_glb("NMT_SateMalam_Grill", loc=(0.0, 0, 0))
    o3 = _import_glb("NMT_SateMalam_Drink", loc=(6.5, 0, 0), glass_names={"NMT_SateMalam_Drink_Jar"})
    o4 = _import_glb("NMT_Menu_EsLimun_A", loc=(6.5 - 1.28, -0.45, 3.00), scale=0.75, glass_names={"NMT_Menu_EsLimun_A_Gelas"})
    _setup_cam_and_lights(o1 + o2 + o3 + o4, (-0.30, -1.0, 0.34), dist_mult=2.35, lens=45.0)
    _render("FamilyLineup_SateMalam.png")

    # 4. Wok Api Malam family lineup: Rack | Stove | Sauce
    _reset()
    o1 = _import_glb("NMT_WokApiMalam_Rack", loc=(-6.0, 0, 0))
    o2 = _import_glb("NMT_WokApiMalam_Stove", loc=(0.2, 0, 0))
    o3 = _import_glb("NMT_WokApiMalam_Sauce", loc=(5.8, 0, 0))
    _setup_cam_and_lights(o1 + o2 + o3, (-0.28, -1.0, 0.34), dist_mult=2.35, lens=45.0)
    _render("FamilyLineup_WokApiMalam.png")

    # 5. Kedai Boba family lineup: Pot | Dispenser | Topping
    _reset()
    o1 = _import_glb("NMT_KedaiBoba_Pot", loc=(-5.0, 0, 0))
    o2 = _import_glb("NMT_KedaiBoba_Dispenser", loc=(0.0, 0, 0))
    o3 = _import_glb("NMT_KedaiBoba_Topping", loc=(5.2, 0, 0))
    _setup_cam_and_lights(o1 + o2 + o3, (-0.28, -1.0, 0.36), dist_mult=2.35, lens=45.0)
    _render("FamilyLineup_KedaiBoba.png")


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


def run_fbx_audit():
    summary = {}
    for name in ASSETS_4A:
        fbx = os.path.join(EXPORT_DIR, f"{name}.fbx")
        info = parse_fbx(fbx)
        glb = os.path.join(GLB_DIR, f"{name}.glb")
        info["glb_bytes"] = os.path.getsize(glb) if os.path.exists(glb) else 0
        summary[name] = info
        print(f"FBX {name:24s} | ver={info['ver']} USF={info['usf']} vids={info['embedded_videos']} sub={len(info['geoms'])} sizes={[g['size'] for g in info['geoms']]} min={[g['min'] for g in info['geoms']]} bytes={info['bytes']}")
    out = os.path.join(EXPORT_DIR, "gelombang4a_fbx_audit.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("WROTE:", out)


def main():
    render_specials()
    run_fbx_audit()


if __name__ == "__main__":
    main()

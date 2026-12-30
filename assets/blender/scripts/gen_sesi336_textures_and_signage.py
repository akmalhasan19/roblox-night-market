"""Generate Sesi 33.6 textures (2 new striped canopy colors + optional muted Semak)
and 5 crisp 1024x256 stall marquee signage PNGs (Fredoka-Bold) for the SW L-shaped bazaar.
Zero reference to old atlas 125391751330213.
"""
from __future__ import annotations

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TEX_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\textures\sesi336"
SIGN_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_s336"
os.makedirs(TEX_DIR, exist_ok=True)
os.makedirs(SIGN_DIR, exist_ok=True)


def hex_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=np.float32)


def tileable_noise(size: int, freq: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    grid = rng.random((freq, freq), dtype=np.float32)
    yy, xx = np.mgrid[0:size, 0:size]
    u = xx * (freq / size)
    v = yy * (freq / size)
    x0 = np.floor(u).astype(np.int32) % freq
    y0 = np.floor(v).astype(np.int32) % freq
    x1 = (x0 + 1) % freq
    y1 = (y0 + 1) % freq
    fx = u - np.floor(u)
    fy = v - np.floor(v)
    sx = fx * fx * (3.0 - 2.0 * fx)
    sy = fy * fy * (3.0 - 2.0 * fy)
    nx0 = grid[y0, x0] * (1.0 - sx) + grid[y0, x1] * sx
    nx1 = grid[y1, x0] * (1.0 - sx) + grid[y1, x1] * sx
    return nx0 * (1.0 - sy) + nx1 * sy


def fbm_tileable(size: int, octaves: list[tuple[int, float]], seed: int) -> np.ndarray:
    acc = np.zeros((size, size), dtype=np.float32)
    wt = 0.0
    for i, (freq, amp) in enumerate(octaves):
        acc += tileable_noise(size, freq, seed + i * 37) * amp
        wt += amp
    return acc / max(wt, 1e-6)


def save_rgb(arr: np.ndarray, path: str) -> None:
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB").save(path, optimize=True)


def build_new_canopy_stripes(size: int = 512) -> None:
    """2 new woven canvas striped awning textures matching Sesi 33 Merah/Kuning/Biru."""
    variants = [
        ("NMT_Kanopi_Stripe_Oranye.png", "#C85A26", "#F2E2C4", "#9E3E18"),  # oranye hangat-krem
        ("NMT_Kanopi_Stripe_Hijau.png",  "#3B663D", "#EFE4CC", "#2A4D2C"),  # hijau pasar malam-krem
    ]
    yy, xx = np.mgrid[0:size, 0:size]
    u = xx / size
    weave = (np.sin(xx * math.pi * 0.5) * 0.5 + 0.5) * 0.04 + (np.sin(yy * math.pi * 0.5) * 0.5 + 0.5) * 0.04
    soft = fbm_tileable(size, [(8, 0.6), (24, 0.4)], seed=3361)

    for fname, c_main, c_cream, c_pin in variants:
        cm = hex_rgb(c_main)
        cc = hex_rgb(c_cream)
        cp = hex_rgb(c_pin)
        stripe_pos = (u * 8.0) % 2.0
        col = np.where(stripe_pos[..., None] < 1.0, cm, cc)
        edge_a = np.abs(stripe_pos - 1.0) < 0.045
        edge_b = np.minimum(stripe_pos, 2.0 - stripe_pos) < 0.045
        col = np.where((edge_a | edge_b)[..., None], cp, col)
        col *= (0.93 + weave[..., None] + (soft[..., None] - 0.5) * 0.08)
        save_rgb(col, os.path.join(TEX_DIR, fname))


def tone_down_semak_texture() -> bool:
    """Optionally create a slightly calmer, deeper olive-green version of SemakOrganik_Daun atlas."""
    src = r"C:\Users\yourlilsan\roblox-night-market\assets\blender\exports\textures\NMT_Env_SemakOrganik_Daun_color.png"
    if not os.path.exists(src):
        # Try alternate filename
        tex_root = r"C:\Users\yourlilsan\roblox-night-market\assets\blender\exports\textures"
        for fn in os.listdir(tex_root) if os.path.isdir(tex_root) else []:
            if "SemakOrganik" in fn and "Daun" in fn and fn.lower().endswith(".png"):
                src = os.path.join(tex_root, fn)
                break
    if not os.path.exists(src):
        print(f"[SKIP] SemakOrganik Daun texture not found on disk: {src}")
        return False

    im = Image.open(src).convert("RGB")
    arr = np.asarray(im, dtype=np.float32)
    # Desaturate ~22% and lower luminance ~24% so bushes harmonize warmly with night lighting
    luma = (0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2])[..., None]
    arr = luma + (arr - luma) * 0.78
    arr *= np.array([0.82, 0.74, 0.76], dtype=np.float32)  # calm lime tint -> muted night olive
    out = os.path.join(TEX_DIR, "NMT_SemakOrganik_Daun_Muted.png")
    save_rgb(arr, out)
    print(f"[OK] Saved muted Semak texture: {src} -> {out}")
    return True


def load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = [
        r"C:\Users\yourlilsan\.gemini\config\skills\roblox-ui\references\fonts\Fredoka-Bold.ttf" if bold else r"C:\Users\yourlilsan\.gemini\config\skills\roblox-ui\references\fonts\Fredoka-SemiBold.ttf",
        r"C:\Users\yourlilsan\.agents\skills\roblox-ui\references\fonts\Fredoka-Bold.ttf" if bold else r"C:\Users\yourlilsan\.agents\skills\roblox-ui\references\fonts\Fredoka-SemiBold.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_stall_marquee(
    fname: str,
    title: str,
    subtitle: str,
    bg_outer: tuple[int, int, int],
    bg_mid: tuple[int, int, int],
    bg_inner: tuple[int, int, int],
    accent: tuple[int, int, int],
) -> None:
    """1024x256 warm lit marquee sign matching Sesi 33 stall marquees."""
    w, h = 1024, 256
    im = Image.new("RGB", (w, h), bg_outer)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=24, fill=bg_outer, outline=(0x24, 0x15, 0x0E), width=8)
    d.rounded_rectangle([18, 18, w - 19, h - 19], radius=18, fill=bg_mid, outline=accent, width=7)
    d.rounded_rectangle([40, 40, w - 41, h - 41], radius=12, fill=bg_inner, outline=(0xF5, 0xE6, 0xC8), width=4)

    for bx in range(52, w - 42, 54):
        for by in (29, h - 29):
            d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(0xFF, 0xE8, 0xA8), outline=accent, width=2)
    for by in (78, 128, 178):
        for bx in (29, w - 29):
            d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(0xFF, 0xE8, 0xA8), outline=accent, width=2)

    f_size = 86 if len(title) <= 10 else (76 if len(title) <= 13 else 68)
    f_main = load_font(f_size, bold=True)
    f_sub = load_font(26, bold=True)

    bb = d.textbbox((0, 0), title, font=f_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = (w - tw) // 2 - bb[0]
    ty = 60 - bb[1] + max(0, (88 - th) // 3)
    d.text((tx + 4, ty + 5), title, font=f_main, fill=(0x1C, 0x0E, 0x08))
    d.text((tx, ty), title, font=f_main, fill=(0xFF, 0xED, 0xC2), stroke_width=4, stroke_fill=(0x4A, 0x22, 0x0D))

    d.line([(165, 168), (w - 165, 168)], fill=accent, width=3)
    sbb = d.textbbox((0, 0), subtitle, font=f_sub)
    stx = (w - (sbb[2] - sbb[0])) // 2 - sbb[0]
    d.text((stx + 2, 180), subtitle, font=f_sub, fill=(0x1E, 0x0F, 0x09))
    d.text((stx, 178), subtitle, font=f_sub, fill=(0xF5, 0xE6, 0xC8))

    for cx in (84, w - 84):
        d.polygon([(cx, 108), (cx + 18, 128), (cx, 148), (cx - 18, 128)], fill=accent, outline=(0xFF, 0xEF, 0xC4))

    im.save(os.path.join(SIGN_DIR, fname), optimize=True)


def main() -> None:
    build_new_canopy_stripes(512)
    tone_down_semak_texture()

    stalls = [
        (
            "NMT_Sign_MartabakManis.png",
            "MARTABAK MANIS",
            "COKLAT KEJU  •  KACANG  •  PISANG",
            (0x3D, 0x1A, 0x14), (0x9E, 0x2E, 0x22), (0x4B, 0x22, 0x18), (0xF2, 0xB3, 0x3D),
        ),
        (
            "NMT_Sign_KerakTelor.png",
            "KERAK TELOR",
            "TELOR BEBEK  •  EBI  •  SERUNDENG",
            (0x3E, 0x26, 0x12), (0xAD, 0x6A, 0x1E), (0x47, 0x2D, 0x16), (0xFF, 0xD9, 0x8A),
        ),
        (
            "NMT_Sign_BaksoMalam.png",
            "BAKSO MALAM",
            "URAT  •  HALUS  •  KUAH KALDU",
            (0x19, 0x2B, 0x3F), (0x2B, 0x5C, 0x8A), (0x1F, 0x37, 0x50), (0xF2, 0xB3, 0x3D),
        ),
        (
            "NMT_Sign_WedangRonde.png",
            "WEDANG RONDE",
            "JAHE HANGAT  •  RONDE  •  KACANG",
            (0x40, 0x1F, 0x12), (0xB0, 0x4E, 0x20), (0x4A, 0x24, 0x15), (0xFF, 0xD9, 0x8A),
        ),
        (
            "NMT_Sign_EsTeler.png",
            "ES TELER",
            "ALPUKAT  •  NANGKA  •  KELAPA",
            (0x1A, 0x33, 0x20), (0x2F, 0x63, 0x3A), (0x1F, 0x3E, 0x26), (0xF2, 0xB3, 0x3D),
        ),
    ]
    for args in stalls:
        build_stall_marquee(*args)

    print("[OK] Generated Sesi 33.6 textures in:", TEX_DIR)
    print("[OK] Generated Sesi 33.6 marquee signs in:", SIGN_DIR)


if __name__ == "__main__":
    main()

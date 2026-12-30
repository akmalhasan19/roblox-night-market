"""Generate Sesi 33 textures & 2D signage PNGs for Night Market Tycoon.

1. Refreshed NMT_PavingBataHangat (smaller natural brick scale, muted warm terracotta-brown, matte roughness)
   + refreshed NMT_RumputMalam (richer soft dark festival grass).
2. 3 Kanopi striped fabric textures (Merah-Oranye-Krem, Kuning-Krem, Biru-Krem).
3. 3 Stall marquee signs (SATE MALAM, WOK API MALAM, KEDAI BOBA) in Fredoka-Bold + warm marquee bulbs.
Zero reference to old atlas 125391751330213.
"""
from __future__ import annotations

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TEX_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\textures\sesi33"
SIGN_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_s33"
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


def height_to_normal(height: np.ndarray, strength: float = 2.6) -> np.ndarray:
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * strength
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * strength
    nx, ny, nz = -dx, dy, np.ones_like(height)
    inv = 1.0 / np.sqrt(nx * nx + ny * ny + nz * nz + 1e-8)
    rgb = np.stack([(nx * inv) * 0.5 + 0.5, (ny * inv) * 0.5 + 0.5, (nz * inv) * 0.5 + 0.5], axis=-1)
    return np.clip(rgb * 255.0, 0, 255).astype(np.uint8)


def save_rgb(arr: np.ndarray, path: str) -> None:
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB").save(path, optimize=True)


def save_gray(arr01: np.ndarray, path: str) -> None:
    Image.fromarray(np.clip(arr01 * 255.0, 0, 255).astype(np.uint8), mode="L").save(path, optimize=True)


def build_paving_bata_s33(size: int = 512) -> None:
    """Finer, calmer, matte terracotta-stone paving matching Gambar 2 warm evening realism."""
    rows, cols = 14, 7  # smaller bricks! Paired with StudsPerTile = 7.5 -> ~1.07 x 0.54 stud brick
    mortar = 0.065
    rng = np.random.default_rng(331)
    brick_var = rng.uniform(-0.08, 0.08, (rows, cols))
    brick_hue = rng.uniform(0.0, 1.0, (rows, cols))

    yy, xx = np.mgrid[0:size, 0:size]
    u, v = xx / size, yy / size

    rf = v * rows
    ri = np.floor(rf).astype(np.int32) % rows
    rv = rf - np.floor(rf)

    shift = (ri % 2) * 0.5
    cf = (u * cols + shift) % cols
    ci = np.floor(cf).astype(np.int32) % cols
    cv = cf - np.floor(cf)

    du = np.minimum(cv, 1.0 - cv)
    dv = np.minimum(rv, 1.0 - rv)
    bevel_u = np.clip((du - mortar * 0.45) / 0.05, 0.0, 1.0)
    bevel_v = np.clip((dv - mortar * 0.85) / 0.08, 0.0, 1.0)
    mask = bevel_u * bevel_v

    n_fine = fbm_tileable(size, [(24, 0.45), (48, 0.35), (96, 0.20)], seed=31)
    n_macro = fbm_tileable(size, [(4, 0.55), (8, 0.45)], seed=47)

    # Calmer, desaturated warm brown-terracotta stone (NOT bright saturated orange!)
    stone_a = hex_rgb("#6E5947")  # muted warm taupe-terracotta
    stone_b = hex_rgb("#5A493B")  # deeper warm earth brown
    stone_c = hex_rgb("#7A5E4B")  # faint warm clay highlight
    mortar_col = hex_rgb("#2F2925")

    t = brick_hue[ri, ci][..., None]
    col = stone_a * (1.0 - t) + stone_b * t
    warm_patch = np.clip((n_macro - 0.52) * 2.0, 0.0, 1.0)[..., None]
    col = col * (1.0 - warm_patch * 0.35) + stone_c * (warm_patch * 0.35)
    col *= (1.0 + brick_var[ri, ci][..., None])
    col *= (0.87 + 0.22 * n_fine[..., None]) * (0.93 + 0.12 * n_macro[..., None])
    col += (mask[..., None] - 0.5) * 9.0
    final = mortar_col * (1.0 - mask[..., None]) + col * mask[..., None]

    height = mask * (0.72 + 0.22 * n_fine + 0.06 * n_macro)
    rough = 0.94 - 0.12 * mask + 0.05 * n_fine  # very matte natural stone!

    save_rgb(final, os.path.join(TEX_DIR, "NMT_PavingBataS33_color.png"))
    save_rgb(height_to_normal(height, strength=3.4), os.path.join(TEX_DIR, "NMT_PavingBataS33_normal.png"))
    save_gray(np.clip(rough, 0.78, 0.97), os.path.join(TEX_DIR, "NMT_PavingBataS33_roughness.png"))


def build_rumput_malam_s33(size: int = 512) -> None:
    """Softer, slightly warmer muted lawn grass blending gently with evening night lights."""
    n1 = fbm_tileable(size, [(4, 0.5), (8, 0.3), (16, 0.2)], seed=51)
    n2 = fbm_tileable(size, [(24, 0.4), (48, 0.35), (96, 0.25)], seed=63)
    n_blade = tileable_noise(size, 128, seed=71)

    dark_g = hex_rgb("#2C3E24")
    mid_g = hex_rgb("#3F5B31")
    tip_g = hex_rgb("#5A763D")
    col = dark_g * (1.0 - n1[..., None]) + mid_g * n1[..., None]
    tuft = np.clip((n2 * 0.65 + n_blade * 0.35 - 0.40) * 1.5, 0.0, 1.0)
    col = col * (1.0 - tuft[..., None] * 0.42) + tip_g * (tuft[..., None] * 0.42)

    height = 0.4 * n1 + 0.45 * n2 + 0.15 * n_blade
    rough = 0.90 - 0.08 * tuft + 0.05 * n2

    save_rgb(col, os.path.join(TEX_DIR, "NMT_RumputS33_color.png"))
    save_rgb(height_to_normal(height, strength=1.8), os.path.join(TEX_DIR, "NMT_RumputS33_normal.png"))
    save_gray(np.clip(rough, 0.80, 0.97), os.path.join(TEX_DIR, "NMT_RumputS33_roughness.png"))


def build_canopy_stripes(size: int = 512) -> None:
    """3 woven canvas striped awning textures (zero swirls, crisp periodic stripes)."""
    variants = [
        ("NMT_Kanopi_Stripe_Merah.png",  "#D43D32", "#F2E2C4", "#E67A35"),  # merah-oranye-krem
        ("NMT_Kanopi_Stripe_Kuning.png", "#E0A42E", "#F4E7CC", "#C97D28"),  # kuning-emas-krem
        ("NMT_Kanopi_Stripe_Biru.png",   "#2E6799", "#F0E6D2", "#4785B8"),  # biru-festival-krem
    ]
    yy, xx = np.mgrid[0:size, 0:size]
    u = xx / size
    v = yy / size
    weave = (np.sin(xx * math.pi * 0.5) * 0.5 + 0.5) * 0.04 + (np.sin(yy * math.pi * 0.5) * 0.5 + 0.5) * 0.04
    soft = fbm_tileable(size, [(8, 0.6), (24, 0.4)], seed=99)

    for fname, c_main, c_cream, c_pin in variants:
        cm = hex_rgb(c_main)
        cc = hex_rgb(c_cream)
        cp = hex_rgb(c_pin)
        # 8 stripes across width (4 main + 4 cream) with delicate accent pinstripe border
        stripe_pos = (u * 8.0) % 2.0
        col = np.where(stripe_pos[..., None] < 1.0, cm, cc)
        # Thin accent edge between stripes
        edge_a = np.abs(stripe_pos - 1.0) < 0.045
        edge_b = np.minimum(stripe_pos, 2.0 - stripe_pos) < 0.045
        col = np.where((edge_a | edge_b)[..., None], cp, col)
        # Subtle woven canvas texture + gentle darkening toward upper/front seam
        col *= (0.93 + weave[..., None] + (soft[..., None] - 0.5) * 0.08)
        save_rgb(col, os.path.join(TEX_DIR, fname))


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


def build_stall_marquee(fname: str, title: str, subtitle: str, bg_outer: tuple, bg_mid: tuple, bg_inner: tuple, accent: tuple) -> None:
    """1024x256 warm lit marquee stall sign matching Gambar 2."""
    w, h = 1024, 256
    im = Image.new("RGB", (w, h), bg_outer)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=24, fill=bg_outer, outline=(0x24, 0x15, 0x0E), width=8)
    d.rounded_rectangle([18, 18, w - 19, h - 19], radius=18, fill=bg_mid, outline=accent, width=7)
    d.rounded_rectangle([40, 40, w - 41, h - 41], radius=12, fill=bg_inner, outline=(0xF5, 0xE6, 0xC8), width=4)

    # Marquee bulbs all around rim
    for bx in range(52, w - 42, 54):
        for by in (29, h - 29):
            d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(0xFF, 0xE8, 0xA8), outline=accent, width=2)
    for by in (78, 128, 178):
        for bx in (29, w - 29):
            d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(0xFF, 0xE8, 0xA8), outline=accent, width=2)

    # Title + subtitle
    f_main = load_font(86 if len(title) <= 12 else 74, bold=True)
    f_sub = load_font(26, bold=True)

    bb = d.textbbox((0, 0), title, font=f_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = (w - tw) // 2 - bb[0]
    ty = 56 - bb[1]
    d.text((tx + 4, ty + 5), title, font=f_main, fill=(0x1C, 0x0E, 0x08))
    d.text((tx, ty), title, font=f_main, fill=(0xFF, 0xED, 0xC2), stroke_width=4, stroke_fill=(0x4A, 0x22, 0x0D))

    # Accent divider + tagline
    d.line([(180, 168), (w - 180, 168)], fill=accent, width=3)
    sbb = d.textbbox((0, 0), subtitle, font=f_sub)
    stx = (w - (sbb[2] - sbb[0])) // 2 - sbb[0]
    d.text((stx + 2, 180), subtitle, font=f_sub, fill=(0x1E, 0x0F, 0x09))
    d.text((stx, 178), subtitle, font=f_sub, fill=(0xF5, 0xE6, 0xC8))

    # Side diamonds
    for cx in (88, w - 88):
        d.polygon([(cx, 108), (cx + 18, 128), (cx, 148), (cx - 18, 128)], fill=accent, outline=(0xFF, 0xEF, 0xC4))

    im.save(os.path.join(SIGN_DIR, fname), optimize=True)


def main() -> None:
    import math as _m
    globals()["math"] = _m
    build_paving_bata_s33(512)
    build_rumput_malam_s33(512)
    build_canopy_stripes(512)
    build_stall_marquee(
        "NMT_Sign_SateMalam.png",
        "SATE MALAM",
        "BAKAR ARANG  •  JAGUNG  •  ES LIMUN",
        bg_outer=(0x3D, 0x1A, 0x14),
        bg_mid=(0x9E, 0x2E, 0x22),
        bg_inner=(0x4B, 0x22, 0x18),
        accent=(0xF2, 0xB3, 0x3D),
    )
    build_stall_marquee(
        "NMT_Sign_WokApiMalam.png",
        "WOK API MALAM",
        "MIE GORENG  •  PANGSIT  •  NASI LAMPION",
        bg_outer=(0x3E, 0x26, 0x12),
        bg_mid=(0xAD, 0x6A, 0x1E),
        bg_inner=(0x47, 0x2D, 0x16),
        accent=(0xFF, 0xD9, 0x8A),
    )
    build_stall_marquee(
        "NMT_Sign_KedaiBoba.png",
        "KEDAI BOBA",
        "TEH SUSU  •  BERRY  •  ES SEGAR",
        bg_outer=(0x19, 0x2B, 0x3F),
        bg_mid=(0x2B, 0x5C, 0x8A),
        bg_inner=(0x1F, 0x37, 0x50),
        accent=(0xF2, 0xB3, 0x3D),
    )
    print("[OK] Generated Sesi 33 textures in:", TEX_DIR)
    print("[OK] Generated Sesi 33 stall marquee signs in:", SIGN_DIR)


if __name__ == "__main__":
    main()

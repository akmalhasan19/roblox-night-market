"""Generate seamless tileable PBR texture swatches (Color + Normal + Roughness)
and crisp 2D signage PNGs for Night Market Tycoon Wave 4B-2 (Master Plaza Festival).

Strictly derived from ReplicatedStorage/Shared/Palette (zero old atlas 125391751330213).
Uses toroidal periodic synthesis so edges tile with zero seams and zero swirls/pinwheels.
"""
from __future__ import annotations

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TEX_OUT = r"C:\Users\yourlilsan\roblox-night-market\assets\textures\plaza"
UI_OUT = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_4b2"
os.makedirs(TEX_OUT, exist_ok=True)
os.makedirs(UI_OUT, exist_ok=True)


def hex_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=np.float32)


# NMT Palette (source of truth: ReplicatedStorage/Shared/Palette)
WARM_CREAM = hex_rgb("#F5E6C8")
LANTERN_RED = hex_rgb("#E23B3B")
DARK_WOOD = hex_rgb("#5A4632")
GOLD = hex_rgb("#F2B33D")
LIGHT_WOOD = hex_rgb("#8A6F4D")
CHARCOAL = hex_rgb("#2E2A26")
WARM_ASPHALT = hex_rgb("#3B3835")
BULB_LIGHT = hex_rgb("#FFD98A")
PLANT_GREEN = hex_rgb("#4E7A3A")


def tileable_noise(size: int, freq: int, seed: int) -> np.ndarray:
    """Periodic smooth value noise on a torus [0, 1]."""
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
    n00 = grid[y0, x0]
    n10 = grid[y0, x1]
    n01 = grid[y1, x0]
    n11 = grid[y1, x1]
    nx0 = n00 * (1.0 - sx) + n10 * sx
    nx1 = n01 * (1.0 - sx) + n11 * sx
    return nx0 * (1.0 - sy) + nx1 * sy


def fbm_tileable(size: int, octaves: list[tuple[int, float]], seed: int) -> np.ndarray:
    acc = np.zeros((size, size), dtype=np.float32)
    wt = 0.0
    for i, (freq, amp) in enumerate(octaves):
        acc += tileable_noise(size, freq, seed + i * 31) * amp
        wt += amp
    return acc / max(wt, 1e-6)


def height_to_normal(height: np.ndarray, strength: float = 2.0) -> np.ndarray:
    """Periodic central-difference tangent-space normal map (OpenGL +Y up / Roblox compatible)."""
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * strength
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * strength
    nx = -dx
    ny = dy
    nz = np.ones_like(height)
    inv_len = 1.0 / np.sqrt(nx * nx + ny * ny + nz * nz + 1e-8)
    rgb = np.stack([(nx * inv_len) * 0.5 + 0.5, (ny * inv_len) * 0.5 + 0.5, (nz * inv_len) * 0.5 + 0.5], axis=-1)
    return np.clip(rgb * 255.0, 0, 255).astype(np.uint8)


def save_rgb(arr: np.ndarray, path: str) -> None:
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB").save(path, optimize=True)


def save_gray(arr01: np.ndarray, path: str) -> None:
    Image.fromarray(np.clip(arr01 * 255.0, 0, 255).astype(np.uint8), mode="L").save(path, optimize=True)


def build_paving_bata(size: int = 512) -> None:
    """Warm terracotta-brown running-bond interlocking paving stones."""
    rows, cols = 8, 4
    mortar = 0.055
    rng = np.random.default_rng(101)
    brick_var = rng.uniform(-0.10, 0.10, (rows, cols))
    brick_hue = rng.uniform(0.0, 1.0, (rows, cols))

    yy, xx = np.mgrid[0:size, 0:size]
    u = xx / size
    v = yy / size

    r_f = v * rows
    ri = np.floor(r_f).astype(np.int32) % rows
    rv = r_f - np.floor(r_f)

    shift = (ri % 2) * 0.5
    c_f = (u * cols + shift) % cols
    ci = np.floor(c_f).astype(np.int32) % cols
    cv = c_f - np.floor(c_f)

    # Edge distances inside each brick
    du = np.minimum(cv, 1.0 - cv)
    dv = np.minimum(rv, 1.0 - rv)
    bevel_u = np.clip((du - mortar * 0.5) / 0.055, 0.0, 1.0)
    bevel_v = np.clip((dv - mortar * 1.0) / 0.09, 0.0, 1.0)
    mask = bevel_u * bevel_v

    n_fine = fbm_tileable(size, [(16, 0.5), (32, 0.3), (64, 0.2)], seed=11)
    n_macro = fbm_tileable(size, [(4, 0.6), (8, 0.4)], seed=23)

    # Palette-derived colors: warm brown paving (#8A6F4D <-> #5A4632 <-> warm red tint)
    base_a = LIGHT_WOOD * 0.85 + LANTERN_RED * 0.15  # warm terracotta brown
    base_b = LIGHT_WOOD * 0.62 + DARK_WOOD * 0.38
    mortar_col = CHARCOAL * 0.68 + DARK_WOOD * 0.32

    t_brick = brick_hue[ri, ci][..., None]
    col = base_a * (1.0 - t_brick) + base_b * t_brick
    col *= (1.0 + brick_var[ri, ci][..., None])
    col *= (0.86 + 0.24 * n_fine[..., None]) * (0.92 + 0.14 * n_macro[..., None])
    # Highlight slightly near brick centers
    col += (mask[..., None] - 0.5) * 14.0
    final = mortar_col * (1.0 - mask[..., None]) + col * mask[..., None]

    height = mask * (0.72 + 0.22 * n_fine + 0.06 * n_macro)
    rough = 0.88 - 0.18 * mask + 0.08 * n_fine

    save_rgb(final, os.path.join(TEX_OUT, "NMT_PavingBata_color.png"))
    save_rgb(height_to_normal(height, strength=4.2), os.path.join(TEX_OUT, "NMT_PavingBata_normal.png"))
    save_gray(np.clip(rough, 0.55, 0.96), os.path.join(TEX_OUT, "NMT_PavingBata_roughness.png"))


def build_rumput_malam(size: int = 512) -> None:
    """Muted lush olive-green lawn grass derived from PlantGreen (#4E7A3A) & Charcoal."""
    n1 = fbm_tileable(size, [(4, 0.5), (8, 0.3), (16, 0.2)], seed=41)
    n2 = fbm_tileable(size, [(24, 0.4), (48, 0.35), (96, 0.25)], seed=47)
    n_blade = tileable_noise(size, 128, seed=53)

    dark_grass = PLANT_GREEN * 0.56 + CHARCOAL * 0.44
    mid_grass = PLANT_GREEN * 0.88 + DARK_WOOD * 0.12
    tip_grass = PLANT_GREEN * 0.80 + GOLD * 0.14 + WARM_CREAM * 0.06

    col = dark_grass * (1.0 - n1[..., None]) + mid_grass * n1[..., None]
    tuft = np.clip((n2 * 0.7 + n_blade * 0.3 - 0.38) * 1.65, 0.0, 1.0)
    col = col * (1.0 - tuft[..., None] * 0.48) + tip_grass * (tuft[..., None] * 0.48)

    height = 0.4 * n1 + 0.45 * n2 + 0.15 * n_blade
    rough = 0.86 - 0.10 * tuft + 0.06 * n2

    save_rgb(col, os.path.join(TEX_OUT, "NMT_RumputMalam_color.png"))
    save_rgb(height_to_normal(height, strength=2.2), os.path.join(TEX_OUT, "NMT_RumputMalam_normal.png"))
    save_gray(np.clip(rough, 0.72, 0.96), os.path.join(TEX_OUT, "NMT_RumputMalam_roughness.png"))


def build_aspal_hangat(size: int = 512) -> None:
    """Warm dark charcoal asphalt road texture derived from WarmAsphalt (#3B3835)."""
    n_mac = fbm_tileable(size, [(4, 0.6), (8, 0.4)], seed=61)
    n_grit = fbm_tileable(size, [(32, 0.35), (64, 0.35), (128, 0.30)], seed=67)
    rng = np.random.default_rng(73)
    speck = rng.normal(0.0, 0.04, (size, size)).astype(np.float32)

    base = WARM_ASPHALT * 0.72 + CHARCOAL * 0.28
    light_agg = WARM_ASPHALT * 0.88 + WARM_CREAM * 0.12
    col = base * (0.88 + 0.22 * n_mac[..., None]) + (light_agg - base) * np.clip((n_grit - 0.42) * 1.4, 0.0, 1.0)[..., None]
    col += speck[..., None] * 255.0

    height = 0.35 * n_mac + 0.45 * n_grit + 0.2 * np.clip(speck * 5.0 + 0.5, 0.0, 1.0)
    rough = 0.80 + 0.12 * n_grit - 0.05 * n_mac

    save_rgb(col, os.path.join(TEX_OUT, "NMT_AspalHangat_color.png"))
    save_rgb(height_to_normal(height, strength=1.8), os.path.join(TEX_OUT, "NMT_AspalHangat_normal.png"))
    save_gray(np.clip(rough, 0.68, 0.96), os.path.join(TEX_OUT, "NMT_AspalHangat_roughness.png"))


def build_bata_merah(size: int = 512) -> None:
    """Muted terracotta-brown brick wall for gate pillars & perimeter fence."""
    rows, cols = 10, 5
    mortar = 0.07
    rng = np.random.default_rng(83)
    var = rng.uniform(-0.10, 0.10, (rows, cols))
    hue = rng.uniform(0.0, 1.0, (rows, cols))

    yy, xx = np.mgrid[0:size, 0:size]
    u = xx / size
    v = yy / size
    rf = v * rows
    ri = np.floor(rf).astype(np.int32) % rows
    rv = rf - np.floor(rf)
    cf = (u * cols + (ri % 2) * 0.5) % cols
    ci = np.floor(cf).astype(np.int32) % cols
    cv = cf - np.floor(cf)

    du = np.minimum(cv, 1.0 - cv)
    dv = np.minimum(rv, 1.0 - rv)
    mask = np.clip((du - mortar * 0.4) / 0.04, 0.0, 1.0) * np.clip((dv - mortar * 0.9) / 0.08, 0.0, 1.0)

    n = fbm_tileable(size, [(16, 0.5), (32, 0.3), (64, 0.2)], seed=89)
    b1 = LANTERN_RED * 0.38 + DARK_WOOD * 0.42 + LIGHT_WOOD * 0.20
    b2 = DARK_WOOD * 0.62 + LANTERN_RED * 0.20 + LIGHT_WOOD * 0.18
    mortar_c = WARM_CREAM * 0.38 + WARM_ASPHALT * 0.62

    t = hue[ri, ci][..., None]
    col = (b1 * (1.0 - t) + b2 * t) * (1.0 + var[ri, ci][..., None]) * (0.88 + 0.22 * n[..., None])
    final = mortar_c * (1.0 - mask[..., None]) + col * mask[..., None]
    height = mask * (0.75 + 0.25 * n)
    rough = 0.90 - 0.14 * mask + 0.06 * n

    save_rgb(final, os.path.join(TEX_OUT, "NMT_BataMerah_color.png"))
    save_rgb(height_to_normal(height, strength=4.5), os.path.join(TEX_OUT, "NMT_BataMerah_normal.png"))
    save_gray(np.clip(rough, 0.65, 0.96), os.path.join(TEX_OUT, "NMT_BataMerah_roughness.png"))


# ---------------------------------------------------------------------------
# 2D Signage Generator (roblox-ui standard: high contrast, warm NMT palette)
# ---------------------------------------------------------------------------
def load_font(size: int, bold: bool = True, serif: bool = False) -> ImageFont.FreeTypeFont:
    candidates = []
    if serif:
        candidates = [
            r"C:\Windows\Fonts\georgiab.ttf" if bold else r"C:\Windows\Fonts\georgia.ttf",
            r"C:\Windows\Fonts\timesbd.ttf",
        ]
    candidates += [
        r"C:\Users\yourlilsan\.agents\skills\roblox-ui\references\fonts\Fredoka-Bold.ttf" if bold else r"C:\Users\yourlilsan\.agents\skills\roblox-ui\references\fonts\Fredoka-SemiBold.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_sign_gerbang() -> None:
    """1024x256 crisp festival arch banner: PASAR MALAM • FESTIVAL RIA."""
    w, h = 1024, 256
    im = Image.new("RGBA", (w, h), (0x4B, 0x26, 0x1B, 255))
    d = ImageDraw.Draw(im)

    # Subtle vertical wood-lacquer warmth gradient
    arr = np.array(im, dtype=np.float32)
    grad = np.linspace(1.12, 0.86, h, dtype=np.float32)[:, None, None]
    arr[:, :, :3] = np.clip(arr[:, :, :3] * grad, 0, 255)
    im = Image.fromarray(arr.astype(np.uint8), mode="RGBA")
    d = ImageDraw.Draw(im)

    # Layered festive borders (dark wood -> lantern red -> gold pinstripe -> warm bulbs)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=22, outline=(0x2E, 0x1C, 0x14, 255), width=10)
    d.rounded_rectangle([18, 18, w - 19, h - 19], radius=16, fill=(0x9A, 0x26, 0x20, 255), outline=(0xF2, 0xB3, 0x3D, 255), width=8)
    d.rounded_rectangle([34, 34, w - 35, h - 35], radius=12, fill=(0x4A, 0x27, 0x19, 255), outline=(0xF5, 0xE6, 0xC8, 255), width=4)

    # Marquee bulbs around border
    for bx in range(60, w - 50, 56):
        for by in (25, h - 25):
            d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(0xFF, 0xD9, 0x8A, 255), outline=(0xF2, 0xB3, 0x3D, 255), width=2)
    for by in (78, 128, 178):
        for bx in (25, w - 25):
            d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(0xFF, 0xD9, 0x8A, 255), outline=(0xF2, 0xB3, 0x3D, 255), width=2)

    # Main typography: PASAR MALAM • FESTIVAL RIA
    font_main = load_font(58, bold=True, serif=False)
    font_sub = load_font(26, bold=True, serif=False)
    text_main = "PASAR MALAM • FESTIVAL RIA"
    bb = d.textbbox((0, 0), text_main, font=font_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = (w - tw) // 2 - bb[0]
    ty = 72 - bb[1]
    # Hard warm shadow + gold stroke + cream fill
    d.text((tx + 4, ty + 5), text_main, font=font_main, fill=(0x2B, 0x14, 0x0E, 255))
    d.text((tx, ty), text_main, font=font_main, fill=(0xFF, 0xE8, 0xB0, 255), stroke_width=3, stroke_fill=(0x5A, 0x2E, 0x14, 255))

    # Decorative ribbon line & welcoming tagline
    d.line([(170, 168), (854, 168)], fill=(0xF2, 0xB3, 0x3D, 255), width=3)
    sub = "KULINER  •  MUSIK  •  WAHANA MALAM"
    sbb = d.textbbox((0, 0), sub, font=font_sub)
    stw = sbb[2] - sbb[0]
    stx = (w - stw) // 2 - sbb[0]
    d.text((stx + 2, 180), sub, font=font_sub, fill=(0x2B, 0x14, 0x0E, 255))
    d.text((stx, 178), sub, font=font_sub, fill=(0xF5, 0xE6, 0xC8, 255))

    # Save solid RGB PNG for clean Roblox Decal/Image upload
    im.convert("RGB").save(os.path.join(UI_OUT, "NMT_Sign_GerbangFestival.png"), optimize=True)


def build_sign_loket() -> None:
    """512x160 wooden plaque: TIKET / LOKET."""
    w, h = 512, 160
    im = Image.new("RGB", (w, h), (0x5A, 0x36, 0x22))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=14, fill=(0x8F, 0x2A, 0x22), outline=(0xF2, 0xB3, 0x3D), width=8)
    d.rounded_rectangle([20, 20, w - 21, h - 21], radius=8, fill=(0x4A, 0x2C, 0x1A), outline=(0xF5, 0xE6, 0xC8), width=3)

    # Small corner ticket diamonds
    for cx, cy in ((44, 80), (w - 44, 80)):
        d.polygon([(cx, cy - 12), (cx + 12, cy), (cx, cy + 12), (cx - 12, cy)], fill=(0xF2, 0xB3, 0x3D))

    font = load_font(48, bold=True)
    txt = "TIKET / LOKET"
    bb = d.textbbox((0, 0), txt, font=font)
    tx = (w - (bb[2] - bb[0])) // 2 - bb[0]
    ty = (h - (bb[3] - bb[1])) // 2 - bb[1] - 2
    d.text((tx + 3, ty + 4), txt, font=font, fill=(0x24, 0x12, 0x0B))
    d.text((tx, ty), txt, font=font, fill=(0xF5, 0xE6, 0xC8), stroke_width=2, stroke_fill=(0x3A, 0x20, 0x10))
    im.save(os.path.join(UI_OUT, "NMT_Sign_LoketTiket.png"), optimize=True)


def build_sign_papan_menu() -> None:
    """512x768 chalkboard menu poster featuring REAL Night Market Tycoon game menus."""
    w, h = 512, 768
    # Dark slate-green chalkboard derived from PlantGreen + Charcoal
    im = Image.new("RGB", (w, h), (0x2A, 0x33, 0x27))
    d = ImageDraw.Draw(im)

    # Wooden frame around board
    d.rectangle([0, 0, w - 1, h - 1], outline=(0x5A, 0x46, 0x32), width=26)
    d.rectangle([26, 26, w - 27, h - 27], outline=(0xF2, 0xB3, 0x3D), width=5)
    d.rectangle([38, 38, w - 39, h - 39], outline=(0xF5, 0xE6, 0xC8), width=2)

    # Faint chalk smudge noise for tactile realism
    arr = np.array(im, dtype=np.float32)
    rng = np.random.default_rng(77)
    dust = rng.normal(0, 4.5, (h, w, 1)).astype(np.float32)
    arr[38:h - 38, 38:w - 38] = np.clip(arr[38:h - 38, 38:w - 38] + dust[38:h - 38, 38:w - 38], 0, 255)
    im = Image.fromarray(arr.astype(np.uint8), mode="RGB")
    d = ImageDraw.Draw(im)

    f_title = load_font(54, bold=True)
    f_sub = load_font(26, bold=True)
    f_item = load_font(30, bold=True)
    f_price = load_font(28, bold=True)
    f_foot = load_font(22, bold=False)

    # Header banner
    d.rounded_rectangle([64, 58, w - 64, 152], radius=12, fill=(0x9A, 0x2A, 0x24), outline=(0xF2, 0xB3, 0x3D), width=4)
    title = "MENU MALAM"
    bb = d.textbbox((0, 0), title, font=f_title)
    d.text(((w - (bb[2] - bb[0])) // 2 - bb[0], 72 - bb[1]), title, font=f_title, fill=(0xFF, 0xE8, 0xB0))

    items = [
        ("SATE MALAM", None),
        ("Sate Ayam", "20 Koin"),
        ("Sate Kambing", "35 Koin"),
        ("Jagung Bakar", "50 Koin"),
        ("Es Limun", "12 Koin"),
        ("WOK & BOBA", None),
        ("Mie Goreng Wok", "30 Koin"),
        ("Pangsit Krispi", "26 Koin"),
        ("Teh Susu Boba", "44 Koin"),
        ("Teh Lampion Berry", "50 Koin"),
    ]
    y = 178
    for name, price in items:
        if price is None:
            d.line([(68, y + 8), (w - 68, y + 8)], fill=(0xF2, 0xB3, 0x3D), width=2)
            sbb = d.textbbox((0, 0), name, font=f_sub)
            d.text(((w - (sbb[2] - sbb[0])) // 2 - sbb[0], y + 14), name, font=f_sub, fill=(0xFF, 0xD9, 0x8A))
            y += 52
        else:
            d.text((68, y), name, font=f_item, fill=(0xF5, 0xE6, 0xC8))
            pbb = d.textbbox((0, 0), price, font=f_price)
            d.text((w - 68 - (pbb[2] - pbb[0]), y + 2), price, font=f_price, fill=(0xF2, 0xB3, 0x3D))
            d.line([(68, y + 40), (w - 68, y + 40)], fill=(0x5A, 0x62, 0x52), width=1)
            y += 50

    foot = "Buka Setiap Malam • Festival Ria"
    fbb = d.textbbox((0, 0), foot, font=f_foot)
    d.text(((w - (fbb[2] - fbb[0])) // 2 - fbb[0], h - 82), foot, font=f_foot, fill=(0xE8, 0xD6, 0xB4))
    im.save(os.path.join(UI_OUT, "NMT_Sign_PapanMenu.png"), optimize=True)


def main() -> None:
    build_paving_bata(512)
    build_rumput_malam(512)
    build_aspal_hangat(512)
    build_bata_merah(512)
    build_sign_gerbang()
    build_sign_loket()
    build_sign_papan_menu()
    print("[OK] Generated 4 PBR texture sets (color/normal/roughness) in:", TEX_OUT)
    print("[OK] Generated 3 crisp 2D signage PNGs in:", UI_OUT)


if __name__ == "__main__":
    main()

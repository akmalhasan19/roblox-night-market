"""Generate crisp 2D signage & stage backdrop PNGs for Night Market Tycoon Wave 4B-3
(Panggung, Backdrop Panggung, Bianglala) following `roblox-ui` design standards.

High contrast, FredokaOne bold typography, warm marquee bulb borders, zero swirls/pinwheels.
Outputs to: C:\\Users\\yourlilsan\\roblox-night-market\\assets\\ui\\signage_4b3\\
"""
from __future__ import annotations

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT_DIR = r"C:\Users\yourlilsan\roblox-night-market\assets\ui\signage_4b3"
os.makedirs(OUT_DIR, exist_ok=True)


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


def draw_marquee_frame(im: Image.Image, fill_outer, fill_mid, fill_inner, bulb_step=52, radius=24) -> ImageDraw.ImageDraw:
    w, h = im.size
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], radius=radius, fill=fill_outer, outline=(0x24, 0x16, 0x10), width=8)
    d.rounded_rectangle([18, 18, w - 19, h - 19], radius=max(8, radius - 6), fill=fill_mid, outline=(0xF2, 0xB3, 0x3D), width=7)
    d.rounded_rectangle([42, 42, w - 43, h - 43], radius=max(6, radius - 10), fill=fill_inner, outline=(0xF5, 0xE6, 0xC8), width=4)

    # Marquee bulbs around mid channel
    for bx in range(44, w - 36, bulb_step):
        for by in (30, h - 30):
            d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(0xFF, 0xE6, 0xA8), outline=(0xF2, 0xB3, 0x3D), width=2)
    for by in range(74, h - 64, 48):
        for bx in (30, w - 30):
            d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(0xFF, 0xE6, 0xA8), outline=(0xF2, 0xB3, 0x3D), width=2)
    return d


def draw_diamond(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, fill, outline=None) -> None:
    d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=fill, outline=outline)


def build_sign_panggung() -> str:
    """1024x256 warm brown-gold lacquer marquee banner: PANGGUNG."""
    w, h = 1024, 256
    im = Image.new("RGB", (w, h), (0x3D, 0x26, 0x18))
    d = draw_marquee_frame(
        im,
        fill_outer=(0x3B, 0x24, 0x16),
        fill_mid=(0x7B, 0x35, 0x1E),
        fill_inner=(0x4A, 0x2A, 0x18),
        bulb_step=52,
        radius=24,
    )

    # Subtle vertical lacquer gradient inside inner panel
    arr = np.array(im, dtype=np.float32)
    grad = np.linspace(1.16, 0.84, h - 92, dtype=np.float32)[:, None, None]
    arr[46:h - 46, 46:w - 46] = np.clip(arr[46:h - 46, 46:w - 46] * grad, 0, 255)
    im = Image.fromarray(arr.astype(np.uint8), mode="RGB")
    d = ImageDraw.Draw(im)

    # Accent diamonds flanking title (no swirls!)
    for dx, dy in ((135, 128), (w - 135, 128)):
        draw_diamond(d, dx, dy, 20, fill=(0xF2, 0xB3, 0x3D), outline=(0xFF, 0xEA, 0xB5))
        draw_diamond(d, dx, dy, 9, fill=(0xFF, 0xF2, 0xCC))
    for dx in (182, w - 182):
        draw_diamond(d, dx, 128, 10, fill=(0xFF, 0xD9, 0x8A))

    # Crisp headline: PANGGUNG
    f_main = load_font(104, bold=True)
    text = "PANGGUNG"
    bb = d.textbbox((0, 0), text, font=f_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = (w - tw) // 2 - bb[0]
    ty = (h - th) // 2 - bb[1] - 4
    d.text((tx + 5, ty + 6), text, font=f_main, fill=(0x1E, 0x0F, 0x09))
    d.text((tx, ty), text, font=f_main, fill=(0xFF, 0xEC, 0xB8), stroke_width=4, stroke_fill=(0x5E, 0x2F, 0x10))

    path = os.path.join(OUT_DIR, "NMT_Sign_Panggung.png")
    im.save(path, optimize=True)
    return path


def build_backdrop_panggung() -> str:
    """1024x384 rich warm festival concert backdrop with drawn terracotta curtains & soft spotlight wash."""
    w, h = 1024, 384
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = xx / float(w - 1)
    v = yy / float(h - 1)

    # Base deep warm plum-indigo velvet sky gradient
    top_col = np.array([44.0, 24.0, 62.0], dtype=np.float32)
    mid_col = np.array([86.0, 36.0, 74.0], dtype=np.float32)
    bot_col = np.array([28.0, 16.0, 28.0], dtype=np.float32)
    t_top = np.clip(v / 0.55, 0.0, 1.0)[..., None]
    t_bot = np.clip((v - 0.55) / 0.45, 0.0, 1.0)[..., None]
    rgb = top_col * (1.0 - t_top) + mid_col * t_top
    rgb = rgb * (1.0 - t_bot) + bot_col * t_bot

    # Warm radial stage glow behind center performers
    glow_c = np.exp(-(((u - 0.50) / 0.30) ** 2 + ((v - 0.58) / 0.36) ** 2))
    rgb += glow_c[..., None] * np.array([150.0, 96.0, 44.0], dtype=np.float32)

    # Soft diagonal concert spotlight wash cones (gold, magenta, cyan - straight beams, no swirls)
    def add_beam(x_top: float, x_bot: float, width_top: float, width_bot: float, color: tuple[float, float, float], strength: float):
        nonlocal rgb
        cx = x_top + (x_bot - x_top) * v
        half_w = width_top + (width_bot - width_top) * v
        dist = np.abs(u - cx) / np.maximum(half_w, 1e-4)
        mask = np.clip(1.0 - dist * dist, 0.0, 1.0) ** 1.7
        fade_v = (1.0 - 0.45 * v) * np.clip(v * 6.0, 0.0, 1.0)
        rgb += (mask * fade_v * strength)[..., None] * np.array(color, dtype=np.float32)

    add_beam(0.22, 0.42, 0.025, 0.14, (255.0, 210.0, 108.0), 0.72)  # warm gold left beam
    add_beam(0.78, 0.58, 0.025, 0.14, (105.0, 225.0, 255.0), 0.56)  # cyan right beam
    add_beam(0.38, 0.62, 0.022, 0.12, (245.0, 88.0, 175.0), 0.50)   # magenta cross beam
    add_beam(0.62, 0.36, 0.022, 0.12, (255.0, 165.0, 72.0), 0.45)   # amber cross beam

    # Warm bokeh dots across mid/upper center
    rng = np.random.default_rng(42)
    bokeh_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bokeh_layer)
    colors = [
        (255, 226, 148, 85),
        (255, 195, 100, 68),
        (255, 118, 190, 56),
        (110, 232, 255, 52),
    ]
    for _ in range(44):
        bx = int(rng.uniform(0.14, 0.86) * w)
        by = int(rng.uniform(0.12, 0.74) * h)
        br = int(rng.uniform(5, 20))
        col = colors[int(rng.integers(0, len(colors)))]
        bd.ellipse([bx - br, by - br, bx + br, by + br], fill=col)
    bokeh_layer = bokeh_layer.filter(ImageFilter.GaussianBlur(radius=3.5))

    # Pleated terracotta-red side curtains framing the backdrop edges
    pleat_left = np.sin(u * 68.0) * 0.5 + 0.5
    curtain_edge_l = 0.14 + 0.05 * np.cos(v * math.pi * 0.85)
    curtain_edge_r = 0.86 - 0.05 * np.cos(v * math.pi * 0.85)
    mask_l = np.clip((curtain_edge_l - u) / 0.014, 0.0, 1.0)
    mask_r = np.clip((u - curtain_edge_r) / 0.014, 0.0, 1.0)
    curtain_m = np.maximum(mask_l, mask_r)
    curtain_shade = 0.62 + 0.48 * pleat_left
    curtain_col = np.array([172.0, 44.0, 38.0], dtype=np.float32) * curtain_shade[..., None]
    rgb = rgb * (1.0 - curtain_m[..., None]) + curtain_col * curtain_m[..., None]

    # Top scalloped valance band
    valance_y = 0.105 + 0.025 * np.abs(np.sin(u * math.pi * 10.0))
    val_m = np.clip((valance_y - v) / 0.010, 0.0, 1.0)
    val_col = np.array([148.0, 34.0, 32.0], dtype=np.float32) * (0.72 + 0.30 * (np.sin(u * 90.0) * 0.5 + 0.5))[..., None]
    rgb = rgb * (1.0 - val_m[..., None]) + val_col * val_m[..., None]

    # Gold trim border right below valance
    trim_m = np.clip(1.0 - np.abs(v - valance_y) / 0.008, 0.0, 1.0)
    rgb = rgb * (1.0 - trim_m[..., None]) + np.array([242.0, 179.0, 61.0]) * trim_m[..., None]

    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")
    im = Image.alpha_composite(im, bokeh_layer)

    # Crisp glowing festival string lights arc across top center
    d = ImageDraw.Draw(im)
    pts = []
    for i in range(19):
        t = i / 18.0
        px = int(120 + (w - 240) * t)
        py = int(68 + 46 * (1.0 - ((t - 0.5) * 2.0) ** 2) * -1.0 + 46)
        # simple catenary sag downward
        py = int(58 + 52 * math.sin(t * math.pi))
        pts.append((px, py))
    d.line(pts, fill=(48, 30, 22, 230), width=3)
    for px, py in pts[1:-1]:
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 232, 160, 255))
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 250, 228, 255))

    # Subtle bottom dark rim frame + gold side tiebacks
    d.rectangle([0, h - 10, w, h], fill=(42, 22, 18, 255))
    d.rectangle([0, h - 14, w, h - 10], fill=(242, 179, 61, 255))

    # Subtle star emblem center-top
    f_sub = load_font(34, bold=True)
    sub = "FESTIVAL RIA • MALAM MUSIK"
    bb = d.textbbox((0, 0), sub, font=f_sub)
    stx = (w - (bb[2] - bb[0])) // 2 - bb[0]
    sty = 152 - bb[1]
    d.text((stx + 3, sty + 4), sub, font=f_sub, fill=(28, 12, 32, 220))
    d.text((stx, sty), sub, font=f_sub, fill=(255, 236, 184, 245), stroke_width=2, stroke_fill=(68, 24, 38, 230))

    path = os.path.join(OUT_DIR, "NMT_Backdrop_Panggung.png")
    im.convert("RGB").save(path, optimize=True)
    return path


def build_sign_bianglala() -> str:
    """1024x256 dark charcoal-terracotta marquee banner: BIANGLALA."""
    w, h = 1024, 256
    im = Image.new("RGB", (w, h), (0x2A, 0x20, 0x1D))
    d = draw_marquee_frame(
        im,
        fill_outer=(0x2B, 0x1F, 0x1B),
        fill_mid=(0x8F, 0x2F, 0x26),
        fill_inner=(0x2E, 0x23, 0x22),
        bulb_step=52,
        radius=24,
    )

    arr = np.array(im, dtype=np.float32)
    grad = np.linspace(1.18, 0.85, h - 92, dtype=np.float32)[:, None, None]
    arr[46:h - 46, 46:w - 46] = np.clip(arr[46:h - 46, 46:w - 46] * grad, 0, 255)
    im = Image.fromarray(arr.astype(np.uint8), mode="RGB")
    d = ImageDraw.Draw(im)

    # Colored carnival diamond dots flanking text (referencing wheel LED accents)
    left_cols = [(0xFF, 0x55, 0xB8), (0x4D, 0xE6, 0xFF), (0xF2, 0xB3, 0x3D)]
    for idx, col in enumerate(left_cols):
        draw_diamond(d, 108 + idx * 34, 128, 12 - idx * 1, fill=col, outline=(0xFF, 0xF5, 0xDE))
        draw_diamond(d, w - (108 + idx * 34), 128, 12 - idx * 1, fill=col, outline=(0xFF, 0xF5, 0xDE))

    f_main = load_font(96, bold=True)
    text = "BIANGLALA"
    bb = d.textbbox((0, 0), text, font=f_main)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = (w - tw) // 2 - bb[0]
    ty = (h - th) // 2 - bb[1] - 4
    d.text((tx + 5, ty + 6), text, font=f_main, fill=(0x14, 0x0B, 0x0A))
    d.text((tx, ty), text, font=f_main, fill=(0xFF, 0xEA, 0xB0), stroke_width=4, stroke_fill=(0x6B, 0x26, 0x1A))

    path = os.path.join(OUT_DIR, "NMT_Sign_Bianglala.png")
    im.save(path, optimize=True)
    return path


def main() -> None:
    paths = [
        build_sign_panggung(),
        build_backdrop_panggung(),
        build_sign_bianglala(),
    ]
    for p in paths:
        print(f"[OK] {p} ({os.path.getsize(p)} bytes)")


if __name__ == "__main__":
    main()

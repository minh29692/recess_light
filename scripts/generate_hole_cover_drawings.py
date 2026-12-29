#!/usr/bin/env python3
"""Generate to-scale 2D engineering drawings for the 58 mm PLA ceiling hole cover (#8-32 hidden screw).

Outputs three single-subject 2D drawings into asset/:
  - asset/hole_cover_cross_section.png  (Section A-A: installed diametral cross-section in 20 mm ceiling)
  - asset/hole_cover_screw_detail.png   (Detail B: reinforced 45° conical #8-32 screw well & flush plug)
  - asset/hole_cover_rear_plan.png      (Rear orthographic plan view + side-entry captive nut toggle bar)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ASSET_DIR = Path(__file__).resolve().parent.parent / "asset"

# --- Parametric dimensions (mm), synced with HOLE_COVER_DESIGN.md & scripts/hole_cover.py ---
D_HOLE = 58.0
R_HOLE = D_HOLE / 2.0               # 29.0
T_CEILING_NOM = 20.0                # 20.0 mm (2 cm) ceiling

# Hardware: #8-32 x 1-1/2" Round Head Square Drive Machine Screw + #8-32 Hex Nut
D_SCREW = 4.17
L_SCREW = 38.10                     # 1-1/2"
D_HEAD = 8.0                        # ASME max 7.85-8.2 mm round head
H_HEAD = 3.05                       # ASME max 3.05 mm
AF_NUT = 8.73
H_NUT = 3.18

# Part 1: Ceiling Faceplate
OD = 72.2
R_OD = OD / 2.0                     # 36.1 (7.1 mm radial overlap past Ø58.0 mm hole)
T_FACE = 1.6
FRONT_CHAMFER = 0.8                 # 0.8 mm x 45 deg front edge chamfer (flat back @ Z = 1.6)

D_COLLAR = 55.6
R_COLLAR_OUT = D_COLLAR / 2.0       # 27.8
T_COLLAR = 2.0
R_COLLAR_IN = R_COLLAR_OUT - T_COLLAR  # 25.8
H_COLLAR = 8.4
Z_COLLAR_TOP = T_FACE + H_COLLAR    # 10.0
COLLAR_CHAMFER = 1.0

# Reinforced Central Screw Boss (45 deg conical seat, NO horizontal bridge!)
D_BOSS_OUT = 20.0
R_BOSS_OUT = D_BOSS_OUT / 2.0       # 10.0
D_BOSS_IN = 12.0
R_BOSS_IN = D_BOSS_IN / 2.0         # 6.0
D_SCREW_CLR = 5.0
R_SCREW_CLR = D_SCREW_CLR / 2.0     # 2.5
Z_CONE_START = 5.0
Z_CONE_END = 8.5                    # #8-32 Ø8.0 head seats at Z = 7.0 mm!
Z_SEAT = 7.0
Z_BOSS_TOP = 10.5
T_RIB = 2.0
Z_RIB_TOP = 10.0                    # Full-height ribs tie boss top into collar & faceplate

# 4x Reinforced Peaked Anti-Rotation Guide Posts
POST_X_CENTER = 14.25
POST_LEN_X = 6.5
POST_Y_INNER = 8.8
POST_THICK_Y = 5.0
POST_BUTTRESS_Y = 19.2
Z_POST_TOP = 27.0
POST_PEAK_H = 2.5

# Part 2: Rear Toggle Bar (70 mm + side-entry captive #8-32 nut trap + 45 deg screw funnel)
L_BAR = 70.0
W_BAR = 16.0
H_BAR = 7.2
BULGE_X = 19.6
BULGE_Y = 20.4
AF_NUT_SLOT = 8.95
H_NUT_SLOT = 3.5
Z_NUT_BOT = 2.0
Z_NUT_TOP = Z_NUT_BOT + H_NUT_SLOT  # 5.5 (1.7 mm solid roof above!)
FUNNEL_DEPTH = 2.0
FUNNEL_R_BOT = R_SCREW_CLR + FUNNEL_DEPTH  # 4.5 (Ø9.0 mm entry mouth)

# Part 3: Flush Cosmetic Center Plug
D_PLUG = 11.8
R_PLUG = D_PLUG / 2.0               # 5.9
T_PLUG = 1.4
D_SKIRT = 11.6
R_SKIRT = D_SKIRT / 2.0             # 5.8
R_SKIRT_IN = 4.4
H_PLUG_TOTAL = 3.2                  # 0.75 mm clear of screw head bottom (Z = 3.95)


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def draw_arrow(draw, p1, p2, color=(30, 30, 30), width=3, head_len=14, head_w=6, both=True):
    draw.line([p1, p2], fill=color, width=width)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dy)
    if length < 1:
        return
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    pts2 = [
        p2,
        (p2[0] - head_len * ux + head_w * nx, p2[1] - head_len * uy + head_w * ny),
        (p2[0] - head_len * ux - head_w * nx, p2[1] - head_len * uy - head_w * ny),
    ]
    draw.polygon(pts2, fill=color)
    if both:
        pts1 = [
            p1,
            (p1[0] + head_len * ux + head_w * nx, p1[1] + head_len * uy + head_w * ny),
            (p1[0] + head_len * ux - head_w * nx, p1[1] + head_len * uy - head_w * ny),
        ]
        draw.polygon(pts1, fill=color)


def draw_dashed_line(draw, p1, p2, dash=14, gap=10, color=(120, 120, 120), width=2):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    ux, uy = dx / dist, dy / dist
    pos = 0.0
    while pos < dist:
        end = min(pos + dash, dist)
        draw.line(
            [(p1[0] + ux * pos, p1[1] + uy * pos), (p1[0] + ux * end, p1[1] + uy * end)],
            fill=color,
            width=width,
        )
        pos += dash + gap


def draw_dashed_circle(draw, cx, cy, r, seg_deg=4.5, gap_deg=3.5, color=(180, 90, 20), width=3):
    a = 0.0
    while a < 360.0:
        a1 = math.radians(a)
        a2 = math.radians(min(a + seg_deg, 360.0))
        pts = []
        for i in range(5):
            t = a1 + (a2 - a1) * i / 4
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        draw.line(pts, fill=color, width=width)
        a += seg_deg + gap_deg


def draw_dim_h(draw, x1, x2, y, y_ext1, y_ext2, text, font, color=(20, 90, 170), text_above=True, text_offset=10, text_dx=0):
    ext_col = (140, 165, 195)
    s1 = 10 if y > y_ext1 else -10
    s2 = 10 if y > y_ext2 else -10
    draw.line([(x1, y_ext1), (x1, y + s1)], fill=ext_col, width=2)
    draw.line([(x2, y_ext2), (x2, y + s2)], fill=ext_col, width=2)
    draw_arrow(draw, (x1, y), (x2, y), color=color, width=3, head_len=14, head_w=6, both=True)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (x1 + x2) / 2 - tw / 2 + text_dx
    ty = (y - th - text_offset) if text_above else (y + text_offset)
    draw.rectangle([tx - 6, ty - 2, tx + tw + 6, ty + th + 4], fill=(255, 255, 255))
    draw.text((tx, ty), text, fill=color, font=font)


def draw_dim_v(draw, y1, y2, x, x_ext1, x_ext2, text, font, color=(20, 90, 170), text_right=True, text_offset=12, text_dy=0):
    ext_col = (140, 165, 195)
    s1 = 10 if x > x_ext1 else -10
    s2 = 10 if x > x_ext2 else -10
    draw.line([(x_ext1, y1), (x + s1, y1)], fill=ext_col, width=2)
    draw.line([(x_ext2, y2), (x + s2, y2)], fill=ext_col, width=2)
    draw_arrow(draw, (x, y1), (x, y2), color=color, width=3, head_len=14, head_w=6, both=True)
    bbox = draw.multiline_textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (x + text_offset) if text_right else (x - tw - text_offset)
    ty = (y1 + y2) / 2 - th / 2 + text_dy
    draw.rectangle([tx - 5, ty - 2, tx + tw + 5, ty + th + 4], fill=(255, 255, 255))
    draw.multiline_text((tx, ty), text, fill=color, font=font)


def fill_hatched_polygon(base_img, pts, fill_color=(235, 238, 242), hatch_color=(175, 185, 198), outline=(30, 35, 42), spacing=14, angle_flip=False, outline_w=4):
    w, h = base_img.size
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    hatch_layer = Image.new("RGB", (w, h), fill_color)
    hdraw = ImageDraw.Draw(hatch_layer)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    min_x, max_x = int(min(xs)) - 10, int(max(xs)) + 10
    min_y, max_y = int(min(ys)) - 10, int(max(ys)) + 10
    span = (max_x - min_x) + (max_y - min_y)
    for d in range(-span, span, spacing):
        if not angle_flip:
            hdraw.line([(min_x + d, max_y), (min_x + d + (max_y - min_y), min_y)], fill=hatch_color, width=2)
        else:
            hdraw.line([(min_x + d, min_y), (min_x + d + (max_y - min_y), max_y)], fill=hatch_color, width=2)
    base_img.paste(hatch_layer, (0, 0), mask)
    ImageDraw.Draw(base_img).polygon(pts, outline=outline, width=outline_w)


def draw_screw_and_nut(draw, pt, z_head_top, z_nut_bot, s):
    """Draw the #8-32 x 1-1/2" round-head machine screw and #8-32 hex nut."""
    z_tip = z_head_top + L_SCREW
    p1 = pt(-D_SCREW / 2, z_tip)
    p2 = pt(D_SCREW / 2, z_head_top)
    draw.rectangle([p1[0], p1[1], p2[0], p2[1]], fill=(185, 194, 206), outline=(45, 52, 62), width=3)
    z_th = z_head_top + 1.2
    while z_th < z_tip - 0.8:
        draw.line([pt(-D_SCREW / 2, z_th), pt(D_SCREW / 2, z_th + 0.5)], fill=(115, 125, 138), width=2)
        z_th += 1.4

    head_pts = [pt(-D_HEAD / 2, z_head_top), pt(D_HEAD / 2, z_head_top)]
    for i in range(1, 20):
        ang = math.radians(180.0 * i / 20)
        x = (D_HEAD / 2) * math.cos(ang)
        z = z_head_top - H_HEAD * math.sin(ang)
        head_pts.append(pt(x, z))
    draw.polygon(head_pts, fill=(175, 186, 200), outline=(45, 52, 62), width=3)
    sq1 = pt(-1.2, z_head_top - 1.3)
    sq2 = pt(1.2, z_head_top - H_HEAD + 0.1)
    draw.rectangle([sq1[0], sq1[1], sq2[0], sq2[1]], fill=(110, 118, 130), outline=(45, 52, 62), width=2)

    n1 = pt(-AF_NUT / 2, z_nut_bot + H_NUT)
    n2 = pt(AF_NUT / 2, z_nut_bot)
    draw.rectangle([n1[0], n1[1], n2[0], n2[1]], fill=(160, 172, 188), outline=(35, 42, 52), width=3)
    for xf in (-AF_NUT / 4, AF_NUT / 4):
        draw.line([pt(xf, z_nut_bot), pt(xf, z_nut_bot + H_NUT)], fill=(70, 80, 92), width=2)


def make_cross_section():
    w, h = 2760, 1520
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(38, bold=True)
    f_sub = get_font(24, bold=True)
    f_dim = get_font(24, bold=True)
    f_note = get_font(22, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 44), "SECTION A-A: INSTALLED DIAMETRAL CROSS-SECTION (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.text(
        (55, 92),
        '58.0 mm PLA CEILING HOLE COVER  |  45° CONICAL SCREW WELL + SIDE-ENTRY CAPTIVE NUT  |  20.0 mm CEILING',
        fill=(80, 90, 105),
        font=f_sub,
    )
    draw.line([(40, 132), (w - 40, 132)], fill=(200, 205, 215), width=2)

    cx, y0, s = 1360, 1180, 20.5
    pt = lambda x_mm, z_mm: (cx + x_mm * s, y0 - z_mm * s)

    draw_dashed_line(draw, (cx, 175), (cx, 1360), dash=22, gap=12, color=(190, 60, 60), width=2)

    # Ceiling slabs (20.0 mm)
    z_ceil_bot = T_FACE                     # 1.6
    z_ceil_top = T_FACE + T_CEILING_NOM     # 21.6
    drywall_ext = 47.0
    for side in (-1, 1):
        poly = [
            pt(side * R_HOLE, z_ceil_bot),
            pt(side * drywall_ext, z_ceil_bot),
            pt(side * drywall_ext, z_ceil_top),
            pt(side * R_HOLE, z_ceil_top),
        ]
        fill_hatched_polygon(
            img,
            poly,
            fill_color=(248, 243, 232),
            hatch_color=(212, 198, 172),
            outline=(110, 95, 70),
            spacing=18,
            angle_flip=True,
            outline_w=3,
        )
    draw.text((pt(-45.5, 13.0)[0], pt(-45.5, 13.0)[1]), "Ceiling\n(20.0 mm)", fill=(105, 85, 55), font=f_note)
    draw.text((pt(37.5, 13.0)[0], pt(37.5, 13.0)[1]), "Ceiling\n(20.0 mm)", fill=(105, 85, 55), font=f_note)

    # Background projection of the 2x rear peaked guide posts (X = ±11.0..17.5, Z = 1.6..27.0)
    for side in (-1, 1):
        gx1, gx2 = sorted([side * (POST_X_CENTER - POST_LEN_X / 2), side * (POST_X_CENTER + POST_LEN_X / 2)])
        gp1, gp2 = pt(gx1, Z_POST_TOP), pt(gx2, T_FACE)
        draw.rectangle([gp1[0], gp1[1], gp2[0], gp2[1]], fill=(238, 242, 248), outline=(95, 110, 130), width=2)
        draw_dashed_line(draw, pt(gx1, Z_POST_TOP - POST_PEAK_H), pt(gx2, Z_POST_TOP - POST_PEAK_H), dash=6, gap=4, color=(115, 130, 150), width=2)

    # Part 1: Flat-backed 1.6 mm Faceplate + full-height Z=10.0 ribs + 45 deg conical screw boss
    for side in (-1, 1):
        face_half = [
            pt(side * R_BOSS_IN, 0.0),
            pt(side * (R_OD - FRONT_CHAMFER), 0.0),
            pt(side * R_OD, FRONT_CHAMFER),
            pt(side * R_OD, T_FACE),
            pt(side * R_COLLAR_OUT, T_FACE),
            pt(side * R_COLLAR_OUT, Z_COLLAR_TOP - COLLAR_CHAMFER),
            pt(side * (R_COLLAR_OUT - COLLAR_CHAMFER), Z_COLLAR_TOP),
            pt(side * R_COLLAR_IN, Z_COLLAR_TOP),
            pt(side * R_BOSS_OUT, Z_RIB_TOP),
            pt(side * R_BOSS_OUT, Z_BOSS_TOP),
            pt(side * R_SCREW_CLR, Z_BOSS_TOP),
            pt(side * R_SCREW_CLR, Z_CONE_END),
            pt(side * R_BOSS_IN, Z_CONE_START),
        ]
        fill_hatched_polygon(img, face_half, fill_color=(235, 238, 242), hatch_color=(175, 185, 198), outline=(30, 35, 42), spacing=14)
        draw.line([pt(side * R_COLLAR_IN, T_FACE), pt(side * R_BOSS_OUT, T_FACE)], fill=(120, 130, 145), width=2)

    # Part 2: Rear Toggle Bar (70 x 16 x 7.2 mm) with 45 deg funnel + CLOSED-ROOF side-entry nut trap
    z_bar_bot = z_ceil_top
    z_bar_top = z_bar_bot + H_BAR
    z_nut_bot = z_bar_bot + Z_NUT_BOT
    z_nut_top = z_bar_bot + Z_NUT_TOP
    for side in (-1, 1):
        bar_half = [
            pt(side * FUNNEL_R_BOT, z_bar_bot),
            pt(side * (L_BAR / 2), z_bar_bot),
            pt(side * (L_BAR / 2), z_bar_top),
            pt(side * R_SCREW_CLR, z_bar_top),
            pt(side * R_SCREW_CLR, z_nut_top),
            pt(side * (AF_NUT_SLOT / 2), z_nut_top),
            pt(side * (AF_NUT_SLOT / 2), z_nut_bot),
            pt(side * R_SCREW_CLR, z_nut_bot),
        ]
        fill_hatched_polygon(
            img,
            bar_half,
            fill_color=(214, 234, 250),
            hatch_color=(140, 185, 222),
            outline=(20, 75, 135),
            spacing=14,
            outline_w=4,
        )

    # Part 3: Flush Cosmetic Plug
    plug_poly = [
        pt(-R_PLUG, 0.0),
        pt(R_PLUG, 0.0),
        pt(R_PLUG, T_PLUG),
        pt(R_SKIRT, T_PLUG),
        pt(R_SKIRT, H_PLUG_TOTAL),
        pt(R_SKIRT_IN, H_PLUG_TOTAL),
        pt(R_SKIRT_IN, T_PLUG),
        pt(-R_SKIRT_IN, T_PLUG),
        pt(-R_SKIRT_IN, H_PLUG_TOTAL),
        pt(-R_SKIRT, H_PLUG_TOTAL),
        pt(-R_SKIRT, T_PLUG),
        pt(-R_PLUG, T_PLUG),
    ]
    fill_hatched_polygon(img, plug_poly, fill_color=(220, 245, 228), hatch_color=(140, 195, 155), outline=(25, 110, 55), spacing=12, outline_w=3)

    # Hardware: #8-32 x 1-1/2" Machine Screw + #8-32 Hex Nut
    draw_screw_and_nut(draw, pt, Z_SEAT, z_nut_bot, s)

    # Dimensions (Horizontal)
    draw_dim_h(draw, pt(-R_OD, 0)[0], pt(R_OD, 0)[0], y0 + 185, y0 - FRONT_CHAMFER * s, y0 - FRONT_CHAMFER * s, f"Faceplate OD = {OD:.1f} mm", f_dim, text_above=False, text_offset=10)
    draw_dim_h(draw, pt(-R_HOLE, 0)[0], pt(R_HOLE, 0)[0], y0 + 115, y0 - T_FACE * s, y0 - T_FACE * s, f"Ceiling Hole Ø{D_HOLE:.1f} mm", f_dim, color=(165, 85, 20), text_above=False, text_offset=8)
    draw_dim_h(draw, pt(-R_COLLAR_OUT, 0)[0], pt(R_COLLAR_OUT, 0)[0], y0 + 50, y0 - T_FACE * s, y0 - T_FACE * s, f"Centering Collar Ø{D_COLLAR:.1f} mm", f_note, color=(65, 80, 100), text_above=False, text_offset=6)
    draw_dim_h(draw, pt(-R_OD, 0)[0], pt(-R_HOLE, 0)[0], y0 + 115, y0 - FRONT_CHAMFER * s, y0 - T_FACE * s, f"{R_OD - R_HOLE:.1f} mm", f_note, text_above=False, text_offset=8)

    draw_dim_h(draw, pt(-L_BAR / 2, z_bar_top)[0], pt(L_BAR / 2, z_bar_top)[0], y0 - 33.2 * s, y0 - z_bar_top * s, y0 - z_bar_top * s, f"Rear Toggle Bar L = {L_BAR:.1f} mm (6.0 mm overlap/side)", f_dim, color=(20, 75, 135), text_above=True, text_offset=10)

    # Dimensions (Vertical)
    draw_dim_v(draw, y0 - z_ceil_top * s, y0 - z_ceil_bot * s, pt(-49.5, 0)[0], pt(-drywall_ext, z_ceil_top)[0], pt(-drywall_ext, z_ceil_bot)[0], f"T = {T_CEILING_NOM:.1f} mm\n(fits 9.0–25 mm)", f_dim, color=(135, 95, 45), text_right=False, text_offset=12)
    draw_dim_v(draw, y0 - T_FACE * s, y0, pt(-42.0, 0)[0], pt(-R_OD, T_FACE)[0], pt(-(R_OD - FRONT_CHAMFER), 0)[0], f"{T_FACE:.1f}", f_note, text_right=False, text_offset=8)

    z_tip = Z_SEAT + L_SCREW
    draw_dim_v(draw, y0 - z_tip * s, y0 - Z_SEAT * s, pt(49.5, 0)[0], pt(D_SCREW / 2, z_tip)[0], pt(R_BOSS_OUT, Z_SEAT)[0], f'#8-32 × 1-1/2"\n({L_SCREW:.1f} mm)', f_dim, text_right=True, text_offset=12)

    # Callout annotations
    draw_arrow(draw, pt(-22.0, 41.0), pt(-2.2, 39.0), color=(45, 52, 62), width=3, both=False)
    draw.text((pt(-55.0, 43.0)[0], pt(-55.0, 43.0)[1]), '#8-32 × 1-1/2" Machine Screw\n(+18.3 mm spare thread above nut)', fill=(45, 52, 62), font=f_note)

    draw_arrow(draw, pt(18.0, 39.5), pt(4.6, 25.5), color=(35, 42, 52), width=3, both=False)
    draw.text((pt(18.5, 41.8)[0], pt(18.5, 41.8)[1]), "Closed-Roof Side-Entry Nut Trap\n(nut cannot pop out!)", fill=(35, 42, 52), font=f_note)

    draw_arrow(draw, pt(-40.0, 31.0), pt(-27.0, 28.8), color=(20, 75, 135), width=3, both=False)
    draw.text((pt(-60.5, 33.5)[0], pt(-60.5, 33.5)[1]), "PLA Toggle Bar (70 × 16 × 7.2 mm)\nlocked by 4× Peaked Posts (Z=27)", fill=(20, 75, 135), font=f_note)

    draw_arrow(draw, pt(41.5, -3.2), pt(35.8, 0.4), color=(70, 70, 70), width=3, both=False)
    draw.text((pt(42.0, -2.2)[0], pt(42.0, -2.2)[1]), "Flat Back + 0.8 mm × 45° Front Chamfer", fill=(70, 70, 70), font=f_note)

    draw_arrow(draw, pt(40.5, -8.5), pt(4.5, 0.2), color=(25, 110, 55), width=3, both=False)
    draw.text((pt(41.2, -7.8)[0], pt(41.2, -7.8)[1]), "Flush Ø11.8 mm Cosmetic Plug\n(hides #8-32 screw + align marks)", fill=(25, 110, 55), font=f_note)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "hole_cover_cross_section.png")


def make_screw_detail():
    w, h = 2280, 1460
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(38, bold=True)
    f_sub = get_font(24, bold=True)
    f_dim = get_font(25, bold=True)
    f_note = get_font(22, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 44), "DETAIL B: REINFORCED 45° CONICAL SCREW WELL & FLUSH PLUG (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.text(
        (55, 92),
        "ZOOMED CENTRAL BOSS (Ø20.0 mm)  |  NO WEAK HORIZONTAL BRIDGE  |  FULL-HEIGHT Z=10.0 mm RIBS",
        fill=(80, 90, 105),
        font=f_sub,
    )
    draw.line([(40, 132), (w - 40, 132)], fill=(200, 205, 215), width=2)

    cx, y0, s = 1140, 1160, 68.0
    pt = lambda x_mm, z_mm: (cx + x_mm * s, y0 - z_mm * s)

    draw_dashed_line(draw, (cx, 180), (cx, 1320), dash=20, gap=12, color=(190, 60, 60), width=2)

    # Reinforced Ø20.0 mm central boss with 45 deg internal conical seat (Z = 5.0 -> 8.5 mm)
    for side in (-1, 1):
        boss_half = [
            pt(side * R_BOSS_IN, 0.0),
            pt(side * 13.5, 0.0),
            pt(side * 13.5, T_FACE),
            pt(side * R_BOSS_OUT, T_FACE),
            pt(side * R_BOSS_OUT, Z_BOSS_TOP),
            pt(side * R_SCREW_CLR, Z_BOSS_TOP),
            pt(side * R_SCREW_CLR, Z_CONE_END),
            pt(side * R_BOSS_IN, Z_CONE_START),
        ]
        fill_hatched_polygon(img, boss_half, fill_color=(235, 238, 242), hatch_color=(175, 185, 198), outline=(30, 35, 42), spacing=18)

    # Flush Cosmetic Plug
    plug_poly = [
        pt(-R_PLUG, 0.0),
        pt(R_PLUG, 0.0),
        pt(R_PLUG, T_PLUG),
        pt(R_SKIRT, T_PLUG),
        pt(R_SKIRT, H_PLUG_TOTAL),
        pt(R_SKIRT_IN, H_PLUG_TOTAL),
        pt(R_SKIRT_IN, T_PLUG),
        pt(-R_SKIRT_IN, T_PLUG),
        pt(-R_SKIRT_IN, H_PLUG_TOTAL),
        pt(-R_SKIRT, H_PLUG_TOTAL),
        pt(-R_SKIRT, T_PLUG),
        pt(-R_PLUG, T_PLUG),
    ]
    fill_hatched_polygon(img, plug_poly, fill_color=(220, 245, 228), hatch_color=(140, 195, 155), outline=(25, 110, 55), spacing=14, outline_w=4)

    # #8-32 Round Head Screw seated at Z = 7.0 mm on the 45 deg cone
    p1 = pt(-D_SCREW / 2, 12.6)
    p2 = pt(D_SCREW / 2, Z_SEAT)
    draw.rectangle([p1[0], p1[1], p2[0], p2[1]], fill=(185, 194, 206), outline=(45, 52, 62), width=3)
    for zt in [7.6, 8.4, 9.2, 10.0, 10.8, 11.6]:
        draw.line([pt(-D_SCREW / 2, zt), pt(D_SCREW / 2, zt + 0.35)], fill=(110, 120, 135), width=2)

    head_pts = [pt(-D_HEAD / 2, Z_SEAT), pt(D_HEAD / 2, Z_SEAT)]
    for i in range(1, 24):
        ang = math.radians(180.0 * i / 24)
        head_pts.append(pt((D_HEAD / 2) * math.cos(ang), Z_SEAT - H_HEAD * math.sin(ang)))
    draw.polygon(head_pts, fill=(175, 186, 200), outline=(45, 52, 62), width=4)
    sq1 = pt(-1.35, Z_SEAT - 1.35)
    sq2 = pt(1.35, Z_SEAT - H_HEAD + 0.12)
    draw.rectangle([sq1[0], sq1[1], sq2[0], sq2[1]], fill=(105, 115, 128), outline=(45, 52, 62), width=2)

    # Dimensions (Horizontal)
    draw_dim_h(draw, pt(-R_BOSS_OUT, Z_BOSS_TOP)[0], pt(R_BOSS_OUT, Z_BOSS_TOP)[0], y0 - 12.0 * s, y0 - Z_BOSS_TOP * s, y0 - Z_BOSS_TOP * s, f"Boss OD = Ø{D_BOSS_OUT:.1f} mm (4.0 mm wall)", f_dim, text_above=True, text_offset=10)
    draw_dim_h(draw, pt(-R_SCREW_CLR, Z_BOSS_TOP)[0], pt(R_SCREW_CLR, Z_BOSS_TOP)[0], y0 - 11.1 * s, y0 - Z_BOSS_TOP * s, y0 - Z_BOSS_TOP * s, f"Ø{D_SCREW_CLR:.1f}", f_note, text_above=True, text_offset=6)
    draw_dim_h(draw, pt(-R_BOSS_IN, 0)[0], pt(R_BOSS_IN, 0)[0], y0 + 95, y0, y0, f"Screw Well Ø{D_BOSS_IN:.1f} mm (Plug Ø{D_PLUG:.1f} mm)", f_dim, text_above=False, text_offset=10)

    # Dimensions (Vertical)
    draw_dim_v(draw, y0 - Z_BOSS_TOP * s, y0 - Z_SEAT * s, pt(-12.2, 0)[0], pt(-R_BOSS_OUT, Z_BOSS_TOP)[0], pt(-D_HEAD / 2, Z_SEAT)[0], "3.5 mm cone\n+ top collar", f_dim, text_right=False, text_offset=12)
    draw_dim_v(draw, y0 - Z_SEAT * s, y0, pt(-12.2, 0)[0], pt(-D_HEAD / 2, Z_SEAT)[0], pt(-R_BOSS_IN, 0)[0], f"Seat Z =\n{Z_SEAT:.1f} mm", f_dim, text_right=False, text_offset=12)

    z_head_bot = Z_SEAT - H_HEAD  # 3.95
    draw_dim_v(draw, y0 - Z_SEAT * s, y0 - z_head_bot * s, pt(11.8, 0)[0], pt(D_HEAD / 2, Z_SEAT)[0], pt(D_HEAD / 2, z_head_bot)[0], f"#8-32 Head\n({H_HEAD:.2f} mm)", f_note, color=(45, 52, 62), text_right=True, text_offset=12)
    draw_dim_v(draw, y0 - z_head_bot * s, y0 - H_PLUG_TOTAL * s, pt(11.8, 0)[0], pt(R_SKIRT, z_head_bot)[0], pt(R_SKIRT, H_PLUG_TOTAL)[0], "0.75 mm air gap", f_note, color=(180, 90, 20), text_right=True, text_offset=12)
    draw_dim_v(draw, y0 - H_PLUG_TOTAL * s, y0, pt(11.8, 0)[0], pt(R_SKIRT, H_PLUG_TOTAL)[0], pt(R_PLUG, 0)[0], f"Plug H = {H_PLUG_TOTAL:.1f} mm", f_dim, color=(25, 110, 55), text_right=True, text_offset=12)

    # Callouts
    draw_arrow(draw, pt(10.8, 9.5), pt(4.8, 6.2), color=(190, 110, 20), width=3, both=False)
    draw.text((pt(11.1, 10.1)[0], pt(11.1, 10.1)[1]), "45° Conical Seat (Z=5.0→8.5)\n100% solid, zero bridge seam!", fill=(190, 110, 20), font=f_note)

    draw_arrow(draw, pt(-6.5, -1.6), pt(-5.8, 2.2), color=(25, 110, 55), width=3, both=False)
    draw.text((pt(-13.0, -1.5)[0], pt(-13.0, -1.5)[1]), "3× 0.25 mm Crush-Ribs @ 120°\n(snug press-fit, zero snap flex)", fill=(25, 110, 55), font=f_note)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "hole_cover_screw_detail.png")


def make_rear_plan():
    w, h = 2600, 1760
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(38, bold=True)
    f_sub = get_font(24, bold=True)
    f_dim = get_font(25, bold=True)
    f_note = get_font(22, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 44), "REAR ORTHOGRAPHIC PLAN VIEW & TOGGLE BAR DETAIL (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.text(
        (55, 92),
        "LEFT: CEILING FACEPLATE BACK (-Z VIEW)  |  RIGHT: PART 2 TOGGLE BAR (SIDE-ENTRY CAPTIVE #8-32 NUT)",
        fill=(80, 90, 105),
        font=f_sub,
    )
    draw.line([(40, 132), (w - 40, 132)], fill=(200, 205, 215), width=2)

    # --- LEFT PANEL: Faceplate Rear Plan ---
    cx, cy, s = 760, 940, 15.2
    pt = lambda x_mm, y_mm: (cx + x_mm * s, cy - y_mm * s)

    r_od_px = R_OD * s
    draw.ellipse([cx - r_od_px, cy - r_od_px, cx + r_od_px, cy + r_od_px], fill=(244, 246, 249), outline=(30, 35, 42), width=4)
    draw_dashed_circle(draw, cx, cy, R_HOLE * s, seg_deg=6, gap_deg=4, color=(190, 95, 25), width=3)

    r_co, r_ci = R_COLLAR_OUT * s, R_COLLAR_IN * s
    draw.ellipse([cx - r_co, cy - r_co, cx + r_co, cy + r_co], fill=(216, 223, 233), outline=(30, 35, 42), width=3)
    draw.ellipse([cx - r_ci, cy - r_ci, cx + r_ci, cy + r_ci], fill=(244, 246, 249), outline=(30, 35, 42), width=3)

    # 4x Full-Height Radial Stiffening Ribs (2.0 mm thick, Z = 1.6 -> 10.0 mm)
    half_r = T_RIB / 2.0
    for ang_deg in (0, 90, 180, 270):
        a = math.radians(ang_deg)
        ca, sa = math.cos(a), math.sin(a)
        nx, ny = -sa, ca
        pts_rib = [pt(rx * ca + ry * nx, rx * sa + ry * ny) for (rx, ry) in [(R_BOSS_OUT, -half_r), (R_COLLAR_IN, -half_r), (R_COLLAR_IN, half_r), (R_BOSS_OUT, half_r)]]
        draw.polygon(pts_rib, fill=(216, 223, 233), outline=(30, 35, 42), width=3)

    # 4x Reinforced Peaked Guide Posts + 45 deg Outer Buttresses
    for sx in (-1, 1):
        for sy in (-1, 1):
            px1, px2 = sorted([sx * (POST_X_CENTER - POST_LEN_X / 2), sx * (POST_X_CENTER + POST_LEN_X / 2)])
            by1, by2 = sorted([sy * (POST_Y_INNER + POST_THICK_Y), sy * POST_BUTTRESS_Y])
            b_tl, b_br = pt(px1, by2), pt(px2, by1)
            draw.rectangle([b_tl[0], b_tl[1], b_br[0], b_br[1]], fill=(214, 228, 245), outline=(70, 115, 165), width=2)
            py1, py2 = sorted([sy * POST_Y_INNER, sy * (POST_Y_INNER + POST_THICK_Y)])
            p_tl, p_br = pt(px1, py2), pt(px2, py1)
            draw.rectangle([p_tl[0], p_tl[1], p_br[0], p_br[1]], fill=(185, 206, 232), outline=(20, 75, 135), width=3)
            # Peak ridge line at Y = ±11.3 mm
            y_ridge = sy * (POST_Y_INNER + POST_THICK_Y / 2.0)
            draw.line([pt(px1, y_ridge), pt(px2, y_ridge)], fill=(20, 75, 135), width=2)

    # Central Ø20.0 boss / Ø5.0 hole + dashed Ø12.0 inner well
    r_bo = R_BOSS_OUT * s
    draw.ellipse([cx - r_bo, cy - r_bo, cx + r_bo, cy + r_bo], fill=(208, 216, 228), outline=(30, 35, 42), width=3)
    draw_dashed_circle(draw, cx, cy, R_BOSS_IN * s, seg_deg=8, gap_deg=6, color=(70, 80, 95), width=2)
    r_sc = R_SCREW_CLR * s
    draw.ellipse([cx - r_sc, cy - r_sc, cx + r_sc, cy + r_sc], fill=(255, 255, 255), outline=(30, 35, 42), width=3)

    # Centerlines & Section A-A cut
    draw_dashed_line(draw, (cx, cy - r_od_px - 60), (cx, cy + r_od_px + 60), dash=22, gap=12, color=(190, 60, 60), width=2)
    draw_dashed_line(draw, (cx - r_od_px - 80, cy), (cx + r_od_px + 80, cy), dash=24, gap=12, color=(20, 25, 35), width=3)
    for sx in (cx - r_od_px - 70, cx + r_od_px + 70):
        draw_arrow(draw, (sx, cy), (sx, cy - 65), color=(20, 25, 35), width=4, head_len=16, head_w=8, both=False)
        draw.text((sx - 12, cy - 106), "A", fill=(20, 25, 35), font=f_title)

    draw_dim_h(draw, cx - r_od_px, cx + r_od_px, cy + r_od_px + 95, cy, cy, f"Faceplate OD = {OD:.1f} mm", f_dim, text_above=False, text_offset=10)
    draw_dim_h(draw, cx - R_HOLE * s, cx + R_HOLE * s, cy - r_od_px - 90, cy, cy, f"Ceiling Hole Ref. Ø{D_HOLE:.1f} mm", f_dim, color=(190, 95, 25), text_above=True, text_offset=10)

    draw_arrow(draw, (1180, 395), (cx + R_COLLAR_OUT * s * math.cos(math.radians(52)), cy - R_COLLAR_OUT * s * math.sin(math.radians(52))), color=(45, 55, 70), width=3, both=False)
    draw.text((1190, 365), f"Centering Collar\nØ{D_COLLAR:.1f} / Ø{D_COLLAR-2*T_COLLAR:.1f}", fill=(45, 55, 70), font=f_note)

    draw_arrow(draw, (1245, 565), pt(POST_X_CENTER + 2.0, POST_Y_INNER + 2.5), color=(20, 75, 135), width=3, both=False)
    draw.text((1255, 535), "4× Peaked Posts\n(5×6.5 + buttress)", fill=(20, 75, 135), font=f_note)

    draw_arrow(draw, (1300, 745), pt(7.5, 5.5), color=(45, 55, 70), width=3, both=False)
    draw.text((1310, 715), f"Boss Ø{D_BOSS_OUT:.1f} + Full Ribs\n(Ø{D_SCREW_CLR:.1f} bore)", fill=(45, 55, 70), font=f_note)

    draw.line([(1535, 170), (1535, 1690)], fill=(210, 215, 222), width=2)

    # --- RIGHT PANEL: Part 2 Rear Toggle Bar ---
    draw.text((1580, 190), "PART 2: REAR TOGGLE BAR (1× PLA)", fill=(20, 60, 115), font=f_title)
    draw.text((1580, 240), "PRINT FLAT  |  SIDE-ENTRY CAPTIVE #8-32 NUT TRAP (CLOSED ROOF)", fill=(80, 90, 105), font=f_note)

    bx, by, sb = 1970, 680, 10.2
    bpt = lambda x_mm, y_mm: (bx + x_mm * sb, by - y_mm * sb)

    draw.rounded_rectangle(
        [bpt(-L_BAR / 2, W_BAR / 2)[0], bpt(-L_BAR / 2, W_BAR / 2)[1], bpt(L_BAR / 2, -W_BAR / 2)[0], bpt(L_BAR / 2, -W_BAR / 2)[1]],
        radius=int(3.0 * sb),
        fill=(218, 236, 252),
        outline=(20, 75, 135),
        width=4,
    )
    draw.rounded_rectangle(
        [bpt(-BULGE_X / 2, BULGE_Y / 2)[0], bpt(-BULGE_X / 2, BULGE_Y / 2)[1], bpt(BULGE_X / 2, -BULGE_Y / 2)[0], bpt(BULGE_X / 2, -BULGE_Y / 2)[1]],
        radius=int(3.0 * sb),
        fill=(218, 236, 252),
        outline=(20, 75, 135),
        width=4,
    )
    draw.rectangle(
        [bpt(-BULGE_X / 2 - 1.5, W_BAR / 2 - 0.3)[0], bpt(-BULGE_X / 2 - 1.5, W_BAR / 2 - 0.3)[1], bpt(BULGE_X / 2 + 1.5, -W_BAR / 2 + 0.3)[0], bpt(BULGE_X / 2 + 1.5, -W_BAR / 2 + 0.3)[1]],
        fill=(218, 236, 252),
    )

    for sx_mm in (-R_HOLE, R_HOLE):
        draw_dashed_line(draw, bpt(sx_mm, W_BAR / 2 + 4.0), bpt(sx_mm, -W_BAR / 2 - 4.0), dash=10, gap=8, color=(190, 95, 25), width=2)
    draw.text((bpt(-R_HOLE - 2.0, W_BAR / 2 + 7.2)[0], bpt(-R_HOLE - 2.0, W_BAR / 2 + 7.2)[1]), "Ø58.0 Hole Edge", fill=(190, 95, 25), font=f_note)

    # Hidden (dashed) side-entry captive nut slot opening to +Y
    r_hex = AF_NUT_SLOT / math.sqrt(3.0)
    half_af = AF_NUT_SLOT / 2.0
    slot_pts = [
        bpt(-half_af, BULGE_Y / 2),
        bpt(-half_af, -r_hex / 2),
        bpt(0.0, -r_hex),
        bpt(half_af, -r_hex / 2),
        bpt(half_af, BULGE_Y / 2),
    ]
    for i in range(len(slot_pts) - 1):
        draw_dashed_line(draw, slot_pts[i], slot_pts[i + 1], dash=7, gap=5, color=(20, 75, 135), width=3)

    # Side-entry arrow showing nut slides in from +Y
    draw_arrow(draw, bpt(0.0, BULGE_Y / 2 + 8.5), bpt(0.0, BULGE_Y / 2 + 1.0), color=(190, 60, 40), width=4, head_len=14, head_w=6, both=False)
    draw.text((bpt(5.5, BULGE_Y / 2 + 7.8)[0], bpt(5.5, BULGE_Y / 2 + 7.8)[1]), "Slide #8-32 Nut\nin from side", fill=(190, 60, 40), font=f_note)

    r_h = R_SCREW_CLR * sb
    draw.ellipse([bx - r_h, by - r_h, bx + r_h, by + r_h], fill=(255, 255, 255), outline=(20, 75, 135), width=3)

    draw_dim_h(draw, bpt(-L_BAR / 2, 0)[0], bpt(L_BAR / 2, 0)[0], by - BULGE_Y / 2 * sb - 135, by - W_BAR / 2 * sb, by - W_BAR / 2 * sb, f"L_bar = {L_BAR:.1f} mm", f_dim, text_above=True, text_offset=10)
    draw_dim_v(draw, by - W_BAR / 2 * sb, by + W_BAR / 2 * sb, bpt(L_BAR / 2 + 6.0, 0)[0], bpt(L_BAR / 2, W_BAR / 2)[0], bpt(L_BAR / 2, -W_BAR / 2)[0], f"W = {W_BAR:.1f}", f_dim, text_right=True, text_offset=10)

    draw_arrow(draw, (bx - 165, by + 165), bpt(-BULGE_X / 2, -BULGE_Y / 2 + 1.5), color=(25, 110, 55), width=3, both=False)
    draw.text((bx - 430, by + 140), "X-Locking Bulge (19.6 × 20.4)\nlocks X ±1.2 mm in 22 mm bay", fill=(25, 110, 55), font=f_note)

    # Side Section View of Toggle Bar (showing closed 1.7 mm roof + 3.5 mm nut slot + 2.0 mm funnel)
    sy = 1280
    spt = lambda x_mm, z_mm: (bx + x_mm * sb, sy - z_mm * sb)
    draw.text((1580, 1030), "TOGGLE BAR SECTION (CLOSED-ROOF NUT TRAP + 45° FUNNEL)", fill=(45, 55, 70), font=f_sub)

    for side in (-1, 1):
        bar_s = [
            spt(side * FUNNEL_R_BOT, 0.0),
            spt(side * (L_BAR / 2), 0.0),
            spt(side * (L_BAR / 2), H_BAR),
            spt(side * R_SCREW_CLR, H_BAR),
            spt(side * R_SCREW_CLR, Z_NUT_TOP),
            spt(side * (AF_NUT_SLOT / 2), Z_NUT_TOP),
            spt(side * (AF_NUT_SLOT / 2), Z_NUT_BOT),
            spt(side * R_SCREW_CLR, Z_NUT_BOT),
        ]
        fill_hatched_polygon(img, bar_s, fill_color=(218, 236, 252), hatch_color=(145, 188, 224), outline=(20, 75, 135), spacing=14, outline_w=4)

    draw_dim_v(draw, sy - H_BAR * sb, sy, spt(-L_BAR / 2 - 5.0, 0)[0], spt(-L_BAR / 2, H_BAR)[0], spt(-L_BAR / 2, 0)[0], f"H = {H_BAR:.1f}", f_dim, text_right=False, text_offset=10)
    draw_dim_v(draw, sy - Z_NUT_TOP * sb, sy - Z_NUT_BOT * sb, spt(L_BAR / 2 + 5.0, 0)[0], spt(AF_NUT_SLOT / 2, Z_NUT_TOP)[0], spt(AF_NUT_SLOT / 2, Z_NUT_BOT)[0], f"{H_NUT_SLOT:.1f} nut slot", f_note, text_right=True, text_offset=10)

    draw_arrow(draw, (bx + 150, sy + 75), spt(3.6, 0.8), color=(25, 110, 55), width=3, both=False)
    draw.text((bx + 158, sy + 52), "45° Screw Funnel (Ø9.0 → Ø5.0 mm)", fill=(25, 110, 55), font=f_note)

    bx1, by1, bx2, by2 = 1580, 1410, 2520, 1690
    draw.rectangle([bx1, by1, bx2, by2], fill=(246, 249, 253), outline=(170, 190, 215), width=3)
    draw.text((bx1 + 24, by1 + 20), "HARDWARE & PRINT SUMMARY (100% PLA)", fill=(20, 60, 115), font=f_sub)
    notes = [
        '• Screw: 1× #8-32 × 1-1/2" Round Head Square Drive (#2 Robertson)',
        "• Nut: 1× Standard #8-32 Machine Screw Hex Nut (slides in from side)",
        "• Supports: NONE on all 3 parts (45° conical well, closed-roof trap)",
        "• Print Tip: 4 walls + 215–220 °C PLA for maximum Z-layer strength",
    ]
    for idx, line in enumerate(notes):
        draw.text((bx1 + 24, by1 + 66 + idx * 46), line, fill=(45, 55, 70), font=f_note)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "hole_cover_rear_plan.png")


if __name__ == "__main__":
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    make_cross_section()
    make_screw_detail()
    make_rear_plan()
    print("Generated 3 ceiling hole cover engineering drawings in", ASSET_DIR)

#!/usr/bin/env python3
"""Generate to-scale 2D engineering drawings for the pot light cover replacement.

Outputs four single-subject 2D drawings into asset/:
  - asset/design_cross_section.png  (Section A-A diametral cross-section)
  - asset/design_bayonet_wedge.png  (Detail B: bayonet L-foot self-tightening wedge)
  - asset/design_glass_pocket.png   (Detail C: glass press-fit pocket & 6x crush-ribs)
  - asset/design_rear_plan.png      (Rear orthographic plan view, ceiling side)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ASSET_DIR = Path(__file__).resolve().parent.parent / "asset"

# --- Parametric dimensions (mm) ---
OD = 72.2
T_RIM = 2.4
RIM_ID = OD - 2 * T_RIM          # 67.4
H_TOTAL = 8.5
T_FACE = 1.4
ID = 38.7

GLASS_OD = 42.0
GLASS_THICK = 2.1
POCKET_ID = 42.2
POCKET_DEPTH = 2.5
POCKET_WALL = 2.0
POCKET_OD = POCKET_ID + 2 * POCKET_WALL  # 46.2

SLOT_ID = 57.0
SLOT_OD = 59.4
SLOT_SPAN_DEG = 35.0

TAB_WIDTH = 6.3
TAB_STEM_IN_R = 28.65            # Ø57.3 (fits inside Ø57.0–59.4 housing locking channel)
TAB_STEM_OUT_R = 29.55           # Ø59.1 (0.90 mm stem, 0.15 mm clearance per side in 1.2 mm slot)
TAB_TIP_R = 31.1                 # Ø62.2 (1.55 mm catch overhang, 0.4 mm clear of Ø63.0 entry cutout)
TAB_H_ENTRY = 6.0                # height above inner collar at leading edge
TAB_H_LOCKED = 5.5               # height above inner collar at trailing edge (0.5 mm wedge)
TAB_FOOT_THICK = 1.4             # top at Z = T_FACE + TAB_H_ENTRY + TAB_FOOT_THICK = 8.8 mm
TAB_ROOT_FILLET = 1.2


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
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


def draw_dim_h(draw, x1, x2, y, y_ext1, y_ext2, text, font, color=(20, 90, 170), text_above=True, text_offset=10):
    ext_col = (140, 165, 195)
    s1 = 10 if y > y_ext1 else -10
    s2 = 10 if y > y_ext2 else -10
    draw.line([(x1, y_ext1), (x1, y + s1)], fill=ext_col, width=2)
    draw.line([(x2, y_ext2), (x2, y + s2)], fill=ext_col, width=2)
    draw_arrow(draw, (x1, y), (x2, y), color=color, width=3, head_len=14, head_w=6, both=True)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (x1 + x2) / 2 - tw / 2
    ty = (y - th - text_offset) if text_above else (y + text_offset)
    draw.rectangle([tx - 6, ty - 2, tx + tw + 6, ty + th + 4], fill=(255, 255, 255))
    draw.text((tx, ty), text, fill=color, font=font)


def draw_dim_v(draw, y1, y2, x, x_ext1, x_ext2, text, font, color=(20, 90, 170), text_right=True, text_offset=12):
    ext_col = (140, 165, 195)
    s1 = 10 if x > x_ext1 else -10
    s2 = 10 if x > x_ext2 else -10
    draw.line([(x_ext1, y1), (x + s1, y1)], fill=ext_col, width=2)
    draw.line([(x_ext2, y2), (x + s2, y2)], fill=ext_col, width=2)
    draw_arrow(draw, (x, y1), (x, y2), color=color, width=3, head_len=14, head_w=6, both=True)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (x + text_offset) if text_right else (x - tw - text_offset)
    ty = (y1 + y2) / 2 - th / 2
    draw.rectangle([tx - 5, ty - 2, tx + tw + 5, ty + th + 4], fill=(255, 255, 255))
    draw.text((tx, ty), text, fill=color, font=font)


def fill_hatched_polygon(base_img, pts, fill_color=(235, 238, 242), hatch_color=(175, 185, 198), outline=(30, 35, 42), spacing=14):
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
        hdraw.line([(min_x + d, max_y), (min_x + d + (max_y - min_y), min_y)], fill=hatch_color, width=2)
    base_img.paste(hatch_layer, (0, 0), mask)
    ImageDraw.Draw(base_img).polygon(pts, outline=outline, width=4)


def make_cross_section():
    w, h = 2400, 960
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(36, bold=True)
    f_sub = get_font(24, bold=True)
    f_dim = get_font(24, bold=True)
    f_note = get_font(22, bold=False)

    z_tab_under = T_FACE + TAB_H_ENTRY
    z_tab_top = z_tab_under + TAB_FOOT_THICK
    protrusion = z_tab_top - H_TOTAL

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 45), "SECTION A-A: DIAMETRAL CROSS-SECTION (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.text(
        (55, 92),
        f"LEFT: SOLID BRIDGE  |  RIGHT: VENT SLOT & BAYONET L-TAB (PROTRUDES {protrusion:.1f} mm ABOVE OUTER RIM)",
        fill=(80, 90, 105),
        font=f_sub,
    )
    draw.line([(40, 132), (w - 40, 132)], fill=(200, 205, 215), width=2)

    cx, y0, s = 1230, 730, 24.0
    pt = lambda r_mm, z_mm: (cx + r_mm * s, y0 - z_mm * s)

    for yy in range(180, 790, 28):
        draw.line([(cx, yy), (cx, min(yy + 18, 790))], fill=(180, 60, 60), width=2)
    draw.text((cx + 10, 182), "CL (Z-axis)", fill=(180, 60, 60), font=f_note)

    y_ceil = y0 - H_TOTAL * s
    for xx in range(210, 2200, 24):
        draw.line([(xx, y_ceil), (min(xx + 12, 2200), y_ceil)], fill=(150, 150, 150), width=2)
    draw.text((cx - 410, y_ceil - 32), f"Outer rim / ceiling plane (Z = {H_TOTAL:.1f} mm)", fill=(100, 100, 100), font=f_note)

    r_od, r_rim_in, r_id = OD / 2, RIM_ID / 2, ID / 2
    r_pin, r_pout = POCKET_ID / 2, POCKET_OD / 2
    r_sin, r_sout = SLOT_ID / 2, SLOT_OD / 2
    z_pocket_top = T_FACE + POCKET_DEPTH

    left_poly = [
        pt(-r_od, 0.0), pt(-r_id, 0.0), pt(-r_id, T_FACE),
        pt(-r_pin, T_FACE), pt(-r_pin, z_pocket_top), pt(-r_pout, z_pocket_top),
        pt(-r_pout, T_FACE), pt(-r_rim_in, T_FACE), pt(-r_rim_in, H_TOTAL), pt(-r_od, H_TOTAL),
    ]
    fill_hatched_polygon(img, left_poly)

    right_inner_poly = [
        pt(r_id, 0.0), pt(r_sin, 0.0), pt(r_sin, T_FACE),
        pt(TAB_STEM_OUT_R, T_FACE), pt(TAB_STEM_OUT_R, z_tab_under),
        pt(TAB_TIP_R, z_tab_under), pt(TAB_TIP_R, z_tab_top),
        pt(TAB_STEM_IN_R, z_tab_top), pt(TAB_STEM_IN_R, T_FACE + TAB_ROOT_FILLET),
        pt(TAB_STEM_IN_R - TAB_ROOT_FILLET, T_FACE),
        pt(r_pout, T_FACE), pt(r_pout, z_pocket_top), pt(r_pin, z_pocket_top),
        pt(r_pin, T_FACE), pt(r_id, T_FACE),
    ]
    fill_hatched_polygon(img, right_inner_poly)

    right_outer_poly = [
        pt(r_sout, 0.0), pt(r_od, 0.0), pt(r_od, H_TOTAL),
        pt(r_rim_in, H_TOTAL), pt(r_rim_in, T_FACE), pt(r_sout, T_FACE),
    ]
    fill_hatched_polygon(img, right_outer_poly)

    g1, g2 = pt(-GLASS_OD / 2, T_FACE + GLASS_THICK), pt(GLASS_OD / 2, T_FACE)
    draw.rectangle([g1[0], g1[1], g2[0], g2[1]], fill=(205, 232, 250), outline=(45, 115, 180), width=3)
    draw.text((cx - 190, y0 - (T_FACE + GLASS_THICK / 2) * s - 12), f"Round Glass Lens (Ø{GLASS_OD:.1f} × {GLASS_THICK:.1f} mm)", fill=(25, 85, 145), font=f_dim)

    draw_dim_h(draw, pt(-r_od, 0)[0], pt(r_od, 0)[0], y0 + 115, y0, y0, f"OD = {OD:.1f} mm", f_dim, text_above=False, text_offset=8)
    draw_dim_h(draw, pt(-r_id, 0)[0], pt(r_id, 0)[0], y0 + 52, y0, y0, f"ID = {ID:.1f} mm", f_dim, text_above=False, text_offset=6)
    draw_dim_h(draw, pt(-r_pin, z_pocket_top)[0], pt(r_pin, z_pocket_top)[0], y0 - 6.0 * s, y0 - z_pocket_top * s, y0 - z_pocket_top * s, f"Glass Pocket Ø{POCKET_ID:.1f} mm ({POCKET_DEPTH:.1f} mm deep)", f_dim, text_above=True, text_offset=8)
    draw_dim_h(draw, pt(-TAB_TIP_R, z_tab_top)[0], pt(TAB_TIP_R, z_tab_top)[0], y0 - 12.2 * s, y0 - H_TOTAL * s, y0 - z_tab_top * s, f"Bayonet L-Foot Tip Circle Ø{2*TAB_TIP_R:.1f} mm", f_dim, text_above=True, text_offset=8)

    draw_dim_v(draw, y0 - H_TOTAL * s, y0, pt(-41.0, 0)[0], pt(-r_od, H_TOTAL)[0], pt(-r_od, 0)[0], f"H_total = {H_TOTAL:.1f} mm", f_dim, text_right=False, text_offset=12)
    draw_dim_v(draw, y0 - T_FACE * s, y0, pt(-38.0, 0)[0], pt(-r_od, T_FACE)[0], pt(-r_od, 0)[0], f"{T_FACE:.1f}", f_note, text_right=False, text_offset=8)

    draw_dim_v(draw, y0 - z_tab_under * s, y0 - T_FACE * s, pt(40.0, 0)[0], pt(TAB_TIP_R, z_tab_under)[0], pt(TAB_STEM_OUT_R, T_FACE)[0], f"H_tab = {TAB_H_ENTRY:.1f} mm", f_dim, text_right=True, text_offset=12)
    draw_dim_v(draw, y0 - z_tab_top * s, y0 - z_tab_under * s, pt(40.0, 0)[0], pt(TAB_TIP_R, z_tab_top)[0], pt(TAB_TIP_R, z_tab_under)[0], f"{TAB_FOOT_THICK:.1f} mm foot (Z={z_tab_top:.1f})", f_note, text_right=True, text_offset=12)

    draw_arrow(draw, (pt(29.1, -1.6)[0] + 90, pt(29.1, -1.6)[1]), pt(29.1, 0.2), color=(180, 70, 20), width=3, both=False)
    draw.text((pt(29.1, -1.6)[0] + 98, pt(29.1, -1.6)[1] - 14), f"Vent Slot ({(SLOT_OD-SLOT_ID)/2:.1f} mm wide, 6× @ 60°)", fill=(180, 70, 20), font=f_note)

    draw_arrow(draw, (pt(22.5, 8.0)[0], pt(22.5, 8.0)[1]), pt(27.6, 5.4), color=(20, 120, 70), width=3, both=False)
    draw.text((pt(12.5, 9.5)[0], pt(12.5, 9.5)[1]), f"{TAB_STEM_OUT_R-TAB_STEM_IN_R:.2f} mm stem (fits 1.2 mm slot)\n+ {TAB_ROOT_FILLET:.1f} mm base root fillet", fill=(20, 120, 70), font=f_note)

    draw_arrow(draw, (pt(32.5, 11.2)[0], pt(32.5, 11.2)[1]), pt(30.2, z_tab_top), color=(20, 90, 170), width=3, both=False)
    draw.text((pt(33.0, 11.8)[0], pt(33.0, 11.8)[1]), f"{TAB_TIP_R-TAB_STEM_OUT_R:.1f} mm catch overhang\n(+{protrusion:.1f} mm above rim)", fill=(20, 90, 170), font=f_note)

    draw_arrow(draw, (pt(-28.5, 11.0)[0], pt(-28.5, 11.0)[1]), pt(-34.9, H_TOTAL), color=(70, 70, 70), width=3, both=False)
    draw.text((pt(-28.0, 11.4)[0], pt(-28.0, 11.4)[1]), f"{T_RIM:.1f} mm rim skirt", fill=(70, 70, 70), font=f_note)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "design_cross_section.png")


def make_bayonet_wedge():
    w, h = 1500, 900
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(34, bold=True)
    f_dim = get_font(26, bold=True)
    f_note = get_font(24, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 45), "DETAIL B: BAYONET L-FOOT TANGENTIAL VIEW (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.line([(40, 100), (w - 40, 100)], fill=(200, 205, 215), width=2)

    bx, by0, sb = 700, 760, 68.0
    bpt = lambda x_mm, z_mm: (bx + x_mm * sb, by0 - z_mm * sb)
    hw = TAB_WIDTH / 2
    z_top = TAB_H_ENTRY + TAB_FOOT_THICK

    draw.rectangle([bpt(-7.0, 0)[0], bpt(-7.0, 0)[1], bpt(7.0, -0.8)[0], bpt(7.0, -0.8)[1]], fill=(235, 238, 242), outline=(30, 35, 42), width=3)
    draw.text((bpt(-6.6, -0.22)[0], bpt(-6.6, -0.22)[1]), f"Inner Collar Surface (Z = {T_FACE:.1f} mm)", fill=(70, 75, 85), font=f_note)

    draw.polygon([bpt(-hw, 0), bpt(hw, 0), bpt(hw, z_top), bpt(-hw, z_top)], fill=(242, 244, 247), outline=(30, 35, 42), width=4)

    foot_pts = [bpt(-hw, TAB_H_ENTRY), bpt(hw, TAB_H_LOCKED), bpt(hw, z_top), bpt(-hw, z_top)]
    fill_hatched_polygon(img, foot_pts, fill_color=(220, 236, 252), hatch_color=(150, 185, 220), outline=(20, 80, 150), spacing=16)
    draw.text((bpt(-1.65, 6.7)[0], bpt(-1.65, 6.7)[1]), "L-Foot (front face)", fill=(20, 75, 145), font=f_note)

    for xx in range(int(bpt(-hw, TAB_H_ENTRY)[0]), int(bpt(4.8, TAB_H_ENTRY)[0]), 18):
        draw.line([(xx, bpt(0, TAB_H_ENTRY)[1]), (min(xx + 9, int(bpt(4.8, TAB_H_ENTRY)[0])), bpt(0, TAB_H_ENTRY)[1])], fill=(190, 60, 60), width=3)

    draw_dim_h(draw, bpt(-hw, z_top)[0], bpt(hw, z_top)[0], bpt(0, 8.2)[1], bpt(-hw, z_top)[1], bpt(hw, z_top)[1], f"W_tab = {TAB_WIDTH:.1f} mm", f_dim, text_above=True)
    draw_dim_v(draw, bpt(-hw, TAB_H_ENTRY)[1], bpt(-hw, 0)[1], bpt(-4.6, 0)[0], bpt(-hw, TAB_H_ENTRY)[0], bpt(-hw, 0)[0], f"{TAB_H_ENTRY:.1f} mm\n(entry)", f_dim, text_right=False, text_offset=14)
    draw_dim_v(draw, bpt(hw, TAB_H_LOCKED)[1], bpt(hw, 0)[1], bpt(4.6, 0)[0], bpt(hw, TAB_H_LOCKED)[0], bpt(hw, 0)[0], f"{TAB_H_LOCKED:.1f} mm\n(locked)", f_dim, text_right=True, text_offset=14)
    draw_dim_v(draw, bpt(-hw, z_top)[1], bpt(-hw, TAB_H_ENTRY)[1], bpt(-4.6, 0)[0], bpt(-hw, z_top)[0], bpt(-hw, TAB_H_ENTRY)[0], f"{TAB_FOOT_THICK:.1f} mm", f_note, text_right=False, text_offset=14)

    draw.text((bpt(4.9, 6.55)[0], bpt(4.9, 6.55)[1]), f"{TAB_H_ENTRY-TAB_H_LOCKED:.1f} mm self-tightening\nwedge (pulls flush)", fill=(190, 50, 50), font=f_note)
    draw_arrow(draw, bpt(2.4, 4.1), bpt(-2.4, 4.1), color=(20, 130, 70), width=5, head_len=18, head_w=8, both=False)
    draw.text((bpt(-2.5, 3.65)[0], bpt(-2.5, 3.65)[1]), "Twist CLOCKWISE to lock", fill=(20, 130, 70), font=f_dim)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "design_bayonet_wedge.png")


def make_glass_pocket():
    w, h = 1500, 960
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(34, bold=True)
    f_dim = get_font(26, bold=True)
    f_note = get_font(24, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 45), "DETAIL C: GLASS PRESS-FIT POCKET & 3× CRUSH-RIBS (UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.line([(40, 100), (w - 40, 100)], fill=(200, 205, 215), width=2)

    gx, gy, sg = 620, 530, 15.0
    r_wout, r_win, r_gl, r_ap = (POCKET_OD / 2) * sg, (POCKET_ID / 2) * sg, (GLASS_OD / 2) * sg, (ID / 2) * sg

    draw.ellipse([gx - r_wout, gy - r_wout, gx + r_wout, gy + r_wout], fill=(235, 238, 242), outline=(30, 35, 42), width=5)
    draw.ellipse([gx - r_win, gy - r_win, gx + r_win, gy + r_win], fill=(255, 255, 255), outline=(30, 35, 42), width=4)
    draw.ellipse([gx - r_gl, gy - r_gl, gx + r_gl, gy + r_gl], fill=(215, 238, 252), outline=(45, 115, 180), width=3)

    for deg in range(0, 360, 8):
        a1, a2 = math.radians(deg), math.radians(deg + 4)
        draw.line([(gx + r_ap * math.cos(a1), gy + r_ap * math.sin(a1)), (gx + r_ap * math.cos(a2), gy + r_ap * math.sin(a2))], fill=(100, 120, 145), width=3)

    for k in range(3):
        ang = math.radians(k * 120 + 30)
        ux, uy = math.cos(ang), math.sin(ang)
        nx, ny = -uy, ux
        rib = [
            (gx + (r_win + 2) * ux - 8 * nx, gy + (r_win + 2) * uy - 8 * ny),
            (gx + (r_win + 2) * ux + 8 * nx, gy + (r_win + 2) * uy + 8 * ny),
            (gx + (r_win - 14) * ux + 4 * nx, gy + (r_win - 14) * uy + 4 * ny),
            (gx + (r_win - 14) * ux - 4 * nx, gy + (r_win - 14) * uy - 4 * ny),
        ]
        draw.polygon(rib, fill=(210, 80, 40), outline=(140, 40, 15), width=2)

    shelf = (GLASS_OD - ID) / 2
    draw.text((gx - 125, gy - 55), f"Round Glass Lens\n Ø{GLASS_OD:.1f} × {GLASS_THICK:.1f} mm", fill=(25, 85, 145), font=f_dim)
    draw.text((gx - 155, gy + 35), f"Front Aperture Ø{ID:.1f} mm\n ({shelf:.2f} mm support shelf)", fill=(75, 90, 110), font=f_note)

    ang_wall = math.radians(-30)
    p_wall = (gx + (r_wout - 12) * math.cos(ang_wall), gy + (r_wout - 12) * math.sin(ang_wall))
    draw_arrow(draw, (gx + 390, gy - 210), p_wall, color=(30, 35, 42), width=3, both=False)
    draw.text((gx + 402, gy - 245), f"Pocket Wall Ø{POCKET_OD:.1f} OD\n(Ø{POCKET_ID:.1f} ID, {POCKET_WALL:.1f} mm wall,\n{POCKET_DEPTH:.1f} mm deep)", fill=(30, 35, 42), font=f_note)

    ang_rib = math.radians(30)
    p_rib = (gx + (r_win - 8) * math.cos(ang_rib), gy + (r_win - 8) * math.sin(ang_rib))
    draw_arrow(draw, (gx + 390, gy + 170), p_rib, color=(190, 60, 20), width=3, both=False)
    draw.text((gx + 402, gy + 140), "3× Compliant Crush-Ribs\n@ 120° (Ø41.85 mm grip,\n0.175 mm radial bump)", fill=(190, 60, 20), font=f_note)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "design_glass_pocket.png")


def make_rear_plan():
    w, h = 2000, 1700
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = get_font(36, bold=True)
    f_dim = get_font(24, bold=True)
    f_note = get_font(22, bold=False)

    draw.rectangle([24, 24, w - 24, h - 24], outline=(180, 185, 195), width=3)
    draw.text((55, 45), "POT LIGHT COVER REPLACEMENT — 2D REAR PLAN VIEW (CEILING SIDE, UNITS: mm)", fill=(20, 25, 35), font=f_title)
    draw.line([(40, 100), (w - 40, 100)], fill=(200, 205, 215), width=2)

    cx, cy, s = 960, 910, 16.5

    def circle(d_mm, fill=None, outline=(30, 35, 42), width=4):
        r = (d_mm / 2.0) * s
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)

    circle(OD, fill=(238, 240, 244), outline=(25, 30, 38), width=5)
    circle(RIM_ID, fill=(248, 249, 251), outline=(70, 75, 85), width=3)

    r_sin, r_sout = (SLOT_ID / 2.0) * s, (SLOT_OD / 2.0) * s
    for k in range(6):
        c_ang = k * 60.0
        pts_out, pts_in = [], []
        for step in range(36):
            a = math.radians(c_ang - SLOT_SPAN_DEG / 2 + step * (SLOT_SPAN_DEG / 35.0))
            pts_out.append((cx + r_sout * math.cos(a), cy + r_sout * math.sin(a)))
            pts_in.append((cx + r_sin * math.cos(a), cy + r_sin * math.sin(a)))
        draw.polygon(pts_out + list(reversed(pts_in)), fill=(55, 60, 70), outline=(25, 30, 38), width=3)

    circle(POCKET_OD, fill=(232, 236, 242), outline=(30, 35, 42), width=4)
    circle(POCKET_ID, fill=(255, 255, 255), outline=(30, 35, 42), width=3)
    circle(GLASS_OD, fill=(215, 238, 252), outline=(45, 115, 180), width=3)
    circle(ID, fill=(255, 255, 255), outline=(90, 110, 135), width=3)

    r_win = (POCKET_ID / 2.0) * s
    for k in range(3):
        ang = math.radians(k * 120 + 30)
        ux, uy = math.cos(ang), math.sin(ang)
        nx, ny = -uy, ux
        rib = [
            (cx + (r_win + 1) * ux - 5 * nx, cy + (r_win + 1) * uy - 5 * ny),
            (cx + (r_win + 1) * ux + 5 * nx, cy + (r_win + 1) * uy + 5 * ny),
            (cx + (r_win - 8) * ux + 2 * nx, cy + (r_win - 8) * uy + 2 * ny),
            (cx + (r_win - 8) * ux - 2 * nx, cy + (r_win - 8) * uy - 2 * ny),
        ]
        draw.polygon(rib, fill=(210, 80, 40))

    hw = (TAB_WIDTH / 2) * s
    for k in range(3):
        ang = math.radians(30.0 + k * 120.0)
        ux, uy = math.cos(ang), math.sin(ang)
        nx, ny = -uy, ux
        r_back, r_stem_out, r_tip = TAB_STEM_IN_R * s, TAB_STEM_OUT_R * s, TAB_TIP_R * s
        foot = [
            (cx + r_back * ux - hw * nx, cy + r_back * uy - hw * ny),
            (cx + r_tip * ux - hw * nx, cy + r_tip * uy - hw * ny),
            (cx + r_tip * ux + hw * nx, cy + r_tip * uy + hw * ny),
            (cx + r_back * ux + hw * nx, cy + r_back * uy + hw * ny),
        ]
        draw.polygon(foot, fill=(195, 224, 250), outline=(20, 80, 155), width=4)
        draw.line(
            [(cx + r_stem_out * ux - hw * nx, cy + r_stem_out * uy - hw * ny), (cx + r_stem_out * ux + hw * nx, cy + r_stem_out * uy + hw * ny)],
            fill=(20, 80, 155),
            width=2,
        )
        draw.line([(cx + 24 * s * ux, cy + 24 * s * uy), (cx + 38.5 * s * ux, cy + 38.5 * s * uy)], fill=(20, 110, 190), width=2)

    for xx in range(cx - int(41 * s), cx + int(41 * s), 32):
        draw.line([(xx, cy), (min(xx + 20, cx + int(41 * s)), cy)], fill=(190, 45, 45), width=3)
    draw.text((cx - int(42.5 * s), cy - 42), "A", fill=(190, 45, 45), font=f_title)
    draw.text((cx + int(41.2 * s), cy - 42), "A", fill=(190, 45, 45), font=f_title)

    draw_dim_h(draw, cx - (OD / 2) * s, cx + (OD / 2) * s, cy + 42.5 * s, cy + (OD / 2) * s, cy + (OD / 2) * s, f"OD = {OD:.1f} mm", f_dim, text_above=False, text_offset=8)
    draw_dim_h(draw, cx - (RIM_ID / 2) * s, cx + (RIM_ID / 2) * s, cy - 41.5 * s, cy - (RIM_ID / 2) * s, cy - (RIM_ID / 2) * s, f"Outer Rim Skirt ID = {RIM_ID:.1f} mm ({T_RIM:.1f} mm wall)", f_dim, text_above=True, text_offset=8)

    draw_arrow(draw, (cx + 660, cy - 220), (cx + TAB_TIP_R * s * math.cos(math.radians(30)), cy + TAB_TIP_R * s * math.sin(math.radians(30))), color=(20, 80, 155), width=3, both=False)
    draw.text((cx + 668, cy - 255), f"3× Bayonet L-Tabs @ 120°\n(rotated 30° onto solid bridges)\n{TAB_WIDTH:.1f} mm wide, Ø{2*TAB_TIP_R:.1f} tip", fill=(20, 80, 155), font=f_note)

    ang_s = math.radians(60)
    draw_arrow(draw, (cx + 630, cy + 360), (cx + 29.1 * s * math.cos(ang_s), cy + 29.1 * s * math.sin(ang_s)), color=(50, 55, 65), width=3, both=False)
    draw.text((cx + 638, cy + 335), f"6× Vent Slots @ 60°\nØ{SLOT_ID:.1f}–{SLOT_OD:.1f} mm ({(SLOT_OD-SLOT_ID)/2:.1f} mm wide)\n{SLOT_SPAN_DEG:.0f}° span, {60-SLOT_SPAN_DEG:.0f}° bridges", fill=(50, 55, 65), font=f_note)

    ang_g = math.radians(-135)
    draw_arrow(draw, (cx - 640, cy - 420), (cx + 22.0 * s * math.cos(ang_g), cy + 22.0 * s * math.sin(ang_g)), color=(190, 60, 20), width=3, both=False)
    draw.text((cx - 900, cy - 465), f"Glass Pocket Ø{POCKET_ID:.1f} ID / Ø{POCKET_OD:.1f} OD\n+ 3× Crush-Ribs (holds Ø{GLASS_OD:.1f} glass)", fill=(190, 60, 20), font=f_note)

    draw.text((cx - 120, cy - 55), f"Light Aperture\n   Ø{ID:.1f} mm", fill=(60, 75, 95), font=f_dim)

    img.resize((w // 2, h // 2), Image.LANCZOS).save(ASSET_DIR / "design_rear_plan.png")


if __name__ == "__main__":
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    make_cross_section()
    make_bayonet_wedge()
    make_glass_pocket()
    make_rear_plan()
    print(f"Generated 4 drawings in {ASSET_DIR}")

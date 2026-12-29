#!/usr/bin/env python3
"""Parametric 3D CAD generator for the 58 mm PLA ceiling hole cover (#8-32 x 1-1/2" hidden screw).

Generates 100% support-free STL & STEP files in output/:
  - output/hole_cover_faceplate.stl / .step   (Part 1: Ø72.2 mm flat-backed faceplate + 4x anti-spin guide posts)
  - output/hole_cover_toggle_bar.stl / .step  (Part 2: 70 x 16 x 7 mm toggle bar + conical screw funnel + #8-32 nut pocket)
  - output/hole_cover_plug.stl / .step        (Part 3: Ø11.8 mm flush press-fit cosmetic plug)
  - output/hole_cover_all_parts.stl           (All 3 parts laid out flat on Z=0 for single-plate printing)
"""

import math
from pathlib import Path
from build123d import *

OUT_DIR = Path(__file__).resolve().parent.parent / "output"

# =============================================================================
# Parametric Dimensions (mm) — synced with HOLE_COVER_DESIGN.md
# =============================================================================
# Part 1: Ceiling Faceplate
OD = 72.2                             # Matches true measured pot light trim ring OD (72.20 mm)
R_OD = OD / 2.0                       # 36.1 mm (7.1 mm radial overlap past Ø58.0 mm hole)
T_FACE = 1.6                          # Thin, opaque, flush profile (8 layers @ 0.20 mm)
FRONT_CHAMFER = 0.8                   # 0.8 mm x 45 deg front edge chamfer (100% flat back @ Z = 1.6)

D_COLLAR = 55.6
R_COLLAR_OUT = D_COLLAR / 2.0         # 27.8 mm (1.2 mm/side clearance in Ø58 mm hole)
T_COLLAR = 2.0
R_COLLAR_IN = R_COLLAR_OUT - T_COLLAR  # 25.8 mm
H_COLLAR = 8.4
Z_COLLAR_TOP = T_FACE + H_COLLAR      # 10.0 mm (flush with central boss top)
COLLAR_CHAMFER = 1.0

D_BOSS_OUT = 17.0
R_BOSS_OUT = D_BOSS_OUT / 2.0         # 8.5 mm
D_BOSS_IN = 12.0
R_BOSS_IN = D_BOSS_IN / 2.0           # 6.0 mm (fits #8-32 round head + #2 Robertson bit)
Z_SHELF_BOT = 7.0                     # Screw bearing plane (5.4 mm above ceiling surface)
T_SHELF = 3.0
Z_SHELF_TOP = Z_SHELF_BOT + T_SHELF   # 10.0 mm
D_SCREW_CLR = 4.6                     # Clears Ø4.17 mm #8-32 screw
R_SCREW_CLR = D_SCREW_CLR / 2.0       # 2.3 mm
STEP_LAYER_H = 0.20                   # 2-layer support-free counterbore bridge

RIB_COUNT = 4
T_RIB = 1.6
Z_RIB_TOP = 6.0

# 4x Reinforced Anti-Rotation Guide Posts flanking the 16.0 mm toggle bar (channel width = 17.6 mm, X-bay = 22.0 mm)
POST_X_CENTER = 14.25                 # X = 11.0 -> 17.5 mm (keeps exact 22.0 mm X-bay)
POST_LEN_X = 6.5
POST_Y_INNER = 8.8                    # 0.8 mm clearance/side over W_BAR = 16.0 mm
POST_THICK_Y = 5.0                    # Reinforced 5.0 mm upper thickness (Y = 8.8 -> 13.8 mm)
POST_BUTTRESS_Y = 19.2                # 45 deg outer buttress base (fuses cleanly into R=25.8..27.8 collar)
POST_BUTTRESS_Z_TOP = 15.0            # Buttress tapers out from Z = 15.0 -> 9.6 mm (~10x stronger in PLA)
POST_BUTTRESS_Z_KNEE = 9.6
Z_POST_TOP = 27.0                     # Engages toggle bar across 8.5–24.0 mm ceilings (5.4 mm overlap on 20 mm)
POST_CHAMFER = 2.0                    # 45 deg top inner lead-in funnels bar into channel (21.6 mm mouth)

# Part 2: Rear Toggle Bar (captive #8-32 hex nut + self-centering screw funnel + X-locking bulge)
L_BAR = 70.0                          # 6.0 mm overlap/side past Ø58 mm hole
W_BAR = 16.0
H_BAR = 7.0                           # 3.6 mm hex pocket + 1.5 mm bearing shelf + 1.9 mm conical funnel
R_BAR_CORNER = 3.0
BULGE_X = 19.6                        # Drops into 22.0 mm bay between X=±11.0 guide posts (±1.2 mm X lock)
BULGE_Y = 20.4                        # Extends 1.4 mm/side past Y=±8.8 post inner faces
BULGE_R = 3.0
AF_NUT_PKT = 9.05                     # +0.32 mm clearance over 8.73 mm #8-32 hex nut
H_NUT_PKT = 3.6                       # Recessed from top face (Z = 3.4 -> 7.0 mm)
FUNNEL_DEPTH = 1.9                    # 45 deg conical screw lead-in on underside (Ø8.4 -> Ø4.6 mm)
FUNNEL_R_BOT = R_SCREW_CLR + FUNNEL_DEPTH  # 4.2 mm (Ø8.4 mm entry mouth)

# Part 3: Flush Cosmetic Center Plug
D_PLUG = 11.8                         # 0.10 mm radial gap in Ø12.0 mm well
R_PLUG = D_PLUG / 2.0                 # 5.9 mm
T_PLUG = 1.4
PLUG_CHAMFER = 0.3
D_SKIRT = 11.6
R_SKIRT = D_SKIRT / 2.0               # 5.8 mm
R_SKIRT_IN = 4.4
H_PLUG_TOTAL = 3.2                    # 0.75 mm air gap below #8-32 round screw head (Z = 3.95)
PLUG_RIB_COUNT = 3
PLUG_RIB_PROTRUSION = 0.25            # Ø12.1 mm effective grip circle in Ø12.0 mm bore
PLUG_RIB_WIDTH = 0.8


def build_faceplate() -> Part:
    """Part 1: Flat-backed 1.6 mm ceiling faceplate with centering collar, radial ribs,
    support-free #8-32 screw well, and 4x buttressed anti-rotation guide posts."""
    with BuildPart() as bp:
        # 1. Main revolved body: 1.6 mm flat-backed faceplate (0.8 mm x 45 deg front chamfer) + collar + central boss
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(
                    (R_BOSS_IN, 0.0),
                    (R_OD - FRONT_CHAMFER, 0.0),
                    (R_OD, FRONT_CHAMFER),
                    (R_OD, T_FACE),
                    (R_COLLAR_OUT, T_FACE),
                    (R_COLLAR_OUT, Z_COLLAR_TOP - COLLAR_CHAMFER),
                    (R_COLLAR_OUT - COLLAR_CHAMFER, Z_COLLAR_TOP),
                    (R_COLLAR_IN, Z_COLLAR_TOP),
                    (R_COLLAR_IN, T_FACE),
                    (R_BOSS_OUT, T_FACE),
                    (R_BOSS_OUT, Z_SHELF_TOP),
                    (R_SCREW_CLR, Z_SHELF_TOP),
                    (R_SCREW_CLR, Z_SHELF_BOT),
                    (R_BOSS_IN, Z_SHELF_BOT),
                    (R_BOSS_IN, 0.0),
                )
            make_face()
        revolve(axis=Axis.Z)

        # 2. Support-free 2-layer sequential bridge at Z = 7.0 -> 7.4 mm
        with BuildSketch(Plane.XY.offset(Z_SHELF_BOT)):
            Circle(R_BOSS_IN + 0.1)
            Rectangle(D_SCREW_CLR, D_BOSS_IN + 0.4, mode=Mode.SUBTRACT)
        extrude(amount=STEP_LAYER_H)

        with BuildSketch(Plane.XY.offset(Z_SHELF_BOT + STEP_LAYER_H)):
            Circle(R_BOSS_IN + 0.1)
            Rectangle(D_SCREW_CLR, D_SCREW_CLR, mode=Mode.SUBTRACT)
        extrude(amount=STEP_LAYER_H)

        # 3. 4x radial stiffening ribs connecting central boss to centering collar
        with BuildSketch(Plane.XY.offset(T_FACE)):
            with PolarLocations(radius=0.0, count=RIB_COUNT):
                with Locations(((R_BOSS_OUT + R_COLLAR_IN) / 2.0, 0.0)):
                    Rectangle(R_COLLAR_IN - R_BOSS_OUT + 1.0, T_RIB)
        extrude(amount=Z_RIB_TOP - T_FACE)

        # 4. 4x reinforced anti-rotation guide posts flanking the 16.0 mm toggle bar
        # Upper post: 6.5 x 5.0 mm (Y = ±8.8..13.8, X = ±11.0..17.5), plus 45 deg outer buttress
        # widening to Y = ±19.2 mm below Z = 9.6 mm (fuses cleanly into the centering collar wall).
        for sx in (-1, 1):
            for sy in (-1, 1):
                with BuildPart(mode=Mode.PRIVATE) as post_bp:
                    with BuildSketch(Plane.YZ.offset(sx * POST_X_CENTER)):
                        y_in = sy * POST_Y_INNER
                        y_out = sy * (POST_Y_INNER + POST_THICK_Y)
                        y_but = sy * POST_BUTTRESS_Y
                        y_ch = sy * (POST_Y_INNER + POST_CHAMFER)
                        with BuildLine():
                            Polyline(
                                (y_in, T_FACE - 0.2),
                                (y_but, T_FACE - 0.2),
                                (y_but, POST_BUTTRESS_Z_KNEE),
                                (y_out, POST_BUTTRESS_Z_TOP),
                                (y_out, Z_POST_TOP),
                                (y_ch, Z_POST_TOP),
                                (y_in, Z_POST_TOP - POST_CHAMFER),
                                (y_in, T_FACE - 0.2),
                            )
                        make_face()
                    extrude(amount=POST_LEN_X / 2.0, both=True)
                insert(post_bp.part)

    return bp.part


def build_toggle_bar() -> Part:
    """Part 2: 70 x 16 x 7 mm rear toggle bar with 19.6 x 20.4 mm central X-locking bulge,
    captive #8-32 hex nut pocket, and 45 deg conical screw-guide funnel on underside."""
    r_hex_circ = AF_NUT_PKT / math.sqrt(3.0)
    with BuildPart() as bp:
        # Solid rounded bar + central X-locking bulge (trapped within 22.0 mm X-bay between guide posts)
        with BuildSketch(Plane.XY):
            RectangleRounded(L_BAR, W_BAR, R_BAR_CORNER)
            RectangleRounded(BULGE_X, BULGE_Y, BULGE_R)
        extrude(amount=H_BAR)

        # Captive #8-32 hex nut pocket recessed from top face (Z = 3.4 -> 7.0 mm)
        with BuildSketch(Plane.XY.offset(H_BAR)):
            RegularPolygon(radius=r_hex_circ, side_count=6, major_radius=True)
        extrude(amount=-H_NUT_PKT, mode=Mode.SUBTRACT)

        # Center Ø4.6 mm clearance through-hole
        with BuildSketch(Plane.XY):
            Circle(R_SCREW_CLR)
        extrude(amount=H_BAR + 1.0, mode=Mode.SUBTRACT)

        # 45 deg conical screw-guide funnel on bottom face (Z = 0 -> 1.9 mm, Ø8.4 -> Ø4.6 mm)
        # Prints 100% support-free and self-centers the #8-32 screw tip straight into the hex nut!
        with BuildPart(mode=Mode.PRIVATE) as funnel_bp:
            with BuildSketch(Plane.XZ):
                with BuildLine():
                    Polyline(
                        (0.0, -0.1),
                        (FUNNEL_R_BOT + 0.1, -0.1),
                        (R_SCREW_CLR, FUNNEL_DEPTH),
                        (0.0, FUNNEL_DEPTH),
                        (0.0, -0.1),
                    )
                make_face()
            revolve(axis=Axis.Z)
        insert(funnel_bp.part, mode=Mode.SUBTRACT)

    return bp.part


def build_plug() -> Part:
    """Part 3: Ø11.8 mm flush press-fit cosmetic plug with 3x crush-ribs."""
    with BuildPart() as bp:
        # Revolved disc + hollow skirt + 0.3 mm front micro-chamfer
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(
                    (0.0, 0.0),
                    (R_PLUG - PLUG_CHAMFER, 0.0),
                    (R_PLUG, PLUG_CHAMFER),
                    (R_PLUG, T_PLUG),
                    (R_SKIRT, T_PLUG),
                    (R_SKIRT, H_PLUG_TOTAL - 0.4),
                    (R_SKIRT - 0.4, H_PLUG_TOTAL),
                    (R_SKIRT_IN, H_PLUG_TOTAL),
                    (R_SKIRT_IN, T_PLUG),
                    (0.0, T_PLUG),
                    (0.0, 0.0),
                )
            make_face()
        revolve(axis=Axis.Z)

        # 3x compliant crush-ribs @ 120 deg on outer skirt (tapered lead-in at top)
        with BuildPart(mode=Mode.PRIVATE) as rib_bp:
            with BuildSketch(Plane.XZ):
                r_in = R_SKIRT - 0.3
                r_tip = R_SKIRT + PLUG_RIB_PROTRUSION
                with BuildLine():
                    Polyline(
                        (r_in, T_PLUG),
                        (r_tip, T_PLUG),
                        (r_tip, H_PLUG_TOTAL - 0.5),
                        (R_SKIRT - 0.2, H_PLUG_TOTAL),
                        (r_in, H_PLUG_TOTAL),
                        (r_in, T_PLUG),
                    )
                make_face()
            extrude(amount=PLUG_RIB_WIDTH / 2.0, both=True)

        with PolarLocations(radius=0.0, count=PLUG_RIB_COUNT):
            insert(rib_bp.part)

    return bp.part


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    faceplate = build_faceplate()
    toggle_bar = build_toggle_bar()
    plug = build_plug()

    export_stl(faceplate, str(OUT_DIR / "hole_cover_faceplate.stl"))
    export_step(faceplate, str(OUT_DIR / "hole_cover_faceplate.step"))

    export_stl(toggle_bar, str(OUT_DIR / "hole_cover_toggle_bar.stl"))
    export_step(toggle_bar, str(OUT_DIR / "hole_cover_toggle_bar.step"))

    export_stl(plug, str(OUT_DIR / "hole_cover_plug.stl"))
    export_step(plug, str(OUT_DIR / "hole_cover_plug.step"))

    # Combined single-plate STL with all 3 parts flat on Z = 0, neatly spaced
    all_parts = Compound(
        children=[
            faceplate,
            Pos(0, -50, 0) * toggle_bar,
            Pos(48, 0, 0) * plug,
        ]
    )
    export_stl(all_parts, str(OUT_DIR / "hole_cover_all_parts.stl"))

    for name, part in [
        ("faceplate", faceplate),
        ("toggle_bar", toggle_bar),
        ("plug", plug),
    ]:
        bb = part.bounding_box()
        vol_cm3 = part.volume / 1000.0
        mass_g = vol_cm3 * 1.24  # PLA density ~1.24 g/cm^3
        print(
            f"{name:12s}: valid={part.is_valid}  "
            f"size=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} mm)  "
            f"vol={vol_cm3:.2f} cm^3  est_PLA={mass_g:.1f} g"
        )

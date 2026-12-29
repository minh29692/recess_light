#!/usr/bin/env python3
"""Parametric 3D CAD generator for the 58 mm PLA ceiling hole cover (#8-32 x 1-1/2" hidden screw).

Generates 100% support-free STL & STEP files in output/:
  - output/hole_cover_faceplate.stl / .step   (Part 1: Ø72.2 mm flat-backed faceplate, 45° conical screw well,
                                               full-height ribs, 4x peaked buttressed guide posts, alignment marks)
  - output/hole_cover_toggle_bar.stl / .step  (Part 2: 70 x 20.4 x 7.2 mm toggle bar with side-entry captive
                                               #8-32 nut trap and 45° underside screw funnel)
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
Z_COLLAR_TOP = T_FACE + H_COLLAR      # 10.0 mm
COLLAR_CHAMFER = 1.0

# Reinforced Central Screw Boss — 45 deg internal conical seat (NO weak horizontal bridge!)
D_BOSS_OUT = 20.0                     # Widened 4.0 mm wall around Ø12.0 mm well
R_BOSS_OUT = D_BOSS_OUT / 2.0         # 10.0 mm
D_BOSS_IN = 12.0
R_BOSS_IN = D_BOSS_IN / 2.0           # 6.0 mm (fits #8-32 round head + #2 Robertson bit)
D_SCREW_CLR = 5.0                     # Generous +0.83 mm clearance over Ø4.17 mm #8-32 screw (zero drag)
R_SCREW_CLR = D_SCREW_CLR / 2.0       # 2.5 mm
Z_CONE_START = 5.0                    # 45 deg cone tapers R=6.0 -> R=2.5 over Z=5.0 -> 8.5 mm
Z_CONE_END = Z_CONE_START + (R_BOSS_IN - R_SCREW_CLR)  # 8.5 mm (#8-32 Ø8.0 head seats at Z = 7.0 mm!)
Z_BOSS_TOP = 10.5                     # 2.0 mm solid top collar above cone (hard min ceiling = 9.0 mm)

RIB_COUNT = 4
T_RIB = 2.0                           # Beefed-up 2.0 mm ribs extending FULL height to Z = 10.0 mm
Z_RIB_TOP = 10.0                      # Ties top of screw boss directly into faceplate & collar!

# 4x Reinforced Peaked Anti-Rotation Guide Posts (channel width = 17.6 mm, X-bay = 22.0 mm)
POST_X_CENTER = 14.25                 # X = 11.0 -> 17.5 mm
POST_LEN_X = 6.5
POST_Y_INNER = 8.8                    # 0.8 mm clearance/side over W_BAR = 16.0 mm
POST_THICK_Y = 5.0                    # Full 5.0 mm upper thickness (Y = 8.8 -> 13.8 mm)
POST_BUTTRESS_Y = 19.2                # 45 deg outer buttress base (fuses cleanly into collar)
POST_BUTTRESS_Z_TOP = 15.0
POST_BUTTRESS_Z_KNEE = 9.6
Z_POST_TOP = 27.0                     # 5.4 mm overlap on 20.0 mm ceiling (works 9.0–24.0 mm)
POST_PEAK_H = 2.5                     # Top 2.5 mm tapers at 45 deg on both Y faces to a sharp ridge (no flat perch!)

# Part 2: Rear Toggle Bar (70 mm KEPT + side-entry captive #8-32 nut trap + 45 deg screw funnel)
L_BAR = 70.0                          # 6.0 mm overlap/side past Ø58 mm hole (safe against chipped drywall)
W_BAR = 16.0
H_BAR = 7.2                           # 2.0 mm funnel + 3.5 mm captive nut slot + 1.7 mm solid roof
R_BAR_CORNER = 3.0
BULGE_X = 19.6                        # Drops into 22.0 mm bay between X=±11.0 guide posts (±1.2 mm X lock)
BULGE_Y = 20.4                        # Extends 1.4 mm/side past Y=±8.8 post inner faces
BULGE_R = 3.0
AF_NUT_SLOT = 8.95                    # +0.22 mm snug side-entry slot over 8.73 mm #8-32 hex nut
H_NUT_SLOT = 3.5                      # +0.32 mm vertical clearance over 3.18 mm nut
Z_NUT_BOT = 2.0                       # Directly above the 2.0 mm conical screw funnel
FUNNEL_DEPTH = 2.0                    # 45 deg conical screw lead-in on underside (Ø9.0 -> Ø5.0 mm)
FUNNEL_R_BOT = R_SCREW_CLR + FUNNEL_DEPTH  # 4.5 mm (Ø9.0 mm entry mouth)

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
    """Part 1: Flat-backed 1.6 mm ceiling faceplate with 45 deg conical screw well (no weak bridge),
    full-height Z=10.0 mm stiffening ribs, 4x peaked buttressed guide posts, and hidden alignment notches."""
    with BuildPart() as bp:
        # 1. Main revolved body: 1.6 mm flat-backed faceplate + centering collar + 45 deg conical screw boss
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
                    (R_BOSS_OUT, Z_BOSS_TOP),
                    (R_SCREW_CLR, Z_BOSS_TOP),
                    (R_SCREW_CLR, Z_CONE_END),
                    (R_BOSS_IN, Z_CONE_START),
                    (R_BOSS_IN, 0.0),
                )
            make_face()
        revolve(axis=Axis.Z)

        # 2. 4x FULL-HEIGHT (Z = 1.6 -> 10.0 mm) radial stiffening ribs tying boss top to collar & faceplate
        with BuildSketch(Plane.XY.offset(T_FACE)):
            with PolarLocations(radius=0.0, count=RIB_COUNT):
                with Locations(((R_BOSS_OUT + R_COLLAR_IN) / 2.0, 0.0)):
                    Rectangle(R_COLLAR_IN - R_BOSS_OUT + 1.4, T_RIB)
        extrude(amount=Z_RIB_TOP - T_FACE)

        # 3. Hidden alignment tick notches at 0 deg & 180 deg on front rim of Ø12.0 mm well
        # Shows toggle-bar channel (X-axis) from below; completely hidden once flush plug is installed.
        for sx in (-1, 1):
            with BuildPart(mode=Mode.PRIVATE) as notch_bp:
                with BuildSketch(Plane.XY):
                    with Locations((sx * (R_BOSS_IN + 0.3), 0.0)):
                        Polygon(
                            (sx * 0.6, 0.0),
                            (-sx * 0.5, 0.7),
                            (-sx * 0.5, -0.7),
                        )
                extrude(amount=1.4)
            insert(notch_bp.part, mode=Mode.SUBTRACT)

        # 4. 4x reinforced peaked anti-rotation guide posts
        # Full 5.0 mm body + 45 deg outer buttress fused into collar + 45 deg peaked ridge tip (no flat perch!)
        for sx in (-1, 1):
            for sy in (-1, 1):
                with BuildPart(mode=Mode.PRIVATE) as post_bp:
                    with BuildSketch(Plane.YZ.offset(sx * POST_X_CENTER)):
                        y_in = sy * POST_Y_INNER
                        y_out = sy * (POST_Y_INNER + POST_THICK_Y)
                        y_mid = sy * (POST_Y_INNER + POST_THICK_Y / 2.0)  # 45 deg peak ridge at Y = ±11.3 mm
                        y_but = sy * POST_BUTTRESS_Y
                        with BuildLine():
                            Polyline(
                                (y_in, T_FACE - 0.2),
                                (y_but, T_FACE - 0.2),
                                (y_but, POST_BUTTRESS_Z_KNEE),
                                (y_out, POST_BUTTRESS_Z_TOP),
                                (y_out, Z_POST_TOP - POST_PEAK_H),
                                (y_mid, Z_POST_TOP),
                                (y_in, Z_POST_TOP - POST_PEAK_H),
                                (y_in, T_FACE - 0.2),
                            )
                        make_face()
                    extrude(amount=POST_LEN_X / 2.0, both=True)
                insert(post_bp.part)

    return bp.part


def build_toggle_bar() -> Part:
    """Part 2: 70 x 16 x 7.2 mm rear toggle bar with 19.6 x 20.4 mm X-locking bulge,
    side-entry captive #8-32 hex nut trap (solid roof — impossible to pop out!), and 45 deg screw funnel."""
    r_hex_circ = AF_NUT_SLOT / math.sqrt(3.0)
    half_af = AF_NUT_SLOT / 2.0
    with BuildPart() as bp:
        # 1. Solid rounded bar + central X-locking bulge
        with BuildSketch(Plane.XY):
            RectangleRounded(L_BAR, W_BAR, R_BAR_CORNER)
            RectangleRounded(BULGE_X, BULGE_Y, BULGE_R)
        extrude(amount=H_BAR)

        # 2. Side-entry captive #8-32 hex nut slot (Z = 2.0 -> 5.5 mm, opens out +Y side)
        # Solid 1.7 mm roof above (Z = 5.5 -> 7.2 mm) bridges 8.95 mm cleanly with zero supports!
        # Hex back nose centered at (0, 0) locks nut concentric with screw hole and prevents spinning.
        with BuildSketch(Plane.XY.offset(Z_NUT_BOT)):
            with BuildLine():
                Polyline(
                    (-half_af, BULGE_Y / 2.0 + 1.0),
                    (-half_af, -r_hex_circ / 2.0),
                    (0.0, -r_hex_circ),
                    (half_af, -r_hex_circ / 2.0),
                    (half_af, BULGE_Y / 2.0 + 1.0),
                    (-half_af, BULGE_Y / 2.0 + 1.0),
                )
            make_face()
        extrude(amount=H_NUT_SLOT, mode=Mode.SUBTRACT)

        # 3. Center Ø5.0 mm screw clearance through-hole
        with BuildSketch(Plane.XY):
            Circle(R_SCREW_CLR)
        extrude(amount=H_BAR + 1.0, mode=Mode.SUBTRACT)

        # 4. 45 deg conical screw-guide funnel on bottom face (Z = 0 -> 2.0 mm, Ø9.0 -> Ø5.0 mm)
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

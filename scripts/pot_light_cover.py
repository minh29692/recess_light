import math
from build123d import *

# =============================================================================
# Parametric Pot Light Cover Replacement (all dimensions in mm)
# See MEASUREMENT.md and DESIGN.md for full photogrammetric & housing specs.
# =============================================================================
OD = 72.2
T_RIM = 2.4
RIM_ID = OD - 2 * T_RIM          # 67.4 mm (clears 65.6 mm housing OD by 0.9 mm/side)
H_TOTAL = 8.5
T_FACE = 1.4
ID = 38.7                        # 1.65 mm front support shelf for Ø42.0 mm glass

# Glass Press-Fit Pocket (holds Ø42.0 x 2.1 mm round glass lens with FDM clearance)
POCKET_ID = 42.5
POCKET_DEPTH = 2.5
POCKET_WALL = 2.0
POCKET_OD = POCKET_ID + 2 * POCKET_WALL  # 46.5 mm
RIB_COUNT = 3                    # 3x @ 120 deg kinematic press-fit centering
RIB_PROTRUSION = 0.175           # Ø42.15 mm effective grip circle (snug after ~0.2 mm FDM bore shrinkage)
RIB_WIDTH = 0.8

# Perimeter Vent Slots (6x @ 60 deg)
SLOT_COUNT = 6
SLOT_ID = 57.0
SLOT_OD = 59.4
SLOT_SPAN_DEG = 35.0
SLOT_MID_R = (SLOT_ID + SLOT_OD) / 4.0   # 29.1 mm
SLOT_W = (SLOT_OD - SLOT_ID) / 2.0       # 1.2 mm

# Twist-Lock Bayonet L-Tabs (3x @ 120 deg, clockwise lock looking up from -Z)
TAB_COUNT = 3
TAB_WIDTH = 6.3                  # clears 7.2 mm housing entry slot (0.45 mm/side at R = 30.5 mm)
TAB_ARC_DEG = math.degrees(TAB_WIDTH / 30.5)  # ~11.83 deg cylindrical arc (prevents flat-chord corner binding)
TAB_STEM_IN_R = 28.65            # Ø57.3 mm (0.15 mm clear of Ø57.0 housing wall)
TAB_STEM_OUT_R = 29.55           # Ø59.1 mm (0.90 mm upper neck, fits 1.2 mm locking channel)
TAB_TIP_R = 31.1                 # Ø62.2 mm (1.55 mm catch overhang, 0.4 mm clear of Ø63.0)
TAB_H_ENTRY = 6.6                # flat underside height above inner collar (Z = 8.0 mm)
TAB_FOOT_THICK = 0.8             # outer tip thickness: Z = 1.4 + 6.6 + 0.8 = 8.8 mm (+0.3 mm above rim)
TAB_FOOT_ROOT_THICK = 1.1        # top taper at stem root (Z = 9.1 mm) for ~1.9x cantilever bending strength
TAB_UNDER_CHAMFER = 0.15         # small underside corner bevel (R = 29.55 -> 29.70, clears Ø59.4 ledge)
TAB_ROOT_FILLET = 1.2            # inner buttress offset (2.10 mm total lower stem thickness, Z = 1.4 -> 4.8 mm)
TAB_BUTTRESS_Z = 4.8             # top of thick lower pedestal; 45 deg taper finishes at Z = 6.0 mm (2.0 mm upper neck)
TAB_OUTER_FILLET = 0.8           # outer base gusset below housing face (Z = 1.4 -> 2.2 mm)
TAB_SIDE_GUSSET_W = 0.8          # tangential base gusset width per side (resists twist-lock torque)
TAB_SIDE_GUSSET_H = 1.0          # tangential base gusset height (Z = 1.4 -> 2.4 mm)

# --- Build canonical feature solids outside/in Mode.PRIVATE for exact polar arrays ---
# Canonical vent slot cutter (centered at 0 deg)
with BuildPart() as slot_bp:
    with BuildSketch(Plane.XY):
        half_ang = math.radians(SLOT_SPAN_DEG / 2.0)
        r_in = SLOT_ID / 2.0
        r_out = SLOT_OD / 2.0
        r_mid = SLOT_MID_R
        p_in_1 = (r_in * math.cos(-half_ang), r_in * math.sin(-half_ang))
        p_in_mid = (r_in, 0.0)
        p_in_2 = (r_in * math.cos(half_ang), r_in * math.sin(half_ang))
        p_out_2 = (r_out * math.cos(half_ang), r_out * math.sin(half_ang))
        p_out_mid = (r_out, 0.0)
        p_out_1 = (r_out * math.cos(-half_ang), r_out * math.sin(-half_ang))
        end_ang_ext = (SLOT_W / 2.0) / r_mid
        p_cap_pos = (r_mid * math.cos(half_ang + end_ang_ext), r_mid * math.sin(half_ang + end_ang_ext))
        p_cap_neg = (r_mid * math.cos(-half_ang - end_ang_ext), r_mid * math.sin(-half_ang - end_ang_ext))
        with BuildLine():
            ThreePointArc(p_in_1, p_in_mid, p_in_2)
            ThreePointArc(p_in_2, p_cap_pos, p_out_2)
            ThreePointArc(p_out_2, p_out_mid, p_out_1)
            ThreePointArc(p_out_1, p_cap_neg, p_in_1)
        make_face()
    extrude(amount=T_FACE + 1.0)
slot_cutter = Pos(0, 0, -0.5) * slot_bp.part

# Canonical compliant crush-rib (centered at 0 deg, protruding inward from POCKET_ID/2)
with BuildPart() as rib_bp:
    with BuildSketch(Plane.XZ):
        r_wall = POCKET_ID / 2.0 + 0.2
        r_tip = POCKET_ID / 2.0 - RIB_PROTRUSION
        z_bot = T_FACE
        z_ch = T_FACE + POCKET_DEPTH - 0.4
        z_top = T_FACE + POCKET_DEPTH
        with BuildLine():
            Polyline(
                (r_tip, z_bot),
                (r_wall, z_bot),
                (r_wall, z_top),
                (POCKET_ID / 2.0, z_top),
                (r_tip, z_ch),
                (r_tip, z_bot),
            )
        make_face()
    extrude(amount=RIB_WIDTH / 2.0, both=True)
crush_rib = rib_bp.part


def _annular_sector_face(r_in: float, r_out: float, half_deg: float, z: float):
    """Build a centered annular sector face on Plane.XY at height z."""
    ha = math.radians(half_deg)
    p_in_1 = (r_in * math.cos(-ha), r_in * math.sin(-ha))
    p_in_m = (r_in, 0.0)
    p_in_2 = (r_in * math.cos(ha), r_in * math.sin(ha))
    p_out_2 = (r_out * math.cos(ha), r_out * math.sin(ha))
    p_out_m = (r_out, 0.0)
    p_out_1 = (r_out * math.cos(-ha), r_out * math.sin(-ha))
    with BuildSketch(Plane.XY.offset(z)) as sk:
        with BuildLine():
            ThreePointArc(p_in_1, p_in_m, p_in_2)
            Line(p_in_2, p_out_2)
            ThreePointArc(p_out_2, p_out_m, p_out_1)
            Line(p_out_1, p_in_1)
        make_face()
    return sk.sketch


# Canonical twist-lock bayonet L-tab (centered at 0 deg, curved cylindrical arc)
# Flat 90 deg L-foot underside at Z = 8.0 mm (6.6 mm above collar) with 0.15 mm root bevel,
# top-tapered L-foot (1.1 mm at stem -> 0.8 mm at tip), and 4-sided base gussets.
z_under = T_FACE + TAB_H_ENTRY                     # 8.0 mm
z_tip_top = z_under + TAB_FOOT_THICK               # 8.8 mm (+0.3 mm above rim)
z_root_top = z_under + TAB_FOOT_ROOT_THICK         # 9.1 mm (top taper at stem root)
half_tab_deg = TAB_ARC_DEG / 2.0
side_gusset_deg = math.degrees(TAB_SIDE_GUSSET_W / ((TAB_STEM_IN_R + TAB_STEM_OUT_R) / 2.0))

with BuildPart() as tab_bp:
    # 1. Curved cylindrical L-profile (revolved around Z-axis for true radial clearance & shell stiffness)
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (TAB_STEM_IN_R - TAB_ROOT_FILLET, 0.0),
                (TAB_STEM_OUT_R + TAB_OUTER_FILLET, 0.0),
                (TAB_STEM_OUT_R + TAB_OUTER_FILLET, T_FACE),
                (TAB_STEM_OUT_R, T_FACE + TAB_OUTER_FILLET),
                (TAB_STEM_OUT_R, z_under - TAB_UNDER_CHAMFER),
                (TAB_STEM_OUT_R + TAB_UNDER_CHAMFER, z_under),
                (TAB_TIP_R, z_under),
                (TAB_TIP_R, z_tip_top),
                (TAB_STEM_OUT_R, z_root_top),
                (TAB_STEM_IN_R, z_root_top),
                (TAB_STEM_IN_R, TAB_BUTTRESS_Z + TAB_ROOT_FILLET),
                (TAB_STEM_IN_R - TAB_ROOT_FILLET, TAB_BUTTRESS_Z),
                (TAB_STEM_IN_R - TAB_ROOT_FILLET, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z, revolution_arc=TAB_ARC_DEG)

    # Rotate main curved tab so it is symmetric about 0 deg before adding symmetric side gussets
    tab_main = Rot(0, 0, -half_tab_deg) * tab_bp.part

with BuildPart() as gusset_bp:
    # 2. Tangential side base gussets (tapered loft from Z = 1.4 to 2.4 mm, resists twist-lock torque)
    s_bot = _annular_sector_face(TAB_STEM_IN_R, TAB_STEM_OUT_R, half_tab_deg + side_gusset_deg, T_FACE)
    s_top = _annular_sector_face(TAB_STEM_IN_R, TAB_STEM_OUT_R, half_tab_deg, T_FACE + TAB_SIDE_GUSSET_H)
    loft([s_bot, s_top])
    # Embed 0.4 mm into floor for clean boolean union
    s_anchor = _annular_sector_face(TAB_STEM_IN_R, TAB_STEM_OUT_R, half_tab_deg + side_gusset_deg, T_FACE - 0.4)
    extrude(s_anchor, amount=0.4)

bayonet_tab = tab_main + gusset_bp.part

# --- Assemble main pot light cover ---
with BuildPart() as bp:
    # 1. Revolved trim ring body (front face + 8.5 mm outer skirt + glass pocket wall)
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (ID / 2, 0.0),
                (OD / 2 - 0.4, 0.0),
                (OD / 2, 0.4),
                (OD / 2, H_TOTAL),
                (RIM_ID / 2, H_TOTAL),
                (RIM_ID / 2, T_FACE),
                (POCKET_OD / 2, T_FACE),
                (POCKET_OD / 2, T_FACE + POCKET_DEPTH),
                (POCKET_ID / 2, T_FACE + POCKET_DEPTH),
                (POCKET_ID / 2, T_FACE),
                (ID / 2, T_FACE),
                (ID / 2, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)

    # 2. Subtract 6 perimeter vent slots (every 60 deg)
    for k in range(SLOT_COUNT):
        add(Rot(0, 0, k * 60.0) * slot_cutter, mode=Mode.SUBTRACT)

    # 3. Add 3 compliant crush-ribs inside glass pocket (120 deg kinematic centering)
    for k in range(RIB_COUNT):
        add(Rot(0, 0, 30.0 + k * 120.0) * crush_rib, mode=Mode.ADD)

    # 4. Add 3 twist-lock bayonet L-tabs (every 120 deg, rotated 30 deg onto solid bridges between vent slots)
    for k in range(TAB_COUNT):
        add(Rot(0, 0, 30.0 + k * 120.0) * bayonet_tab, mode=Mode.ADD)

result = bp.part

if __name__ == "__main__":
    from pathlib import Path

    out_dir = Path(__file__).resolve().parent.parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    export_stl(result, str(out_dir / "pot_light_cover.stl"), tolerance=0.03)
    export_step(result, str(out_dir / "pot_light_cover.step"))
    print(f"Exported STL and STEP to {out_dir}")

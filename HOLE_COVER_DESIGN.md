# 3D-Printable 58 mm Ceiling Hole Cover — Design Specification (PLA + #8-32 Hidden Screw)

This document defines the mechanical design, parametric geometry, off-the-shelf hardware selection, 2D engineering drawings, and FDM printing guidelines for a **100% PLA-printable, zero-creep, support-free** blanking cover to close a **Ø58 mm circular ceiling hole** left after removing a recessed pot light.

---

## 1. Design Goals & Hardware Selection

Removing a mini recessed pot light leaves an unfinished **Ø58.0 mm** circular cutout in the ceiling (typically `1/2"` / `12.7 mm` or `5/8"` / `15.9 mm` gypsum drywall) along with minor paint chipping or ragged drywall paper around the rim.

Because **PLA** is stiff (`E ≈ 3200 MPa`) and creeps under sustained bending load, plastic spring clips are prone to cracking during insertion or sagging over time. Instead, this design uses a **single standard `#8-32 × 1-1/2"` machine screw and hex nut** hidden inside a recessed central counterbore covered by a flush snap-in PLA plug:

1. **Zero PLA Flex / Zero Creep:** All clamping load is carried in compression by rigid PLA and steel threads—never bends or sags over time.
2. **Clean, Hidden Fastener:** Low-profile matte faceplate (`Ø72.2 mm` OD, matching the original pot light trim ring in [MEASUREMENT.md](MEASUREMENT.md) with `7.1 mm` radial overlap) and a tiny **`Ø11.8 mm` flush press-fit center plug** that completely hides the screw head.
3. **Blind Installation from Below:** The `70 mm` rear toggle bar threads onto the screw tip, tilts cleanly through the `Ø58 mm` hole (`~36°`), flattens behind the drywall, and tightens dead-flush with a `#2` Robertson (square) screwdriver.
4. **Universal Ceiling Thickness:** Works on **`8.5 mm` to `25 mm` (`3/8"` to `1"`)** ceilings, covering `3/8"`, `1/2"`, and `5/8"` drywall with generous spare thread (`8.4 mm` collar/boss height sets the hard minimum).
5. **100% Support-Free FDM Printing:** All 3 parts print flat with zero supports (~`25 g` PLA total, ~40 minutes print time).

### Required Off-the-Shelf Hardware (Home Depot / Hardware Store)
| Item | Specification | Key Dimensions | Notes |
| :--- | :--- | :--- | :--- |
| **1× Machine Screw** | **`#8-32 × 1-1/2"` Round Head Square Drive** (Robertson `#2`) | Shaft `Ø4.17 mm` × `38.10 mm` long; Head `Ø7.85–8.2 mm` × `3.05 mm` tall | Zinc-plated or stainless steel. |
| **1× Hex Nut** | **`#8-32` Machine Screw Hex Nut** | `11/32"` (`8.73 mm`) AF × `1/8"` (`3.18 mm`) thick | Use a **standard hex nut** (not a Nyloc lock nut) so it spins freely without stripping the PLA hex pocket. |

> [!IMPORTANT]
> **Electrical & Building Code Safety:** Before sealing any former pot light opening, confirm that all wiring has been disconnected or properly terminated inside an accessible, code-compliant electrical junction box (per NEC/CEC, active wire splices must not be buried loose behind a non-accessible cover). This 3D-printed PLA cover is intended for **unheated, non-fire-rated residential ceilings** only.

---

## 2. Parametric CAD Architecture

All faceplate features are concentric about the Z-axis (`X = 0, Y = 0`), with **`Z = 0`** at the **front visible ceiling face** (build plate plane) and **`+Z`** extending upward into the ceiling cavity.

### 2.1 Primary Parameters

#### Target Opening & Hardware Clearances
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Ceiling hole diameter | `D_hole` | `58.0 mm` | Tolerates `56.5–59.5 mm` (`±1.5 mm`) drywall cuts |
| Supported ceiling thickness | `T_ceiling` | `8.5–25.0 mm` | Nominal `12.7 mm` (`1/2"` drywall); covers `3/8"`, `1/2"`, `5/8"`, and `1"` panels (hard min `8.4 mm` set by collar/boss height) |
| Screw clearance hole | `D_screw_clr` | `4.6 mm` | `+0.43 mm` clearance over `Ø4.17 mm` `#8-32` screw |
| Captive hex nut pocket | `AF_nut_pkt` × `H_nut_pkt` | `9.05 mm` AF × `3.6 mm` | `+0.32 mm` FDM clearance over `8.73 mm` `#8-32` hex nut (anti-rotation locked) |

#### Part 1 — Ceiling Faceplate (`output/hole_cover_faceplate.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Faceplate outer diameter | `OD` | `72.2 mm` | Matches true measured pot light trim ring OD in [MEASUREMENT.md](MEASUREMENT.md) (`7.1 mm` radial overlap past `Ø58 mm` hole) |
| Faceplate thickness | `t_face` | `1.6 mm` | Thin, flush, 100% opaque disc (`8` layers @ `0.20 mm`); **100% flat back** presses dead-flush against drywall |
| Front outer edge chamfer | `C_front` | `0.8 mm × 45°` | Visible front-side chamfer softens edge shadow and prints cleanly face-down with zero supports |
| Centering collar OD / ID / height | `D_collar` / `H_collar` | `Ø55.6` / `Ø51.6` × `8.4 mm` | `1.2 mm`/side clearance in `Ø58 mm` hole (`Z = 1.6 → 10.0 mm`, `1.0 mm × 45°` top chamfer) |
| Recessed screw boss OD / ID | `D_boss_out` / `D_boss_in` | `Ø17.0 mm` / `Ø12.0 mm` | `2.5 mm` wall; `Ø12.0 mm` well fits `Ø8.2 mm` round head + `#2` Robertson screwdriver |
| Screw bearing shelf Z-level | `Z_shelf` / `t_shelf` | `Z = 7.0 → 10.0 mm` (`3.0 mm`) | Hides `3.05 mm` screw head (`Z = 3.95 → 7.0 mm`), leaving `0.75 mm` air gap above the `3.2 mm` plug; uses 2-layer (`0.4 mm`) support-free step-bridge |
| Radial stiffening ribs | `N_ribs` × `t_rib` | `4× @ 90°` × `1.6 mm` | Connects central boss to centering collar (`Z = 1.6 → 6.0 mm`) to prevent center bowing under screw tension |
| Anti-rotation guide posts | `4×` (`6 × 3 mm`, `Z = 20.0`) | `17.6 mm` channel (`21.6 mm` mouth) | Located at `X = ±14.0 mm, Y = ±(8.8 → 11.8 mm)` with `2.0 mm × 45°` top inner lead-in chamfers; self-funnels the `16.0 mm` toggle bar into the channel and makes spinning impossible during tightening or removal (`3/8"`–`5/8"` drywall) |

#### Part 2 — Rear Toggle Bar (`output/hole_cover_toggle_bar.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Toggle bar length × width × height | `L_bar` × `W_bar` × `H_bar` | `70.0 × 16.0 × 7.0 mm` | `6.0 mm` solid drywall overlap per side; `3.0 mm` corner fillets; tilts cleanly through `Ø58 mm` hole at `~36°` |
| Central X-locking bulge | `B_x` × `B_y` | `19.6 × 20.4 mm` (`R = 3.0`) | Drops into the `22.0 mm` bay between the left (`X = -11`) and right (`X = +11`) guide posts, locking **X within `±1.2 mm`** and **Y within `±0.8 mm`** so the `#8-32` screw always lands inside the `Ø8.4 mm` funnel (`±2.1 mm` capture radius) |
| Captive `#8-32` hex pocket | `AF_nut_pkt` × `H_nut_pkt` | `9.05 mm` AF × `3.6 mm` deep | Recessed into top face (`Z = 3.4 → 7.0 mm`), leaving a `1.5 mm` solid flat bearing shelf directly below the nut |
| Conical screw-guide funnel | `D_funnel` × `H_funnel` | `Ø8.4 → Ø4.6 mm` (`45°`, `1.9 mm` deep) | Built into the underside of the toggle bar (`Z = 0 → 1.9 mm`, prints 100% support-free); automatically self-centers the `#8-32` screw tip straight into the captive hex nut |

#### Part 3 — Flush Cosmetic Center Plug (`output/hole_cover_plug.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Plug front disc diameter × thickness | `D_plug` × `t_plug` | `Ø11.8 mm` × `1.4 mm` | Sits dead-flush at `Z = 0` inside `Ø12.0 mm` well (`0.3 mm × 45°` front micro-chamfer) |
| Press-fit hollow skirt | `D_skirt` × `H_skirt` | `Ø11.6 mm` × `1.8 mm` | Total plug height `3.2 mm` (`0.75 mm` clear of screw head); 3× `0.25 mm` crush-ribs @ `120°` (`Ø12.1 mm` effective grip for snug, zero-creep friction fit) |

### 2.2 2D Engineering Drawings

All three drawings are generated to scale by [scripts/generate_hole_cover_drawings.py](scripts/generate_hole_cover_drawings.py).

**1. Section A–A: Installed Diametral Cross-Section (`hole_cover_cross_section.png`)**

![Section A-A installed diametral cross-section](asset/hole_cover_cross_section.png)

*Full assembled cover installed in standard `1/2"` (`12.7 mm`) drywall (`Ø58.0 mm` hole), showing the flat-backed `1.6 mm` thin faceplate (`Ø72.2 mm` OD with `0.8 mm × 45°` front chamfer), `Ø55.6 mm` centering collar, `4×` anti-rotation guide posts (`Z = 20.0 mm`), recessed `Ø12.0 mm` screw well with `3.0 mm` bearing shelf, `#8-32 × 1-1/2"` round head screw (`24.2 mm` spare thread above nut), `70.0 × 16.0 × 7.0 mm` rear toggle bar with `45°` conical screw funnel and captive `#8-32` hex nut, and the flush `Ø11.8 mm` cosmetic plug hiding the screw head.*

**2. Detail B: Recessed Screw Well, Support-Free Bridge & Flush Plug (`hole_cover_screw_detail.png`)**

![Detail B recessed screw well and flush plug](asset/hole_cover_screw_detail.png)

*Zoomed section of the central boss (`Z = 0 → 10.0 mm`) showing the `#8-32` round head (`Ø8.0 × 3.05 mm`) seated against the `3.0 mm` solid bearing shelf (`Z = 7.0 → 10.0 mm`), the 2-layer (`0.4 mm`) support-free step-bridge, the `0.75 mm` air clearance gap, and the `Ø11.8 mm` flush plug with 3× crush-ribs.*

**3. Rear Orthographic Plan View & Toggle Bar Detail (`hole_cover_rear_plan.png`)**

![Rear orthographic plan view and toggle bar](asset/hole_cover_rear_plan.png)

*Left: Ceiling-side plan view of the flat-backed faceplate showing the `Ø72.2 mm` outer perimeter, `Ø58.0 mm` hole reference, `Ø55.6 mm` centering collar, 4× radial stiffening ribs, 4× anti-rotation guide posts (`17.6 mm` channel), and `Ø17.0 mm` central boss. Right: Top & side views of the `70.0 × 16.0 × 7.0 mm` rear toggle bar showing its captive `9.05 mm` AF `#8-32` hex nut pocket and `45°` conical screw-guide funnel (`Ø8.4 → Ø4.6 mm`).*

---

## 3. Thread Stack-Up & Mechanical Verification

With the `#8-32` screw head seated at **`Z = 7.0 mm`** (`5.4 mm` above the `Z = 1.6 mm` ceiling surface) and a `1-1/2"` (`38.10 mm`) shaft, the screw tip reaches **`Z = 45.10 mm`**:

| Ceiling Thickness | Top of Ceiling (`Z`) | Captive Nut Position (`Z`) | Spare Thread Above Nut | Fit Status |
| :--- | :---: | :---: | :---: | :---: |
| **`3/8"` (`9.5 mm`) Drywall** | `11.1 mm` | `14.5 → 17.7 mm` | `+27.4 mm` | 100% full engagement |
| **`1/2"` (`12.7 mm`) Drywall** | `14.3 mm` | `17.7 → 20.9 mm` | `+24.2 mm` | 100% full engagement |
| **`5/8"` (`15.9 mm`) Drywall** | `17.5 mm` | `20.9 → 24.1 mm` | `+21.0 mm` | 100% full engagement |
| **`1"` (`25.4 mm`) Wood/Plaster** | `27.0 mm` | `30.4 → 33.6 mm` | `+11.5 mm` | 100% full engagement |

- **Load Path:** Tightening the `#8-32` screw pulls the `70.0 mm` toggle bar flat against the upper drywall surface and transfers compressive clamping load through the `3.0 mm` bearing shelf and 4× radial stiffening ribs into the faceplate perimeter—zero cantilever bending in PLA and **zero creep over time**.
- **Support-Free Counterbore:** Instead of printing a floating circular `Ø4.6 mm` hole over a `Ø12.0 mm` void (which would sag without supports), the CAD model cuts a standard 2-layer (`0.2 mm` × 2) sequential bridge (`4.6 × 12.0 mm` slot → `4.6 × 4.6 mm` square → `Ø4.6 mm` circle) directly below the bearing shelf so it bridges cleanly in PLA with zero supports and zero post-processing.

---

## 4. Material & Recommended Print Settings (PLA)

All three parts are optimized for standard **PLA** (matte white recommended to match flat ceiling paint) and print **100% support-free** on a `0.4 mm` nozzle.

| Setting | Part 1: Faceplate | Part 2: Toggle Bar | Part 3: Cosmetic Plug | Why |
| :--- | :--- | :--- | :--- | :--- |
| **STL File** | [hole_cover_faceplate.stl](output/hole_cover_faceplate.stl) | [hole_cover_toggle_bar.stl](output/hole_cover_toggle_bar.stl) | [hole_cover_plug.stl](output/hole_cover_plug.stl) | All 3 can be printed on one build plate (~`20 g`, ~35 min). |
| **Orientation** | **Front face down (`Z = 0`)** | **Flat on bottom (hex pocket UP)** | **Front face down (`Z = 0`)** | Textured PEI gives both visible faces a matching matte finish. |
| **Layer Height** | **`0.20 mm`** *(or `0.16 mm`)* | **`0.20 mm`** | **`0.16 mm`** | `0.20 mm` matches the exact `0.20 mm` 2-layer step-bridge inside the screw well. |
| **Walls / Perimeters** | `4` walls + **Arachne** | `4` walls | `3` walls | Makes the collar, ribs, and `2.5 mm` screw boss wall 100% solid. |
| **Infill** | `25%` Gyroid | `40%` Gyroid | `20%` Gyroid | Solid screw bearing strength without wasting filament. |
| **Supports** | **None (Disabled)** | **None (Disabled)** | **None (Disabled)** | Internal 2-layer step-bridge prints cleanly without supports. |

---

## 5. Regenerating Drawings & 3D Models

```bash
source .venv/bin/activate

# Regenerate 2D engineering drawings in asset/
python3 scripts/generate_hole_cover_drawings.py

# Regenerate 3D STL & STEP files in output/
python3 scripts/hole_cover.py
```

---

## 6. Assembly & Ceiling Installation

1. **Seat the `#8-32` Hex Nut:** Press the `#8-32` hex nut firmly into the hexagonal pocket on top of the toggle bar until flush. *(Optional: add a tiny dab of superglue or tape over the top if you want it permanently captive during future removals.)*
2. **Pre-Thread the Screw:** Drop the `#8-32 × 1-1/2"` machine screw through the faceplate's recessed center hole and thread it ~3–4 turns into the toggle bar's captive nut so the bar hangs near the tip of the screw.
3. **Insert Into Ceiling Hole:**
   - Confirm electrical/wiring safety above the opening (see Section 1).
   - Tilt the toggle bar ~`36°` and push it up through the `Ø58 mm` ceiling hole, then let it drop flat horizontally across the top of the drywall.
4. **Tighten Flush:** Gently pull the faceplate down slightly so the toggle bar engages the drywall (preventing it from spinning), then tighten the `#8-32` screw with a **`#2` Robertson (square) screwdriver** until the tapered flange sits **snug and flush** against the ceiling. *(Do not over-torque—hand-snug is plenty.)*
5. **Hide the Screw:** Press the flush **`Ø11.8 mm` cosmetic plug** into the center recess until completely flat with the faceplate. To remove later, pop the plug out with a small flathead or utility knife tip and unscrew.

# 3D-Printable 58 mm Ceiling Hole Cover — Design Specification (PLA + #8-32 Hidden Screw)

This document defines the mechanical design, parametric geometry, off-the-shelf hardware selection, 2D engineering drawings, and FDM printing guidelines for a **100% PLA-printable, zero-creep, support-free** blanking cover to close a **Ø58 mm circular ceiling hole** left after removing a recessed pot light.

---

## 1. Design Goals & Hardware Selection

Removing a mini recessed pot light leaves an unfinished **Ø58.0 mm** circular cutout in the ceiling (typically `12.5–20.0 mm` gypsum drywall or ceiling paneling) along with minor paint chipping or ragged drywall paper around the rim.

Because **PLA** is stiff (`E ≈ 3200 MPa`) and creeps under sustained bending load, plastic spring clips are prone to cracking during insertion or sagging over time. Instead, this design uses a **single standard `#8-32 × 1-1/2"` machine screw and hex nut** hidden inside a recessed central counterbore covered by a flush snap-in PLA plug:

1. **Zero PLA Flex / Zero Creep:** All clamping load is carried in compression by rigid PLA and steel threads—never bends or sags over time.
2. **Clean, Hidden Fastener:** Low-profile matte faceplate (`Ø72.2 mm` OD, matching the original pot light trim ring in [MEASUREMENT.md](MEASUREMENT.md) with `7.1 mm` radial overlap) and a tiny **`Ø11.8 mm` flush press-fit center plug** that completely hides the screw head.
3. **Blind Installation from Below:** The `70 mm` rear toggle bar threads onto the screw tip, tilts cleanly through the `Ø58 mm` hole (`~36°`), flattens behind the drywall, and tightens dead-flush with a `#2` Robertson (square) screwdriver.
4. **Universal Ceiling Thickness:** Works on **`8.5 mm` to `25.0 mm`** ceilings with generous spare thread (`8.4 mm` collar/boss height sets the hard minimum).
5. **100% Support-Free FDM Printing:** All 3 parts print flat with zero supports (~`25 g` PLA total, ~40 minutes print time).

---

## 2. Screw & Nut Requirements

### 2.1 Off-the-Shelf Hardware (Per Cover)
| Item | Specification | Key Dimensions | Notes |
| :--- | :--- | :--- | :--- |
| **1× Machine Screw** | **`#8-32 × 1-1/2"` Round Head Square Drive** *(Robertson `#2`)* | Shaft `Ø4.17 mm` × `38.10 mm` long; Head `Ø7.85–8.2 mm` × `≤3.05 mm` tall | Zinc-plated or stainless steel. Pan head (`≤3.05 mm` tall, `≤Ø8.5 mm`) also fits. Avoid flat/countersunk heads (must seat flat on the `Z = 7.0 mm` shelf). |
| **1× Hex Nut** | **`#8-32` Standard Machine Screw Hex Nut** | `8.73 mm` across flats × `3.18 mm` thick | Use a **regular hex nut** (not a nylon-insert lock nut / Nyloc) so it threads smoothly without stripping the PLA hex pocket. |

### 2.2 Screw Length Guide
Because the screw head bears at `Z = 7.0 mm` and the top of the `#8-32` hex nut sits at `Z = T_ceiling + 8.2 mm`:
- **Minimum shaft length for full nut engagement:** $L_{\min} = T_{\text{ceiling}} + 1.2\text{ mm}$
- **Recommended shaft length (easy pre-threaded tilting through the `Ø58 mm` hole):** $L_{\text{rec}} \approx T_{\text{ceiling}} + 12\text{–}18\text{ mm}$

| Ceiling Thickness | Min. Length (Full Nut) | Recommended Screw | Spare Thread Above Nut | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **`10.0–12.7 mm`** | `14 mm` (`3/4"`) | **`#8-32 × 1-1/4"`** or **`1-1/2"`** | `+18–27 mm` | `1-1/2"` works universally |
| **`16.0 mm`** | `18 mm` (`3/4"`) | **`#8-32 × 1-1/2"`** (`38.1 mm`) | `+20.9 mm` | Ideal for pre-threaded tilt |
| **`20.0 mm`** *(your ceiling)* | `22 mm` (`1"`) | **`#8-32 × 1-1/2"`** (`38.1 mm`) | `+16.9 mm` | **`1"` (`25.4 mm`)** is minimum; **`1-1/4"` (`31.8 mm`)** or **`1-1/2"` (`38.1 mm`)** recommended |
| **`25.0 mm`** | `27 mm` (`1-1/4"`) | **`#8-32 × 1-1/2"`** (`38.1 mm`) | `+11.9 mm` | `2"` (`50.8 mm`) also fits if cavity ≥`55 mm` deep |

> [!IMPORTANT]
> **Electrical & Building Code Safety:** Before sealing any former pot light opening, confirm that all wiring has been disconnected or properly terminated inside an accessible, code-compliant electrical junction box (per NEC/CEC, active wire splices must not be buried loose behind a non-accessible cover). This 3D-printed PLA cover is intended for **unheated, non-fire-rated residential ceilings** only.

---

## 3. Parametric CAD Architecture

All faceplate features are concentric about the Z-axis (`X = 0, Y = 0`), with **`Z = 0`** at the **front visible ceiling face** (build plate plane) and **`+Z`** extending upward into the ceiling cavity.

### 3.1 Primary Parameters

#### Target Opening & Hardware Clearances
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Ceiling hole diameter | `D_hole` | `58.0 mm` | Tolerates `56.5–59.5 mm` (`±1.5 mm`) drywall cuts |
| Supported ceiling thickness | `T_ceiling` | `9.0–25.0 mm` | Covers `9.5–25.0 mm` ceilings (hard min `8.9 mm` set by `Z = 10.5 mm` boss top) |
| Screw clearance hole | `D_screw_clr` | `5.0 mm` | `+0.83 mm` clearance over `Ø4.17 mm` `#8-32` screw (zero thread drag) |
| Side-entry captive nut slot | `AF_nut_slot` × `H_nut_slot` | `8.95 mm` × `3.5 mm` | `+0.22 mm` snug horizontal trap over `8.73 × 3.18 mm` `#8-32` hex nut (closed `1.7 mm` roof — cannot pop out!) |

#### Part 1 — Ceiling Faceplate (`output/hole_cover_faceplate.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Faceplate outer diameter | `OD` | `72.2 mm` | Matches true measured pot light trim ring OD in [MEASUREMENT.md](MEASUREMENT.md) (`7.1 mm` radial overlap past `Ø58 mm` hole) |
| Faceplate thickness | `t_face` | `1.6 mm` | Thin, flush, 100% opaque disc (`8` layers @ `0.20 mm`); **100% flat back** presses dead-flush against drywall |
| Front outer edge chamfer | `C_front` | `0.8 mm × 45°` | Visible front-side chamfer softens edge shadow and prints cleanly face-down with zero supports |
| Centering collar OD / ID / height | `D_collar` / `H_collar` | `Ø55.6` / `Ø51.6` × `8.4 mm` | `1.2 mm`/side clearance in `Ø58 mm` hole (`Z = 1.6 → 10.0 mm`, `1.0 mm × 45°` top chamfer) |
| Reinforced screw boss OD / ID | `D_boss_out` / `D_boss_in` | `Ø20.0 mm` / `Ø12.0 mm` | Heavy `4.0 mm` wall; `Ø12.0 mm` well fits `#8-32` round head + `#2` Robertson screwdriver |
| `45°` conical screw seat | `Z_cone` / `Z_boss_top` | `Z = 5.0 → 8.5 mm` / `10.5 mm` | Replaces the weak horizontal bridge with a **100% solid `45°` internal cone** (`#8-32` `Ø8.0 mm` head seats at `Z = 7.0 mm`, leaving `0.75 mm` air gap above the `3.2 mm` plug) |
| Full-height radial stiffening ribs | `N_ribs` × `t_rib` | `4× @ 90°` × `2.0 mm` | Extends full height (`Z = 1.6 → 10.0 mm`) to tie the top of the screw boss directly into the collar & faceplate |
| Hidden alignment notches | `2× @ 0°, 180°` | `1.2 × 0.8 mm` | Tiny V-notches on the front rim of the `Ø12.0 mm` well showing the toggle-bar channel direction from below (hidden once plug is installed) |
| Reinforced peaked guide posts | `4×` (`6.5 × 5.0 mm`, `Z = 27.0`) | `17.6 mm` channel | Located at `X = ±(11.0 → 17.5 mm), Y = ±(8.8 → 13.8 mm)` with `45°` outer buttresses (`Y = ±19.2 mm` fused into collar) and **`45°` peaked ridge tips** (`Z = 24.5 → 27.0 mm`) so the bar cannot perch flat on top; `~1.16 N·m` anti-spin capacity (`9.0–24.0 mm` ceilings) |

#### Part 2 — Rear Toggle Bar (`output/hole_cover_toggle_bar.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Toggle bar length × width × height | `L_bar` × `W_bar` × `H_bar` | `70.0 × 16.0 × 7.2 mm` | `6.0 mm` solid drywall overlap per side (`70 mm` kept so it cannot slip back through chipped edges) |
| Central X-locking bulge | `B_x` × `B_y` | `19.6 × 20.4 mm` (`R = 3.0`) | Drops into the `22.0 mm` bay between the left (`X = -11`) and right (`X = +11`) guide posts, locking **X within `±1.2 mm`** and **Y within `±0.8 mm`** |
| Side-entry captive `#8-32` nut trap | `8.95 × 3.5 mm` (`Z = 2.0 → 5.5`) | `1.7 mm` solid roof above | Nut slides in from the `+Y` side; once the screw is threaded through, it is **physically impossible for the nut to pop out** while tilting into the ceiling |
| Conical screw-guide funnel | `D_funnel` × `H_funnel` | `Ø9.0 → Ø5.0 mm` (`45°`, `2.0 mm` deep) | Built into the underside (`Z = 0 → 2.0 mm`, prints 100% support-free); self-centers the `#8-32` screw straight into the captive nut |

#### Part 3 — Flush Cosmetic Center Plug (`output/hole_cover_plug.stl`)
| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Plug front disc diameter × thickness | `D_plug` × `t_plug` | `Ø11.8 mm` × `1.4 mm` | Sits dead-flush at `Z = 0` inside `Ø12.0 mm` well (`0.3 mm × 45°` front micro-chamfer) |
| Press-fit hollow skirt | `D_skirt` × `H_skirt` | `Ø11.6 mm` × `1.8 mm` | Total plug height `3.2 mm` (`0.75 mm` clear of screw head); 3× `0.25 mm` crush-ribs @ `120°` (`Ø12.1 mm` effective grip for snug, zero-creep friction fit) |

### 3.2 2D Engineering Drawings

All three drawings are generated to scale by [scripts/generate_hole_cover_drawings.py](scripts/generate_hole_cover_drawings.py).

**1. Section A–A: Installed Diametral Cross-Section (`hole_cover_cross_section.png`)**

![Section A-A installed diametral cross-section](asset/hole_cover_cross_section.png)

*Full assembled cover installed in a `20.0 mm` ceiling (`Ø58.0 mm` hole), showing the flat-backed `1.6 mm` thin faceplate (`Ø72.2 mm` OD), `Ø55.6 mm` centering collar, `4×` peaked guide posts (`Z = 27.0 mm`), reinforced `Ø20.0 mm` boss with `45°` conical screw seat and full-height `Z = 10.0 mm` ribs, `#8-32 × 1-1/2"` screw (`+18.3 mm` spare thread above nut), `70.0 × 16.0 × 7.2 mm` toggle bar with closed-roof side-entry nut trap, and flush `Ø11.8 mm` cosmetic plug.*

**2. Detail B: Reinforced `45°` Conical Screw Well & Flush Plug (`hole_cover_screw_detail.png`)**

![Detail B reinforced conical screw well and flush plug](asset/hole_cover_screw_detail.png)

*Zoomed section of the `Ø20.0 mm` central boss showing the `#8-32` round head (`Ø8.0 × 3.05 mm`) seated at `Z = 7.0 mm` on the solid `45°` internal conical taper (`Z = 5.0 → 8.5 mm`, zero bridge delamination risk), `0.75 mm` air gap, and `Ø11.8 mm` flush plug with 3× crush-ribs.*

**3. Rear Orthographic Plan View & Toggle Bar Detail (`hole_cover_rear_plan.png`)**

![Rear orthographic plan view and toggle bar](asset/hole_cover_rear_plan.png)

*Left: Ceiling-side plan view showing the `Ø72.2 mm` faceplate, `Ø55.6 mm` collar, `4×` full-height `2.0 mm` radial ribs, `4×` peaked buttressed guide posts (`17.6 mm` channel), and `Ø20.0 mm` boss. Right: Top & side section views of the `70.0 × 16.0 × 7.2 mm` toggle bar showing the side-entry captive `#8-32` hex nut trap (`1.7 mm` solid roof) and `45°` conical screw funnel (`Ø9.0 → Ø5.0 mm`).*

---

## 4. Thread Stack-Up & Mechanical Verification

With the `#8-32 × 1-1/2"` (`38.10 mm` shaft) screw head seated at **`Z = 7.0 mm`** (`5.4 mm` above the `Z = 1.6 mm` ceiling surface), the screw tip reaches **`Z = 45.10 mm`**:

| Ceiling Thickness | Top of Ceiling (`Z`) | Captive Nut Position (`Z`) | Spare Thread Above Nut | Fit Status |
| :--- | :---: | :---: | :---: | :---: |
| **`10.0 mm` Drywall** | `11.6 mm` | `13.6 → 16.8 mm` | `+28.3 mm` | 100% full engagement |
| **`12.7 mm` Drywall** | `14.3 mm` | `16.3 → 19.5 mm` | `+25.6 mm` | 100% full engagement |
| **`16.0 mm` Drywall** | `17.6 mm` | `19.6 → 22.8 mm` | `+22.3 mm` | 100% full engagement |
| **`20.0 mm` Ceiling** | `21.6 mm` | `23.6 → 26.8 mm` | `+18.3 mm` | 100% full engagement |
| **`25.0 mm` Ceiling** | `26.6 mm` | `28.6 → 31.8 mm` | `+13.3 mm` | 100% full engagement |

- **Zero Bridge Delamination:** Replacing the flat bridged shelf with a **`45°` internal conical taper (`Z = 5.0 → 8.5 mm`)** + `Ø20.0 mm` boss (`4.0 mm` wall) + full-height `Z = 10.0 mm` radial ribs eliminates the single-layer Z-tension failure mode while printing **100% support-free**.

---

## 5. Material & Recommended Print Settings (PLA)

All three parts are optimized for standard **PLA** (matte white recommended to match flat ceiling paint) and print **100% support-free** on a `0.4 mm` nozzle.

| Setting | Part 1: Faceplate | Part 2: Toggle Bar | Part 3: Cosmetic Plug | Why |
| :--- | :--- | :--- | :--- | :--- |
| **STL File** | [hole_cover_faceplate.stl](output/hole_cover_faceplate.stl) | [hole_cover_toggle_bar.stl](output/hole_cover_toggle_bar.stl) | [hole_cover_plug.stl](output/hole_cover_plug.stl) | All 3 can be printed on one build plate (~`31 g`, ~45 min). |
| **Orientation** | **Front face down (`Z = 0`)** | **Flat on bottom (`Z = 0` funnel down)** | **Front face down (`Z = 0`)** | Textured PEI gives both visible faces a matching matte finish. |
| **Layer Height** | **`0.20 mm`** *(or `0.16 mm`)* | **`0.20 mm`** | **`0.16 mm`** | Smooth `45°` conical seat and clean `8.95 mm` nut-trap roof bridge. |
| **Walls / Perimeters** | `4` walls + **Arachne** | `4` walls | `3` walls | Makes the collar, ribs, boss wall, and guide posts 100% solid. |
| **Nozzle Temp** | **`215–220 °C`** *(+5 °C warmer)* | `215–220 °C` | `205–210 °C` | Maximizes PLA Z-layer adhesion on the boss and guide posts. |
| **Infill** | `25%` Gyroid | `40%` Gyroid | `20%` Gyroid | Solid screw bearing strength without wasting filament. |
| **Supports** | **None (Disabled)** | **None (Disabled)** | **None (Disabled)** | `45°` conical well and `8.95 mm` nut-trap roof print cleanly without supports. |

---

## 6. Regenerating Drawings & 3D Models

```bash
source .venv/bin/activate

# Regenerate 2D engineering drawings in asset/
python3 scripts/generate_hole_cover_drawings.py

# Regenerate 3D STL & STEP files in output/
python3 scripts/hole_cover.py
```

---

## 7. Assembly & Ceiling Installation

1. **Slide the `#8-32` Hex Nut Into the Side Trap:** Push the `#8-32` hex nut straight into the side slot on the toggle bar until it bottoms out concentric with the `Ø5.0 mm` hole.
2. **Pre-Thread the Screw (Important):** Drop the `#8-32 × 1-1/2"` machine screw through the faceplate's `Ø5.0 mm` center clearance hole and thread it **~3–4 turns** into the captive `#8-32` nut. Once threaded, the nut is **100% trapped** and cannot pop out.
3. **Align & Tilt Toggle Bar Through the Ceiling Hole:**
   - Confirm electrical/wiring safety above the opening (see Section 2).
   - Line up the toggle bar with the **two hidden alignment notches** inside the `Ø12.0 mm` screw well, tilt the bar steeply (`~60–70°`), push it up through the `Ø58 mm` ceiling hole, and let it drop flat horizontally across the top of the `20 mm` ceiling.
4. **Slide the Faceplate Up *Without* Pushing the Screw Up:**
   - Slide the faceplate straight up against the ceiling while **letting the screw hang `~15 mm` below the faceplate** (keeps the toggle bar resting flat on the ceiling so it drops cleanly between the `Z = 27.0 mm` peaked guide posts).
   - *Feel check:* If the faceplate stops `~5 mm` shy of the ceiling before tightening, gently twist the faceplate by hand until you feel it drop flush onto the ceiling (bar seated in the channel).
5. **Drive Clockwise Until Flush:**
   - Place a manual **`#2` Robertson (square) screwdriver** on the hanging screw head and turn clockwise with light upward pressure until the flange sits **snug and flush**. *(Hand-snug only—skip impact drivers.)*
6. **Hide the Screw:** Press the flush **`Ø11.8 mm` cosmetic plug** into the center recess until completely flat with the faceplate (hiding both the screw head and the alignment notches).

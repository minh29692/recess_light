# 3D-Printable Pot Light Cover — Design Specification

This document defines the mechanical design, parametric geometry, failure-mode fixes, material selection, and printing guidelines for a 3D-printable replacement of the damaged pot light trim ring documented in [MEASUREMENT.md](MEASUREMENT.md).

---

## 1. Failure Analysis of the Original Part

Examining [asset/back.jpeg](asset/back.jpeg) reveals why all 3 retaining tabs failed:

1. **Thermal Embrittlement:** The entire inner collar on the back face is heavily yellowed compared to the outer rim—a textbook sign of long-term thermal aging (likely from a halogen or hot incandescent MR16/GU10 lamp) degrading standard injection-molded ABS/PC-ABS plastic.
2. **Ultra-Thin Cantilever Stem + Sharp Root:** Direct measurement of the recovered broken tab ([asset/tab_1.jpeg](asset/tab_1.jpeg)) shows the original injection-molded L-clip cantilever is only **`~0.7 mm` thick** above a sharp root transition right at the edge of the vent slots. Once heat-embrittled, the bending strain during bulb removal cleanly sheared all 3 tabs off at their base.

**Design Goal:** Create a clean, functional 3D-printable replacement (no need to replicate cosmetic mold marks or complex decorative contours) that keeps the full **`8.5 mm` outer rim skirt** (to hide ceiling gaps) and **6 vent slots**, securely **press-fits the `Ø42.0 × 2.1 mm` round glass lens**, and reinforces the **3 twist-lock bayonet L-tabs** (protruding slightly above the `8.5 mm` outer rim) for FDM printing in heat-resistant filament.

---

## 2. Parametric CAD Architecture

All features are concentric about the Z-axis (`X = 0, Y = 0`), with `Z = 0` at the **front decorative face** (print bed plane) and `+Z` extending toward the ceiling housing.

### 2.1 Primary Parameters

| Parameter | Symbol | Default Value | Notes |
| :--- | :--- | :---: | :--- |
| Outer diameter | `OD` | `72.2 mm` | Matches rear outer rim flange |
| Outer rim wall thickness | `t_rim` | `2.4 mm` | Rear skirt ID = `67.4 mm` |
| Total trim ring height / skirt depth | `H_total` | `8.5 mm` | Physically remeasured; bayonet L-foot top (`Z = 8.8 mm`) sits `+0.3 mm` above outer rim |
| Front face wall thickness | `t_face` | `1.4 mm` *(or `1.6 mm`)* | Physically measured `1.4 mm`; `1.6 mm` optional for extra FDM stiffness |
| Inner light aperture diameter | `ID` | `38.7 mm` | Forms a `1.65 mm` annular support ledge for the glass lens |
| Glass lens press-fit pocket diameter | `D_glass_pocket` | `42.5 mm` | Fits `Ø42.0 mm` glass with `+0.5 mm` nominal clearance + 3 crush-ribs @ 120° (`Ø42.15 mm` grip, snug after ~0.2 mm FDM bore shrinkage) |
| Glass lens pocket depth | `H_glass_pocket` | `2.5 mm` | Fully seats `2.1 mm` thick glass with a `0.4 mm` protective lip |
| Glass pocket outer wall thickness | `t_glass_wall` | `2.0 mm` | Outer diameter of glass collar = `46.5 mm` (clears `Ø49.3 mm` MR16 bulb bezel) |
| Vent slot count | `N_slots` | `6` | 60° polar array (kept for LED/can airflow) |
| Vent slot inner / outer diameter | `D_slot_in` / `D_slot_out` | `57.0 mm` / `59.4 mm` | Radial width = `1.2 mm` |
| Vent slot angular span | `A_slot` | `35.0°` | Rounded ends (`R = 0.6 mm`) |
| Bayonet tab count | `N_tabs` | `3` | 120° polar array, rotated 30° onto the **solid bridges** between vent slots (keeps all 6 slots 100% open) |
| Bayonet tab root pitch diameter | `D_tab_root` | `57.3 mm` | Inner wall (`R = 28.65 mm`) clears `Ø57.0 mm` housing slot inner wall by `0.15 mm` |
| Bayonet tab tangential width | `W_tab` | `6.3 mm` | Housing entry cutout is `7.2 mm` wide (`0.45 mm` clearance/side — do not widen) |
| Bayonet stem radial thickness | `t_tab_stem` | `2.10 mm` lower → `0.90 mm` upper neck | **Stepped curved arc** (`11.83°`): thick `2.10 mm` lower pedestal (`Z = 1.4 → 4.8 mm`, 45° taper to `Z = 6.0 mm`) below the housing face + `2.0 mm` tall `0.90 mm` upper neck (`Z = 6.0 → 8.0 mm`) inside the `1.2 mm` locking channel, plus outer (`0.8 mm`) & tangential (`0.8 × 1.0 mm`) base gussets |
| Bayonet tab height (above inner collar) | `H_tab` | `6.6 mm` | Flat 90° underside (`Z = 8.0 mm`) with `0.15 mm` root bevel (`R = 29.55 → 29.70 mm`, clears `Ø59.4 mm` ledge) |
| Bayonet L-hook total outer depth | `D_hook_total` | `2.45 mm` | Stem inner `R = 28.65 mm` to L-foot tip `R = 31.1 mm` (`Ø62.2 mm` tip circle, `0.4 mm` clear of `Ø63.0 mm` entry slot) |
| Bayonet L-hook foot thickness | `t_hook` | `0.8 mm` tip → `1.1 mm` root | Top-tapered cantilever (`Z = 8.8 mm` tip, `Z = 9.1 mm` root) for ~1.9× bending strength while keeping the tip sleek and underside flat |

### 2.2 Critical Parameter Comparison (Design vs. Original)

The table below compares each functional parameter in the 3D-printable replacement against the original part measurements from [MEASUREMENT.md](MEASUREMENT.md), highlighting where dimensions are matched verbatim versus intentionally adjusted for FDM strength or printability.

| Critical Parameter | Original Measured | Replacement Design | Delta | Rationale |
| :--- | :---: | :---: | :---: | :--- |
| **Outer Diameter (`OD`)** | `72.20 mm` *(±0.3)* | **`72.2 mm`** | `0.0 mm` | Exact match to cover the ceiling drywall cutout. |
| **Outer Rim Skirt ID / Wall (`t_rim`)** | `~67.4 mm` / `2.4 mm` | **`67.4 mm` / `2.4 mm`** | `0.0 mm` | Exact match; leaves `0.9 mm`/side radial clearance over the `Ø65.6 mm` housing flange. |
| **Total Ring Height (`H_total`)** | `8.5 mm` *(physical)* | **`8.5 mm`** | `0.0 mm` | Exact match for flush ceiling skirt depth. |
| **Front Face Thickness (`t_face`)** | `1.4 mm` *(physical)* | **`1.4 mm`** | `0.0 mm` | Exact match to original front wall thickness. |
| **Inner Aperture (`ID`)** | `38.66 mm` *(±0.3)* | **`38.7 mm`** | `0.0 mm` | Exact match; provides a `1.65 mm` annular front shelf for the glass lens. |
| **Glass Lens Retention** | `Ø42.0 × 2.1 mm` lens *(physical)* | **`Ø42.5 × 2.5 mm` pocket + 3 crush-ribs (`Ø42.15 mm` grip)** | *FDM upgrade* | Adds a `0.4 mm` protective rear lip and 3-point compliant press-fit sized for ~0.2 mm FDM inner-bore shrinkage. |
| **Perimeter Vent Slots** | `6× @ 60°`, `Ø57.0–59.4 mm` (`1.2 mm` wide, `35°`) | **`6× @ 60°`, `Ø57.0–59.4 mm` (`1.2 mm` wide, `35°`)** | `0.0 mm` | Exact match to preserve convection airflow around the bulb. |
| **Bayonet Tab Placement** | `3× @ 120°`, centered on alternating vent slots | **`3× @ 120°`, rotated `30°` onto solid bridges** | `+30°` | Original placement was an injection-mold shut-off necessity; shifting onto solid bridges strengthens the tab base and keeps all 6 vent slots open (housing is 3-fold symmetric). |
| **Bayonet Tab Shape & Width (`W_tab`)** | `6.3 mm` *(`6.14–6.44 mm`)* | **`6.3 mm` curved cylindrical arc (`11.83°`)** | *Curved arc* | Eliminates flat-chord corner binding against the `Ø59.4 mm` locking channel and increases shell stiffness; keeps `0.45 mm`/side entry clearance. |
| **Bayonet Stem Thickness (`t_tab_stem`)** | `~0.7 mm` *(`0.6–0.8 mm`)* | **`2.10 mm` lower → `0.90 mm` upper neck** | **`+1.40 / +0.20 mm`** | Only the top `2.0 mm` (`Z = 6.0 → 8.0 mm`) enters the `1.2 mm` housing locking channel; reinforcing the lower stem (`Z = 1.4 → 4.8 mm`, 45° taper to `6.0 mm`) cuts the thin cantilever span by >3× (dramatically stronger against twist-lock torque). |
| **Bayonet Root Transition** | Sharp molded root at slot edge | **Stepped `2.10 mm` pedestal + outer (`0.8 mm`) & side (`0.8 × 1.0 mm`) gussets** | *FDM upgrade* | Self-supporting (~45°) transitions below the housing face reinforce against both radial bending and clockwise twist-lock torque. |
| **Bayonet Underside Height (`H_tab`)** | `~6.0 mm` *(reconstructed ±0.5 mm)* | **`6.6 mm`** *(`Z = 8.0 mm`, `+0.15 mm` root bevel)* | **`+0.6 mm`** | Positions the hook above the `8.5 mm` rim (`Z = 8.8 mm` tip) while breaking the 90° notch stress riser at the stem junction. |
| **Bayonet Hook Thickness (`t_hook`)** | `~0.75 mm` *(`0.6–0.8 mm`)* | **`0.8 mm` tip → `1.1 mm` root** | `+0.05–0.35 mm` | Sleek `0.8 mm` outer tip with a top-only taper (`+0.3 mm` at root) that roughly doubles cantilever bending strength with zero extra support needed. |
| **Bayonet L-Hook Depth / Catch Lip** | `2.30 mm` depth / `~1.6 mm` overhang | **`2.45 mm` depth / `1.55 mm` overhang** | `+0.15 mm` depth | Preserves the `~1.6 mm` locking catch lip with the thicker `0.90 mm` stem while keeping `0.4 mm` tip clearance inside the `Ø63.0 mm` entry cutout. |

### 2.3 2D Engineering Drawings

**1. Section A–A: Diametral Cross-Section (`design_cross_section.png`)**

![Section A-A diametral cross-section](asset/design_cross_section.png)

*Left half cuts through a solid bridge (`H_total = 8.5 mm`); right half cuts through a vent slot and bayonet L-tab (top at `Z = 8.8 mm`, protruding `+0.3 mm` above the outer rim). The `0.90 mm` stem (`Ø57.3–59.1 mm`) fits cleanly inside the housing's `1.2 mm` locking channel (`Ø57.0–59.4 mm`) with a `1.2 mm` base root fillet below the housing face.*

**2. Detail B: Bayonet L-Foot Tangential View (`design_bayonet_wedge.png`)**

![Detail B bayonet L-foot tangential view](asset/design_bayonet_wedge.png)

*Tangential view of the `6.3 mm` wide L-foot showing the flat `6.6 mm` underside (`0.8 mm` outer tip thickness) for clean single-layer printing on supports.*

**3. Detail B2: Bayonet L-Tab Side Profile (`design_bayonet_side.png`)**

![Detail B2 bayonet L-tab side profile](asset/design_bayonet_side.png)

*Radial cross-section of the reinforced bayonet tab showing the `2.10 mm` lower pedestal (`Z = 1.4 → 4.8 mm`), self-supporting `45°` taper (`Z = 4.8 → 6.0 mm`), `2.0 mm` tall `0.90 mm` upper neck inside the `1.2 mm` housing locking channel, `0.15 mm` underside bevel, `0.8 → 1.1 mm` top-tapered L-foot, and `0.8 mm` outer base gusset.*

**4. Detail C: Glass Press-Fit Pocket & 3× Crush-Ribs (`design_glass_pocket.png`)**

![Detail C glass press-fit pocket](asset/design_glass_pocket.png)

*Top view of the `Ø42.5 mm` pocket (`2.5 mm` deep) with 3 compliant crush-ribs at 120° (`Ø42.15 mm` grip circle) holding the `Ø42.0 × 2.1 mm` glass lens on the `1.65 mm` front aperture shelf.*

**5. Rear Orthographic Plan View — Ceiling Side (`design_rear_plan.png`)**

![2D rear orthographic plan view](asset/design_rear_plan.png)

*Ceiling-side plan view showing the `Ø72.2 mm` outer skirt (`2.4 mm` wall), 6 unobstructed perimeter vent slots (`60°` pitch), 3 twist-lock bayonet L-tabs (`120°` pitch, rotated `30°` onto solid bridges), and the `A — A` section cut line.*

---

## 3. Redesigning the Twist-Lock Bayonet Tabs & Glass Pocket for FDM

### 3.1 Glass Lens Press-Fit Pocket (`Ø42.0 × 2.1 mm`)
- The front aperture (`Ø38.7 mm`) creates a **`1.65 mm` wide annular shelf** around the perimeter that stops the glass lens from falling out the front.
- A raised circular pocket wall (`Ø42.5 mm` ID, `2.5 mm` deep above the shelf, `2.0 mm` wall thickness) surrounds the glass.
- **Compliant Press-Fit Ribs:** Add **3 small vertical crush-ribs** (0.175 mm radial protrusion per side, 0.8 mm wide, chamfered lead-in at the top) spaced every 120° around the `Ø42.5 mm` pocket wall (effective gripping diameter `Ø42.15 mm`). Three-point kinematic centering absorbs FDM dimensional variance so the `Ø42.0 mm` glass presses in snugly without rocking or cracking.

### 3.2 Twist-Lock Bayonet Tabs (3× @ 120°)
Because the cover uses a **twist-lock / bayonet** mechanism (push in, rotate slightly to lock) rather than a bending snap-fit, the 3 tabs **do not need to flex radially**. This is a huge advantage for FDM printing:

1. **Housing-Constrained Stem (`0.90 mm`) + Base Root Fillet:**
   - Measurements of [asset/housing.jpeg](asset/housing.jpeg) show the ceiling housing's narrow locking channel is **`1.2 mm` wide** (`Ø57.0–59.4 mm`) and the entry cutout is **`7.2 mm` wide tangentially** (`Ø57.0–63.0 mm`).
   - Therefore, the upper stem that slides through the locking channel must stay at **`0.90 mm` radial thickness** (`R = 28.65–29.55 mm`, leaving `0.15 mm` clearance per side and printing as 2 solid 0.45 mm FDM perimeter walls — ~30% thicker / ~1.65× stronger in bending than the `0.7 mm` original), and tangential width must remain **`6.3 mm`** (`0.45 mm` clearance per side).
   - Add a **`1.2 mm` inner root fillet** at the collar base (`Z = 1.4 → 2.6 mm`, which stays *below* the housing locking channel) to eliminate the sharp stress concentration where the original tabs snapped.
   - Keep the **outer L-foot tip at `Ø62.2 mm`** (`R = 31.1 mm`, `1.55 mm` catch overhang, `0.4 mm` radial clearance inside the `Ø63.0 mm` entry cutout).
   - **Flat 90° Bayonet Underside (`6.6 mm`):** Keep the L-foot underside completely flat at `6.6 mm` above the inner collar (`Z = 8.0 mm`) so it prints on a single horizontal layer over supports with clean breakaway and avoids extra axial wedging tension on the `0.90 mm` stem during clockwise twist-lock installation.
2. **Slicer Strength Tuning (Z-Axis Layer Adhesion):**
   - Print with **4–5 walls/perimeters** so the bayonet stems are 100% solid plastic.
   - Print `+5 °C` warmer within filament spec and reduce part cooling (20–30% for PETG, 0–15% for ASA/ABS) to maximize interlayer bond strength against twist torque.
3. **Optional High-Durability Upgrade (2-Piece Flat-Printed Bayonet Clips):**
   - If the bayonet tabs ever shear along Z-layers during installation, print the 3 L-tabs lying **flat on their side** (continuous filament strands running around the 90° L-bend!) and slide/bond them into matching slots in the collar.

---

## 4. Material Selection & Thermal Safety

> [!CAUTION]
> **Do NOT print this part in PLA.** Standard PLA has a glass transition temperature ($T_g$) of only ~55–60 °C and will warp, droop, or lose clip tension inside a recessed light fixture—potentially causing the cover to fall.

| Material | Heat Deflection Temp (HDT) | Suitability | Notes |
| :--- | :---: | :--- | :--- |
| **PC / PC-ABS (or UL94 V-0 FR)** | ~110–130 °C | **Best** | Highest heat resistance and toughness; ideal for enclosed cans. |
| **ASA / ABS** | ~95–100 °C | **Recommended** | Good heat resistance, UV-stable (ASA won't yellow), easy to sand/paint off-white. |
| **PETG** | ~70–75 °C | **LED Bulbs Only** | Acceptable *only* with cool-running LED bulbs; good flex for snap-fit clips. |
| **PLA / PLA+** | ~55–60 °C | **Not Recommended** | Only use for quick room-temperature **fit-test gauges**, never for installed use. |

- **Bulb Recommendation:** Given the visible heat yellowing on the original plastic, ensure the fixture uses a cool-running **LED bulb** rather than a halogen lamp before installing any 3D-printed cover.

---

## 5. Recommended Print Settings

- **Orientation:** Front decorative face down on the build plate.
  - Use a **textured PEI sheet** to mimic the subtle matte/pebbled texture visible on the original cover in [asset/front.jpeg](asset/front.jpeg).
- **Nozzle:** 0.4 mm
- **Layer Height:** `0.16 mm` (better overhang quality on snap-hook chamfers and cleaner curved front bevel).
- **Walls / Perimeters:** `4` (makes the rim wall and retaining tabs solid).
- **Infill:** 25% Gyroid (for the main ring body).
- **Supports:** Enable **Snug or tree / organic supports (Everywhere or paint-on enforcers, not build plate only)** strictly under the three 90° bayonet L-feet (`Top / Bottom Z distance = 0.20 mm`) so they rest cleanly on the inner ring floor and their flat locking undersides print crisp and dimensionally accurate.

---

## 6. Iterative Fit-Test Strategy

Before printing the full `8.5 mm` trim ring in final heat-resistant filament:

1. **Print a Bayonet & Glass-Pocket Test Ring (~15 min, PLA is fine):** Export a thin (`2.5 mm` base) test ring containing the **`Ø42.5 mm` glass press-fit pocket** (with 3 crush-ribs) and the **3 twist-lock bayonet tabs** (flat `6.6 mm` underside).
2. **Test Both Fits:**
   - Press the `Ø42.0 × 2.1 mm` round glass piece into the pocket—verify snug retention without excessive force.
   - Push the test ring into the ceiling pot light sleeve and twist-lock—verify smooth slot entry and flush seating.
3. **Adjust & Print Final Cover:** Fine-tune `H_tab` (±0.5 mm) or crush-rib interference (±0.1 mm) if needed, then print the full `8.5 mm` cover in **PETG** (for cool LED bulbs) or **ASA/ABS**.

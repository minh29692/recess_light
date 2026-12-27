# Photogrammetric Measurement Specification

This document records all dimensions extracted from the reference photographs of the original pot light trim ring ([asset/front.jpeg](asset/front.jpeg) and [asset/back.jpeg](asset/back.jpeg)) and a recovered broken-off retaining tab ([asset/tab_1.jpeg](asset/tab_1.jpeg) and [asset/tab_2.jpeg](asset/tab_2.jpeg)) using the included metric steel ruler for scale calibration.

---

## 1. Calibration & Photogrammetry Methodology

### Image & Camera Metadata
- **Resolution:** `4032 × 3024` px (both images)
- **Camera:** iPhone 17 back dual wide camera (`2.22 mm` f/2.2, `27 mm` 35mm-equivalent focal length)
- **Scale Calibration:** Sub-pixel dark-line detection across **70 contiguous 1 mm intervals** (`0–70 mm`) along the metric edge of the ruler in both photos:

| Image | Contiguous Span | Linear Fit Scale | Max Residual | Camera-to-Ruler Distance ($Z_{\text{ruler}}$) |
| :--- | :---: | :---: | :---: | :---: |
| [asset/front.jpeg](asset/front.jpeg) | 70 mm (71 ticks) | **26.670 px/mm** | 1.37 px (0.05 mm) | ~113.4 mm |
| [asset/back.jpeg](asset/back.jpeg) | 70 mm (71 ticks) | **26.678 px/mm** | 2.26 px (0.08 mm) | ~113.4 mm |
| [asset/tab_1.jpeg](asset/tab_1.jpeg) | 34 mm (35 ticks) | **35.879 px/mm** | 0.69 px (0.019 mm) | ~84.3 mm |
| [asset/tab_2.jpeg](asset/tab_2.jpeg) | 32 mm (33 ticks) | **35.729 px/mm** | 0.65 px (0.018 mm) | ~84.6 mm |
| [asset/housing.jpeg](asset/housing.jpeg) | 28 mm (FFT + linear) | **33.047 px/mm** | 0.23 mm (FFT `33.195`) | ~125 mm (`26 mm` eq.) |

### Parallax & Plane-Height Correction
Because the camera was close to the part (`27 mm` equivalent FOV over a `151.2 mm` horizontal frame width → **camera-to-ruler distance $Z_{\text{ruler}} \approx 113.4\text{ mm}$**), features sitting below the ruler plane appear slightly smaller by a factor of $Z_{\text{ruler}} / (Z_{\text{ruler}} + \Delta Z)$:

- **Outer Rim (OD):**
  - In [asset/back.jpeg](asset/back.jpeg), the ring sits face-down so the **rear outer rim touches the ruler directly** ($\Delta Z \approx 0$) → **True OD = 72.20 mm** (circle-fit $\sigma = 0.07\text{ mm}$ across 202 edge points).
  - In [asset/front.jpeg](asset/front.jpeg), the ring sits face-up so the **rear outer rim rests on the countertop** below the ruler → apparent OD = **69.01 mm** (circle-fit $\sigma = 0.04\text{ mm}$ across 141 edge points).
  - The apparent scale ratio ($72.20 / 69.01 = 1.0462$) corresponds to a height offset $\Delta Z \approx 113.4 \times 0.0462 \approx \mathbf{5.2\text{ mm}}$, giving an indirect photogrammetric estimate of the **total ring height/depth ($\approx 5.2\text{ mm}$)**.
- **Inner Aperture (ID):**
  - In [asset/front.jpeg](asset/front.jpeg), the **front inner aperture rim touches the ruler directly** ($\Delta Z \approx 0$) → **True ID = 38.66 mm** (circle-fit $\sigma = 0.03\text{ mm}$ across 126 edge points).
  - In [asset/back.jpeg](asset/back.jpeg), the inner front lip sits on the countertop ($\Delta Z \approx 5.2\text{ mm}$ below the ruler), appearing at $\approx 36.0\text{–}37.0\text{ mm}$, which is consistent with $38.66 / 1.0462 = 36.95\text{ mm}$ plus the small internal step/chamfer visible around the bore.

### Visual Circle-Fit Verification

**Front Concentric Fit (`front_measured.jpg`)**

![Front circle-fit overlay](asset/front_measured.jpg)

*Red: OD, Orange: front step, Green/Cyan: vent slots, Magenta: ID (38.66 mm).*

**Back Concentric & 120° Tab Fit (`back_measured.jpg`)**

![Back circle-fit and 120° tab overlay](asset/back_measured.jpg)

*Red: OD (72.20 mm), Orange: rim ID, Green/Cyan: slots, Yellow rays: 120° broken tab centers.*

---

## 2. Master Dimension Summary (in mm)

| Feature | Measured Value | Nominal CAD Target | Uncertainty | Measurement Source & Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Outer Diameter (OD)** | 72.20 mm | **72.2 mm** | ±0.3 mm | Direct in-plane circle fit on `back.jpeg` |
| **Rear Outer Rim Wall ID** | ~67.4 mm | **67.4 mm** | ±0.5 mm | `back.jpeg` radial transition (rim wall width ≈ 2.4 mm) |
| **Front Outer Decorative Step Diameter** | ~65.5 mm | **65.5 mm** | ±0.6 mm | `front.jpeg` apparent 63.7–64.5 mm, mid-height parallax corrected |
| **Vent Slot Outer Diameter** | 59.0–59.8 mm | **59.4 mm** | ±0.4 mm | Average of `front.jpeg` and `back.jpeg` slot outer edges |
| **Vent Slot Inner Diameter** | 56.5–57.6 mm | **57.0 mm** | ±0.4 mm | Coincides with outer perimeter of yellowed inner collar |
| **Vent Slot Radial Width** | 1.05–1.35 mm | **1.2 mm** | ±0.15 mm | Measured radially across open slots |
| **Vent Slot Count & Pitch** | 6 slots @ 60.0° | **6 × 60°** | Exact | Evenly spaced around full 360° perimeter |
| **Vent Slot Angular Span** | 34.5°–36.0° | **35.0°** | ±1.0° | Arc length ≈ 17.8 mm at Ø58.2 mm pitch circle |
| **Bridge Span Between Slots** | 24.0°–25.5° | **25.0°** | ±1.0° | Arc length ≈ 12.7 mm between adjacent slots |
| **Inner Collar Outer Diameter** | ~56.6 mm | **56.6 mm** | ±0.4 mm | Yellowed heat-aged inner flange on `back.jpeg` |
| **Inner Collar Stepped Bore** | ~39.0–39.4 mm | **39.2 mm** | ±0.4 mm | Shallow internal ledge/rabbet around aperture on `back.jpeg` |
| **Inner Aperture Diameter (ID)** | 38.66 mm | **38.7 mm** | ±0.3 mm | Direct in-plane circle fit on `front.jpeg` |
| **Retaining Tab Count & Pitch** | 3 tabs @ 120.3° | **3 × 120°** | Exact | Centered on every second vent slot |
| **Retaining Tab Pitch Circle (Root)** | Ø57.4–59.4 mm | **Ø57.4 mm** | ±0.4 mm | Rises from outer edge of inner collar, aligned with slot |
| **Retaining Tab Tangential Width** | 6.14–6.44 mm | **6.3 mm** | ±0.15 mm | Confirmed across `back.jpeg` (6.14–6.44 mm) and `tab_2.jpeg` (6.2–6.4 mm) |
| **Broken Tab Stem Length (recovered piece)** | 4.6–4.8 mm | **4.75 mm** | ±0.15 mm | Direct in-plane on `tab_2.jpeg` (4.8 mm) & parallax-corrected `tab_1.jpeg` (4.77 mm) |
| **Original Unbroken Tab Height (above collar)** | ~5.8–6.3 mm *(est.)* | **6.0 mm** | ±0.5 mm | Recovered stem (4.75 mm) + remaining root stub on ring (~1.0–1.5 mm) |
| **Tab Cantilever Stem Thickness** | 0.6–0.8 mm | **0.7 mm** *(orig.)* | ±0.1 mm | 3D perspective-corrected cross-section on `tab_1.jpeg` (thicker at molded root) |
| **Tab L-Hook Total Depth (back to tip)** | 2.30 mm | **2.3 mm** | ±0.15 mm | `tab_1.jpeg` apparent 2.46 mm, corrected for 6.3 mm height above table ($\div 1.070$) |
| **Tab L-Hook Net Catch Lip Overhang** | ~1.6 mm | **1.6 mm** | ±0.15 mm | Total hook depth (2.3 mm) minus stem thickness (~0.7 mm) |
| **Tab L-Hook Foot Thickness** | 0.6–0.8 mm | **0.75 mm** *(orig.)* | ±0.1 mm | `tab_1.jpeg` 3D perspective-corrected vertical leg |
| **Total Trim Ring Depth / Height ($H$)** | **8.5 mm** | **8.5 mm** | ±0.1 mm | **User-measured physically** (bayonet tab top at `Z ≈ 8.8 mm` sits slightly above rim) |
| **Front Face Wall Thickness ($t_{\text{face}}$)** | **1.4 mm** | **1.4 mm** | ±0.1 mm | **User-measured physically** (see Section 4) |

> \* Dimensions marked with an asterisk cannot be directly read from top-down photos (Z-axis depth or missing broken-off geometry) and should be verified physically before the final print.

---

## 3. Detailed Feature Breakdown

### 3.1 Vent Slots (6× Perimeter Cutouts)
- **Count & Symmetry:** 6 curved slots arranged on a **60° radial pattern**.
- **Dual Purpose:**
  1. **Thermal convection venting** around the pot light bulb.
  2. **Injection-molding shut-off windows** on the 3 alternating slots that align with the retaining snap-tabs (allowing the mold to form the snap-hook undercuts without side-actions).
- **Geometry:**
  - Radial boundaries: $R_{\text{in}} \approx 28.5\text{ mm}$ (Ø57.0 mm) to $R_{\text{out}} \approx 29.7\text{ mm}$ (Ø59.4 mm) → **1.2 mm** radial width.
  - Angular span: **35.0°** slot + **25.0°** solid bridge = **60.0°** pitch.
  - End radii: Full rounded ends ($R \approx 0.6\text{ mm}$).

### 3.2 The 3 Broken Retaining Tabs
Inspection of [asset/back.jpeg](asset/back.jpeg) confirms **3 broken snap-fit retaining tabs** spaced at **120°** intervals, each centered directly along the inner edge of an alternating vent slot:

| Tab ID | Location in `back.jpeg` | Measured Angle | Measured Width | Condition Observed |
| :--- | :--- | :---: | :---: | :--- |
| **Tab 1** | Top slot (~12:30) | `-75.2°` | 6.14 mm (12.3°) | Snapped ~1–2 mm above collar; clean rectangular fracture face (~1.86 mm thick radially). |
| **Tab 2** | Bottom-right slot (~4:30) | `+45.1°` | 6.44 mm (12.9°) | Snapped slightly higher, retaining a small stepped/angled root stub projecting toward the outer rim. |
| **Tab 3** | Left slot (~8:30) | `+164.8°` | *Fractured flush* | Sheared nearly flush with the inner collar wall, with a tiny white plastic remnant near the outer slot edge. |

- **Angular spacing check:** Tab 1 → Tab 2 = `45.1° - (-75.2°) = 120.3°` (nominal **120.0°**).
- **Non-structural mold marks (do not confuse with tabs):** Three circular ejector-pin / gate pads (~4.5 mm diameter) sit on the yellowed inner collar in the solid bridge regions between slots (`-46°`, `+14°`, `+134°`), along with a raised mold-cavity marking (`14` / `M`) near 3 o'clock. These are injection-molding artifacts and do **not** need to be replicated in the 3D-printed replacement.

### 3.3 Recovered Broken-Off Tab Profile (`tab_1.jpeg` & `tab_2.jpeg`)
Direct macro photos of a recovered broken tab placed against the 0–10 mm ruler scale reveal its exact **90° L-shaped cantilever clip** geometry:

- **Side Profile ([asset/tab_1.jpeg](asset/tab_1.jpeg)):**
  - The tab lies on its `6.3 mm` side next to the ruler (`Z_ruler ≈ 84.3 mm`, `35.879 px/mm`). Because the top cross-section sits `~5.5 mm` closer to the camera than the ruler top surface, top-face features are magnified by `1.070×`, and the `6.3 mm` tall inner yellowed wall projects `~0.8–0.9 mm` inward (toward the ruler) and `~0.47 mm` along the ruler due to the tab's offset from the optical center.
  - **Broken stem length:** `5.10 mm` apparent on top face ÷ `1.070` = **`4.77 mm`** (bottom in-plane edge = `4.60 mm`).
  - **L-hook total outer depth (back of stem to hook tip):** `2.46 mm` apparent ÷ `1.070` = **`2.30 mm`**, giving a net outward catch lip overhang of **`~1.6 mm`**.
  - **Wall thickness:** Both the flexible cantilever stem and the 90° catch foot are remarkably thin (**`~0.7 mm`**, range `0.6–0.8 mm`) above the thicker molded root fillet—explaining why heat embrittlement caused clean brittle shear fractures.
- **Flat Face View ([asset/tab_2.jpeg](asset/tab_2.jpeg)):**
  - Lying flat on the table (`~0.7 mm` thick, essentially zero parallax at `35.729 px/mm`):
  - **Tangential width:** **`6.2–6.4 mm`** (nominal **`6.3 mm`**, confirming the `6.14–6.44 mm` measurement on `back.jpeg`).
  - **Broken stem length:** **`4.80 mm`** at the longest side of the slightly angled fracture line (`4.4–4.8 mm` across the width).
- **Reconstructed Original Unbroken Height:** Combining the recovered piece (`4.75 mm`) with the `~1.0–1.5 mm` broken root stub still attached to the inner collar in [asset/back.jpeg](asset/back.jpeg) yields an original unbroken cantilever height of **`~6.0 mm`** above the inner collar face (or **`~8.0 mm`** total from the front decorative face, assuming a `2.0 mm` face thickness).

#### Aligned 1 mm Grid Measurement Proof

**Side Profile (`tab_1_aligned_mm.png`)**

![Broken tab side profile on 1 mm grid](asset/tab_1_aligned_mm.png)

*Rotated flush to ruler (`35.879 px/mm`); 1 mm cyan grid, 5 mm red lines. Shows 90° L-hook depth (`2.30 mm` parallax-corrected) and stem length (`4.77 mm`).*

**Flat Face View (`tab_2_aligned_mm.png`)**

![Broken tab flat face on 1 mm grid](asset/tab_2_aligned_mm.png)

*Rotated flush to ruler (`35.729 px/mm`); 1 mm cyan grid, 5 mm red lines. Confirms `6.3 mm` tangential width and `4.80 mm` broken stem length.*

### 3.4 Ceiling Housing & Bayonet Slot Measurements (`housing.jpeg`)
Calibrating [asset/housing.jpeg](asset/housing.jpeg) (`5712 × 4284`, `33.05 px/mm`) and polar-unwrapping both visible bayonet cutouts yields exact mating clearances:

| Housing Feature | Measured Value | Clearance vs. Replacement Design |
| :--- | :---: | :--- |
| **Black Housing Outer Flange OD** | **65.6 mm** | Fits inside `Ø67.4 mm` trim skirt ID (`0.9 mm` radial clearance/side) |
| **Silver MR16 LED Bulb Bezel OD** | **49.3 mm** | Standard 50 mm MR16 bezel; clears `Ø46.2 mm` glass pocket OD |
| **Bayonet Entry Cutout (Radial)** | **Ø57.0 – Ø63.0 mm** (`3.0 mm` deep) | Fits `Ø57.3 – Ø62.2 mm` L-foot (`0.4 mm` outer tip clearance) |
| **Bayonet Entry Cutout (Tangential Width)** | **7.2 mm** | Fits `W_tab = 6.3 mm` (`0.45 mm` clearance per side — **do not widen**) |
| **Bayonet Locking Channel (Radial Width)** | **Ø57.0 – Ø59.4 mm** (**`1.2 mm`** wide) | **Critical constraint:** Stem must be `≤ 0.90–0.95 mm` (`Ø57.3–59.1 mm`) |
| **Bayonet Locking Travel (Tangential)** | **~7.3 mm** | Full overlap for `6.3 mm` L-foot under the `1.8 mm` locking ledge |
| **Locking Twist Direction** | **Clockwise** *(looking up at ceiling)* | Entry cutout is CCW; locking ledge is CW |

**Polar-Unwrapped Bayonet Slot Proof (`housing_slot_measured.png`)**

![Polar-unwrapped housing bayonet slot on 1 mm grid](asset/housing_slot_measured.png)

*1 mm radial rings (`D = 54–70 mm`) and 2 mm tangential grid along `R = 30.5 mm`. Left (`1.4–8.6 mm`): `7.2 mm` wide entry cutout (`Ø57.0–63.0 mm`). Right (`8.6–15.5 mm`): `1.2 mm` narrow locking channel (`Ø57.0–59.4 mm`) below the white locking ledge.*

---

## 4. Manual Measurements

Physical measurements taken directly on the part and ceiling fixture housing (used to override or verify Z-axis and mating dimensions that cannot be read directly from top-down photos).

| Feature | Symbol | Measured Value | Status | Method / Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Total Trim Ring Height** | $H_{\text{total}}$ | **8.5 mm** | Verified | Remeasured directly on the physical trim ring (tab top sits slightly above the outer rim). |
| **Front Wall Thickness** | $t_{\text{face}}$ | **1.4 mm** | Verified | Measured directly on the physical trim ring. |
| **Round Glass Lens Diameter** | $D_{\text{glass}}$ | **42.0 mm** | Verified | Measured directly on the round glass piece (press-fits into back circular pocket). |
| **Round Glass Lens Thickness** | $t_{\text{glass}}$ | **2.1 mm** | Verified | Measured directly on the round glass piece. |
| **Latch Mechanism Type** | — | **Twist-lock / bayonet** | Verified | Push in and rotate slightly so the 3 outward 90° L-hooks lock into ceiling housing slots. |
| **Unbroken Bayonet Tab Height** | $H_{\text{tab}}$ | **~6.0 mm** *(reconstructed)* | Test-ring check | Reconstructed from recovered piece (`4.75 mm`) + ring stub (`~1.25 mm`); verify via quick test ring. |
| **Housing Mating Bore & Bayonet Slots** | $D_{\text{slot}}$ | **Ø57.0–59.4 mm** (`1.2 mm` lock slot) | Verified (`housing.jpeg`) | Entry cutout `7.2 mm` wide (`Ø57.0–63.0 mm`); black housing OD `65.6 mm`; twists **clockwise** to lock. |

### Remaining Verification Strategy
All critical dimensions needed to model the replacement are now captured. Rather than trying to measure inside the ceiling housing with calipers, the final bayonet height (`~6.0 mm`) and radial clearance (`Ø57.4–62.0 mm`) will be validated directly using a quick 15-minute **bayonet + glass-pocket test ring** (see [DESIGN.md](DESIGN.md#6-iterative-fit-test-strategy)).

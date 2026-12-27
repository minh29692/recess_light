# 3D-Printable Pot Light Cover Replacement

A reverse-engineered 3D-printable replacement for a round recessed ("pot light") trim ring whose **3 internal snap-fit retaining tabs** broke off due to heat embrittlement.

## Reference Photos

- [asset/front.jpeg](asset/front.jpeg) — Front decorative face with metric ruler (`0–7 cm` scale)
- [asset/back.jpeg](asset/back.jpeg) — Rear view showing the heat-yellowed inner collar, 6 perimeter vent slots, and the 3 broken retaining tabs at 120° intervals
- [asset/tab_1.jpeg](asset/tab_1.jpeg) — Side profile of a recovered broken-off L-shaped retaining tab next to the metric ruler
- [asset/tab_2.jpeg](asset/tab_2.jpeg) — Flat face view of the recovered broken-off retaining tab next to the metric ruler
- [asset/housing.jpeg](asset/housing.jpeg) — Ceiling pot light housing with metric ruler (confirms `65.6 mm` OD, `7.2 mm` entry slots, `1.2 mm` locking channels, and clockwise twist-lock)

## Key Dimensions (Quick Reference)

All measurements were extracted photogrammetrically from the reference photos (`26.67 px/mm` calibrated across 70 contiguous 1 mm ruler ticks) with perspective parallax accounted for. See [MEASUREMENT.md](MEASUREMENT.md) for full derivations and tolerances.

| Feature | Nominal Value |
| :--- | :---: |
| Outer Diameter (OD) | **72.2 mm** |
| Inner Light Aperture (ID) | **38.7 mm** |
| Round Glass Lens (Press-Fit Pocket) | **Ø42.5 mm pocket** (`Ø42.15 mm` crush-rib grip for `Ø42.0 × 2.1 mm` glass) |
| Total Ring Height / Outer Skirt Depth | **8.5 mm** *(physically remeasured; tab tip at `8.8 mm`, root taper `9.1 mm`)* |
| Front Face Wall Thickness | **1.4 mm** *(physically measured)* |
| Perimeter Vent Slots | **6× @ 60°** (`Ø57.0–59.4 mm`, `1.2 mm` wide, `35°` span) |
| Twist-Lock Bayonet Tabs | **3× @ 120°** (stepped curved arc on solid bridges; `2.10 mm` lower pedestal → `0.90 mm` upper neck, `6.3 mm` wide, flat `6.6 mm` underside, `0.8 → 1.1 mm` tapered L-foot) |

## Documentation & Scripts

- **[MEASUREMENT.md](MEASUREMENT.md)** — Full photogrammetric calibration, parallax analysis, master dimension table (mm), broken-tab inspection, and manual caliper measurements.
- **[DESIGN.md](DESIGN.md)** — Failure analysis, parametric CAD specification, 2D engineering drawings, FDM-friendly bayonet & glass-pocket design, heat-resistant filament selection, print settings, and fit-test workflow.
- **[scripts/generate_2d_drawings.py](scripts/generate_2d_drawings.py)** — Parametric Python (`Pillow`) script that regenerates all five to-scale 2D engineering drawings in `asset/`.
- **[scripts/pot_light_cover.py](scripts/pot_light_cover.py)** — Parametric `build123d` CAD script that generates [output/pot_light_cover.stl](output/pot_light_cover.stl) and [output/pot_light_cover.step](output/pot_light_cover.step).
- **[requirements.txt](requirements.txt)** — Python dependencies for regenerating the 2D drawings and 3D CAD exports.

## Regenerating Drawings & 3D Models

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Regenerate 2D engineering drawings in asset/
python3 scripts/generate_2d_drawings.py

# Regenerate 3D STL & STEP models in output/
python3 scripts/pot_light_cover.py
```

## 3D Printing & Installation Instructions

Download **[output/pot_light_cover.stl](output/pot_light_cover.stl)** (~`8.5 cm³` / `~10–11 g` of filament) and slice with the settings below:

### Recommended Slicer Settings
| Setting | Value | Why |
| :--- | :--- | :--- |
| **Material** | **ASA / ABS** *(best)* or **PETG** *(cool LED bulbs only)* | **Do not use PLA** for permanent installation—softens/creeps at 45–60 °C inside ceiling fixtures. |
| **Build Orientation** | **Front face down (`Z = 0`)** | Cleanest visible ceiling finish; textured PEI sheet matches the original matte texture. |
| **Nozzle / Layer Height** | `0.4 mm` nozzle / **`0.16 mm`** layer height | Crisp flat bayonet underside and smooth front edge chamfer. |
| **Walls / Perimeters** | **`4` walls** + **Arachne** wall generator enabled | Ensures the `0.90 mm` bayonet stems print as 2 solid continuous perimeter lines (no weak gap-fill). |
| **Infill** | `25%` Gyroid | Solid enough for the ring body without wasting print time. |
| **Supports** | **Snug or Tree / Organic (Everywhere or paint-on enforcers)**, `Top / Bottom Z distance = 0.20 mm` | Supports only the three flat 90° bayonet L-feet (`< 1 g`, resting on the inner ring floor—do *not* restrict to build plate only); snaps off cleanly with fingernails. |
| **Cooling / Temp** | `+5 °C` nozzle temp, **reduced part cooling** (20–30% PETG, 0–15% ASA/ABS) | Maximizes Z-axis interlayer adhesion on the vertical bayonet stems. |

### Post-Processing & Installation
1. **Remove supports** from under the three bayonet L-feet and verify the flat `6.6 mm` locking undersides are clean.
2. **Press-fit the round glass lens (`Ø42.0 × 2.1 mm`)** into the rear circular pocket until seated flat against the front shelf (held by the 3× `120°` crush-ribs).
3. **Install into ceiling housing:** With the light **switched off and cool**, align the 3 bayonet L-feet with the `7.2 mm` entry cutouts in the black housing ring, push straight up, and **twist clockwise** (looking up at the ceiling) until locked flush.

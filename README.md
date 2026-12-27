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
| Round Glass Lens (Press-Fit Pocket) | **Ø42.0 mm × 2.1 mm** *(physically measured)* |
| Total Ring Height / Outer Skirt Depth | **8.5 mm** *(physically remeasured; tab top sits at `8.8 mm`)* |
| Front Face Wall Thickness | **1.4 mm** *(physically measured)* |
| Perimeter Vent Slots | **6× @ 60°** (`Ø57.0–59.4 mm`, `1.2 mm` wide, `35°` span) |
| Twist-Lock Bayonet Tabs | **3× @ 120°** (on solid bridges between slots; `6.3 mm` wide, `0.90 mm` stem, `6.0 → 5.5 mm` CW wedge) |

## Documentation & Scripts

- **[MEASUREMENT.md](MEASUREMENT.md)** — Full photogrammetric calibration, parallax analysis, master dimension table (mm), broken-tab inspection, and manual caliper measurements.
- **[DESIGN.md](DESIGN.md)** — Failure analysis, parametric CAD specification, 2D engineering drawings, FDM-friendly bayonet & glass-pocket design, heat-resistant filament selection, print settings, and fit-test workflow.
- **[scripts/generate_2d_drawings.py](scripts/generate_2d_drawings.py)** — Parametric Python (`Pillow`) script that regenerates all four to-scale 2D engineering drawings in `asset/`.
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

## Recommended Workflow

1. **Model the parametric part:** Use the finalized parameter table in [DESIGN.md](DESIGN.md#2-parametric-cad-architecture) (`8.5 mm` outer skirt, `Ø42.0 × 2.1 mm` glass press-fit pocket, 6 vent slots, and 3 rigid twist-lock bayonet tabs).
2. **Print a quick bayonet & glass-pocket test ring (~15 min, PLA OK):** Verify both the glass press-fit and twist-lock engagement in the ceiling fixture.
3. **Print final cover in heat-resistant filament:** Use **PETG** (for cool LED bulbs) or **ASA/ABS** — avoid PLA for permanent ceiling installation due to thermal creep.

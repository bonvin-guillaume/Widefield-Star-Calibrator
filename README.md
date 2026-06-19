# WISC — Widefield Star Calibrator

Tools for calibrating all-sky / widefield camera images by mapping between
sky coordinates (azimuth / elevation) and image pixels.

## What's here

Each dated folder (e.g. `2021-12-15/`, `2025-01-01/`) contains one observation set:

- **`mapper_*.py`** — a self-contained calibration module exported by WISC.
  It implements the optical model (`optpar` / `optmod`) and exposes helpers to
  convert between sky and image coordinates.
- **`test_*.py`** — sanity-check scripts that project known stars and planets
  onto the corresponding image and save an annotated overlay.
- **`*.png`** — the source camera frame and the generated `*_sanity_check.png`.

## Mapper API

The generated `mapper_*.py` modules expose:

| Function | Purpose |
| --- | --- |
| `az_el_to_pixel_default(az, el)` | Sky (deg) → image pixel, using the embedded calibration |
| `pixel_to_az_el_default(x, y)` | Image pixel → sky (deg), numerical inverse |
| `az_el_to_image(...)` / `image_to_az_el(...)` | Same, with explicit `optpar` / image size |
| `WiscCamera` | Class wrapper holding `optpar`, width, and height |

Supported optical models (`optmod`) include perspective, several fisheye
projections, and Brown–Conrady distortion.

## Running a sanity check

```bash
cd "WISC - Widefield Star Calibrator"
python 2025-01-01/test_NYA.py
```

This overlays labeled circles for Polaris, Jupiter, Mars, Vega, etc. on the
camera frame and writes a `*_sanity_check.png`.

## Requirements

- Python 3
- `numpy`
- `matplotlib`

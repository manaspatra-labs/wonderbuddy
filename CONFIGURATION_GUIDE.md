# WonderBuddy UI configuration

You can change age-group pictures, the application logo, branding text, and the main theme colours without editing Python.

## Change an age-group picture

1. Open `src/wonderbuddy/ui/assets/age_groups/`.
2. Replace the relevant image, keeping its exact standard filename:
   - `age_4_5.webp`
   - `age_6_8.webp`
   - `age_9_12.webp`
   - `age_13_16.webp`
3. Keep the image in WEBP, PNG, JPG, or JPEG format. If you use another filename/format, update `config/wonderbuddy_ui.json` under `age_group_images`.
4. Restart Streamlit or rerun the app. No Python changes are needed.

## Change the application logo

1. Copy your logo into `src/wonderbuddy/ui/assets/branding/`.
2. In `config/wonderbuddy_ui.json`, set `branding.logo_image` to the exact filename, for example `wonderbuddy_logo.png`.
3. Supported formats: PNG, JPG, JPEG, WEBP. A transparent PNG/WEBP is recommended.
4. The logo appears in the application header and, when supported by the browser, as the Streamlit page/tab icon.
5. To return to the star emoji, set `logo_image` to an empty string (`""`). You can change the fallback emoji with `logo_emoji`.

The loader accepts only a filename (not a path), and ignores missing or unsupported files safely.

## Other editable settings

Edit `config/wonderbuddy_ui.json`:
- `branding`: app name, logo image filename, fallback logo emoji, hero tagline, welcome text, footer text.
- `age_group_images`: maps each age band to an image filename.
- `theme`: main ink, muted text, primary, border, and surface colours (hex values).

The age-band definitions and learning rules remain in the domain layer and are intentionally not configurable here, so UI changes cannot accidentally alter learning behaviour. Subject content remains in `data/catalogues/subjects.json`.

## Image recommendations

Use clear portrait-oriented images with the learner centred; use the same general crop/aspect ratio across groups for a consistent layout. Keep filenames lowercase and avoid spaces.

## Files changed

- Added `config/wonderbuddy_ui.json` (editable UI settings).
- Added `src/wonderbuddy/config/ui_config.py` (safe configuration loader and image resolver).
- Updated `src/wonderbuddy/ui/app.py` (loads configured age images and branding).
- Updated `src/wonderbuddy/ui/components/header.py` (reads brand/theme settings and renders the configured logo).
- Updated `src/wonderbuddy/ui/app.py` (uses the configured logo for the Streamlit page icon when an image is configured).
- Added `src/wonderbuddy/ui/assets/branding/README.txt` (logo asset instructions).
- Mirrored the two updated UI Python files into the legacy root `ui/` tree.
- Added canonical image assets under `src/wonderbuddy/ui/assets/age_groups/` and matching legacy mirror copies.
- Added `tests/unit/test_ui_config.py`.

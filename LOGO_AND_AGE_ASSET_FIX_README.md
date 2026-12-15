# WonderBuddy logo + age-group asset patch

This patch combines the logo configuration update with the complete standard age-group image assets.

The `src/wonderbuddy/ui/assets/age_groups/` directory must contain `age_4_5.webp`, `age_6_8.webp`, `age_9_12.webp`, and `age_13_16.webp`. The matching `ui/assets/age_groups/` copies are included for the legacy UI mirror.

Logo files belong in `src/wonderbuddy/ui/assets/branding/` (and the mirrored `ui/assets/branding/` folder). Set `branding.logo_image` in `config/wonderbuddy_ui.json` to the logo filename. Leave it empty to use `logo_emoji`.

Install by extracting at the project root and allowing overwrite. Run `python -m pytest -q` and `streamlit run app.py`.

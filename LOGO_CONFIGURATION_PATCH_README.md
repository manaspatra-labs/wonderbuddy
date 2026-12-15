# WonderBuddy logo configuration patch

This patch adds an optional image-based application logo while preserving the existing emoji fallback.

## Configure the logo

1. Copy a logo file into `src/wonderbuddy/ui/assets/branding/`.
2. Edit `config/wonderbuddy_ui.json`:

```json
"branding": {
  "logo_image": "wonderbuddy_logo.png",
  "logo_emoji": "🌟"
}
```

3. Restart Streamlit. Supported formats: PNG, JPG, JPEG, WEBP. Use a transparent PNG/WEBP where possible.
4. To use the emoji instead, set `logo_image` to an empty string.

The configured image is displayed in the app header and is also used as the browser tab icon when configured. The resolver accepts only a filename within the branding asset directory; invalid/missing files fall back safely to the emoji.

## Files changed

- `config/wonderbuddy_ui.json`
- `src/wonderbuddy/config/ui_config.py`
- `src/wonderbuddy/ui/components/header.py`
- `src/wonderbuddy/ui/app.py`
- Mirrored legacy files under `ui/`
- `tests/unit/test_ui_config.py`
- `CONFIGURATION_GUIDE.md`
- Branding asset-folder README files

No database migration is required. Age-group images, learning logic, and navigation behaviour are unchanged.

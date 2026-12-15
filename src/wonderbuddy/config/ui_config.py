"""Load user-editable UI configuration from the project-level config file."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = PROJECT_ROOT / "config" / "wonderbuddy_ui.json"
ASSET_DIR = PROJECT_ROOT / "src" / "wonderbuddy" / "ui" / "assets" / "age_groups"
BRANDING_ASSET_DIR = PROJECT_ROOT / "src" / "wonderbuddy" / "ui" / "assets" / "branding"

DEFAULT_CONFIG: dict[str, Any] = {
    "branding": {
        "app_name": "WonderBuddy",
        "logo_image": "",
        "logo_emoji": "🌟",
        "hero_tagline": "Discover something wonderful today. Ask questions, explore ideas and learn at your own pace.",
        "welcome_eyebrow": "YOUR PERSONAL LEARNING COMPANION",
        "welcome_title": "Welcome to WonderBuddy",
        "welcome_subtitle": "Learn · Explore · Practise · Grow",
        "footer_text": "WonderBuddy · A personal learning companion for curious minds.",
    },
    "age_group_images": {
        "4-5": "age_4_5.webp", "6-8": "age_6_8.webp",
        "9-12": "age_9_12.webp", "13-16": "age_13_16.webp",
    },
    "theme": {"ink": "#172b4d", "muted": "#5b6b82", "primary": "#315fbd", "border": "#e4eaf2", "surface": "#f6f8fc"},
}


def load_ui_config() -> dict[str, Any]:
    """Read JSON on each rerun so edits take effect after a Streamlit rerun."""
    config = json.loads(json.dumps(DEFAULT_CONFIG))
    try:
        user_config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        if isinstance(user_config, dict):
            for section in ("branding", "age_group_images", "theme"):
                values = user_config.get(section)
                if isinstance(values, dict):
                    config[section].update(values)
    except (OSError, json.JSONDecodeError):
        pass
    return config


def age_group_image_path(age_id: str, config: dict[str, Any] | None = None) -> Path:
    """Resolve a configured image safely, falling back to the standard image."""
    config = config or load_ui_config()
    filename = config.get("age_group_images", {}).get(age_id, DEFAULT_CONFIG["age_group_images"].get(age_id))
    # Only accept a plain filename to prevent paths escaping the asset directory.
    if not isinstance(filename, str) or Path(filename).name != filename:
        filename = DEFAULT_CONFIG["age_group_images"].get(age_id, "")
    candidate = ASSET_DIR / filename
    if candidate.is_file() and candidate.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
        return candidate
    fallback = ASSET_DIR / DEFAULT_CONFIG["age_group_images"].get(age_id, "")
    return fallback if fallback.is_file() else ASSET_DIR / "age_4_5.webp"


def logo_image_path(config: dict[str, Any] | None = None) -> Path | None:
    """Resolve the optional configured brand logo from the branding asset folder.

    Set branding.logo_image to a filename such as ``wonderbuddy_logo.png``.
    An empty value uses the configurable emoji fallback.
    """
    config = config or load_ui_config()
    filename = config.get("branding", {}).get("logo_image", "")
    if not isinstance(filename, str) or not filename.strip():
        return None
    if Path(filename).name != filename:
        return None
    candidate = BRANDING_ASSET_DIR / filename
    if candidate.is_file() and candidate.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
        return candidate
    return None

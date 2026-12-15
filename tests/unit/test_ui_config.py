from wonderbuddy.config.ui_config import DEFAULT_CONFIG, age_group_image_path, load_ui_config, logo_image_path


def test_all_age_groups_have_existing_standard_images():
    for age_id in ("4-5", "6-8", "9-12", "13-16"):
        path = age_group_image_path(age_id)
        assert path.is_file()
        assert path.name == DEFAULT_CONFIG["age_group_images"][age_id]


def test_ui_config_contains_editable_branding_theme_and_images():
    config = load_ui_config()
    assert set(config["age_group_images"]) == {"4-5", "6-8", "9-12", "13-16"}
    assert config["branding"]["app_name"]
    assert config["theme"]["primary"].startswith("#")


def test_unsafe_image_path_falls_back_to_standard_asset():
    config = load_ui_config()
    config["age_group_images"]["4-5"] = "../../outside.webp"
    path = age_group_image_path("4-5", config)
    assert path.name == "age_4_5.webp"


def test_logo_configuration_defaults_to_emoji_without_image():
    config = load_ui_config()
    assert config["branding"]["logo_emoji"]
    assert logo_image_path(config) is None


def test_logo_path_rejects_directory_traversal():
    config = load_ui_config()
    config["branding"]["logo_image"] = "../../outside.png"
    assert logo_image_path(config) is None

"""Regression checks for the responsive Streamlit shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_mobile_navigation_is_in_main_content():
    app = (ROOT / "src/wonderbuddy/ui/app.py").read_text(encoding="utf-8")
    assert 'initial_sidebar_state="collapsed"' in app
    assert 'pages = ["Home", "Explore & Learn", "My Learning", "Parent & Settings"]' in app
    assert 'horizontal=True' in app
    assert 'key="navigation_selection"' in app
    assert 'key="active_page"' not in app


def test_responsive_styles_cover_common_phone_widths_and_touch_targets():
    css = (ROOT / "src/wonderbuddy/ui/components/header.py").read_text(encoding="utf-8")
    assert "@media (max-width: 768px)" in css
    assert "@media (max-width: 380px)" in css
    assert "min-height: 3rem" in css
    assert "grid-template-columns: repeat(2" in css
    assert "overflow-x: auto" in css


def test_home_screen_has_direct_explore_action():
    home = (ROOT / "src/wonderbuddy/ui/pages/home.py").read_text(encoding="utf-8")
    assert "Explore & Learn" in home
    assert 'def _navigate(page: str' in home
    assert 'st.session_state.active_page = page' in home
    assert "_feature_card(" in home
    assert '"Quick Quiz"' in home


def test_duplicate_ui_tree_matches_active_package():
    package_root = ROOT / "src/wonderbuddy/ui"
    mirror_root = ROOT / "ui"
    package_files = sorted(path.relative_to(package_root) for path in package_root.rglob("*.py"))
    mirror_files = sorted(path.relative_to(mirror_root) for path in mirror_root.rglob("*.py"))
    assert package_files == mirror_files
    for relative in package_files:
        package_file = package_root / relative
        mirror_file = mirror_root / relative
        assert package_file.read_text(encoding="utf-8") == mirror_file.read_text(encoding="utf-8")


def test_navigation_widgets_commit_user_selection_with_callbacks():
    app = (ROOT / "src/wonderbuddy/ui/app.py").read_text(encoding="utf-8")
    assert 'on_change=_on_main_navigation_change' in app
    assert 'on_change=_on_explore_navigation_change' in app
    assert 'st.session_state.active_page = st.session_state.navigation_selection' in app
    assert 'st.session_state.explore_section = st.session_state.explore_selection' in app
    # A stale application value must never overwrite a user's widget selection
    # unconditionally at the start of a rerun.
    assert 'if st.session_state.navigation_selection != st.session_state.active_page:' not in app
    assert 'if st.session_state.get("explore_selection") != st.session_state.explore_section:' not in app


def test_every_main_and_explore_destination_has_a_render_path():
    app = (ROOT / "src/wonderbuddy/ui/app.py").read_text(encoding="utf-8")
    assert 'pages = ["Home", "Explore & Learn", "My Learning", "Parent & Settings"]' in app
    assert 'if page == "Home":' in app
    assert 'elif page == "Explore & Learn":' in app
    assert 'elif page == "My Learning":' in app
    assert 'preferences.render(container)' in app
    assert 'if section == "Subjects":' in app
    assert 'elif section == "Learn & Chat":' in app
    assert 'quizzes.render(container)' in app


def test_home_shortcuts_queue_widget_state_changes_for_next_run():
    home = (ROOT / "src/wonderbuddy/ui/pages/home.py").read_text(encoding="utf-8")
    app = (ROOT / "src/wonderbuddy/ui/app.py").read_text(encoding="utf-8")
    assert 'st.session_state.active_page = page' in home
    assert 'st.session_state.pending_navigation_page = page' in home
    assert 'st.session_state.pending_explore_section = section' in home
    assert 'st.session_state.navigation_selection = page' not in home
    assert 'st.session_state.explore_selection = section' not in home
    assert 'def _apply_pending_navigation()' in app
    assert '_apply_pending_navigation()' in app
    assert app.index('_apply_pending_navigation()') < app.index('key="navigation_selection"')


def test_age_group_can_be_changed_from_student_shell():
    from pathlib import Path
    app = Path("src/wonderbuddy/ui/app.py").read_text(encoding="utf-8")
    assert 'key="change_age_group"' in app
    assert 'st.session_state.age_id = None' in app
    assert '_reset_learning_context()' in app
    assert 'st.rerun()' in app


def test_mobile_buttons_are_touch_friendly():
    from pathlib import Path
    header = Path("src/wonderbuddy/ui/components/header.py").read_text(encoding="utf-8")
    assert 'touch-action: manipulation' in header
    assert 'min-height: 3rem' in header
    assert 'min-height: 3.25rem' in header

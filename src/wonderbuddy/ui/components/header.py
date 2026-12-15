"""WonderBuddy page header and responsive, accessible mobile styling."""
import base64
import mimetypes
import streamlit as st
from wonderbuddy.config.ui_config import logo_image_path


def render_header(config=None):
    config = config or {}
    branding = config.get("branding", {})
    theme = config.get("theme", {})
    app_name = branding.get("app_name", "WonderBuddy")
    logo_emoji = branding.get("logo_emoji", "🌟")
    logo_path = logo_image_path(config)
    logo_markup = f"<span class=\"wb-logo-emoji\">{logo_emoji}</span>"
    if logo_path:
        mime = mimetypes.guess_type(logo_path.name)[0] or "image/png"
        encoded = base64.b64encode(logo_path.read_bytes()).decode("ascii")
        logo_markup = f"<img class=\"wb-logo-image\" src=\"data:{mime};base64,{encoded}\" alt=\"{app_name} logo\" />"
    tagline = branding.get("hero_tagline", "Discover something wonderful today. Ask questions, explore ideas and learn at your own pace.")
    ink = theme.get("ink", "#172b4d")
    muted = theme.get("muted", "#5b6b82")
    primary = theme.get("primary", "#315fbd")
    border = theme.get("border", "#e4eaf2")
    surface = theme.get("surface", "#f6f8fc")
    st.markdown(
        """
        <style>
        :root {
            --wb-ink: {ink};
            --wb-muted: {muted};
            --wb-blue: {primary};
            --wb-border: {border};
            --wb-surface: {surface};
        }
        .block-container {
            width: 100%;
            max-width: 1120px;
            padding-top: 1.1rem;
            padding-bottom: 5rem;
            padding-left: clamp(1rem, 3vw, 2.2rem);
            padding-right: clamp(1rem, 3vw, 2.2rem);
        }
        .wb-hero {
            padding: clamp(1rem, 3vw, 1.55rem);
            border: 1px solid #e2eafa;
            border-radius: 20px;
            background: linear-gradient(115deg, #edf5ff 0%, #f7f4ff 100%);
            margin-bottom: 1.1rem;
        }
        .wb-hero h1 {
            margin: 0;
            color: var(--wb-ink);
            font-size: clamp(1.65rem, 4vw, 2.15rem);
            letter-spacing: -0.035em;
        }
        .wb-logo-image { width: 3rem; height: 3rem; object-fit: contain; vertical-align: middle; margin-right: .45rem; }
        .wb-logo-emoji { display: inline-block; margin-right: .45rem; }
        .wb-hero p { margin: .35rem 0 0; color: var(--wb-muted); font-size: 1rem; }
        .wb-muted { color: var(--wb-muted); }

        .wb-welcome {
            padding: clamp(1.25rem, 4vw, 2rem);
            border: 1px solid #dce8f7;
            border-radius: 22px;
            background: linear-gradient(130deg, #edf5ff 0%, #f7faff 58%, #eef5ff 100%);
            margin: .5rem 0 1.25rem;
        }
        .wb-welcome h1, .wb-dashboard-hero h1 {
            color: var(--wb-ink);
            font-size: clamp(1.7rem, 4vw, 2.45rem);
            margin: .25rem 0;
            letter-spacing: -.04em;
        }
        .wb-welcome p, .wb-dashboard-hero p {
            color: var(--wb-muted);
            margin: .2rem 0;
        }
        .wb-eyebrow {
            color: #315fbd;
            font-size: .72rem;
            font-weight: 800;
            letter-spacing: .12em;
        }
        .wb-profile-chip {
            display: inline-block;
            padding: .45rem .8rem;
            margin: .15rem 0 .8rem;
            border-radius: 999px;
            background: #eaf2ff;
            color: #244e86;
            font-size: .88rem;
            font-weight: 700;
        }
        .wb-dashboard-hero {
            padding: clamp(1.1rem, 3vw, 1.6rem);
            border-radius: 20px;
            background: linear-gradient(115deg, #edf5ff, #f8fbff);
            border: 1px solid #dce8f7;
            margin: .35rem 0 1.2rem;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #e1e9f3;
            border-radius: 18px;
            box-shadow: 0 3px 12px rgba(25, 55, 95, .055);
            background: rgba(255,255,255,.92);
        }
        div[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stImage"] img {
            border-radius: 12px;
            object-fit: cover;
        }

        .wb-profile-label, .wb-nav-label {
            color: #62728a;
            font-size: .72rem;
            font-weight: 750;
            letter-spacing: .09em;
            margin: .45rem 0 .35rem;
        }
        [data-testid="stChatMessage"] { border-radius: 16px; }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            border-radius: 12px;
        }
        [data-testid="stButton"] button,
        [data-testid="stFormSubmitButton"] button {
            min-height: 2.75rem;
            border-radius: 12px;
            font-weight: 650;
        }
        [data-testid="stTabs"] [role="tablist"] {
            gap: .35rem;
            border-bottom: 1px solid var(--wb-border);
        }
        [data-testid="stTabs"] button[role="tab"] {
            min-height: 2.7rem;
            padding: .55rem .85rem;
            white-space: nowrap;
        }
        [data-testid="stMetric"] {
            padding: .8rem;
            border: 1px solid var(--wb-border);
            border-radius: 14px;
            background: white;
        }
        [data-testid="stRadio"] [role="radiogroup"] { gap: .4rem; }
        [data-testid="stRadio"] [role="radiogroup"] label {
            border: 1px solid var(--wb-border);
            border-radius: 12px;
            padding: .45rem .75rem;
            background: white;
        }
        [data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) {
            border-color: #9bb8ee;
            background: #edf4ff;
        }
        div[data-testid="stExpander"] { border-radius: 14px; }
        @media (max-width: 768px) {
            .block-container {
                padding-top: .65rem;
                padding-bottom: 6rem;
                padding-left: .85rem;
                padding-right: .85rem;
            }
            .wb-hero { border-radius: 16px; margin-bottom: .85rem; }
            .wb-welcome, .wb-dashboard-hero { border-radius: 16px; }
            div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 14px; }
            .wb-hero p { font-size: .92rem; line-height: 1.45; }
            .wb-profile-label, .wb-nav-label { font-size: .68rem; }
            [data-testid="stHorizontalBlock"] {
                flex-wrap: wrap !important;
                gap: .55rem !important;
            }
            [data-testid="stHorizontalBlock"] > [data-testid="column"] {
                flex: 1 1 100% !important;
                min-width: 100% !important;
                width: 100% !important;
            }
            [data-testid="stRadio"] [role="radiogroup"] {
                display: grid !important;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                width: 100%;
                gap: .45rem;
            }
            [data-testid="stRadio"] [role="radiogroup"] label {
                width: 100%;
                min-height: 2.85rem;
                justify-content: center;
                margin: 0;
                padding: .55rem .35rem;
                font-size: .88rem;
            }
            [data-testid="stTabs"] [role="tablist"] {
                overflow-x: auto;
                flex-wrap: nowrap;
                scrollbar-width: thin;
            }
            [data-testid="stTabs"] button[role="tab"] {
                flex: 0 0 auto;
                font-size: .86rem;
                padding: .5rem .65rem;
            }
            [data-testid="stButton"] button,
            [data-testid="stFormSubmitButton"] button {
                width: 100%;
                min-height: 3rem;
                touch-action: manipulation;
                -webkit-tap-highlight-color: rgba(49, 95, 189, .16);
                position: relative;
                z-index: 1;
            }
            /* Age cards remain a single, full-width tap target on phones. */
            [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stButton"] button {
                min-height: 3.25rem;
                white-space: normal;
            }
            [data-testid="stChatInput"] {
                padding-left: 0;
                padding-right: 0;
            }
            [data-testid="stChatMessage"] { padding: .75rem; }
            [data-testid="stMetric"] { padding: .65rem; }
            h1 { font-size: 1.65rem !important; }
            h2 { font-size: 1.35rem !important; }
            h3 { font-size: 1.12rem !important; }
            p, li, label { line-height: 1.5; }
        }
        @media (max-width: 380px) {
            .block-container { padding-left: .65rem; padding-right: .65rem; }
            [data-testid="stRadio"] [role="radiogroup"] label { font-size: .8rem; }
        }
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after { scroll-behavior: auto !important; transition: none !important; }
        }
        </style>
        <div class="wb-hero">
            <h1>{logo_markup} {app_name}</h1>
            <p>{tagline}</p>
        </div>
        """.replace("{ink}", ink).replace("{muted}", muted).replace("{primary}", primary)
        .replace("{border}", border).replace("{surface}", surface)
        .replace("{app_name}", app_name).replace("{tagline}", tagline).replace("{logo_markup}", logo_markup),
        unsafe_allow_html=True,
    )

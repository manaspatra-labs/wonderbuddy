"""WonderBuddy page header and shared styling."""
import streamlit as st

def render_header():
    st.markdown("""
    <style>
    .block-container {padding-top: 1.6rem; max-width: 1150px;}
    .wb-hero {padding:1.4rem 1.6rem;border-radius:18px;background:linear-gradient(120deg,#e9f4ff,#f4edff);margin-bottom:1rem;}
    .wb-hero h1 {margin:0;color:#20304a;}
    .wb-muted {color:#586579;}
    [data-testid="stChatMessage"] {border-radius:14px;}
    </style>
    <div class="wb-hero"><h1>🌟 WonderBuddy</h1><p class="wb-muted">Discover something wonderful today. Ask questions, explore ideas and learn at your own pace.</p></div>
    """, unsafe_allow_html=True)

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Wonderbuddy",
    page_icon="🤖",
    layout="wide"
)

# Application heading
st.title("🤖 Welcome to Wonderbuddy")

st.subheader("Your intelligent digital companion")

st.write(
    "Welcome! Wonderbuddy is now running "
    "on your local machine."
)

# User input
name = st.text_input("Enter your name")

if st.button("Get Started"):
    if name:
        st.success(f"Welcome to Wonderbuddy, {name}!")
    else:
        st.warning("You are taking too long....")
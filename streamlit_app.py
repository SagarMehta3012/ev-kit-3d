"""EV powertrain kit lab 3D: shows the simulator (index.html) full screen inside Streamlit."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="EV powertrain kit lab 3D", page_icon="⚡", layout="wide")

# Remove the Streamlit margins so that the simulator fills the window.
st.html(
    """<style>
    [data-testid="stHeader"] {display: none;}
    [data-testid="stMainBlockContainer"] {padding: 0; max-width: 100%;}
    [data-testid="stVerticalBlock"] {gap: 0;}
    [data-testid="stMain"] {overflow: hidden;}
    iframe[data-testid="stIFrame"] {display: block; width: 100%; height: 100dvh; border: 0;}
    </style>"""
)

# To update the simulator, replace index.html in this folder. Nothing here needs to change.
st.iframe(Path(__file__).parent / "index.html", height=800)

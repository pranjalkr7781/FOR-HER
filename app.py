from pathlib import Path
import streamlit as st

st.set_page_config(page_title="For my Piddi Bubs", page_icon="💖", layout="wide")

st.markdown("""
<style>
header, footer, #MainMenu {visibility: hidden;}
iframe {position: fixed; inset: 0; width: 100vw !important;
        height: 100vh !important; height: 100dvh !important;
        border: 0; z-index: 999;}
</style>
""", unsafe_allow_html=True)

page = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
st.iframe(page, height=700)

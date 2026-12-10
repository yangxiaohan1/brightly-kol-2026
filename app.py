from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Brightly｜2026 KOL 与投放观察", layout="wide")
board = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
st.components.v1.html(board, height=3000, scrolling=True)

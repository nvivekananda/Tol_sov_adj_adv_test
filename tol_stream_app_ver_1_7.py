import os
import sys
import streamlit as st

# Force Python to include the current script's folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from tol_1 import APP_FILE_NAME, APP_VERSION, BUILD_TIMESTAMP, LEXICON
from tol_2 import VERB_LEXICON
from tol_3 import render_slot_selectors
from tol_4 import render_translation_matrix

st.set_page_config(page_title=f"Tol App Ver {APP_VERSION}", layout="wide")

st.title(f"🏛️ Tolkappiyam Slot Matrix Engine (Version {APP_VERSION})")
st.caption(
    f"📄 **Module:** `{APP_FILE_NAME}` | "
    f"🕒 **Timestamp:** `{BUILD_TIMESTAMP}` | "
    f"**Loaded Concepts:** {len(LEXICON)} words, {len(VERB_LEXICON)} verbs"
)
st.write("Expanded with Feminine Singular (FEM_SG) agreement and cultural/daily-action concept slots.")

slots = render_slot_selectors()
render_translation_matrix(*slots)

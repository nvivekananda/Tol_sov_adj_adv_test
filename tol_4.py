import streamlit as st
from datetime import datetime
from tol_1 import APP_FILE_NAME, APP_VERSION, BUILD_TIMESTAMP, LEXICON
from tol_2 import VERB_LEXICON

def render_translation_matrix(selected_sub, selected_adj, selected_obj, selected_adv, selected_vrb, png_marker, is_negative):
    st.subheader("2. Real-Time Comparative Translation Matrix")

    eng_sub = LEXICON[selected_sub]["english"].capitalize()
    eng_adj = LEXICON[selected_adj]["english"]
    eng_obj = LEXICON[selected_obj]["english"]
    eng_adv = LEXICON[selected_adv]["english"]

    v_meta = VERB_LEXICON[selected_vrb]
    eng_vrb = f"did not {v_meta['base_en']}" if is_negative else v_meta["past_en"]
    eng_sentence = f"{eng_sub} {eng_adv} {eng_vrb} the {eng_adj} {eng_obj}."

    st.code(
        f"📄 Source File    : {APP_FILE_NAME}\n"
        f"📦 Engine Version : {APP_VERSION}\n"
        f"📅 Generated On   : {BUILD_TIMESTAMP}\n"
        f"🇬🇧 Global Context : {eng_sentence}",
        language="text"
    )
    st.markdown(" ")

    verb_mode_key = "NEG" if is_negative else png_marker

    export_lines = [
        "============================================================",
        f"TOLKAPPIYAM SLOT MATRIX ENGINE — VERSION {APP_VERSION}",
        f"Source File         : {APP_FILE_NAME}",
        f"Generated Timestamp : {BUILD_TIMESTAMP}",
        f"Global Meaning      : {eng_sentence}",
        "============================================================"
    ]

    lang_labels = {
        "ta": "Tamil (தமிழ்)",
        "te": "Telugu (తెలుగు)",
        "kn": "Kannada (ಕನ್ನಡ)",
        "ml": "Malayalam (മലയാളം)"
    }

    for lang, lang_name in lang_labels.items():
        sub_nat, sub_rom = LEXICON[selected_sub][lang], LEXICON[selected_sub][f"{lang}_rom"]
        adj_nat, adj_rom = LEXICON[selected_adj][lang], LEXICON[selected_adj][f"{lang}_rom"]
        obj_nat, obj_rom = LEXICON[selected_obj][lang], LEXICON[selected_obj][f"{lang}_rom"]
        adv_nat, adv_rom = LEXICON[selected_adv][lang], LEXICON[selected_adv][f"{lang}_rom"]
        vrb_nat = VERB_LEXICON[selected_vrb][lang][verb_mode_key]
        vrb_rom = VERB_LEXICON[selected_vrb][f"{lang}_rom"][verb_mode_key]

        native_sentence = f"{sub_nat} {adj_nat} {obj_nat} {adv_nat} {vrb_nat}"
        roman_sentence = f"{sub_rom} {adj_rom} {obj_rom} {adv_rom} {vrb_rom}"

        export_lines.extend([f"\n[{lang_name}]", f"Native : {native_sentence}", f"ISO    : {roman_sentence}"])

        with st.container():
            st.markdown(f"### **{lang_name}**")
            st.info(f"**Native Script:** {native_sentence}")
            st.caption(f"✍️ **Romanized Pronunciation (ISO 15919):** *{roman_sentence}*")
            st.markdown("<br>", unsafe_allow_html=True)

    st.download_button(
        label="📥 Download Timestamped Matrix Output (.txt)",
        data="\n".join(export_lines),
        file_name=f"tol_matrix_v{APP_VERSION}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain"
    )

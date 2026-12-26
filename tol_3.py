import streamlit as st
from tol_1 import LEXICON
from tol_2 import VERB_LEXICON

def render_slot_selectors():
    vocab_groups = {"subject": {}, "noun": {}, "adjective": {}, "adverb": {}}
    for cid, details in LEXICON.items():
        vocab_groups[details["category"]][cid] = details

    st.subheader("1. Configure Interlingua Core Slots")
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        sub_opts = {cid: f"{d['english'].capitalize()} ({d['ta']})" for cid, d in vocab_groups["subject"].items()}
        selected_sub = st.selectbox("Subject Slot (Peyarsol)", list(sub_opts.keys()), format_func=lambda x: sub_opts[x])
        png_marker = LEXICON[selected_sub]["png"]

    with col2:
        adj_opts = {cid: f"{d['english']} ({d['ta']})" for cid, d in vocab_groups["adjective"].items()}
        selected_adj = st.selectbox("Adjective Slot (Urisol)", list(adj_opts.keys()), format_func=lambda x: adj_opts[x])

    with col3:
        obj_opts = {cid: f"{d['english']} ({d['ta']})" for cid, d in vocab_groups["noun"].items()}
        selected_obj = st.selectbox("Object Slot (Peyarsol)", list(obj_opts.keys()), format_func=lambda x: obj_opts[x])

    with col4:
        adv_opts = {cid: f"{d['english']} ({d['ta']})" for cid, d in vocab_groups["adverb"].items()}
        selected_adv = st.selectbox("Adverb Slot (Urisol)", list(adv_opts.keys()), format_func=lambda x: adv_opts[x])

    with col5:
        selected_vrb = st.selectbox(
            "Verb Slot (Vinaiysol)",
            list(VERB_LEXICON.keys()),
            format_func=lambda x: VERB_LEXICON[x]["label"]
        )

    st.markdown("---")
    is_negative = st.toggle("⚠️ **Activate Negative Transformation Slot ([NEG])**", value=False)
    st.markdown("---")

    return selected_sub, selected_adj, selected_obj, selected_adv, selected_vrb, png_marker, is_negative

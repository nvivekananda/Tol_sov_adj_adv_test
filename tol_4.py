import streamlit as st
import pandas as pd
from datetime import datetime
from tol_1 import APP_FILE_NAME, APP_VERSION, BUILD_TIMESTAMP, LEXICON
from tol_2 import VERB_LEXICON


def render_translation_matrix(selected_sub, selected_adj, selected_obj, selected_adv, selected_vrb, png_marker, is_negative):
    # Inject crisp Google Indic & English fonts so Tamil, Telugu, Kannada, Malayalam & English render sharply
    st.markdown(
        """<link href="https://googleapis.com&family=Noto+Sans+Kannada:wght@400;700&family=Noto+Sans+Malayalam:wght@400;700&family=Noto+Sans+Tamil:wght@400;700&family=Noto+Sans+Telugu:wght@400;700&display=swap" rel="stylesheet">
        <style>
        .tol-table-wrap { width: 100%; overflow-x: auto; margin-top: 8px; margin-bottom: 14px; }
        table.tol-matrix {
            width: 100%; border-collapse: collapse; background: #FFFFFF;
            border: 2px solid #B91C1C; border-radius: 8px; overflow: hidden;
            font-family: 'Noto Sans Tamil', 'Noto Sans Telugu', 'Noto Sans Kannada', 'Noto Sans Malayalam', 'Inter', 'Segoe UI', sans-serif;
            -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility;
        }
        table.tol-matrix th {
            background: #7F1D1D; color: #FFFFFF; font-weight: 600; font-size: 0.90rem;
            padding: 10px 12px; text-align: left; border-bottom: 2px solid #B91C1C;
        }
        table.tol-matrix td {
            padding: 10px 12px; border-bottom: 1px solid #E5E7EB; vertical-align: top;
            font-weight: 400; font-size: 1.02rem; line-height: 1.55; color: #111827;
        }
        table.tol-matrix tr:nth-child(even) td { background: #FAFAFA; }
        .tol-lang-cell { font-weight: 700 !important; color: #7F1D1D !important; white-space: nowrap; }
        .tol-sentence { font-size: 1.08rem; font-weight: 400; color: #0F172A; }
        .tol-roman { font-size: 0.88rem; color: #4B5563; font-style: italic; margin-top: 2px; }
        .tol-en-box {
            background-color: #F7F9F4; color: #1F2A14; border: 2px solid #B91C1C; border-left: 6px solid #3F5228;
            border-radius: 8px; padding: 12px 18px; margin-bottom: 12px;
            font-family: 'Segoe UI', 'Inter', sans-serif; font-size: 1.08rem; font-weight: 400; line-height: 1.50;
        }
        </style>""",
        unsafe_allow_html=True,
    )

    st.subheader("2. Real-Time Comparative Translation Matrix")

    eng_sub = LEXICON[selected_sub]["english"].capitalize()
    eng_adj = LEXICON[selected_adj]["english"]
    eng_obj = LEXICON[selected_obj]["english"]
    eng_adv = LEXICON[selected_adv]["english"]

    v_meta = VERB_LEXICON[selected_vrb]
    eng_vrb = f"did not {v_meta['base_en']}" if is_negative else v_meta["past_en"]
    eng_sentence = f"{eng_sub} {eng_adv} {eng_vrb} the {eng_adj} {eng_obj}."

    # Crisp Dark-Olive English Global Context Banner
    st.markdown(
        f"""<div class="tol-en-box">
            <div style="font-size:0.90rem; font-weight:700; color:#253118; margin-bottom:3px;">
                English Global Clause (SVO Order)
            </div>
            <div>{eng_sentence}</div>
        </div>""",
        unsafe_allow_html=True,
    )

    verb_mode_key = "NEG" if is_negative else png_marker

    export_lines = [
        "============================================================",
        f"TOLKAPPIYAM SLOT MATRIX ENGINE — VERSION {APP_VERSION}",
        f"Source File         : {APP_FILE_NAME}",
        f"Generated Timestamp : {BUILD_TIMESTAMP}",
        f"Global Meaning      : {eng_sentence}",
        "============================================================",
    ]

    lang_labels = {
        "ta": "Tamil (தமிழ்)",
        "te": "Telugu (తెలుగు)",
        "kn": "Kannada (ಕನ್ನಡ)",
        "ml": "Malayalam (മലയാളം)",
    }

    rows_html = []
    table_records = []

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

        table_records.append({
            "Language": lang_name,
            "Subject (S)": sub_nat,
            "Adjective (Adj)": adj_nat,
            "Object (O)": obj_nat,
            "Adverb (Adv)": adv_nat,
            "Verb (V)": vrb_nat,
            "Synthesized SOV Clause": native_sentence,
            "ISO 15919 Romanized": roman_sentence,
        })

        rows_html.append(
            f"""<tr>
                <td class="tol-lang-cell">{lang_name}</td>
                <td>{sub_nat}<div class="tol-roman">{sub_rom}</div></td>
                <td>{adj_nat}<div class="tol-roman">{adj_rom}</div></td>
                <td>{obj_nat}<div class="tol-roman">{obj_rom}</div></td>
                <td>{adv_nat}<div class="tol-roman">{adv_rom}</div></td>
                <td>{vrb_nat}<div class="tol-roman">{vrb_rom}</div></td>
                <td>
                    <div class="tol-sentence">{native_sentence}</div>
                    <div class="tol-roman">{roman_sentence}</div>
                </td>
            </tr>"""
        )

    # Render the comparative multi-script SOV tabular matrix
    st.markdown(
        f"""<div class="tol-table-wrap">
        <table class="tol-matrix">
            <thead>
                <tr>
                    <th>Language</th>
                    <th>Subject (S)</th>
                    <th>Adjective (Adj)</th>
                    <th>Object (O)</th>
                    <th>Adverb (Adv)</th>
                    <th>Verb (V)</th>
                    <th>Synthesized SOV Sentence &amp; ISO 15919</th>
                </tr>
            </thead>
            <tbody>
                {''.join(rows_html)}
            </tbody>
        </table>
        </div>""",
        unsafe_allow_html=True,
    )

    col_dl1, col_dl2 = st.columns([1, 1])
    with col_dl1:
        st.download_button(
            label="📥 Download Timestamped Matrix Output (.txt)",
            data="\n".join(export_lines),
            file_name=f"tol_matrix_v{APP_VERSION}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
        )
    with col_dl2:
        csv_data = pd.DataFrame(table_records).to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📊 Download Comparative SOV Table (.csv)",
            data=csv_data,
            file_name=f"tol_matrix_v{APP_VERSION}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )

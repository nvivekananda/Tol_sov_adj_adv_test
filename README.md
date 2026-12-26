# Tol_sov_adj_adv_test
A streamlit GUI app for testing multi lingual translation using pull down menus
# 🏛️ Tolkāppiyam Slot Matrix Engine (`Tol_sov_adj_adv_test`)

An interactive **Rule-Based Pan-Dravidian Machine Translation & Classical Grammatical Slot Synthesis** web application built with **Streamlit**. Grounded in the classical morphosyntactic categories of the ***Tolkāppiyam*** (*Peyarsol*, *Urisol*, and *Vinaiysol*), the engine synthesizes parallel **Subject–Object–Verb (SOV)** clauses across **Tamil**, **Telugu**, **Kannada**, and **Malayalam** alongside **ISO 15919 Romanized transliteration** and an **English (SVO) semantic gloss**.

🔗 **Live Web Application:** [Launch Tolkāppiyam Slot Matrix Engine](https://streamlit.app)

---

## ✨ Key Features

- **Interactive *Tolkāppiyam* Slot Selectors:** Configure Subject (*Peyarsol*), Adjective (*Urisol*), Object (*Peyarsol*), Adverb (*Urisol*), Verb (*Vinaiysol*), Person–Number–Gender (PNG) agreement markers (including Feminine Singular `FEM_SG`), and Negative transformation (`[NEG]`) via dropdown menus.
- **7-Column Comparative Multi-Script Matrix:** Displays real-time morphological alignment across **Tamil (தமிழ்)**, **Telugu (తెలుగు)**, **Kannada (ಕನ್ನಡ)**, and **Malayalam (മലയാളം)** using crisp `Noto Sans` Indic typography.
- **ISO 15919 Phonetic Transliteration:** Automatically pairs every native Dravidian constituent and full synthesized SOV clause with standardized ISO 15919 Romanization.
- **One-Click Research Exports:** Download timestamped plain-text reports (`.txt`) or structured multi-script datasets (`.csv`) directly from the UI.

---

## 🧩 *Tolkāppiyam* Slot Architecture Overview

The application maps English Subject–Verb–Object (SVO) semantics onto a shared **Pan-Dravidian SOV Interlingua Matrix** organized into five core grammatical slots plus agreement/polarity operators:

| Slot Order | *Tolkāppiyam* Category | Grammatical Role | Example Constituent (`EN`) | Tamil (`TA`) |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Peyarsol (பெயர்ச்சொல்)** | Subject (`S`) | She (`FEM_SG`) | அவள் (*avaḷ*) |
| **2** | **Urisol (உரிச்சொல்)** | Adjective (`Adj`) | traditional | பாரம்பரிய (*pārampariya*) |
| **3** | **Peyarsol (பெயர்ச்சொல்)** | Object (`O` + Accusative) | dance | நடனத்தை (*naṭaṉattai*) |
| **4** | **Urisol (உரிச்சொல்)** | Adverb (`Adv`) | systematically | முறையாக (*muṟaiyāga*) |
| **5** | **Vinaiysol (வினைச்சொல்)** | Finite Verb (`V` + PNG / `[NEG]`) | practiced | பயின்றாள் (*payiṉṟāḷ*) |

### Modular Codebase Structure
- `tol_stream_app_ver_1_7.py` — Main Streamlit entry point, page configuration, and header metadata.
- `tol_1.py` — Multi-script nominal, adjectival, and adverbial lexicon (`TA`, `TE`, `KN`, `ML`, `ISO 15919`, `EN`).
- `tol_2.py` — Inflected Dravidian verb paradigm table (`PNG` agreement and `[NEG]` polarity forms).
- `tol_3.py` — Interactive Streamlit dropdown slot selectors and transformation toggles.
- `tol_4.py` — Real-time HTML/CSS comparative matrix renderer (`Noto Sans` Indic web fonts) and `.txt` / `.csv` exporters.

---

## 📊 Sample SOV Outputs

**English Global Clause (SVO):**
> *She systematically practiced the traditional dance.*

| Language | Synthesized SOV Sentence | ISO 15919 Romanized |
| :--- | :--- | :--- |
| **Tamil (தமிழ்)** | அவள் பாரம்பரிய நடனத்தை முறையாக பயின்றாள் | *avaḷ pārampariya naṭaṉattai muṟaiyāga payiṉṟāḷ* |
| **Telugu (తెలుగు)** | ఆమె సంప్రదాయ నాట్యాన్ని పద్ధతిగా అభ్యసించింది | *āme sampradāya nāṭyānni paddhatigā abhyasiñcindi* |
| **Kannada (ಕನ್ನಡ)** | ಅವಳು ಸಾಂಪ್ರದಾಯಿಕ ನೃತ್ಯವನ್ನು ಕ್ರಮಬದ್ಧವಾಗಿ ಅಭ್ಯಾಸ ಮಾಡಿದಳು | *avaḷu sāmpradāyika nr̥tyavannu kramabaddhavāgi abhyāsa māḍidaḷu* |
| **Malayalam (മലയാളം)** | അവൾ പരമ്പരാഗത നൃത്തത്തെ ക്രമപ്രകാരം അഭ്യസിച്ചു | *avaḷ paramparāgata nr̥ttatte kramaprakāram abhyasiccu* |

---

## 🚀 Run Locally

```bash
git clone https://github.com<your-username>/Tol_sov_adj_adv_test.git
cd Tol_sov_adj_adv_test
pip install -r requirements.txt
streamlit run tol_stream_app_ver_1_7.py
```

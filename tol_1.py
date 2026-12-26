from datetime import datetime

APP_FILE_NAME = "tol_stream_app_ver_1_7.py"

APP_VERSION = "1.7.0-STABLE"
BUILD_TIMESTAMP = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

LEXICON = {
    # --- SUBJECTS (Peyarsol) ---
    "concept_he": {
        "category": "subject", "english": "He", "png": "MASC_SG",
        "ta": "அவன்", "ta_rom": "avaṉ",
        "te": "వాడు", "te_rom": "vāḍu",
        "kn": "ಅವನು", "kn_rom": "avaṉu",
        "ml": "അവൻ", "ml_rom": "avaṉ"
    },
    "concept_she": {
        "category": "subject", "english": "She", "png": "FEM_SG",
        "ta": "அவள்", "ta_rom": "avaḷ",
        "te": "ఆమె", "te_rom": "āme",
        "kn": "ಅವಳು", "kn_rom": "avaḷu",
        "ml": "അവൾ", "ml_rom": "avaḷ"
    },
    "concept_they": {
        "category": "subject", "english": "They", "png": "PLUR",
        "ta": "அவர்கள்", "ta_rom": "avargaḷ",
        "te": "వారు", "te_rom": "vāru",
        "kn": "ಅವರು", "kn_rom": "avaru",
        "ml": "അവർ", "ml_rom": "avar"
    },

    # --- OBJECTS / NOUNS (Peyarsol - Accusative) ---
    "concept_fruit": {
        "category": "noun", "english": "fruit",
        "ta": "பழத்தை", "ta_rom": "paḻattai",
        "te": "పండును", "te_rom": "paṇḍunu",
        "kn": "ಹಣ್ಣನ್ನು", "kn_rom": "haṇṇannu",
        "ml": "പഴത്തെ", "ml_rom": "paḻatte"
    },
    "concept_rice": {
        "category": "noun", "english": "rice",
        "ta": "சோற்றை", "ta_rom": "cōṟṟai",
        "te": "అన్నాన్ని", "te_rom": "annānni",
        "kn": "ಅನ್ನವನ್ನು", "kn_rom": "annavannu",
        "ml": "ചോറിനെ", "ml_rom": "cōṟiṉe"
    },
    "concept_milk": {
        "category": "noun", "english": "milk",
        "ta": "பாலை", "ta_rom": "pālai",
        "te": "పాలను", "te_rom": "pālanu",
        "kn": "ಹಾಲನ್ನು", "kn_rom": "hālaṉṉu",
        "ml": "പാലിനെ", "ml_rom": "pāliṉe"
    },
    "concept_dance": {
        "category": "noun", "english": "dance",
        "ta": "நடனத்தை", "ta_rom": "naṭaṉattai",
        "te": "నాట్యాన్ని", "te_rom": "nāṭyānni",
        "kn": "ನೃತ್ಯವನ್ನು", "kn_rom": "nr̥tyavannu",
        "ml": "നൃത്തത്തെ", "ml_rom": "nr̥ttatte"
    },
    "concept_attire": {
        "category": "noun", "english": "attire",
        "ta": "உடையை", "ta_rom": "uḍaiyai",
        "te": "దుస్తులను", "te_rom": "dustulanu",
        "kn": "ಉಡುಪನ್ನು", "kn_rom": "uḍupannu",
        "ml": "വസ്ത്രത്തെ", "ml_rom": "vastratte"
    },
    "concept_food": {
        "category": "noun", "english": "food",
        "ta": "உணவை", "ta_rom": "uṇavai",
        "te": "ఆహారాన్ని", "te_rom": "āhārānni",
        "kn": "ಆಹಾರವನ್ನು", "kn_rom": "āhāravannu",
        "ml": "ഭക്ഷണത്തെ", "ml_rom": "bhakṣaṇatte"
    },

    # --- ADJECTIVES (Urisol) ---
    "concept_sweet": {
        "category": "adjective", "english": "sweet",
        "ta": "இனிப்பான", "ta_rom": "iṉippāṉa",
        "te": "తీపి", "te_rom": "tīpi",
        "kn": "ಸಿಹಿ", "kn_rom": "sihi",
        "ml": "മധുരമുള്ള", "ml_rom": "madhuramuḷḷa"
    },
    "concept_good": {
        "category": "adjective", "english": "good",
        "ta": "நல்ல", "ta_rom": "nalla",
        "te": "మంచి", "te_rom": "mañci",
        "kn": "ಒಳ್ಳೆಯ", "kn_rom": "oḷḷeya",
        "ml": "നല്ല", "ml_rom": "nalla"
    },
    "concept_traditional": {
        "category": "adjective", "english": "traditional",
        "ta": "பாரம்பரிய", "ta_rom": "pārampariya",
        "te": "సంప్రదాయ", "te_rom": "sampradāya",
        "kn": "ಸಾಂಪ್ರದಾಯಿಕ", "kn_rom": "sāmpradāyika",
        "ml": "പരമ്പരാഗത", "ml_rom": "paramparāgata"
    },
    "concept_tasty": {
        "category": "adjective", "english": "tasty",
        "ta": "சுவையான", "ta_rom": "cuvaiyāṉa",
        "te": "రుచికరమైన", "te_rom": "rucikaramaina",
        "kn": "ರುಚಿಕರವಾದ", "kn_rom": "rucikaravāda",
        "ml": "രുചികരമായ", "ml_rom": "rucikaramāya"
    },

    # --- ADVERBS (Urisol) ---
    "concept_quickly": {
        "category": "adverb", "english": "quickly",
        "ta": "வேகமாக", "ta_rom": "vēgamāga",
        "te": "త్వరగా", "te_rom": "tvaragā",
        "kn": "ವೇಗವಾಗಿ", "kn_rom": "vēgavāgi",
        "ml": "വേഗത്തിൽ", "ml_rom": "vēgattil"
    },
    "concept_slowly": {
        "category": "adverb", "english": "slowly",
        "ta": "மெதுவாக", "ta_rom": "meduvāga",
        "te": "మెల్లగా", "te_rom": "mellagā",
        "kn": "ನಿಧಾನವಾಗಿ", "kn_rom": "nidhānavāgi",
        "ml": "പതുക്കെ", "ml_rom": "patukke"
    },
    "concept_systematically": {
        "category": "adverb", "english": "systematically",
        "ta": "முறையாக", "ta_rom": "muṟaiyāga",
        "te": "పద్ధతిగా", "te_rom": "paddhatigā",
        "kn": "ಕ್ರಮಬದ್ಧವಾಗಿ", "kn_rom": "kramabaddhavāgi",
        "ml": "முறைപ്രകാരം", "ml_rom": "muṟaprakāram"
    },
    "concept_always": {
        "category": "adverb", "english": "always",
        "ta": "எந்நேரமும்", "ta_rom": "eṉṉēramum",
        "te": "ఎల్లప్పుడూ", "te_rom": "ellappuḍū",
        "kn": "ಯಾವಾಗಲೂ", "kn_rom": "yāvāgalū",
        "ml": "എപ്പോഴും", "ml_rom": "eppōḻum"
    }
}

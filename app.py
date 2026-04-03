import streamlit as st
import pandas as pd
import re

# 1. CONFIGURATION
st.set_page_config(page_title="Bible", layout="wide", initial_sidebar_state="expanded")

# 2. DONNÉES
@st.cache_data
def load_bible():
    try:
        df = pd.read_csv("Sg1910.csv", sep='\t', encoding='utf-8')
        df['text'] = df['text'].apply(lambda x: re.sub(r'<[^>]+>', '', str(x)))
        noms = {
            "Gen": "Genèse", "Exo": "Exode", "Lev": "Lévitique", "Num": "Nombres", "Deut": "Déutéronome",
            "Josh": "Josué", "Judg": "Juges", "Ruth": "Ruth", "1Sam": "1 Samuel", "2Sam": "2 Samuel",
            "1Kgs": "1 Rois", "2Kgs": "2 Rois", "1Chr": "1 Chroniques", "2Chr": "2 Chroniques", "Ezra": "Esdras",
            "Neh": "Néhémie", "Esth": "Esther", "Job": "Job", "Ps": "Psaumes", "Prov": "Proverbes",
            "Eccl": "Ecclésiaste", "Song": "Cantique des Cantiques", "Isa": "Ésaïe", "Jer": "Jérémie",
            "Lam": "Lamentations", "Ezek": "Ézéchiel", "Dan": "Daniel", "Hos": "Osée", "Joel": "Joël",
            "Amos": "Amos", "Obad": "Abdias", "Jonah": "Jonas", "Mic": "Michée", "Nah": "Nahum",
            "Hab": "Habakuk", "Zeph": "Sophonie", "Hag": "Aggée", "Zech": "Zacharie", "Mal": "Malachie",
            "Matt": "Matthieu", "Mark": "Marc", "Luke": "Luc", "John": "Jean", "Acts": "Actes",
            "Rom": "Romains", "1Cor": "1 Corinthiens", "2Cor": "2 Corinthiens", "Gal": "Galates",
            "Eph": "Éphésiens", "Phil": "Philippiens", "Col": "Colossiens", "1Thess": "1 Thessaloniciens",
            "2Thess": "2 Thessaloniciens", "1Tim": "1 Timothée", "2Tim": "2 Timothée", "Titus": "Tite",
            "Phlm": "Philémon", "Heb": "Hébreux", "Jas": "Jacques", "1Pet": "1 Pierre", "2Pet": "2 Pierre",
            "1John": "1 Jean", "2John": "2 Jean", "3John": "3 Jean", "Jude": "Jude", "Rev": "Apocalypse"
        }
        df['book_full'] = df['book_id'].map(noms).fillna(df['book_id'])
        return df
    except Exception:
        return pd.DataFrame()

df = load_bible()

# 3. ÉTAT ET COULEURS
if "mode_nuit" not in st.session_state: st.session_state.mode_nuit = False
accent = "#007BFF" 
bg, txt = ("#000000", "#FFFFFF") if st.session_state.mode_nuit else ("#FDFBF7", "#1A1A1A")

# 4. CSS DYNAMIQUE (REFERMABLE & BOUTON FIXE)
st.markdown(f"""
    <style>
    .stApp {{ background-color: {bg} !important; color: {txt} !important; }}

    /* ---------------------------------------------------
       CORRECTIF STREAMLIT: ON LAISSE STREAMLIT GÉRER LA 
       MÉCANIQUE, ON CHANGE JUSTE LE STYLE VISUEL DU BOUTON
       --------------------------------------------------- */
       
    /* 1. Bouton ">>" (quand la barre est FERMÉE) */
    [data-testid="collapsedControl"] {{
        z-index: 999999 !important;
    }}
    [data-testid="collapsedControl"] button {{
        background-color: {accent} !important;
        color: white !important;
        border-radius: 8px !important;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.3) !important;
    }}
    [data-testid="collapsedControl"] svg {{
        fill: white !important;
    }}

    /* 2. Bouton "X" / "<" (quand la barre est OUVERTE) */
    [data-testid="stSidebarCollapseButton"] {{
        background-color: transparent !important;
        color: {accent} !important;
        box-shadow: none !important;
    }}
    [data-testid="stSidebarCollapseButton"] svg {{
        fill: {accent} !important;
        width: 25px !important;
        height: 25px !important;
    }}

    /* --------------------------------------------------- */

    /* SLIDER BLEU */
    div[data-baseweb="slider"] > div:first-child > div:first-child {{
        background: rgba(0, 123, 255, 0.2) !important;
    }}
    div[data-baseweb="slider"] div[aria-valuenow] + div {{
        background-color: {accent} !important;
    }}
    div[data-baseweb="slider"] div[role="slider"] {{
        background-color: white !important;
        border: 3px solid {accent} !important;
    }}
    div[role="slider"] > div {{ color: {accent} !important; font-weight: bold; }}

    /* SURBRILLANCE BLEUE */
    ::selection {{ background: {accent} !important; color: white !important; }}

    .verse-box {{ 
        padding: 15px 30px; 
        transition: 0.2s; 
        text-align: justify; 
        border-left: 5px solid transparent; 
    }}
    .verse-box:hover {{ 
        background: rgba(0, 123, 255, 0.08); 
        border-left: 5px solid {accent}; 
    }}

    .chapter-header {{
        display: flex; align-items: center; justify-content: center;
        color: #666666; letter-spacing: 6px; margin: 40px 0;
        text-transform: uppercase; font-size: 0.85rem; font-family: sans-serif;
    }}
    .chapter-header::before, .chapter-header::after {{
        content: ''; flex: 0.2; height: 1px; background: #666666; margin: 0 25px; opacity: 0.3;
    }}

    #MainMenu, footer, header {{ visibility: hidden; }}
    </style>
""", unsafe_allow_html=True)

# 5. BARRE LATÉRALE
with st.sidebar:
    st.title("📖 Bible")
    
    col_t, col_i = st.columns([1, 4])
    with col_t:
        mode_nuit = st.toggle("Mode", value=st.session_state.mode_nuit, label_visibility="collapsed", key="mode_nuit")
    
    icon = "🌙" if mode_nuit else "☀️"
    st.markdown(f"<div style='margin-left: 52px; margin-top: -41px; font-size: 1.3rem;'>{icon}</div>", unsafe_allow_html=True)
    
    st.divider()
    
    st.write("**Style de police**")
    font_map = {
        "Classique (Serif)": "'Source Serif Pro', serif",
        "Moderne (Sans)": "'Inter', sans-serif",
        "Livre (Georgia)": "Georgia, serif"
    }
    font_choice = st.selectbox("Police", list(font_map.keys()), label_visibility="collapsed")
    sel_font = font_map[font_choice]

    st.write("**Taille du texte**")
    f_size = st.slider("Taille", 16, 60, 26, label_visibility="collapsed")

    st.divider()
    
    if not df.empty:
        all_books = list(df['book_full'].unique())
        if "book" not in st.session_state: st.session_state.book = "Genèse"
        if "chap" not in st.session_state: st.session_state.chap = 1

        sel_book = st.selectbox("Choisir un livre", all_books, index=all_books.index(st.session_state.book))
        if sel_book != st.session_state.book:
            st.session_state.book = sel_book
            st.session_state.chap = 1
            st.rerun()

        st.write("**Chapitre**")
        ch_list = sorted(df[df['book_full'] == st.session_state.book]['num_chapter'].unique())
        n_cols = 4 
        for i in range(0, len(ch_list), n_cols):
            cols = st.columns(n_cols)
            for j, ch in enumerate(ch_list[i:i+n_cols]):
                if cols[j].button(str(ch), key=f"ch_{ch}", type="primary" if ch == st.session_state.chap else "secondary", use_container_width=True):
                    st.session_state.chap = ch
                    st.rerun()

# 6. RENDU
st.markdown(f"<div style='font-family: {sel_font} !important;'>", unsafe_allow_html=True)
if not df.empty:
    st.markdown(f"<h1 style='text-align:center; font-size:4.5rem; font-weight:700;'>{st.session_state.book.upper()}</h1>", unsafe_allow_html=True)
    st.markdown(f'<div class="chapter-header">Chapitre {st.session_state.chap}</div>', unsafe_allow_html=True)
    
    versets = df[(df['book_full'] == st.session_state.book) & (df['num_chapter'] == st.session_state.chap)]
    for _, r in versets.iterrows():
        st.markdown(f'''
            <div class="verse-box" style="font-size: {f_size}px;">
                <span style="opacity:0.4; font-size:0.6em; margin-right:15px; font-weight:bold; font-family:sans-serif;">{r["num_verse"]}</span>
                {r["text"]}
            </div>
        ''', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
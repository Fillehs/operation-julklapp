import os
import random
import time
import streamlit as st

# ==========================================================
# INSTÄLLNINGAR - ERA PERSONLIGA SVAR
# ==========================================================
PAPPA_BDAY = "19/10"
ISAC_BDAY = "18/09"

PAPPA_AGE_2009 = "42"
ISAC_CODEWORD = "chonk"
FILIPPA_APT_CODE = "1478"

JULKLAPP_TEXT = "Nu firar vi jul tillsammans! God Jul Pappa & Isac!"
# ==========================================================


st.set_page_config(
    page_title="Operation: Julklapp 2026",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- Kontinuerlig pixel-snö på alla nivåer ---
snow_flakes = []
for idx in range(36):
    left_pos = (idx * 29) % 100
    dur = 6 + (idx % 7) * 1.4
    delay = -((idx * 1.3) % 10)
    size = 4 if idx % 3 != 0 else 6
    opacity = 0.45 if idx % 2 == 0 else 0.8
    snow_flakes.append(
        f'<div class="px-snow" style="left:{left_pos}%;width:{size}px;height:{size}px;'
        f'opacity:{opacity};animation-duration:{dur}s;animation-delay:{delay}s;"></div>'
    )
SNOW_HTML = '<div class="snow-layer">' + "".join(snow_flakes) + "</div>"

# --- CSS: Mörkt terminal-jultema, tydlig text, kompakt layout & snö ---
st.markdown(
    """
<style>
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #0a0c10 !important;
        color: #f0f6fc !important;
        font-family: 'Courier New', Courier, monospace !important;
    }
    #MainMenu, footer, header {visibility: hidden; height: 0;}

    /* Kompakt layout så allt får plats på en skärm */
    .block-container {
        max-width: 740px !important;
        padding-top: 1rem !important;
        padding-bottom: 0.8rem !important;
        position: relative;
        z-index: 2;
    }
    div[data-testid="stVerticalBlock"] {
        gap: 0.55rem !important;
    }

    /* Fallande pixel-snö i bakgrunden */
    .snow-layer {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        pointer-events: none;
        overflow: hidden;
        z-index: 1;
    }
    .px-snow {
        position: absolute;
        top: -10px;
        background-color: #ffffff;
        animation-name: px-fall;
        animation-timing-function: linear;
        animation-iteration-count: infinite;
    }
    @keyframes px-fall {
        0% { transform: translateY(-10px) translateX(0px); }
        50% { transform: translateY(50vh) translateX(12px); }
        100% { transform: translateY(105vh) translateX(-8px); }
    }

    /* Skarpa pixel-bilder och 100% centrering i mitten */
    img, svg {
        image-rendering: pixelated;
    }
    [data-testid="stElementContainer"]:has([data-testid="stImage"]),
    .element-container:has([data-testid="stImage"]),
    [data-testid="stFullScreenFrame"],
    [data-testid="stImage"],
    [data-testid="stImageContainer"] {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        width: 100% !important;
        margin-left: auto !important;
        margin-right: auto !important;
        overflow: visible !important;
    }
    [data-testid="stImage"] > div {
        width: auto !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }
    [data-testid="stImage"] img {
        margin-left: auto !important;
        margin-right: auto !important;
        display: block !important;
        border-radius: 8px;
    }

    /* Rutor */
    .terminal-box {
        background-color: rgba(13, 17, 23, 0.94);
        border: 1px solid #00ff88;
        border-radius: 6px;
        padding: 14px 18px;
        margin: 4px 0 6px 0;
        box-shadow: 0 0 16px rgba(0, 255, 136, 0.1);
    }
    .grinch-box {
        background-color: rgba(19, 28, 17, 0.95);
        border: 1px solid #66ff33;
        border-radius: 6px;
        padding: 14px 18px;
        margin: 4px 0 6px 0;
        box-shadow: 0 0 16px rgba(102, 255, 51, 0.12);
    }
    .prompt-text {
        color: #00ff88;
        font-weight: bold;
        letter-spacing: 1px;
        font-size: 0.9rem;
    }
    .grinch-text {
        color: #66ff33;
        font-weight: bold;
        letter-spacing: 1px;
        font-size: 0.92rem;
    }
    .clue-text {
        color: #f0f6fc;
        font-size: 0.96rem;
        line-height: 1.45;
        margin-top: 6px;
    }
    .avatar-wrap {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        width: 100%;
        margin-bottom: 6px;
    }
    .avatar-label {
        color: #c9d1d9;
        font-size: 0.85rem;
        font-weight: bold;
        letter-spacing: 1px;
        margin-top: 10px;
        margin-bottom: 12px;
        line-height: 1.4;
        text-align: center;
        position: relative;
        z-index: 5;
    }

    /* Tydlig ljus text i alla formulär, etiketter och radioknappar */
    [data-testid="stForm"] {
        background-color: rgba(13, 17, 23, 0.94);
        border: 1px solid #30363d;
        border-radius: 6px;
        padding: 12px 16px !important;
    }
    label, p, span, .stMarkdown,
    [data-testid="stWidgetLabel"] p,
    .stTextInput label, .stTextInput label p,
    .stRadio label, .stRadio label p,
    .stRadio div[role="radiogroup"] label,
    .stRadio div[role="radiogroup"] label p {
        color: #f0f6fc !important;
    }
    [data-testid="InputInstructions"] {
        color: #8b949e !important;
        font-size: 0.75rem !important;
    }
    .stTextInput input {
        background-color: #010409 !important;
        color: #00ff88 !important;
        border: 1px solid #30363d !important;
        font-family: 'Courier New', Courier, monospace !important;
        font-size: 0.95rem !important;
    }
    .stTextInput input::placeholder {
        color: #9aa5b1 !important;
        opacity: 1 !important;
    }
    code {
        background-color: #161b22 !important;
        color: #00ff88 !important;
        border: 1px solid #30363d;
        padding: 2px 6px !important;
        border-radius: 4px;
    }

    /* Knappar */
    .stButton > button, .stFormSubmitButton > button {
        background-color: #00ff88 !important;
        color: #0a0c10 !important;
        border: none !important;
        font-family: 'Courier New', Courier, monospace !important;
        font-weight: bold !important;
        letter-spacing: 1px;
        padding: 0.45rem 1rem !important;
    }
    .stButton > button p, .stFormSubmitButton > button p {
        color: #0a0c10 !important;
        font-weight: bold !important;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        background-color: #00cc6e !important;
    }

    /* Svart text i Streamlits ljusa meddelanderutor (success/error/warning) */
    [data-testid="stAlert"],
    [data-testid="stAlertContainer"],
    [role="alert"],
    .stAlert {
        color: #0a0c10 !important;
    }
    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div,
    [data-testid="stAlertContainer"] p,
    [data-testid="stAlertContainer"] span,
    [data-testid="stAlertContainer"] div,
    [role="alert"] p,
    [role="alert"] span,
    [role="alert"] div,
    .stAlert p,
    .stAlert span,
    .stAlert div {
        color: #0a0c10 !important;
        font-weight: bold !important;
    }
</style>
"""
    + SNOW_HTML,
    unsafe_allow_html=True,
)


# ==========================================================
# INBYGGD PIXEL-ART GENERATOR (RESERV OM BILD SAKNAS)
# ==========================================================
def build_pixel_svg(grid, palette, width_px=96):
    rows = len(grid)
    cols = len(grid[0])
    height_px = int(width_px * rows / cols)
    rects = []
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in palette:
                rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{palette[ch]}"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cols} {rows}" '
        f'width="{width_px}" height="{height_px}" shape-rendering="crispEdges">'
        + "".join(rects)
        + "</svg>"
    )


PALETTE = {
    "R": "#d92626",  # Röd tomteluva / julkula
    "W": "#ffffff",  # Vit pälskant / snö
    "S": "#f2c19b",  # Hudton
    "H": "#5c4033",  # Mörkt hår (Pappa)
    "B": "#e6c35c",  # Blont hår (Isac / Filippa)
    "K": "#11161c",  # Svart (ögon / kontur)
    "G": "#1f8f45",  # Grön tröja / julgran
    "D": "#145c2c",  # Mörkgrön gran
    "L": "#52e038",  # Grinch grön
    "Y": "#ffd43b",  # Gul stjärna / Grinch-ögon
    "U": "#2f6fd6",  # Blå tröja / tår
    "T": "#56c2ff",  # Ljusblå tår / svettdroppe
    "N": "#8b5a2b",  # Brun stam / bälte
    "P": "#ff6b6b",  # Glad mun / rosett
    "A": "#8b949e",  # Grå skäggstubb / glasögon
}

# Pappa (normal, glad, ledsen)
PAPPA_GRIDS = {
    "normal": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..HSSSSSSH..",
        "..SKSSKSSH..",
        "..SSSSSSSS..",
        "..SAKKKKAS..",
        "...AAAAAA...",
        "..GGGGGGGG..",
        ".GGRGGGGRGG.",
        ".GGGGGGGGGG.",
    ],
    "happy": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..HSSSSSSH..",
        "..SKSSKSSH..",
        "..SSSSSSSS..",
        "..SPPPPPPS..",
        "...AAWWAA...",
        "..GGGGGGGG..",
        ".GGRGGGGRGG.",
        ".GGGGGGGGGG.",
    ],
    "sad": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..HSSSSSSH..",
        "..SKSSKSTT..",
        "..SSSSSSSS..",
        "..SSKKKKSS..",
        "..SKAAAASS..",
        "..GGGGGGGG..",
        ".GGRGGGGRGG.",
        ".GGGGGGGGGG.",
    ],
}

# Isac (normal, glad, ledsen)
ISAC_GRIDS = {
    "normal": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..BBBBBBBB..",
        "..BSKSSKSB..",
        "..SSSSSSSS..",
        "...SKKKKS...",
        "....SSSS....",
        "..UUUUUUUU..",
        ".UURUUUURUU.",
        ".UUUUUUUUUU.",
    ],
    "happy": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..BBBBBBBB..",
        "..BSKSSKSB..",
        "..SSSSSSSS..",
        "..SSPPPPSS..",
        "...SSWWSS...",
        "..UUUUUUUU..",
        ".UURUUUURUU.",
        ".UUUUUUUUUU.",
    ],
    "sad": [
        "....RRRR....",
        "...RRRRRW...",
        "..WWWWWWWW..",
        "..BBBBBBBB..",
        "..BSKSSKST..",
        "..SSSSSSSS..",
        "...SKKKKS...",
        "..SKSSSSKS..",
        "..UUUUUUUU..",
        ".UURUUUURUU.",
        ".UUUUUUUUUU.",
    ],
}

# Grinchen
GRINCH_GRID = [
    "....RRRR....",
    "...RRRRRW...",
    "..WWWWWWWW..",
    "..LLLLLLLL..",
    ".LLKLLLLKLL.",
    ".LLYKLLKYLL.",
    "..LLLLLLLL..",
    ".LLKKKKKKLL.",
    "..LLWWWWLL..",
    "..RRRRRRRR..",
    ".RRWWWWWWRR.",
]

# Pixlad tärning
DICE_GRID = [
    ".KKKKKKKK.",
    "KWWWWWWWWK",
    "KWKKWWKKWK",
    "KWKKWWKKWK",
    "KWWWWWWWWK",
    "KWWWKWWWWK",
    "KWWWWWWWWK",
    "KWKKWWKKWK",
    "KWKKWWKKWK",
    ".KKKKKKKK.",
]

# Filippa väntar glatt vid julgranen
FILIPPA_WAIT_GRID = [
    "..............Y.....",
    ".............YYY....",
    ".............GDG....",
    "...RRRR.....GGRGG...",
    "..RRRRRW...GDGGGDG..",
    ".WWWWWWWW..GBGGGGG..",
    ".BBBBBBBB.GGRGGGGDG.",
    ".BSKSSKSB.GGGGYGGGG.",
    ".BSSSSSSB..DDNNDDD..",
    ".BBPPPPBB....NN..RR.",
    "..GGGGGG....NNNN.RYR",
    ".GGGRGGGG..UUU...RR.",
    ".GGGGGGGG..UYU......",
]

# Filippa ledsen ensam under julgranen
FILIPPA_SAD_GRID = [
    "..............Y.....",
    ".............YYY....",
    ".............GDG....",
    "...RRRR.....GGRGG...",
    "..RRRRRW...GDGGGDG..",
    ".WWWWWWWW..GBGGGGG..",
    ".BBBBBBBB.GGRGGGGDG.",
    ".BSKSSKST.GGGGYGGGG.",
    ".BSSSSSST..DDNNDDD..",
    ".BBKKKKBB....NN..RR.",
    "..GGGGGG....NNNN.RYR",
    ".GGGRGGGG..UUU...RR.",
    ".GGGGGGGG..UYU......",
]

# Alla tre tillsammans vid granen
ALL_TOGETHER_GRID = [
    "...........Y............",
    "..........YYY...........",
    "..........GDG...........",
    "..RRR....GGRGG....RRR...",
    ".WWWWW..GDGGGDG..WWWWW..",
    ".HSSSH..GRGGGGB..BSSSB..",
    ".SKKKS..GGBGGDG..SKKKS..",
    ".SPPPS...BPPPB...SPPPS..",
    ".GGGGG...GGGGG...UUUUU..",
    ".GGRGG..GGRGGGG..UURUU..",
    ".GGGGG..GGNNNGG..UUUUU..",
    "........RR.NN.UU........",
    "........RYRNN.UYU.......",
]


def show_pixel_asset(path, fallback_grid, caption="", width_px=190):
    base = path.rsplit(".", 1)[0]
    found_path = None
    for ext in [".png", ".jpg", ".jpeg", ".png.jpg", ".png.jpeg", ".png.png"]:
        if os.path.exists(base + ext):
            found_path = base + ext
            break

    if found_path:
        st.image(found_path, width=width_px)
        if caption:
            st.markdown(f'<div class="avatar-label">{caption}</div>', unsafe_allow_html=True)
    else:
        svg = build_pixel_svg(fallback_grid, PALETTE, width_px=width_px)
        label_html = f'<div class="avatar-label">{caption}</div>' if caption else ""
        st.markdown(f'<div class="avatar-wrap">{svg}{label_html}</div>', unsafe_allow_html=True)


def show_players(mood="normal", size=190):
    col1, col2 = st.columns(2)
    with col1:
        p_path = f"assets/pappa_{mood}.png"
        if not os.path.exists(p_path):
            p_path = "assets/pappa_normal.png"
        show_pixel_asset(p_path, PAPPA_GRIDS.get(mood, PAPPA_GRIDS["normal"]), "PAPPA", width_px=size)
    with col2:
        i_path = f"assets/isac_{mood}.png"
        if not os.path.exists(i_path):
            i_path = "assets/isac_normal.png"
        show_pixel_asset(i_path, ISAC_GRIDS.get(mood, ISAC_GRIDS["normal"]), "ISAC", width_px=size)


# --- Session State ---
if "level" not in st.session_state:
    st.session_state.level = 0
if "mood" not in st.session_state:
    st.session_state.mood = "normal"
if "dice_step" not in st.session_state:
    st.session_state.dice_step = 0
if "dice_nums" not in st.session_state:
    st.session_state.dice_nums = {"a": None, "b": None, "c": None, "d": None}
if "ending_choice" not in st.session_state:
    st.session_state.ending_choice = "waiting"

# --- Progress bar (Nivå 1 till 4) ---
if 1 <= st.session_state.level <= 4:
    st.markdown(
        f'<div class="prompt-text">[ SYSTEM STATUS: JULLÅST | NIVÅ {st.session_state.level}/4 ]</div>',
        unsafe_allow_html=True,
    )
    st.progress(st.session_state.level / 4)


# ==========================================================
# STARTSKÄRM (LEVEL 0)
# ==========================================================
if st.session_state.level == 0:
    show_players("happy", size=220)
    st.markdown(
        """
<div class="terminal-box" style="text-align: center; padding: 26px 20px;">
    <div class="prompt-text">[ XMAS_PROTOCOL_2026 ]</div>
    <h1 style="color: #00ff88; margin: 10px 0;">OPERATION: JULKLAPP</h1>
    <div class="clue-text">
        Välkomna, Pappa &amp; Isac.<br>
        Vinsten i slutet av systemet är att få fira jul och vara med <b>Filippa</b>.<br><br>
        <i>Är ni redo att låsa upp vägen dit tillsammans?</i>
    </div>
</div>
""",
        unsafe_allow_html=True,
    )
    if st.button("STARTA OPERATION JULKLAPP >", use_container_width=True, key="btn_lvl0_start"):
        st.session_state.level = 1
        st.rerun()


# ==========================================================
# NIVÅ 1: IDENTITETSKOLL
# ==========================================================
elif st.session_state.level == 1:
    show_players(st.session_state.mood, size=190)

    st.markdown(
        """
<div class="terminal-box">
    <div class="prompt-text">&gt; NIVÅ 01 // IDENTITETSKOLL</div>
    <div class="clue-text">
        För att verifiera att det verkligen är ni: ange era födelsedatum (format: <code>DD/MM</code>).
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    with st.form("id_form"):
        p_input = st.text_input("Pappas födelsedag (DD/MM):", placeholder="DD/MM")
        i_input = st.text_input("Isacs födelsedag (DD/MM):", placeholder="DD/MM")
        submitted = st.form_submit_button("VERIFIERA IDENTITET >", use_container_width=True)

    if submitted:
        if p_input.strip() == PAPPA_BDAY and i_input.strip() == ISAC_BDAY:
            st.session_state.mood = "happy"
            st.success("Identitet verifierad! Välkomna in...")
            time.sleep(2.2)
            st.session_state.mood = "normal"
            st.session_state.level = 2
            st.rerun()
        else:
            st.session_state.mood = "sad"
            st.error("ÅTKOMST NEKAD! Fel datum. Glömde ni när ni fyller år?")
            time.sleep(0.4)
            st.rerun()


# ==========================================================
# NIVÅ 2: GRINCHEN & TÄRNINGSPROVET
# ==========================================================
elif st.session_state.level == 2:
    col_g, col_t = st.columns([1.2, 3])
    with col_g:
        show_pixel_asset("assets/grinch.png", GRINCH_GRID, "GRINCHEN // SYSTEMINTRÅNG", width_px=180)
    with col_t:
        st.markdown(
            """
<div class="grinch-box">
    <div class="grinch-text">&gt; NIVÅ 02 // VARNING! OKÄNT INTRÅNG UPPTÄCKT</div>
    <div class="clue-text">
        <b>Grinchen flinar elakt:</b><br>
        "Trodde ni att det bara var att logga in och fira jul? GLÖM DET!
        Vägen till julgranen där <b>Filippa</b> sitter och väntar på er är <b>hemlig</b> och jag har låst den!<br><br>
        Vill ni träffa henne får ni först klara mitt <b>tärningsprov</b> nedan. Om ni ens vågar försöka..."
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown(
        """
<div class="terminal-box">
    <div class="prompt-text">&gt; TÄRNINGSPROVET</div>
    <div class="clue-text">
        Kasta tärningen för att slumpa fram era tal (1 till 9). Ordning: <b>Multiplikation (×)</b>, <b>Plus (+)</b>, <b>Minus (−)</b>.
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    col_dice, col_info = st.columns([1.2, 2])
    with col_dice:
        show_pixel_asset("assets/tarning.png", DICE_GRID, "TÄRNING", width_px=160)
        if st.session_state.dice_step < 3:
            btn_labels = ["KASTA FÖR (×)", "KASTA FÖR (+)", "KASTA FÖR (−)"]
            if st.button(btn_labels[st.session_state.dice_step], use_container_width=True):
                if st.session_state.dice_step == 0:
                    st.session_state.dice_nums["a"] = random.randint(1, 9)
                    st.session_state.dice_nums["b"] = random.randint(1, 9)
                elif st.session_state.dice_step == 1:
                    st.session_state.dice_nums["c"] = random.randint(1, 9)
                elif st.session_state.dice_step == 2:
                    st.session_state.dice_nums["d"] = random.randint(1, 9)
                st.session_state.dice_step += 1
                st.rerun()

    with col_info:
        nums = st.session_state.dice_nums
        if st.session_state.dice_step == 0:
            st.markdown('<div class="clue-text">Tryck på knappen för att slå fram första talet!</div>', unsafe_allow_html=True)
        if st.session_state.dice_step >= 1:
            st.markdown(f"**1. Multiplikation:** `{nums['a']} × {nums['b']}`")
        if st.session_state.dice_step >= 2:
            st.markdown(f"**2. Plus:** `+ {nums['c']}`")
        if st.session_state.dice_step >= 3:
            st.markdown(f"**3. Minus:** `− {nums['d']}`")
            st.markdown(f"**Ekvation:** `({nums['a']} × {nums['b']}) + {nums['c']} − {nums['d']} = ?`")

    if st.session_state.dice_step == 3:
        correct_answer = (nums["a"] * nums["b"]) + nums["c"] - nums["d"]
        with st.form("dice_form"):
            ans = st.text_input("SKRIV IN RÄTT SIFFRA:", placeholder="t.ex. 25")
            submitted = st.form_submit_button("KÖR >", use_container_width=True)

        if submitted:
            if ans.strip() == str(correct_answer):
                st.session_state.mood = "happy"
                st.success(f"RÄTT! Svaret var {correct_answer}. Ni klarade tärningarna!")
                time.sleep(2.2)
                st.session_state.mood = "normal"
                st.session_state.level = 3
                st.rerun()
            else:
                st.session_state.mood = "sad"
                st.error("FEL SVAR! Räkna om och försök igen.")
                time.sleep(0.4)
                st.rerun()


# ==========================================================
# NIVÅ 3: GRINCHENS JULQUIZ
# ==========================================================
elif st.session_state.level == 3:
    col_g, col_t = st.columns([1.2, 3])
    with col_g:
        show_pixel_asset("assets/grinch.png", GRINCH_GRID, "GRINCHEN", width_px=180)
    with col_t:
        st.markdown(
            """
<div class="grinch-box">
    <div class="grinch-text">&gt; NIVÅ 03 // GRINCHENS JULQUIZ</div>
    <div class="clue-text">
        <b>Grinchen hånler:</b> "Ni kanske klarade tärningarna, men ni kommer aldrig förbi mitt julquiz!
        Svara rätt på <b>alla 3</b> frågor nedan. Svarar ni fel på en enda håller jag porten låst."
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

    with st.form("grinch_quiz_form"):
        q1 = st.radio(
            "1. Vilket år sändes Kalle Ankas jul för första gången i svensk TV?",
            ["1945", "1960", "1972"],
            index=None,
            horizontal=True,
        )
        q2 = st.radio(
            "2. Vad heter Tomtens ren med röd mule som leder släden i dimma?",
            ["Blixten", "Prancer", "Rudolf"],
            index=None,
            horizontal=True,
        )
        q3 = st.radio(
            "3. Vilket påstående stämmer INTE om klassisk svensk julmat?",
            [
                "Julskinka är en klassiker på julbordet",
                "Janssons frestelse innehåller traditionellt banan och curry",
                "Risgrynsgröt serveras ofta med kanel och mjölk",
            ],
            index=None,
        )
        submitted = st.form_submit_button("LÅS UPP UTGÅNGEN >", use_container_width=True)

    if submitted:
        if q1 is None or q2 is None or q3 is None:
            st.warning("Ni måste välja ett svar på alla 3 frågor först!")
        else:
            score = sum([
                q1 == "1960",
                q2 == "Rudolf",
                q3 == "Janssons frestelse innehåller traditionellt banan och curry",
            ])
            if score == 3:
                st.session_state.mood = "happy"
                st.success("BOOM! 3/3 RÄTT! Grinchen flyr och vägen öppnas...")
                time.sleep(2.2)
                st.session_state.mood = "normal"
                st.session_state.level = 4
                st.rerun()
            else:
                st.session_state.mood = "sad"
                st.error(f"HA! Ni fick bara {score}/3 rätt. Grinchen skrattar. Försök igen!")


# ==========================================================
# NIVÅ 4: SISTA LÅSET TILL JULGRANEN
# ==========================================================
elif st.session_state.level == 4:
    show_players(st.session_state.mood, size=170)

    st.markdown(
        """
<div class="terminal-box">
    <div class="prompt-text">&gt; NIVÅ 04 // SISTA LÅSET TILL GRANEN</div>
    <div class="clue-text">
        Ni är nästan framme! För att låsa upp dörren till Filippa och julgranen krävs tre personliga nycklar:
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    with st.form("final_lock_form"):
        ans_pappa = st.text_input("1. Hur gammal var pappa år 2009?", placeholder="Siffra")
        ans_isac = st.text_input("2. Vad är den manliga versionen av Isacs kodspråk?", placeholder="Ord")
        ans_filippa = st.text_input("3. Vad är koden till Filippas lägenhet?", placeholder="4 siffror", type="password")
        submitted = st.form_submit_button("LÅS UPP DÖRREN TILL GRANEN >", use_container_width=True)

    if submitted:
        ok_pappa = ans_pappa.strip() == PAPPA_AGE_2009
        ok_isac = ans_isac.strip().lower() == ISAC_CODEWORD.lower()
        ok_filippa = ans_filippa.strip() == FILIPPA_APT_CODE

        if ok_pappa and ok_isac and ok_filippa:
            st.session_state.mood = "happy"
            st.success("KLICK! Alla tre nycklar stämde. Dörren till julgranen öppnas...")
            time.sleep(2.2)
            st.session_state.mood = "normal"
            st.session_state.level = 5
            st.rerun()
        else:
            st.session_state.mood = "sad"
            wrong = []
            if not ok_pappa:
                wrong.append("Pappas ålder 2009")
            if not ok_isac:
                wrong.append("Isacs kodspråk")
            if not ok_filippa:
                wrong.append("Filippas lägenhetskod")
            st.error(f"LÅST! Kolla igen på: {', '.join(wrong)}.")


# ==========================================================
# SLUTET: FILIPPA VID JULGRANEN (LEVEL 5)
# ==========================================================
elif st.session_state.level == 5:
    if st.session_state.ending_choice == "waiting":
        st.markdown(
            "<h2 style='text-align: center; color: #00ff88; margin: 4px 0;'>[ ACCESS GRANTED // SLUTMÅL NÅTT ]</h2>",
            unsafe_allow_html=True,
        )
        show_pixel_asset(
            "assets/filippa_vantar.png",
            FILIPPA_WAIT_GRID,
            "Filippa sitter vid julgranen och väntar på er...",
            width_px=600,
        )

        st.markdown(
            """
<div class="terminal-box" style="text-align: center;">
    <b>Ni besegrade Grinchen och nådde fram till julen!</b><br>
    Filippa sitter här vid granen och har väntat på er. Vad gör ni nu?
</div>
""",
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns(2)
        with c1:
            if st.button("JOINA FILIPPA VID GRANEN", use_container_width=True):
                st.session_state.ending_choice = "joined"
                st.rerun()
        with c2:
            if st.button("GÅ VIDARE...", use_container_width=True):
                st.session_state.ending_choice = "passed"
                st.rerun()

    elif st.session_state.ending_choice == "joined":
        st.balloons()
        st.markdown(
            "<h1 style='text-align: center; color: #00ff88; margin: 4px 0;'>GOD JUL TILLSAMMANS!</h1>",
            unsafe_allow_html=True,
        )
        show_pixel_asset(
            "assets/alla_tillsammans.png",
            ALL_TOGETHER_GRID,
            "Fullständig anslutning! Alla samlade runt granen.",
            width_px=640,
        )

        st.markdown(
            f"""
<div class="terminal-box" style="text-align: center;">
    <b>Snyggt jobbat Pappa &amp; Isac!</b><br><br>
    Ni valde rätt. Nu sitter vi alla tillsammans runt granen.<br>
    Tack för att ni spelade!<br><br>
    <i>{JULKLAPP_TEXT}</i>
</div>
""",
            unsafe_allow_html=True,
        )
        if st.button("SPELA IGEN", use_container_width=True):
            st.session_state.level = 0
            st.session_state.dice_step = 0
            st.session_state.ending_choice = "waiting"
            st.rerun()

    elif st.session_state.ending_choice == "passed":
        st.markdown(
            "<h2 style='text-align: center; color: #ff4444; margin: 4px 0;'>SYSTEMFEL: ENSAMHET</h2>",
            unsafe_allow_html=True,
        )
        show_pixel_asset(
            "assets/filippa_ledsen.png",
            FILIPPA_SAD_GRID,
            "Filippa sitter ensam under granen och blir ledsen...",
            width_px=600,
        )

        st.markdown(
            """
<div class="terminal-box" style="border-color: #ff4444; text-align: center;">
    <b>Snyft... Ni valde att gå vidare?</b><br>
    Filippa blev lämnad kvar ensam med paketen under granen.<br><br>
    <i>Är ni säkra på att ni inte vill ångra er?</i>
</div>
""",
            unsafe_allow_html=True,
        )
        if st.button("GÅ TILLBAKA OCH JOINA FILIPPA (RÄDDA JULEN!)", use_container_width=True):
            st.session_state.ending_choice = "joined"
            st.rerun()
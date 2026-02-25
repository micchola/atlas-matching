"""
Atlas Matching System — v3.0 Verde Amazzonia
Impact SB | Co-Housing Intergenerazionale
"""

import streamlit as st
import sqlite3
import json
from datetime import datetime

st.set_page_config(
    page_title="Atlas · Impact SB",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300&family=Outfit:wght@300;400;500;600&display=swap');

:root {
    --amazzonia:     #0B2E1A;
    --foresta:       #133D24;
    --foglia:        #1E5C38;
    --muschio:       #2A7A4B;
    --menta:         #3D9E65;
    --oro:           #D4A84B;
    --oro-chiaro:    #F0C97A;
    --crema:         #F5F0E8;
    --bianco-caldo:  #FEFCF8;
    --testo-chiaro:  rgba(245,240,232,0.92);
    --testo-dim:     rgba(245,240,232,0.55);
    --bordo:         rgba(255,255,255,0.08);
    --card-bg:       rgba(19,61,36,0.6);
    --card-hover:    rgba(30,92,56,0.7);
}

html, body, .stApp, [class*="css"] {
    font-family: 'Outfit', sans-serif !important;
    background-color: var(--amazzonia) !important;
    color: var(--testo-chiaro) !important;
}

/* Sfondo con texture sottile */
.stApp {
    background-image:
        radial-gradient(ellipse at 20% 50%, rgba(42,122,75,0.15) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 20%, rgba(212,168,75,0.08) 0%, transparent 50%),
        radial-gradient(ellipse at 60% 80%, rgba(19,61,36,0.4) 0%, transparent 60%) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--amazzonia) !important;
    border-right: 1px solid var(--bordo) !important;
}
section[data-testid="stSidebar"] > div {
    background: transparent !important;
    padding: 2.5rem 1.8rem !important;
}
section[data-testid="stSidebar"] * { color: var(--testo-chiaro) !important; }
section[data-testid="stSidebar"] .stRadio label {
    font-size: 0.88rem !important;
    font-weight: 400 !important;
    padding: 0.45rem 0.8rem !important;
    border-radius: 8px !important;
    transition: background 0.2s !important;
    display: block !important;
}
section[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,0.06) !important;
}

/* Main area */
.block-container {
    padding: 2.5rem 3rem !important;
    max-width: 1180px !important;
}

/* Nascondi chrome Streamlit */
#MainMenu, footer, header { visibility: hidden; }

/* Typography */
h1, h2, h3 {
    font-family: 'Cormorant Garamond', serif !important;
    color: var(--crema) !important;
}

/* Header hero */
.hero {
    background: linear-gradient(135deg, var(--foresta) 0%, var(--foglia) 100%);
    border: 1px solid rgba(212,168,75,0.25);
    border-radius: 16px;
    padding: 3rem 3.5rem;
    margin-bottom: 2.5rem;
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: '🌿';
    position: absolute;
    right: 3rem;
    top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.15;
}
.hero-tag {
    display: inline-block;
    background: rgba(212,168,75,0.2);
    border: 1px solid rgba(212,168,75,0.4);
    color: var(--oro-chiaro) !important;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 20px;
    margin-bottom: 1rem;
    display: block;
    width: fit-content;
}
.hero h1 {
    font-size: 2.8rem !important;
    font-weight: 600 !important;
    line-height: 1.1 !important;
    margin: 0.5rem 0 !important;
    color: var(--crema) !important;
}
.hero p {
    font-size: 1.05rem;
    color: var(--testo-dim);
    margin: 0.5rem 0 0 0;
    font-weight: 300;
}

/* KPI cards */
.kpi-card {
    background: var(--foresta);
    border: 1px solid var(--bordo);
    border-radius: 14px;
    padding: 1.6rem 1.4rem;
    text-align: left;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--oro), var(--menta));
}
.kpi-card:hover { transform: translateY(-2px); box-shadow: 0 8px 32px rgba(0,0,0,0.3); }
.kpi-numero {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.8rem;
    font-weight: 300;
    color: var(--crema);
    line-height: 1;
}
.kpi-label {
    font-size: 0.78rem;
    color: var(--testo-dim);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 0.4rem;
    font-weight: 500;
}
.kpi-icon { font-size: 1.2rem; margin-bottom: 0.5rem; }

/* Content cards */
.card {
    background: var(--foresta);
    border: 1px solid var(--bordo);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: rgba(212,168,75,0.3); }

/* Match card */
.match-card {
    background: var(--foresta);
    border: 1px solid var(--bordo);
    border-radius: 14px;
    padding: 1.5rem 2rem;
    margin-bottom: 1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1.5rem;
    transition: all 0.2s;
}
.match-card:hover {
    border-color: rgba(212,168,75,0.35);
    background: var(--foglia);
}
.match-nomi { font-size: 1rem; font-weight: 500; color: var(--crema); }
.match-dettagli { font-size: 0.82rem; color: var(--testo-dim); margin-top: 0.3rem; }
.score-ring {
    min-width: 64px;
    height: 64px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    font-weight: 600;
    font-size: 1.1rem;
    border: 2px solid;
}

/* Chat */
.chat-wrap {
    background: var(--foresta);
    border: 1px solid var(--bordo);
    border-radius: 14px;
    padding: 1.5rem;
    max-height: 460px;
    overflow-y: auto;
    margin-bottom: 1rem;
    scrollbar-width: thin;
    scrollbar-color: var(--muschio) transparent;
}
.msg-atlas {
    background: var(--foglia);
    border: 1px solid rgba(255,255,255,0.06);
    color: var(--crema);
    border-radius: 4px 16px 16px 16px;
    padding: 0.9rem 1.2rem;
    margin: 0.6rem 0;
    max-width: 78%;
    font-size: 0.93rem;
    line-height: 1.5;
    display: inline-block;
}
.msg-row-atlas { display: flex; justify-content: flex-start; }
.msg-user {
    background: rgba(212,168,75,0.15);
    border: 1px solid rgba(212,168,75,0.25);
    color: var(--crema);
    border-radius: 16px 4px 16px 16px;
    padding: 0.9rem 1.2rem;
    margin: 0.6rem 0;
    max-width: 78%;
    font-size: 0.93rem;
    line-height: 1.5;
    display: inline-block;
}
.msg-row-user { display: flex; justify-content: flex-end; }

/* SDG pill */
.sdg {
    background: rgba(42,122,75,0.35);
    border: 1px solid rgba(42,122,75,0.5);
    color: var(--menta);
    border-radius: 20px;
    padding: 0.25rem 0.8rem;
    font-size: 0.78rem;
    font-weight: 500;
    display: inline-block;
    margin: 0.2rem;
    letter-spacing: 0.02em;
}

/* Section label */
.section-label {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--oro-chiaro);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(212,168,75,0.2);
}

/* Streamlit overrides */
.stButton > button {
    background: var(--muschio) !important;
    color: var(--crema) !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
    padding: 0.55rem 1.4rem !important;
    letter-spacing: 0.03em !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: var(--menta) !important;
    transform: translateY(-1px) !important;
}
[data-testid="stMetric"] {
    background: var(--foresta) !important;
    border: 1px solid var(--bordo) !important;
    border-radius: 12px !important;
    padding: 1.2rem 1.4rem !important;
}
[data-testid="stMetricLabel"] p { color: var(--testo-dim) !important; font-size: 0.78rem !important; text-transform: uppercase !important; letter-spacing: 0.08em !important; }
[data-testid="stMetricValue"] { color: var(--crema) !important; font-family: 'Cormorant Garamond', serif !important; font-size: 2rem !important; }
.stTextInput input {
    background: var(--foglia) !important;
    border: 1px solid var(--bordo) !important;
    color: var(--crema) !important;
    border-radius: 8px !important;
    font-family: 'Outfit', sans-serif !important;
}
.stTextInput input:focus { border-color: var(--oro) !important; box-shadow: 0 0 0 2px rgba(212,168,75,0.2) !important; }
.stTextInput input::placeholder { color: var(--testo-dim) !important; }
.stSelectbox > div > div, .stMultiSelect > div > div {
    background: var(--foglia) !important;
    border: 1px solid var(--bordo) !important;
    color: var(--crema) !important;
    border-radius: 8px !important;
}
.stSlider .stMarkdown { color: var(--testo-dim) !important; }
div[data-baseweb="slider"] div { background: var(--muschio) !important; }
.stNumberInput input { background: var(--foglia) !important; border: 1px solid var(--bordo) !important; color: var(--crema) !important; border-radius: 8px !important; }
.stSuccess > div { background: rgba(42,122,75,0.25) !important; border: 1px solid rgba(42,122,75,0.4) !important; color: var(--crema) !important; border-radius: 10px !important; }
.stWarning > div { background: rgba(212,168,75,0.15) !important; border: 1px solid rgba(212,168,75,0.3) !important; color: var(--crema) !important; border-radius: 10px !important; }
.stInfo > div { background: rgba(61,158,101,0.15) !important; border: 1px solid rgba(61,158,101,0.3) !important; color: var(--crema) !important; border-radius: 10px !important; }
[data-testid="stForm"] { background: var(--foresta) !important; border: 1px solid var(--bordo) !important; border-radius: 14px !important; padding: 2rem !important; }
.stDownloadButton > button { background: transparent !important; color: var(--oro-chiaro) !important; border: 1px solid rgba(212,168,75,0.4) !important; }
.stDownloadButton > button:hover { background: rgba(212,168,75,0.1) !important; }
hr { border-color: var(--bordo) !important; }
label, .stRadio label, .stCheckbox label { color: var(--testo-chiaro) !important; font-family: 'Outfit', sans-serif !important; }
p, li, span { color: var(--testo-chiaro) !important; }
</style>
""", unsafe_allow_html=True)


# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "atlas_matching.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS anziani (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT, eta INTEGER, citta TEXT, quartiere TEXT,
            stanze_disponibili INTEGER DEFAULT 1, esigenze TEXT,
            preferenze_genere TEXT, contatto TEXT, note TEXT,
            creato_il TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS giovani (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT, eta INTEGER, citta TEXT, quartiere TEXT,
            budget_max REAL, competenze TEXT, disponibilita_ore TEXT,
            genere TEXT, tipo TEXT, contatto TEXT, note TEXT,
            creato_il TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS match (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            anziano_id INTEGER, giovane_id INTEGER, score REAL,
            stato TEXT DEFAULT 'proposto',
            data_match TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()

init_db()


# ─── Matching Engine ──────────────────────────────────────────────────────────
def calcola_score(a, g):
    if a["citta"].lower().strip() != g["citta"].lower().strip():
        return 0.0
    score = 40.0
    if a.get("quartiere") and g.get("quartiere"):
        if a["quartiere"].lower().strip() == g["quartiere"].lower().strip():
            score += 10
    esigenze = set(e.strip().lower() for e in (a.get("esigenze") or "").split(",") if e.strip())
    competenze = set(c.strip().lower() for c in (g.get("competenze") or "").split(",") if c.strip())
    if esigenze:
        score += 30 * (len(esigenze & competenze) / len(esigenze))
    pref = (a.get("preferenze_genere") or "Indifferente").lower()
    if pref == "indifferente" or pref == (g.get("genere") or "").lower():
        score += 10
    disp = (g.get("disponibilita_ore") or "").lower()
    score += 10 if "flessibile" in disp else (5 if disp else 0)
    return round(score, 1)


# ─── Claude AI ────────────────────────────────────────────────────────────────
def chiama_claude(messages, api_key):
    try:
        import urllib.request
        payload = json.dumps({
            "model": "claude-sonnet-4-20250514",
            "max_tokens": 1024,
            "system": """Sei Atlas, l'assistente AI di Impact SB per il co-housing intergenerazionale.
Raccoglierai queste info in modo naturale e conversazionale, UNA domanda alla volta:
nome, età, città, quartiere, esigenze/competenze, genere, contatto.

Quando hai TUTTO, scrivi alla fine PROFILO_COMPLETO: seguito dal JSON.

Per anziani:
PROFILO_COMPLETO:{"tipo":"anziano","nome":"...","eta":70,"citta":"...","quartiere":"...","esigenze":"...","preferenze_genere":"...","contatto":"...","note":"..."}

Per giovani:
PROFILO_COMPLETO:{"tipo":"giovane","nome":"...","eta":25,"citta":"...","quartiere":"...","budget_max":400,"competenze":"...","disponibilita_ore":"...","genere":"...","tipo_utente":"studente","contatto":"...","note":"..."}

Parla in italiano. Sii empatico, caldo, professionale.""",
            "messages": messages
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=payload,
            headers={"Content-Type": "application/json", "x-api-key": api_key, "anthropic-version": "2023-06-01"}
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read())["content"][0]["text"]
    except Exception as e:
        return f"Errore connessione Atlas AI: {e}"

def estrai_profilo(testo):
    if "PROFILO_COMPLETO:" in testo:
        try:
            return json.loads(testo.split("PROFILO_COMPLETO:")[1].strip())
        except:
            return None
    return None

def salva_profilo(p):
    conn = get_conn()
    if p.get("tipo") == "anziano":
        conn.execute("INSERT INTO anziani (nome,eta,citta,quartiere,esigenze,preferenze_genere,contatto,note) VALUES (?,?,?,?,?,?,?,?)",
            (p.get("nome"),p.get("eta"),p.get("citta"),p.get("quartiere"),p.get("esigenze"),p.get("preferenze_genere"),p.get("contatto"),p.get("note")))
    else:
        conn.execute("INSERT INTO giovani (nome,eta,citta,quartiere,budget_max,competenze,disponibilita_ore,genere,tipo,contatto,note) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (p.get("nome"),p.get("eta"),p.get("citta"),p.get("quartiere"),p.get("budget_max"),p.get("competenze"),p.get("disponibilita_ore"),p.get("genere"),p.get("tipo_utente"),p.get("contatto"),p.get("note")))
    conn.commit()
    conn.close()


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='margin-bottom:2rem'>
        <div style='font-family:Cormorant Garamond,serif;font-size:1.8rem;font-weight:600;color:#F5F0E8;line-height:1'>Atlas</div>
        <div style='font-size:0.72rem;text-transform:uppercase;letter-spacing:0.14em;color:rgba(245,240,232,0.45);margin-top:0.2rem'>Impact SB · v3.0</div>
    </div>
    """, unsafe_allow_html=True)
    pagina = st.radio("", ["🏠  Dashboard", "💬  Registrazione AI", "🔍  Matching", "📊  Report ESG", "⚙️  Impostazioni"])
    st.markdown("""
    <div style='position:absolute;bottom:2rem;left:1.8rem;right:1.8rem;border-top:1px solid rgba(255,255,255,0.08);padding-top:1rem'>
        <div style='font-size:0.72rem;color:rgba(245,240,232,0.35);line-height:1.6'>
            Co-Housing Intergenerazionale<br>Powered by Claude AI
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─── DASHBOARD ────────────────────────────────────────────────────────────────
if pagina == "🏠  Dashboard":
    conn = get_conn()
    n_a = conn.execute("SELECT COUNT(*) FROM anziani").fetchone()[0]
    n_g = conn.execute("SELECT COUNT(*) FROM giovani").fetchone()[0]
    n_m = conn.execute("SELECT COUNT(*) FROM match").fetchone()[0]
    sc  = conn.execute("SELECT AVG(score) FROM match").fetchone()[0] or 0
    conn.close()

    st.markdown("""
    <div class="hero">
        <span class="hero-tag">🌿 Impact SB · Co-Housing Intergenerazionale</span>
        <h1>Atlas Matching</h1>
        <p>Connettere anziani e giovani. Generare impatto misurabile.<br>Un'iniziativa di Impact SB per la coesione sociale italiana.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-icon">👴</div><div class="kpi-numero">{n_a}</div><div class="kpi-label">Anziani registrati</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="kpi-card"><div class="kpi-icon">🎓</div><div class="kpi-numero">{n_g}</div><div class="kpi-label">Giovani registrati</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="kpi-card"><div class="kpi-icon">🔗</div><div class="kpi-numero">{n_m}</div><div class="kpi-label">Match generati</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="kpi-card"><div class="kpi-icon">⭐</div><div class="kpi-numero">{sc:.0f}</div><div class="kpi-label">Score medio / 100</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Come funziona</div>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    for col, icon, titolo, testo in [
        (col1, "💬", "Parla con Atlas", "Il chatbot AI raccoglie il profilo in modo naturale"),
        (col2, "🧠", "Matching AI", "Algoritmo calcola compatibilità su 5 dimensioni"),
        (col3, "📬", "Match proposto", "Notifica automatica ai profili compatibili"),
        (col4, "📊", "Report ESG", "Impatto misurabile per bandi e stakeholder"),
    ]:
        with col:
            st.markdown(f'<div class="card"><div style="font-size:1.5rem;margin-bottom:0.5rem">{icon}</div><div style="font-weight:600;font-size:0.95rem;color:#F5F0E8;margin-bottom:0.3rem">{titolo}</div><div style="font-size:0.82rem;color:rgba(245,240,232,0.55);line-height:1.5">{testo}</div></div>', unsafe_allow_html=True)


# ─── REGISTRAZIONE AI ─────────────────────────────────────────────────────────
elif pagina == "💬  Registrazione AI":
    st.markdown('<div class="section-label">Registrazione con Atlas AI</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='margin-top:0;font-size:2rem'>Parla con Atlas</h2>", unsafe_allow_html=True)

    api_key = st.session_state.get("claude_api_key", "")
    if not api_key:
        st.warning("⚠️ Inserisci la tua API key Claude in **⚙️ Impostazioni** per attivare il chatbot.")
        st.stop()

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
        st.session_state.profilo_salvato = False

    if not st.session_state.chat_messages:
        st.session_state.chat_messages.append({"role": "assistant", "content": "Ciao! Sono **Atlas**, l'assistente di Impact SB 🌿\n\nSono qui per registrarti sulla piattaforma di co-housing intergenerazionale.\n\nSei un **anziano** che offre una stanza, o un **giovane** in cerca di alloggio?"})

    html = '<div class="chat-wrap">'
    for msg in st.session_state.chat_messages:
        testo = msg["content"].split("PROFILO_COMPLETO:")[0].strip() if "PROFILO_COMPLETO:" in msg["content"] else msg["content"]
        if msg["role"] == "assistant":
            html += f'<div class="msg-row-atlas"><div class="msg-atlas">{testo}</div></div>'
        else:
            html += f'<div class="msg-row-user"><div class="msg-user">{testo}</div></div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    if st.session_state.get("profilo_salvato"):
        st.success("✅ Profilo registrato con successo! Vai in **🔍 Matching** per trovare i match.")
        if st.button("🔄 Nuova registrazione"):
            st.session_state.chat_messages = []
            st.session_state.profilo_salvato = False
            st.rerun()
    else:
        col_i, col_b = st.columns([6, 1])
        with col_i:
            user_input = st.text_input("", placeholder="Scrivi qui…", label_visibility="collapsed", key="chat_input")
        with col_b:
            invia = st.button("Invia →", type="primary")
        if invia and user_input:
            st.session_state.chat_messages.append({"role": "user", "content": user_input})
            with st.spinner("Atlas sta scrivendo…"):
                risposta = chiama_claude(st.session_state.chat_messages, api_key)
            profilo = estrai_profilo(risposta)
            if profilo:
                salva_profilo(profilo)
                st.session_state.profilo_salvato = True
                testo_finale = risposta.split("PROFILO_COMPLETO:")[0].strip() or f"Perfetto {profilo.get('nome','')}! Profilo registrato 🌿"
                st.session_state.chat_messages.append({"role": "assistant", "content": testo_finale})
            else:
                st.session_state.chat_messages.append({"role": "assistant", "content": risposta})
            st.rerun()


# ─── MATCHING ─────────────────────────────────────────────────────────────────
elif pagina == "🔍  Matching":
    st.markdown('<div class="section-label">Motore di compatibilità</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='margin-top:0;font-size:2rem'>Matching Intelligente</h2>", unsafe_allow_html=True)

    soglia = st.slider("Soglia minima di compatibilità", 0, 100, 50, format="%d / 100")

    if st.button("🚀 Avvia Matching Globale", type="primary"):
        conn = get_conn()
        anziani = [dict(r) for r in conn.execute("SELECT * FROM anziani").fetchall()]
        giovani = [dict(r) for r in conn.execute("SELECT * FROM giovani").fetchall()]
        conn.close()

        risultati = sorted(
            [{"a": a, "g": g, "score": calcola_score(a, g)} for a in anziani for g in giovani if calcola_score(a, g) >= soglia],
            key=lambda x: x["score"], reverse=True
        )

        if risultati:
            st.success(f"✅ {len(risultati)} match trovati con compatibilità ≥ {soglia}/100")
            st.markdown("<br>", unsafe_allow_html=True)
            for r in risultati:
                a, g, score = r["a"], r["g"], r["score"]
                if score >= 75: colore, etichetta = "#3D9E65", "Ottimo"
                elif score >= 60: colore, etichetta = "#D4A84B", "Buono"
                else: colore, etichetta = "#C4622D", "Discreto"

                st.markdown(f"""
                <div class="match-card">
                    <div style="flex:1">
                        <div class="match-nomi">👴 {a['nome']} &nbsp;·&nbsp; {a.get('eta','?')} anni &nbsp;·&nbsp; {a['citta']}{f" · {a['quartiere']}" if a.get('quartiere') else ''}</div>
                        <div class="match-dettagli">Cerca: {a.get('esigenze','—')}</div>
                        <div style="height:0.8rem"></div>
                        <div class="match-nomi">🎓 {g['nome']} &nbsp;·&nbsp; {g.get('eta','?')} anni &nbsp;·&nbsp; {g['citta']}{f" · {g['quartiere']}" if g.get('quartiere') else ''}</div>
                        <div class="match-dettagli">Offre: {g.get('competenze','—')}</div>
                    </div>
                    <div style="text-align:center;min-width:80px">
                        <div class="score-ring" style="color:{colore};border-color:{colore};margin:0 auto">{score}<div style="font-size:0.55rem;font-weight:400;letter-spacing:0.05em">/100</div></div>
                        <div style="font-size:0.72rem;color:{colore};margin-top:0.4rem;font-weight:500">{etichetta}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                conn = get_conn()
                if not conn.execute("SELECT id FROM match WHERE anziano_id=? AND giovane_id=?", (a["id"], g["id"])).fetchone():
                    conn.execute("INSERT INTO match (anziano_id,giovane_id,score) VALUES (?,?,?)", (a["id"], g["id"], score))
                    conn.commit()
                conn.close()
        else:
            st.warning(f"Nessun match con soglia {soglia}. Prova ad abbassarla o registra più profili.")


# ─── REPORT ESG ───────────────────────────────────────────────────────────────
elif pagina == "📊  Report ESG":
    st.markdown('<div class="section-label">Impatto Sociale & Ambientale</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='margin-top:0;font-size:2rem'>Report ESG</h2>", unsafe_allow_html=True)

    conn = get_conn()
    n_a = conn.execute("SELECT COUNT(*) FROM anziani").fetchone()[0]
    n_g = conn.execute("SELECT COUNT(*) FROM giovani").fetchone()[0]
    n_m = conn.execute("SELECT COUNT(*) FROM match").fetchone()[0]
    sc  = conn.execute("SELECT AVG(score) FROM match").fetchone()[0] or 0
    tipi = dict(conn.execute("SELECT tipo, COUNT(*) FROM giovani GROUP BY tipo").fetchall())
    conn.close()

    trimestre = (datetime.now().month - 1) // 3 + 1
    periodo = f"{datetime.now().year}-Q{trimestre}"
    persone = n_a + n_g
    ore = n_m * 20 * 12
    valore = ore * 15
    co2 = n_m * 50

    st.markdown(f"<div style='font-size:0.8rem;color:rgba(245,240,232,0.45);margin-bottom:1.5rem'>Periodo: {periodo} &nbsp;·&nbsp; Generato: {datetime.now().strftime('%d/%m/%Y %H:%M')}</div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Persone coinvolte", persone)
    col2.metric("Match generati", n_m)
    col3.metric("Score medio", f"{sc:.1f}/100")

    col4, col5, col6 = st.columns(3)
    col4.metric("Ore assistenza/anno", f"{ore:,}")
    col5.metric("Valore sociale generato", f"€ {valore:,.0f}")
    col6.metric("CO₂ risparmiata/anno", f"{co2} kg")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">SDGs ONU coperti</div>', unsafe_allow_html=True)
    sdgs = ["SDG 1 · Povertà", "SDG 3 · Salute", "SDG 10 · Disuguaglianze", "SDG 11 · Città", "SDG 13 · Clima"]
    st.markdown(" ".join([f'<span class="sdg">✅ {s}</span>' for s in sdgs]), unsafe_allow_html=True)

    if tipi:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Tipologia giovani partecipanti</div>', unsafe_allow_html=True)
        st.bar_chart(tipi)

    report = f"""REPORT ESG — ATLAS MATCHING · Impact SB
{periodo} · {datetime.now().strftime('%d/%m/%Y')}
{'─'*50}
Persone coinvolte : {persone}
Match generati    : {n_m}
Score medio       : {sc:.1f}/100
Ore assist./anno  : {ore}
Valore sociale    : € {valore:,.2f}
CO₂ risparmiata   : {co2} kg
SDGs              : 1, 3, 10, 11, 13"""

    st.markdown("<br>", unsafe_allow_html=True)
    st.download_button("📥 Scarica Report TXT", data=report, file_name=f"atlas_esg_{periodo}.txt")


# ─── IMPOSTAZIONI ─────────────────────────────────────────────────────────────
elif pagina == "⚙️  Impostazioni":
    st.markdown('<div class="section-label">Configurazione</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='margin-top:0;font-size:2rem'>Impostazioni</h2>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("**🔑 API Key Claude (Anthropic)**")
    st.markdown("<div style='font-size:0.85rem;color:rgba(245,240,232,0.55);margin-bottom:1rem'>Necessaria per il chatbot AI. Ottienila su console.anthropic.com — gratuita con credito iniziale.</div>", unsafe_allow_html=True)

    api_input = st.text_input("API Key", value=st.session_state.get("claude_api_key", ""), type="password", placeholder="sk-ant-...")
    if st.button("💾 Salva", type="primary"):
        st.session_state["claude_api_key"] = api_input
        st.success("✅ API Key salvata per questa sessione!")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="card"><div style="font-size:0.82rem;color:rgba(245,240,232,0.45);line-height:1.8">Atlas Matching v3.0 · Impact SB<br>Co-Housing Intergenerazionale<br>Powered by Claude AI (Anthropic)</div></div>', unsafe_allow_html=True)

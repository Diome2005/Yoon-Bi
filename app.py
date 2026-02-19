# app.py - Yoon-Bi SN Sublime 🇸🇳 - Version Stable

import streamlit as st
import folium
from streamlit_folium import st_folium
from data import COORDONNEES, ALERTES, PRIX_CARBURANT, CONSO_DEFAUT
from logic import calculer_trajet, comparer_trajets
import requests
from datetime import datetime
import time

st.set_page_config(
    page_title="Yoon-Bi SN Sublime 🇸🇳",
    page_icon="🛣️",
    layout="wide",
)

# ──────────────────────────────────────────────────────────────────
# CSS
# ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
.stApp { background: #f0f4f8; }
h1 { color: #1a1a2e !important; }

[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e2e8f0; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stNumberInput label,
[data-testid="stSidebar"] .stCheckbox label { font-weight: 600; color: #374151; font-size: 0.85rem; }

@keyframes fadeInDown { from { opacity:0; transform:translateY(-30px); } to { opacity:1; transform:translateY(0); } }
@keyframes fadeInUp   { from { opacity:0; transform:translateY(30px);  } to { opacity:1; transform:translateY(0); } }
@keyframes slideIn    { from { opacity:0; transform:translateX(-20px); } to { opacity:1; transform:translateX(0); } }
@keyframes pulse      { 0%,100% { transform:scale(1); } 50% { transform:scale(1.05); } }
@keyframes countUp    { from { opacity:0; transform:scale(0.8); } to { opacity:1; transform:scale(1); } }

.welcome-banner {
    background: linear-gradient(135deg, #064e3b 0%, #065f46 40%, #047857 75%, #059669 100%);
    border-radius: 24px; padding: 36px 44px; color: white; margin-bottom: 28px;
    position: relative; overflow: hidden;
    animation: fadeInDown 0.7s ease both;
    box-shadow: 0 8px 32px rgba(6,95,70,0.25);
}
.welcome-banner::before {
    content:''; position:absolute; top:-60px; right:-60px;
    width:240px; height:240px; background:rgba(255,255,255,0.06); border-radius:50%;
}
.welcome-banner h1 { font-size:2rem; font-weight:800; color:white !important; margin:6px 0 10px 0; letter-spacing:-0.02em; }
.welcome-banner p  { font-size:1.05rem; color:rgba(255,255,255,0.82); margin:0; }
.welcome-tag {
    display:inline-block; background:rgba(255,255,255,0.15);
    border:1px solid rgba(255,255,255,0.25); border-radius:20px;
    padding:4px 14px; font-size:0.82rem; font-weight:600; margin-bottom:10px;
}

.feature-card {
    background:white; border-radius:20px; padding:28px 22px;
    box-shadow:0 2px 12px rgba(0,0,0,0.06); border:1px solid #e8f0fe;
    height:100%; text-align:center; animation:fadeInUp 0.6s ease both;
    transition:transform 0.25s, box-shadow 0.25s;
}
.feature-card:hover { transform:translateY(-4px); box-shadow:0 10px 30px rgba(0,0,0,0.1); }
.feature-card .icon { font-size:2.4rem; margin-bottom:14px; display:block; }
.feature-card h4 { font-size:0.95rem; font-weight:700; color:#111827; margin:0 0 8px 0; }
.feature-card p  { font-size:0.82rem; color:#6b7280; margin:0; line-height:1.55; }

.metric-card {
    background:white; border-radius:18px; padding:22px 24px;
    box-shadow:0 2px 12px rgba(0,0,0,0.06); border:1px solid #f0f4f8;
    transition:transform 0.2s, box-shadow 0.2s; animation:countUp 0.5s ease both;
}
.metric-card:hover { transform:translateY(-3px); box-shadow:0 8px 24px rgba(0,0,0,0.1); }
.metric-icon  { font-size:1.8rem; margin-bottom:8px; }
.metric-label { font-size:0.72rem; text-transform:uppercase; letter-spacing:0.06em; color:#9ca3af; font-weight:700; margin-bottom:4px; }
.metric-value { font-size:1.55rem; font-weight:800; color:#111827; line-height:1.2; }
.metric-sub   { font-size:0.76rem; color:#9ca3af; margin-top:5px; }

.stButton > button {
    background:linear-gradient(135deg,#16a34a 0%,#15803d 100%);
    color:white; border:none; border-radius:14px; padding:14px 28px;
    font-weight:700; font-size:1rem; width:100%; transition:all 0.25s;
}
.stButton > button:hover {
    background:linear-gradient(135deg,#15803d 0%,#166534 100%);
    transform:translateY(-2px); box-shadow:0 8px 24px rgba(22,163,74,0.4);
}

.compare-card {
    background:white; border-radius:18px; padding:22px 24px;
    box-shadow:0 2px 12px rgba(0,0,0,0.07); border-top:4px solid #16a34a;
    animation:fadeInUp 0.5s ease both;
}
.compare-card.alt { border-top-color:#f59e0b; }
.compare-title { font-size:0.9rem; font-weight:700; color:#374151; margin-bottom:14px; }
.compare-row { display:flex; justify-content:space-between; padding:7px 0; border-bottom:1px solid #f9fafb; font-size:0.88rem; }
.compare-row:last-child { border-bottom:none; font-weight:700; }
.compare-row .lbl { color:#6b7280; }
.compare-row .val { font-weight:600; color:#111827; }
.winner-badge {
    display:inline-block; background:#dcfce7; color:#166534;
    border-radius:20px; padding:2px 10px; font-size:0.72rem; font-weight:700; margin-left:8px;
}

.path-step {
    display:inline-flex; align-items:center; gap:6px;
    background:white; border:1px solid #e5e7eb; border-radius:8px;
    padding:6px 12px; font-size:0.84rem; font-weight:600; color:#374151;
    margin:3px; animation:slideIn 0.3s ease both;
}
.path-arrow { color:#16a34a; font-weight:900; }

.alert-box {
    background:#fffbeb; border-left:4px solid #f59e0b;
    border-radius:0 12px 12px 0; padding:12px 16px; margin:8px 0;
    font-size:0.87rem; color:#78350f; animation:slideIn 0.4s ease both;
}

.budget-card { background:white; border-radius:18px; padding:20px 24px; box-shadow:0 2px 12px rgba(0,0,0,0.06); }
.budget-row { display:flex; justify-content:space-between; align-items:center; padding:10px 0; border-bottom:1px solid #f3f4f6; font-size:0.92rem; }
.budget-row:last-child { border-bottom:none; font-weight:700; font-size:1rem; }
.budget-row .label  { color:#6b7280; }
.budget-row .amount { font-weight:600; color:#111827; }

.meteo-card {
    background:linear-gradient(135deg,#1e40af,#3b82f6);
    border-radius:18px; padding:20px 24px; color:white; text-align:center;
    animation:fadeInUp 0.5s ease both;
}
.meteo-card .temp  { font-size:2.5rem; font-weight:800; }
.meteo-card .desc  { font-size:0.9rem; opacity:0.85; margin-top:4px; }
.meteo-card .ville { font-size:0.78rem; opacity:0.7; margin-bottom:8px; font-weight:600; text-transform:uppercase; letter-spacing:0.05em; }

.history-item {
    background:white; border-radius:12px; padding:12px 16px; margin:6px 0;
    border:1px solid #e5e7eb; display:flex; justify-content:space-between;
    align-items:center; font-size:0.85rem; transition:background 0.2s;
}
.history-item:hover { background:#f9fafb; }
.history-route { font-weight:700; color:#111827; }
.history-info  { color:#6b7280; font-size:0.78rem; margin-top:2px; }
.history-cost  { font-weight:700; color:#16a34a; }

.section-title { font-size:1.05rem; font-weight:700; color:#111827; margin:24px 0 14px 0; }

#MainMenu, footer, header { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────
# SESSION STATE — clé du fix
# ──────────────────────────────────────────────────────────────────
if "historique"   not in st.session_state: st.session_state.historique   = []
if "resultats"    not in st.session_state: st.session_state.resultats    = None
if "res_avec"     not in st.session_state: st.session_state.res_avec     = None
if "res_sans"     not in st.session_state: st.session_state.res_sans     = None
if "last_depart"  not in st.session_state: st.session_state.last_depart  = None
if "last_arrivee" not in st.session_state: st.session_state.last_arrivee = None
if "last_mode"    not in st.session_state: st.session_state.last_mode    = None

# ──────────────────────────────────────────────────────────────────
# MÉTÉO
# ──────────────────────────────────────────────────────────────────
def get_meteo(ville: str):
    try:
        lat, lon = COORDONNEES[ville]
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        r = requests.get(url, timeout=4)
        if r.status_code == 200:
            data = r.json()["current_weather"]
            temp = data["temperature"]
            code = data["weathercode"]
            codes = {
                0:("☀️","Ciel dégagé"), 1:("🌤️","Peu nuageux"), 2:("⛅","Partiellement nuageux"),
                3:("☁️","Couvert"), 45:("🌫️","Brouillard"), 51:("🌦️","Bruine légère"),
                61:("🌧️","Pluie légère"), 80:("🌦️","Averses"), 95:("⛈️","Orage"),
            }
            emoji, desc = codes.get(code, ("🌡️","Variable"))
            return {"temp": temp, "emoji": emoji, "desc": desc}
    except Exception:
        pass
    return None

# ──────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────
villes = sorted(COORDONNEES.keys())

with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:20px 0 28px 0;">
        <div style="display:inline-flex; align-items:center; justify-content:center;
                    width:88px; height:88px; border-radius:22px; overflow:hidden;
                    box-shadow:0 6px 24px rgba(0,0,0,0.3); margin-bottom:14px;">
            <svg width="88" height="88" viewBox="0 0 90 90" xmlns="http://www.w3.org/2000/svg">
                <rect x="0"  y="0" width="30" height="90" fill="#00853F"/>
                <rect x="30" y="0" width="30" height="90" fill="#FDEF42"/>
                <rect x="60" y="0" width="30" height="90" fill="#E31B23"/>
                <polygon points="45,28 47.9,37.1 57.5,37.1 49.8,42.7 52.6,51.8 45,46.2 37.4,51.8 40.2,42.7 32.5,37.1 42.1,37.1" fill="#00853F"/>
            </svg>
        </div>
        <div style="font-size:1.15rem; font-weight:800; color:#065f46;">Yoon-Bi</div>
        <div style="font-size:0.75rem; color:#6b7280; margin-top:3px;">Le Chemin · Sénégal 🇸🇳</div>
    </div>
    <hr style="border:none; border-top:1px solid #e5e7eb; margin:0 0 20px 0;">
    """, unsafe_allow_html=True)

    st.markdown("**📍 Itinéraire**")
    depart  = st.selectbox("Départ",  villes, index=villes.index("Dakar"))
    arrivee = st.selectbox("Arrivée", villes, index=villes.index("Saint-Louis"))

    st.markdown("<hr style='border:none;border-top:1px solid #f0f0f0;margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown("**🚗 Véhicule**")
    vehicule = st.selectbox("Type", ["Voiture (SUV/Berline)", "Moto (Jakarta/Cylindrée)", "Transport / Fret"])

    st.markdown("<hr style='border:none;border-top:1px solid #f0f0f0;margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown("**⛽ Carburant**")
    type_carb = st.selectbox("Type de carburant", list(PRIX_CARBURANT.keys()))
    conso = st.number_input("Consommation (L/100km)", min_value=1.0, max_value=40.0,
                            value=float(CONSO_DEFAUT.get(vehicule, 9.0)), step=0.5)

    st.markdown("<hr style='border:none;border-top:1px solid #f0f0f0;margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown("**⚙️ Options**")
    eviter_peages  = st.checkbox("🚫 Éviter les péages")
    mode_compare   = st.checkbox("⚖️ Comparer 2 routes")
    afficher_meteo = st.checkbox("🌤️ Météo sur le trajet", value=True)

    st.markdown("<div style='margin:24px 0 8px 0;'>", unsafe_allow_html=True)
    calculer = st.button("🚀 Calculer le trajet")
    st.markdown("</div>", unsafe_allow_html=True)

    # Historique
    if st.session_state.historique:
        st.markdown("<hr style='border:none;border-top:1px solid #f0f0f0;margin:16px 0;'>", unsafe_allow_html=True)
        st.markdown("**🕘 Trajets récents**")
        for h in reversed(st.session_state.historique[-5:]):
            st.markdown(f"""
            <div class="history-item">
                <div>
                    <div class="history-route">{h['depart']} → {h['arrivee']}</div>
                    <div class="history-info">{h['km']} km · {h['temps']}</div>
                </div>
                <div class="history-cost">{h['total']:,} F</div>
            </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────
# CALCUL ET SAUVEGARDE EN SESSION
# ──────────────────────────────────────────────────────────────────
if calculer and depart != arrivee:
    # Page de chargement
    loading = st.empty()
    loading.markdown("""
    <div style="text-align:center; padding:80px 20px;">
        <div style="font-size:5rem; animation:pulse 1s infinite;">🛣️</div>
        <div style="font-size:1.2rem; font-weight:700; color:#065f46; margin-top:20px;">
            Calcul de votre itinéraire...
        </div>
        <div style="font-size:0.9rem; color:#6b7280; margin-top:8px;">
            Algorithme Dijkstra en cours · Sénégal 🇸🇳
        </div>
    </div>""", unsafe_allow_html=True)
    time.sleep(1.2)
    loading.empty()

    # Calcul et stockage dans session_state
    if mode_compare:
        res_avec, res_sans = comparer_trajets(depart, arrivee, vehicule, type_carb, conso)
        st.session_state.res_avec  = res_avec
        st.session_state.res_sans  = res_sans
        st.session_state.resultats = res_avec if res_avec else res_sans
    else:
        res = calculer_trajet(depart, arrivee, vehicule, type_carb, conso, eviter_peages)
        st.session_state.resultats = res
        st.session_state.res_avec  = None
        st.session_state.res_sans  = None

    st.session_state.last_depart  = depart
    st.session_state.last_arrivee = arrivee
    st.session_state.last_mode    = mode_compare

    # Historique
    if st.session_state.resultats:
        r = st.session_state.resultats
        st.session_state.historique.append({
            "depart":  depart,
            "arrivee": arrivee,
            "km":      r["distance_km"],
            "temps":   f"{r['temps_min']//60}h{r['temps_min']%60:02d}",
            "total":   r["total_fcfa"],
        })

elif calculer and depart == arrivee:
    st.warning("⚠️ Le départ et l'arrivée sont identiques.")

# ──────────────────────────────────────────────────────────────────
# AFFICHAGE (persistant grâce au session_state)
# ──────────────────────────────────────────────────────────────────

# Banner toujours visible
st.markdown("""
<div class="welcome-banner">
    <div class="welcome-tag">Yoon-Bi SN Sublime 🇸🇳</div>
    <h1>Bienvenue sur Yoon-Bi (Senblime 🇸🇳)</h1>
    <p>Votre Partenaire pour une Navigation Optimale au Sénégal</p>
</div>""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""<div class="feature-card"><span class="icon">⏱️</span>
        <h4>Gain de Temps & Efficacité</h4>
        <p>L'algorithme Dijkstra vous garantit l'itinéraire le plus rapide.</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class="feature-card"><span class="icon">💰</span>
        <h4>Gain de Temps & Économie</h4>
        <p>Calcul précis de vos dépenses carburant et péages.</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class="feature-card"><span class="icon">🛡️</span>
        <h4>Sécurité & Vigilance</h4>
        <p>Alertes en temps réel sur les zones à risque.</p></div>""", unsafe_allow_html=True)

# ── Résultats persistants ──
res = st.session_state.resultats

if res is not None:
    depart_affi  = st.session_state.last_depart
    arrivee_affi = st.session_state.last_arrivee
    temps_h = res["temps_min"] // 60
    temps_m = res["temps_min"] % 60

    # ── Comparaison ──
    if st.session_state.last_mode and st.session_state.res_avec:
        def fmt(t): return f"{t//60}h {t%60:02d}min"
        ra = st.session_state.res_avec
        rs = st.session_state.res_sans

        st.markdown('<div class="section-title">⚖️ Comparaison des Itinéraires</div>', unsafe_allow_html=True)
        cc1, cc2 = st.columns(2)

        with cc1:
            if ra:
                badge = '<span class="winner-badge">⚡ Plus rapide</span>' if (rs and ra["temps_min"] < rs["temps_min"]) else ""
                st.markdown(f"""<div class="compare-card">
                    <div class="compare-title">🛣️ Avec péages {badge}</div>
                    <div class="compare-row"><span class="lbl">📏 Distance</span><span class="val">{ra['distance_km']} km</span></div>
                    <div class="compare-row"><span class="lbl">⏱️ Durée</span><span class="val">{fmt(ra['temps_min'])}</span></div>
                    <div class="compare-row"><span class="lbl">⛽ Carburant</span><span class="val">{ra['carburant_fcfa']:,} F</span></div>
                    <div class="compare-row"><span class="lbl">🛣️ Péages</span><span class="val">{ra['peage_fcfa']:,} F</span></div>
                    <div class="compare-row"><span class="lbl">💰 Total</span><span class="val">{ra['total_fcfa']:,} F</span></div>
                </div>""", unsafe_allow_html=True)

        with cc2:
            if rs:
                badge = '<span class="winner-badge">💰 Moins cher</span>' if (ra and rs["total_fcfa"] < ra["total_fcfa"]) else ""
                st.markdown(f"""<div class="compare-card alt">
                    <div class="compare-title">🚫 Sans péages {badge}</div>
                    <div class="compare-row"><span class="lbl">📏 Distance</span><span class="val">{rs['distance_km']} km</span></div>
                    <div class="compare-row"><span class="lbl">⏱️ Durée</span><span class="val">{fmt(rs['temps_min'])}</span></div>
                    <div class="compare-row"><span class="lbl">⛽ Carburant</span><span class="val">{rs['carburant_fcfa']:,} F</span></div>
                    <div class="compare-row"><span class="lbl">🛣️ Péages</span><span class="val">0 F</span></div>
                    <div class="compare-row"><span class="lbl">💰 Total</span><span class="val">{rs['total_fcfa']:,} F</span></div>
                </div>""", unsafe_allow_html=True)
            else:
                st.info("Pas d'itinéraire sans péages disponible.")

    # ── Métriques ──
    st.markdown('<div class="section-title">📊 Résultats du Trajet</div>', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-icon">📏</div><div class="metric-label">Distance</div>
            <div class="metric-value">{res['distance_km']} km</div>
            <div class="metric-sub">{depart_affi} → {arrivee_affi}</div></div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-icon">⏱️</div><div class="metric-label">Durée estimée</div>
            <div class="metric-value">{temps_h}h {temps_m:02d}min</div>
            <div class="metric-sub">{vehicule.split('(')[0].strip()}</div></div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-icon">⛽</div><div class="metric-label">Carburant</div>
            <div class="metric-value">{res['carburant_fcfa']:,} F</div>
            <div class="metric-sub">{res['litres']} L · {type_carb.split('(')[0].strip()}</div></div>""", unsafe_allow_html=True)
    with m4:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-icon">💰</div><div class="metric-label">Coût total</div>
            <div class="metric-value">{res['total_fcfa']:,} F</div>
            <div class="metric-sub">Carburant + Péages</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Météo ──
    if afficher_meteo:
        st.markdown('<div class="section-title">🌤️ Météo sur le trajet</div>', unsafe_allow_html=True)
        chemin = res["chemin"]
        villes_meteo = [chemin[0], chemin[-1]]
        if len(chemin) > 2:
            villes_meteo.insert(1, chemin[len(chemin)//2])
        cols_m = st.columns(len(villes_meteo))
        for i, v in enumerate(villes_meteo):
            meteo = get_meteo(v)
            with cols_m[i]:
                if meteo:
                    st.markdown(f"""<div class="meteo-card">
                        <div class="ville">{v}</div>
                        <div style="font-size:2rem;">{meteo['emoji']}</div>
                        <div class="temp">{meteo['temp']}°C</div>
                        <div class="desc">{meteo['desc']}</div></div>""", unsafe_allow_html=True)
                else:
                    st.markdown(f"""<div class="meteo-card">
                        <div class="ville">{v}</div>
                        <div style="font-size:2rem;">🌡️</div>
                        <div class="temp">--°C</div>
                        <div class="desc">Indisponible</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Chemin + Budget | Carte ──
    col_info, col_map = st.columns([1, 1.6])

    with col_info:
        st.markdown('<div class="section-title">🗺️ Itinéraire étape par étape</div>', unsafe_allow_html=True)
        chemin_html = ""
        for i, ville in enumerate(res["chemin"]):
            if i == 0:
                chemin_html += f'<span class="path-step">🟢 {ville}</span>'
            elif i == len(res["chemin"]) - 1:
                chemin_html += f'<span class="path-arrow"> → </span><span class="path-step">🔴 {ville}</span>'
            else:
                chemin_html += f'<span class="path-arrow"> → </span><span class="path-step">📍 {ville}</span>'
        st.markdown(f'<div style="line-height:2.4;">{chemin_html}</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-title">💵 Budget du Trajet</div>', unsafe_allow_html=True)
        st.markdown(f"""<div class="budget-card">
            <div class="budget-row">
                <span class="label">⛽ Carburant ({type_carb.split("(")[0].strip()})</span>
                <span class="amount">{res['carburant_fcfa']:,} F</span>
            </div>
            <div class="budget-row">
                <span class="label">🛣️ Péages</span>
                <span class="amount">{res['peage_fcfa']:,} F</span>
            </div>
            <div class="budget-row">
                <span class="label">💰 Total estimé</span>
                <span class="amount">{res['total_fcfa']:,} F CFA</span>
            </div>
        </div>""", unsafe_allow_html=True)

        alertes_trajet = [v for v in res["chemin"] if v in ALERTES]
        if alertes_trajet:
            st.markdown('<div class="section-title">⚠️ Alertes Sécurité</div>', unsafe_allow_html=True)
            for v in alertes_trajet:
                st.markdown(f'<div class="alert-box">{ALERTES[v]}</div>', unsafe_allow_html=True)

    with col_map:
        st.markdown('<div class="section-title">🗺️ Carte Interactive</div>', unsafe_allow_html=True)
        chemin = res["chemin"]
        coords_chemin = [COORDONNEES[v] for v in chemin]
        lat_moy = sum(c[0] for c in coords_chemin) / len(coords_chemin)
        lon_moy = sum(c[1] for c in coords_chemin) / len(coords_chemin)

        m = folium.Map(location=[lat_moy, lon_moy], zoom_start=7,
                       tiles="CartoDB positron", max_bounds=True,
                       min_lat=10, max_lat=18, min_lon=-18, max_lon=-11)

        pts = [COORDONNEES[v] for v in chemin]
        folium.PolyLine(pts, color="#bbf7d0", weight=9, opacity=0.4).add_to(m)
        folium.PolyLine(pts, color="#16a34a", weight=5, opacity=0.95).add_to(m)

        for i, v in enumerate(chemin):
            if i == 0:
                icon = folium.Icon(color="green", icon="play", prefix="fa")
            elif i == len(chemin) - 1:
                icon = folium.Icon(color="red", icon="flag", prefix="fa")
            else:
                icon = folium.Icon(color="blue", icon="map-marker", prefix="fa")
            folium.Marker(COORDONNEES[v],
                          popup=folium.Popup(f"<b>{v}</b>", max_width=120),
                          tooltip=v, icon=icon).add_to(m)

        for ville, coords in COORDONNEES.items():
            if ville not in chemin:
                folium.CircleMarker(coords, radius=4, color="#94a3b8",
                                    fill=True, fill_color="#94a3b8",
                                    fill_opacity=0.5, tooltip=ville).add_to(m)

        st_folium(m, width=720, height=480)

else:
    # ── État initial ──
    st.markdown('<div class="section-title">🗺️ Carte du Sénégal — Choisissez votre trajet</div>', unsafe_allow_html=True)
    m0 = folium.Map(location=[14.5, -14.5], zoom_start=7, tiles="CartoDB positron",
                    max_bounds=True, min_lat=10, max_lat=18, min_lon=-18, max_lon=-11)
    for ville, coords in COORDONNEES.items():
        folium.CircleMarker(coords, radius=7, color="#16a34a", fill=True,
                            fill_color="#16a34a", fill_opacity=0.75,
                            tooltip=f"📍 {ville}",
                            popup=folium.Popup(f"<b>{ville}</b>", max_width=120)).add_to(m0)
    st_folium(m0, width=None, height=500, use_container_width=True)
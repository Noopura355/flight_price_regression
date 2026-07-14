import streamlit as st
import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="✈️ Flight Price Predictor",
    page_icon="✈️",
    layout="wide"
)

# ── Full Custom CSS ───────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');

* { font-family: 'Poppins', sans-serif; }

/* ── Background: aerial clouds / runway ── */
.stApp {
    background-image: url("https://images.unsplash.com/photo-1436491865332-7a61a109cc05?auto=format&fit=crop&w=1920&q=80");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* ── NEW PURPLE PREMIUM OVERLAY ── */
.stApp::before {
    content: "";
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;

    background: linear-gradient(135deg,
        rgba(20,0,35,0.90) 0%,
        rgba(55,0,80,0.85) 40%,
        rgba(120,20,120,0.78) 100%);

    z-index: 0;
}

.block-container {
    position: relative;
    z-index: 1;
    padding-top: 2rem !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#020c28 0%,#041535 60%,#010a1e 100%) !important;
    border-right: 1px solid rgba(56,189,248,0.18);
}
section[data-testid="stSidebar"] * { color: #e0f2fe !important; }
section[data-testid="stSidebar"] .stMarkdown h2 {
    color: #38bdf8 !important; font-size: 1.25rem !important; font-weight: 700 !important;
}
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #7dd3fc !important; font-size: 0.95rem !important; font-weight: 600 !important;
}

/* ── Page title ── */
h1 {
    color: #ffffff !important;
    text-align: center !important;
    font-size: 2.9rem !important;
    font-weight: 800 !important;
    letter-spacing: 1px;
    text-shadow: 0 0 35px rgba(56,189,248,0.55), 0 2px 10px rgba(0,0,0,0.9);
    margin-bottom: 0 !important;
}
h2, h3 { color: #7dd3fc !important; font-weight: 700 !important; }

/* ── Glass form card ── */
.form-card {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(56,189,248,0.22);
    border-radius: 20px;
    padding: 1.8rem 2rem;
    backdrop-filter: blur(14px);
    margin-bottom: 1.5rem;
}

/* ── Input labels ── */
label,
.stNumberInput label,
.stSelectbox label,
.stSlider label {
    color: #7dd3fc !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.4px;
    text-transform: uppercase;
}

/* ── Number inputs ── */
input[type="number"] {
    background: rgba(2,15,50,0.72) !important;
    color: #e0f2fe !important;
    border: 1px solid rgba(56,189,248,0.28) !important;
    border-radius: 10px !important;
}
input[type="number"]:focus {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 10px rgba(56,189,248,0.35) !important;
}

/* ── Selectbox ── */
.stSelectbox > div > div {
    background: rgba(2,15,50,0.72) !important;
    color: #e0f2fe !important;
    border: 1px solid rgba(56,189,248,0.28) !important;
    border-radius: 10px !important;
}

/* ── Predict button ── */
.stButton > button {
    background: linear-gradient(135deg,#0369a1 0%,#0ea5e9 50%,#0284c7 100%) !important;
    color: #ffffff !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    border-radius: 14px !important;
    padding: 0.75rem 2rem !important;
    border: none !important;
    box-shadow: 0 6px 28px rgba(14,165,233,0.45) !important;
    letter-spacing: 1px;
    text-transform: uppercase !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 10px 38px rgba(14,165,233,0.65) !important;
}

/* ── Result cards ── */
.result-low {
    background: linear-gradient(135deg,rgba(16,185,129,0.18),rgba(5,150,105,0.12));
    border: 2px solid rgba(16,185,129,0.45);
    border-radius: 18px; padding: 1.6rem 2rem;
    text-align: center; backdrop-filter: blur(10px); margin: 1rem 0;
}
.result-mid {
    background: linear-gradient(135deg,rgba(245,158,11,0.18),rgba(180,83,9,0.12));
    border: 2px solid rgba(245,158,11,0.45);
    border-radius: 18px; padding: 1.6rem 2rem;
    text-align: center; backdrop-filter: blur(10px); margin: 1rem 0;
}
.result-high {
    background: linear-gradient(135deg,rgba(239,68,68,0.18),rgba(185,28,28,0.12));
    border: 2px solid rgba(239,68,68,0.45);
    border-radius: 18px; padding: 1.6rem 2rem;
    text-align: center; backdrop-filter: blur(10px); margin: 1rem 0;
}
.result-text {
    font-size: 2.2rem; font-weight: 800; letter-spacing: 2px; margin: 0;
}
.low-text  { color:#6ee7b7; text-shadow:0 0 20px rgba(16,185,129,0.6); }
.mid-text  { color:#fcd34d; text-shadow:0 0 20px rgba(245,158,11,0.6); }
.high-text { color:#fca5a5; text-shadow:0 0 20px rgba(239,68,68,0.6); }

/* ── Metrics ── */
[data-testid="stMetricValue"] {
    color: #38bdf8 !important; font-size: 1.55rem !important; font-weight: 700 !important;
}
[data-testid="stMetricLabel"] { color: #94a3b8 !important; font-size: 0.82rem !important; }

/* ── Table ── */
table {
    background: rgba(2,15,50,0.62) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(56,189,248,0.18) !important;
    color: #e0f2fe !important; width: 100% !important;
}
th {
    background: rgba(14,165,233,0.25) !important;
    color: #7dd3fc !important; font-weight: 700 !important;
    text-transform: uppercase; letter-spacing: 1px;
}
td { color: #e0f2fe !important; }
tr:nth-child(even) { background: rgba(255,255,255,0.035) !important; }

/* ── Divider ── */
hr { border-color: rgba(56,189,248,0.18) !important; }

/* ── Progress bar ── */
.stProgress > div > div {
    background: linear-gradient(90deg,#0ea5e9,#06b6d4) !important;
    border-radius: 10px !important;
}

/* ── Subtitle ── */
.subtitle {
    text-align: center; color: #94a3b8;
    font-size: 1.05rem; margin-top: -0.4rem; margin-bottom: 1.5rem;
}

/* ── Section badge ── */
.section-badge {
    display: inline-block;
    background: linear-gradient(135deg,#0369a1,#0284c7);
    color: white; padding: 0.3rem 1.1rem;
    border-radius: 20px; font-size: 0.88rem;
    font-weight: 600; margin-bottom: 1rem; letter-spacing: 0.4px;
}

/* ── Route display pill ── */
.route-pill {
    display: inline-block;
    background: rgba(14,165,233,0.15);
    border: 1px solid rgba(56,189,248,0.3);
    border-radius: 30px; padding: 0.25rem 1rem;
    color: #7dd3fc; font-size: 0.9rem; font-weight: 600;
    margin: 0.2rem;
}

/* ── Price scale label ── */
.price-scale-label {
    color: #ffffff !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    margin-bottom: 0.4rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.price-scale-pct {
    color: #38bdf8 !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
}

/* ── Progress bar track (background track) ── */
.stProgress > div {
    background: rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ✈️ Flight Price Predictor")
    st.markdown("""
    Predict domestic Indian flight prices using
    a **Random Forest** regression model.
    """)
    st.divider()

    st.markdown("### 📌 How to Use")
    st.markdown("""
    1️⃣ Select your flight details  
    2️⃣ Set departure & arrival time  
    3️⃣ Click **Predict Price**  
    4️⃣ View instant price estimate  
    """)
    st.divider()

    st.markdown("### 🤖 Model Details")
    st.markdown("""
    | Info | Detail |
    |---|---|
    | **Model** | Random Forest |
    | **Tuning** | GridSearchCV |
    | **Metric** | R² / RMSE |
    | **Dataset** | Indian Flights |
    """)
    st.divider()

    st.markdown("### 💡 Price Guide")
    st.markdown("""
    🟢 **< ₹5,000** → Budget flight  
    🟡 **₹5,000–₹12,000** → Mid-range  
    🔴 **> ₹12,000** → Premium  
    """)
    st.divider()

    st.markdown("### 🛫 Airlines")
    st.markdown("""
    IndiGo · Air India · Jet Airways  
    SpiceJet · Vistara · GoAir  
    Multiple Carriers · Air Asia  
    """)
    st.divider()
    st.caption("© 2025 Flight Price Intelligence | ML Project")

# ── Load model artifacts ──────────────────────────────────────────────────────
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle, os

@st.cache_resource
def load_model():
    """Load pickled model if available, else return None."""
    try:
        model  = pickle.load(open('flight_model.pkl',  'rb'))
        scaler = pickle.load(open('flight_scaler.pkl', 'rb'))
        le_map = pickle.load(open('flight_le.pkl',     'rb'))
        return model, scaler, le_map
    except FileNotFoundError:
        return None, None, None

model, scaler, le_map = load_model()

# ── Static reference data ─────────────────────────────────────────────────────
AIRLINES     = ["IndiGo","Air India","Jet Airways","SpiceJet","Vistara",
                "GoAir","Multiple carriers","Air Asia","Jet Airways Business","Trujet"]
SOURCES      = ["Banglore","Kolkata","Delhi","Chennai","Mumbai"]
DESTINATIONS = ["New Delhi","Banglore","Cochin","Kolkata","Delhi","Hyderabad"]
STOPS        = ["non-stop","1 stop","2 stops","3 stops","4 stops"]
ADD_INFO     = ["No info","In-flight meal not included","No check-in baggage included",
                "1 Short layover","1 Long layover","Change airports",
                "Business class","Red-eye flight","2 Long layover"]

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>✈️ Flight Price Predictor</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='subtitle'>Select your journey details and get an instant AI-powered price estimate</p>",
    unsafe_allow_html=True
)
st.divider()

# ── Input Form ────────────────────────────────────────────────────────────────
st.markdown("<div class='section-badge'>🛫 Journey Details</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='form-card'>", unsafe_allow_html=True)
    airline      = st.selectbox("✈️  Airline",          AIRLINES)
    source       = st.selectbox("🛫  Source City",       SOURCES)
    destination  = st.selectbox("🛬  Destination City",  DESTINATIONS)
    total_stops  = st.selectbox("🔁  Total Stops",       STOPS)
    additional   = st.selectbox("ℹ️  Additional Info",   ADD_INFO)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='form-card'>", unsafe_allow_html=True)
    journey_day   = st.number_input("📅  Journey Day",      min_value=1,  max_value=31, value=15, step=1)
    journey_month = st.number_input("🗓️  Journey Month",    min_value=1,  max_value=12, value=6,  step=1)
    dep_hour      = st.slider("🕐  Departure Hour",         0, 23, 8)
    dep_min       = st.slider("🕐  Departure Minute",       0, 59, 0, step=5)
    arrival_hour  = st.slider("🕑  Arrival Hour",           0, 23, 11)
    arrival_min   = st.slider("🕑  Arrival Minute",         0, 59, 30, step=5)
    duration_mins = st.number_input("⏱️  Duration (minutes)", min_value=30, max_value=1440, value=150, step=15)
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# ── Route preview ─────────────────────────────────────────────────────────────
route_html = (
    f"<div style='text-align:center;margin-bottom:1rem;'>"
    f"<span class='route-pill'>🛫 {source}</span>"
    f"<span style='color:#38bdf8;font-size:1.4rem;margin:0 0.5rem;'>→</span>"
    f"<span class='route-pill'>🛬 {destination}</span>"
    f"&nbsp;&nbsp;<span class='route-pill'>⏱️ {duration_mins} min</span>"
    f"&nbsp;&nbsp;<span class='route-pill'>🔁 {total_stops}</span>"
    f"</div>"
)
st.markdown(route_html, unsafe_allow_html=True)

# ── Predict button ────────────────────────────────────────────────────────────
if st.button("🔍  PREDICT FLIGHT PRICE", use_container_width=True):

    # ── Encode categoricals (simple label map) ────────────────────────────
    airline_map = {a: i for i, a in enumerate(AIRLINES)}
    source_map  = {s: i for i, s in enumerate(SOURCES)}
    dest_map    = {d: i for i, d in enumerate(DESTINATIONS)}
    stops_map   = {"non-stop":0,"1 stop":1,"2 stops":2,"3 stops":3,"4 stops":4}
    add_map     = {a: i for i, a in enumerate(ADD_INFO)}

    airline_enc = airline_map.get(airline, 0)
    source_enc  = source_map.get(source,  0)
    dest_enc    = dest_map.get(destination, 0)
    stops_enc   = stops_map.get(total_stops, 0)
    add_enc     = add_map.get(additional, 0)

    features = np.array([[
        airline_enc, source_enc, dest_enc, stops_enc, add_enc,
        journey_day, journey_month,
        dep_hour, dep_min,
        arrival_hour, arrival_min,
        duration_mins
    ]])

    # ── Predict (use real model if available, else heuristic demo) ────────
    if model is not None:
        try:
            feat_scaled = scaler.transform(features)
            price = model.predict(feat_scaled)[0]
        except Exception:
            price = None
    else:
        price = None

    if price is None:
        # Demo heuristic so the UI always shows something meaningful
        base         = 3500
        airline_bump = [0,2500,3000,500,4000,800,1500,600,12000,1200][airline_enc]
        stop_bump    = stops_enc * 900
        duration_bump= duration_mins * 4.2
        month_bump   = 1200 if journey_month in [5,6,10,11,12] else 0
        price = base + airline_bump + stop_bump + duration_bump + month_bump
        is_demo = True
    else:
        is_demo = False

    st.divider()
    st.markdown("<div class='section-badge'>💰 Prediction Result</div>", unsafe_allow_html=True)

    # ── Result card colour based on price tier ────────────────────────────
    if price < 5000:
        card_cls, txt_cls, tier, emoji = "result-low",  "low-text",  "Budget",    "🟢"
    elif price < 12000:
        card_cls, txt_cls, tier, emoji = "result-mid",  "mid-text",  "Mid-Range", "🟡"
    else:
        card_cls, txt_cls, tier, emoji = "result-high", "high-text", "Premium",   "🔴"

    demo_note = "<p style='color:#94a3b8;font-size:0.78rem;margin:0.4rem 0 0;'>⚠️ Demo estimate — load your trained model for real predictions.</p>" if is_demo else ""

    st.markdown(f"""
    <div class='{card_cls}'>
        <p class='result-text {txt_cls}'>{emoji} &nbsp; ₹{price:,.0f}</p>
        <p style='color:#94a3b8;margin:0.4rem 0 0;font-size:1rem;'>
            Estimated ticket price &nbsp;·&nbsp; {tier} class
        </p>
        {demo_note}
    </div>
    """, unsafe_allow_html=True)

    if tier == "Budget":
        st.balloons()

    # ── Metrics row ───────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💰 Predicted Price",    f"₹{price:,.0f}")
    m2.metric("⏱️ Duration",           f"{duration_mins} min")
    m3.metric("🔁 Stops",              total_stops)
    m4.metric("📅 Travel Date",        f"{journey_day:02d}/{journey_month:02d}")

    # ── Price Scale with white label and visible % ────────────────────────
    budget_pct = min(int((price / 20000) * 100), 100)
    st.markdown(
        f"""
        <div class='price-scale-label'>
            <span>📊 Price Scale <span style='color:#94a3b8;font-size:0.82rem;'>(relative to ₹20,000 max)</span></span>
            <span class='price-scale-pct'>{budget_pct}%</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.progress(budget_pct)

    # ── Summary table ─────────────────────────────────────────────────────
    st.divider()
    st.markdown("<div class='section-badge'>📝 Input Summary</div>", unsafe_allow_html=True)

    summary_df = pd.DataFrame({
        "Field": [
            "Airline","Source","Destination","Total Stops","Additional Info",
            "Journey Day","Journey Month",
            "Departure Time","Arrival Time","Duration",
        ],
        "Value": [
            airline, source, destination, total_stops, additional,
            str(journey_day), str(journey_month),
            f"{dep_hour:02d}:{dep_min:02d}",
            f"{arrival_hour:02d}:{arrival_min:02d}",
            f"{duration_mins} minutes",
        ]
    })
    st.table(summary_df)
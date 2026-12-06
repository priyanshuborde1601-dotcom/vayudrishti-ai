import io
import random
import joblib
import pandas as pd
import requests
import streamlit as st

st.set_page_config(
    page_title="VayuDrishti AI | Future AQI Intelligence",
    page_icon="🍃",
    layout="wide",
)

TEAM_MEMBERS = [
    "Priyanshu Sanjay Borde (Lead Developer & ML/DL Architect)",
    "Tanvi S Wadhekar (Data Engineering & Validation)",
    "Vaishnavi N Bhagat (Environmental Analytics & Testing)",
    "Tanmay R Ravate (Documentation & Field Coordination)",
]
PROJECT_GUIDE = "Dr. Sushant Waghmare, Department of Civil Engineering"
INSTITUTION_NAME = "D.Y. Patil College Of Engineering, Akurdi, Pune"

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap');

    .hero-banner {
        background: radial-gradient(circle at top right, #1f6f5b 0%, #0d3b33 45%, #071e22 100%);
        border: 1px solid rgba(72, 207, 173, 0.35);
        padding: 2.2rem 2.4rem;
        border-radius: 18px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    .brand-badge {
        display: inline-block;
        background: rgba(56, 239, 125, 0.14);
        border: 1px solid rgba(56, 239, 125, 0.45);
        color: #6ee7b7;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        padding: 0.32rem 0.85rem;
        border-radius: 999px;
        margin-bottom: 0.75rem;
    }
    .brand-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.85rem;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin: 0 0 0.35rem 0;
        background: linear-gradient(90deg, #ffffff 0%, #a7f3d0 55%, #34d399 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.15;
    }
    .brand-subtitle {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: #d1fae5;
        font-size: 1.08rem;
        font-weight: 400;
        margin: 0;
        opacity: 0.92;
    }
    .eco-card {
        border-radius: 14px;
        padding: 1.25rem;
        color: white;
        min-height: 165px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 14px rgba(0,0,0,0.22);
        border: 1px solid rgba(255,255,255,0.12);
    }
    .quote-box {
        background-color: #0d2622;
        border-left: 5px solid #34d399;
        padding: 0.95rem 1.25rem;
        border-radius: 10px;
        color: #d1fae5;
        font-style: italic;
        margin: 1.2rem 0 1.5rem 0;
    }
    .stat-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        height: 100%;
    }
    .stat-label {
        color: #8b949e;
        font-size: 0.88rem;
        margin-bottom: 0.3rem;
    }
    .stat-value {
        color: #ffffff;
        font-size: 1.55rem;
        font-weight: 700;
        line-height: 1.25;
        word-wrap: break-word;
    }
    .credits-card {
        background: linear-gradient(145deg, #121820 0%, #162220 100%);
        border: 1px solid #2ea043;
        padding: 1.6rem;
        border-radius: 14px;
        margin-top: 2.2rem;
        color: #e6edf3;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-banner">
        <div class="brand-badge">🍃 Global Atmospheric Foresight &amp; Eco-Intelligence</div>
        <div class="brand-title">VayuDrishti AI</div>
        <p class="brand-subtitle">Next-Generation Global City Future AQI Forecasting, Health Shield &amp; Urban Green Action Engine</p>
    </div>
    """,
    unsafe_allow_html=True,
)

ECO_VISUAL_POOL = [
    (
        "linear-gradient(135deg, #134e5e 0%, #71b280 100%)",
        "🌳",
        "Urban Forest Canopy",
        "Native trees like Banyan, Peepal & Neem act as natural bio-filters trapping PM2.5 and PM10.",
    ),
    (
        "linear-gradient(135deg, #1d4350 0%, #a43931 100%)",
        "🏭",
        "Emission Surveillance",
        "Real-time tracking of NO2, SO2, and CO prevents industrial and vehicular pollution spikes.",
    ),
    (
        "linear-gradient(135deg, #0f2027 0%, #2c5364 100%)",
        "🌬️",
        "Clean Air Foresight",
        "Early AI forecasting empowers communities and planners to deploy green measures proactively.",
    ),
    (
        "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
        "🌱",
        "One Citizen, One Tree",
        "A single mature tree absorbs ~22 kg of CO2 annually and cools urban heat islands.",
    ),
    (
        "linear-gradient(135deg, #2b5876 0%, #4e4376 100%)",
        "🩺",
        "Public Health Shield",
        "Timely AQI alerts protect children, senior citizens, and respiratory patients from smog exposure.",
    ),
    (
        "linear-gradient(135deg, #1e3c72 0%, #2a5298 100%)",
        "🌍",
        "Sustainable Future",
        "Data-driven environmental intelligence for cleaner neighborhoods, green corridors, and zero waste burning.",
    ),
]

selected_cards = random.sample(ECO_VISUAL_POOL, 3)
vis_cols = st.columns(3)
for col, (bg_grad, icon, card_title, card_desc) in zip(vis_cols, selected_cards):
    with col:
        st.markdown(
            f"""
            <div class="eco-card" style="background: {bg_grad};">
                <div style="font-size: 2.2rem;">{icon}</div>
                <div>
                    <h4 style="margin: 0.3rem 0; color: white;">{card_title}</h4>
                    <p style="margin: 0; font-size: 0.9rem; color: #f0f8ff;">{card_desc}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

quotes = [
    "What we are doing to the forests of the world is but a mirror reflection of what we are doing to ourselves. — Mahatma Gandhi",
    "A single mature tree can absorb up to 22 kg of carbon dioxide per year and trap harmful particulate matter. Save Trees, Breathe Clean.",
    "Clean air is not a privilege—it is a fundamental right. Every tree planted today is a breath of life for tomorrow.",
    "He who plants a tree plants a hope. Together for a greener, cleaner tomorrow.",
]
st.markdown(
    f'<div class="quote-box">🌍 <b>Green Thought of the Moment:</b> "{random.choice(quotes)}"</div>',
    unsafe_allow_html=True,
)

MODEL_FILE = "CPCB_Pune_RF_AQI_Model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)


try:
    model = load_model()
except Exception:
    st.error(f"Could not load '{MODEL_FILE}'. Make sure it is in the same folder as app.py.")
    st.stop()


def classify_aqi(aqi):
    if aqi <= 50:
        return "Good (0–50)"
    elif aqi <= 100:
        return "Satisfactory (51–100)"
    elif aqi <= 200:
        return "Moderate (101–200)"
    elif aqi <= 300:
        return "Poor (201–300)"
    elif aqi <= 400:
        return "Very Poor (301–400)"
    else:
        return "Severe (401+)"


def get_health_and_eco_advisory(avg_aqi):
    if avg_aqi <= 50:
        return (
            "success",
            "🟢 GOOD AIR QUALITY — Minimal Health Impact",
            "• Ideal conditions for outdoor exercise, walking, and cycling.\n"
            "• **Eco Action:** Continue planting native species (Neem, Banyan, Peepal) to maintain green canopies.",
        )
    elif avg_aqi <= 100:
        return (
            "info",
            "🟡 SATISFACTORY AIR QUALITY — Minor Discomfort to Sensitive People",
            "• Unusually sensitive individuals (asthma/allergies) should limit prolonged heavy exertion.\n"
            "• **Eco Action:** Prefer public transport/EVs and water roadside saplings to trap settling dust.",
        )
    elif avg_aqi <= 200:
        return (
            "warning",
            "🟠 MODERATE AIR QUALITY — Breathing Discomfort on Prolonged Exposure",
            "• People with lung/heart disease, children, and older adults should reduce prolonged outdoor exertion.\n"
            "• **Green Action:** Suppress road dust with water misting, avoid open waste burning, and expand urban green belts.",
        )
    elif avg_aqi <= 300:
        return (
            "warning",
            "🔴 POOR AIR QUALITY — Health Alert for All Residents",
            "• Wear an **N95 mask** outdoors; avoid morning/evening jogging near heavy traffic corridors.\n"
            "• **Mitigation Action:** Enforce construction dust barriers, regulate diesel emissions, and deploy water mist cannons.",
        )
    else:
        return (
            "error",
            "🚨 VERY POOR / SEVERE AIR QUALITY — Emergency Health Warning",
            "• Stay indoors with windows closed; use HEPA air purifiers; strictly wear N95 masks if stepping out.\n"
            "• **Emergency Action:** Halt non-essential construction, restrict heavy commercial vehicles, and issue public health alerts.",
        )


def fetch_global_city_forecast(city_query, forecast_days=5):
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_resp = requests.get(
        geo_url,
        params={"name": city_query, "count": 1, "language": "en", "format": "json"},
        timeout=12,
    ).json()

    if not geo_resp.get("results"):
        return None, None

    loc = geo_resp["results"][0]
    lat = loc["latitude"]
    lon = loc["longitude"]
    full_name = f"{loc.get('name', city_query)}, {loc.get('admin1', '')} ({loc.get('country', '')})".replace(",  (", " (")

    aq_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    aq_resp = requests.get(
        aq_url,
        params={
            "latitude": lat,
            "longitude": lon,
            "hourly": "pm2_5,pm10,sulphur_dioxide,carbon_monoxide,ozone,nitrogen_dioxide",
            "forecast_days": forecast_days,
            "timezone": "auto",
        },
        timeout=12,
    ).json()

    wx_url = "https://api.open-meteo.com/v1/forecast"
    wx_resp = requests.get(
        wx_url,
        params={
            "latitude": lat,
            "longitude": lon,
            "hourly": "precipitation,temperature_2m,relative_humidity_2m,surface_pressure",
            "forecast_days": forecast_days,
            "timezone": "auto",
        },
        timeout=12,
    ).json()

    aq_hourly = pd.DataFrame(aq_resp["hourly"])
    wx_hourly = pd.DataFrame(wx_resp["hourly"])
    merged = pd.merge(aq_hourly, wx_hourly, on="time", how="inner")
    merged["Date"] = pd.to_datetime(merged["time"]).dt.date

    # Aggregate hourly satellite/station data into daily averages matching our ML training schema
    # Note: Training dataset uses Kelvin for Temperature (~294K) and Pascals for Pressure (~93500 Pa)
    daily = (
        merged.groupby("Date", as_index=False)
        .agg(
            {
                "pm2_5": "mean",
                "pm10": "mean",
                "sulphur_dioxide": "mean",
                "carbon_monoxide": "mean",
                "ozone": "mean",
                "nitrogen_dioxide": "mean",
                "precipitation": "sum",
                "temperature_2m": "mean",
                "relative_humidity_2m": "mean",
                "surface_pressure": "mean",
            }
        )
        .rename(
            columns={
                "pm2_5": "PM2.5",
                "pm10": "PM10",
                "sulphur_dioxide": "SO2",
                "carbon_monoxide": "CO",
                "ozone": "O3",
                "nitrogen_dioxide": "NO2",
                "precipitation": "Precipitation",
                "temperature_2m": "Temperature",
                "relative_humidity_2m": "Humidity",
                "surface_pressure": "Pressure",
            }
        )
    )

    daily["Temperature"] = (daily["Temperature"] + 273.15).round(2)
    daily["Pressure"] = (daily["Pressure"] * 100.0).round(2)
    daily["Latitude"] = lat
    daily["Longitude"] = lon

    numeric_cols = [
        "PM2.5",
        "PM10",
        "SO2",
        "CO",
        "O3",
        "NO2",
        "Precipitation",
        "Temperature",
        "Humidity",
        "Pressure",
    ]
    for c in numeric_cols:
        daily[c] = daily[c].round(2)

    meta = {"name": full_name, "lat": lat, "lon": lon}
    return daily, meta


def render_dashboard(df, location_title, file_prefix):
    features = [
        "PM2.5",
        "PM10",
        "SO2",
        "CO",
        "O3",
        "NO2",
        "Precipitation",
        "Temperature",
        "Humidity",
        "Pressure",
        "Latitude",
        "Longitude",
    ]

    for col in features:
        if col not in df.columns:
            df[col] = None
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Predicted_AQI"] = model.predict(df[features]).round(2)
    df["AQI_Health_Category"] = df["Predicted_AQI"].apply(classify_aqi)

    st.success(
        f"✅ **VayuDrishti AI** generated predictions for **{location_title}** "
        f"(Lat: `{df['Latitude'].iloc[0]:.4f}`, Lon: `{df['Longitude'].iloc[0]:.4f}`) across **{len(df)} days**!"
    )

    avg_aqi = df["Predicted_AQI"].mean()
    max_aqi = df["Predicted_AQI"].max()
    min_aqi = df["Predicted_AQI"].min()
    dom_cat = df["AQI_Health_Category"].mode()[0]

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Average Predicted AQI</div><div class="stat-value">{avg_aqi:.1f}</div></div>',
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Peak AQI Forecasted</div><div class="stat-value">{max_aqi:.1f}</div></div>',
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Lowest AQI Forecasted</div><div class="stat-value">{min_aqi:.1f}</div></div>',
            unsafe_allow_html=True,
        )
    with m4:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Dominant Health Category</div><div class="stat-value" style="font-size:1.3rem;">{dom_cat}</div></div>',
            unsafe_allow_html=True,
        )

    st.write("")

    level, title, advice = get_health_and_eco_advisory(avg_aqi)
    st.subheader("🩺 Public Health Precautions & Green Action Advisory")
    if level == "success":
        st.success(f"**{title}**\n\n{advice}")
    elif level == "info":
        st.info(f"**{title}**\n\n{advice}")
    elif level == "warning":
        st.warning(f"**{title}**\n\n{advice}")
    else:
        st.error(f"**{title}**\n\n{advice}")

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.subheader("📈 Future AQI Trend Over Time")
        if "Date" in df.columns:
            st.line_chart(df.set_index("Date")[["Predicted_AQI"]])
        else:
            st.line_chart(df[["Predicted_AQI"]])

    with chart_col2:
        st.subheader("📊 Air Quality Category Breakdown")
        cat_counts = df["AQI_Health_Category"].value_counts()
        st.bar_chart(cat_counts)

    st.subheader(f"📋 Forecast & Sensor Parameter Report — {location_title}")
    st.dataframe(df, use_container_width=True)

    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)

    st.download_button(
        label="⬇️ Download VayuDrishti AI Forecast Report (.xlsx)",
        data=buffer.getvalue(),
        file_name=f"VayuDrishti_AI_{file_prefix}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


# ==============================================================================
# SIDEBAR: SCALE & INNOVATOR CREDITS
# ==============================================================================
st.sidebar.markdown("### 🍃 VayuDrishti AI")
st.sidebar.caption("Global Future Air Quality Foresight Engine")
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Standard AQI Scale")
st.sidebar.markdown(
    """
- **0 – 50:** 🟢 Good
- **51 – 100:** 🟡 Satisfactory
- **101 – 200:** 🟠 Moderate
- **201 – 300:** 🔴 Poor
- **301 – 400:** 🟣 Very Poor
- **401+:** ⚫ Severe
"""
)

st.sidebar.markdown("---")
st.sidebar.subheader("🏆 Invented & Developed By")
for member in TEAM_MEMBERS:
    st.sidebar.markdown(f"- **{member}**")
st.sidebar.markdown(f"**🎓 Guided By:** {PROJECT_GUIDE}")
st.sidebar.markdown(f"**🏛️ Institution:** {INSTITUTION_NAME}")

# ==============================================================================
# DUAL-MODE INTERFACE: LIVE GLOBAL CITY FORECAST vs. EXCEL UPLOAD
# ==============================================================================
tab1, tab2 = st.tabs(["🌍 Live Global City Forecast (Auto-Fetch)", "📂 Upload Station Excel (.xlsx)"])

with tab1:
    st.subheader("🌍 Predict Future AQI for Any City Worldwide")
    st.markdown(
        "Type any city name (e.g., **Pune**, **Buldhana**, **Mumbai**, **New Delhi**, **Tokyo**, **London**, **New York**). "
        "**VayuDrishti AI** automatically fetches verified map coordinates, live atmospheric pollutants (`PM2.5`, `PM10`, `NO2`, `SO2`, `CO`, `O3`), "
        "and meteorological parameters to forecast Future AQI."
    )

    search_col1, search_col2, search_col3 = st.columns([2.5, 1, 1])
    with search_col1:
        city_input = st.text_input("Enter City Name", value="Pune", placeholder="e.g. Pune, Mumbai, Tokyo, London...")
    with search_col2:
        days_input = st.selectbox("Forecast Horizon", options=[3, 5, 7], index=1, format_func=lambda d: f"{d} Days")
    with search_col3:
        st.write("")
        st.write("")
        fetch_btn = st.button("🚀 Fetch & Predict AQI", type="primary", use_container_width=True)

    if fetch_btn or city_input:
        if city_input.strip():
            with st.spinner(f"🛰️ Connecting to global atmospheric & weather satellites for '{city_input}'..."):
                try:
                    live_df, meta = fetch_global_city_forecast(city_input.strip(), forecast_days=days_input)
                    if live_df is None:
                        st.warning(f"Could not find coordinates for '{city_input}'. Try checking the spelling or adding the country name.")
                    else:
                        # Display interactive map pin of the detected city!
                        st.map(pd.DataFrame({"lat": [meta["lat"]], "lon": [meta["lon"]]}), zoom=10)
                        clean_city_slug = city_input.strip().replace(" ", "_")
                        render_dashboard(live_df, meta["name"], f"{clean_city_slug}_{days_input}Day_Forecast")
                except Exception as e:
                    st.error(f"Network or API error while fetching live city data: {e}")

with tab2:
    st.subheader("📂 Upload Custom Station Sensor Excel (.xlsx)")
    col_a, col_b, col_c = st.columns([2, 1, 1])
    with col_a:
        custom_station = st.text_input("Custom Station / City Name", value="Pune (Panchwati, Pashan)")
    with col_b:
        custom_lat = st.number_input("Latitude", value=18.5416, format="%.6f")
    with col_c:
        custom_lon = st.number_input("Longitude", value=73.8064, format="%.6f")

    override_coords = st.checkbox(
        "Override Excel Coordinates with Custom Latitude & Longitude above",
        value=False,
    )

    uploaded_file = st.file_uploader(
        "Upload any station's sensor Excel file (.xlsx)",
        type=["xlsx"],
    )

    if uploaded_file is not None:
        df_up = pd.read_excel(uploaded_file)
        df_up.columns = [str(c).strip() for c in df_up.columns]
        df_up = df_up.rename(columns={"SO2 ug/m3": "SO2", "NO2 ug/m3": "NO2"})

        if override_coords or "Latitude" not in df_up.columns:
            df_up["Latitude"] = custom_lat
        if override_coords or "Longitude" not in df_up.columns:
            df_up["Longitude"] = custom_lon

        render_dashboard(df_up, custom_station, uploaded_file.name.replace(".xlsx", ""))

# ==============================================================================
# FOOTER CREDITS
# ==============================================================================
team_html = "".join([f"<li><b>{member}</b></li>" for member in TEAM_MEMBERS])
st.markdown(
    f"""
    <div class="credits-card">
        <h3>🏅 Project Innovation & Research Credits</h3>
        <p><b>VayuDrishti AI</b> — a Global Future AQI Prediction &amp; Environmental Advisory System — was conceptualized, engineered, and validated by our research team to enable proactive air quality forecasting and sustainable urban planning.</p>
        <ul>{team_html}</ul>
        <p><b>🎓 Under the Esteemed Guidance of:</b> {PROJECT_GUIDE}<br>
        <b>🏛️ Institution:</b> {INSTITUTION_NAME}<br>
        <b>🌱 Mission:</b> <i>"Save Trees, Curb Emissions, and Safeguard Clean Air for Future Generations."</i></p>
    </div>
    """,
    unsafe_allow_html=True,
)

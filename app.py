import streamlit as st
import pandas as pd
import numpy as np
import joblib
import requests
import random
from io import BytesIO

# ---------------------------------------------------------
# 1. PAGE CONFIGURATION & BRANDING (VayuPragya AI)
# ---------------------------------------------------------
st.set_page_config(
    page_title="VayuPragya AI | Global Atmospheric Foresight & AQI Engine",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# 2. CUSTOM CSS STYLING (Eco-Glassmorphism & Mobile Friendly)
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    .hero-banner {
        background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #0f766e 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: #ffffff;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px rgba(6, 78, 59, 0.25);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        margin-bottom: 0.75rem;
        color: #a7f3d0;
    }
    .hero-title {
        font-size: 2.35rem;
        font-weight: 800;
        margin: 0 0 0.4rem 0;
        line-height: 1.15;
    }
    .hero-sub {
        font-size: 1.02rem;
        color: #d1fae5;
        margin: 0;
    }
    .eco-card {
        background: linear-gradient(145deg, #1e293b, #0f172a);
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 1.2rem;
        color: #f8fafc;
        height: 100%;
    }
    .eco-card-green {
        background: linear-gradient(145deg, #065f46, #047857);
        border: 1px solid #10b981;
        border-radius: 14px;
        padding: 1.2rem;
        color: #ffffff;
        height: 100%;
    }
    .quote-box {
        background: rgba(16, 185, 129, 0.12);
        border-left: 4px solid #10b981;
        padding: 0.95rem 1.2rem;
        border-radius: 10px;
        margin: 1rem 0 1.4rem 0;
        font-style: italic;
        color: #a7f3d0;
    }
    .legend-bar {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-top: 0.8rem;
        margin-bottom: 1.2rem;
    }
    .legend-pill {
        padding: 0.4rem 0.85rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        color: #ffffff;
        display: inline-block;
    }
    .day-card {
        border-radius: 12px;
        padding: 0.9rem 1rem;
        color: #ffffff;
        margin-bottom: 0.6rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 3. LOAD TRAINED RANDOM FOREST MODEL
# ---------------------------------------------------------
@st.cache_resource
def load_rf_model():
    try:
        return joblib.load("CPCB_Pune_RF_AQI_Model.pkl")
    except Exception as e:
        st.error(f"Error loading model file 'CPCB_Pune_RF_AQI_Model.pkl': {e}")
        return None

model = load_rf_model()

# ---------------------------------------------------------
# 4. HELPER FUNCTIONS: AQI CATEGORIES, HEALTH SHIELD & APIS
# ---------------------------------------------------------
def get_aqi_category(aqi):
    if aqi <= 50:
        return "Good", "🟢 Good", "#059669", "#ecfdf5", "Air quality is satisfactory and poses little or no health risk. Great time for outdoor activities and plantation drives!"
    elif aqi <= 100:
        return "Satisfactory", "🟡 Satisfactory", "#65a30d", "#f7fee7", "Air quality is acceptable. Unusually sensitive individuals should consider limiting prolonged outdoor exertion."
    elif aqi <= 200:
        return "Moderate", "🟠 Moderate", "#d97706", "#fffbeb", "Breathing discomfort possible for people with asthma, lung, or heart conditions. Prefer public transit or carpooling."
    elif aqi <= 300:
        return "Poor", "🔴 Poor", "#ea580c", "#fff7ed", "Breathing discomfort on prolonged exposure. Wear an N95 mask outdoors and avoid heavy morning/evening traffic corridors."
    elif aqi <= 400:
        return "Very Poor", "🟣 Very Poor", "#dc2626", "#fef2f2", "Respiratory illness risk on prolonged exposure. Keep windows closed, use indoor air purifiers, and wear N95 masks."
    else:
        return "Severe", "⚫ Severe (Dangerous)", "#7f1d1d", "#fef2f2", "Health emergency warning: affects healthy people and seriously impacts those with respiratory/cardiac diseases. Stay indoors."

def style_category_cell(val):
    if "Good" in str(val):
        return "background-color: #059669; color: white; font-weight: bold;"
    elif "Satisfactory" in str(val):
        return "background-color: #65a30d; color: white; font-weight: bold;"
    elif "Moderate" in str(val):
        return "background-color: #d97706; color: white; font-weight: bold;"
    elif "Poor" in str(val) and "Very" not in str(val):
        return "background-color: #ea580c; color: white; font-weight: bold;"
    elif "Very Poor" in str(val):
        return "background-color: #dc2626; color: white; font-weight: bold;"
    elif "Severe" in str(val):
        return "background-color: #7f1d1d; color: white; font-weight: bold;"
    return ""

def render_aqi_legend_banner():
    st.markdown("""
    <div style="background: rgba(15, 23, 42, 0.75); border: 1px solid #334155; border-radius: 14px; padding: 1rem 1.2rem; margin: 1.2rem 0;">
        <div style="font-weight: 700; font-size: 0.95rem; color: #f8fafc; margin-bottom: 0.55rem;">
            🚦 CPCB Standard AQI Health & Severity Indicator Scale
        </div>
        <div class="legend-bar">
            <span class="legend-pill" style="background:#059669;">🟢 0–50: Good (Safe)</span>
            <span class="legend-pill" style="background:#65a30d;">🟡 51–100: Satisfactory</span>
            <span class="legend-pill" style="background:#d97706;">🟠 101–200: Moderate</span>
            <span class="legend-pill" style="background:#ea580c;">🔴 201–300: Poor</span>
            <span class="legend-pill" style="background:#dc2626;">🟣 301–400: Very Poor</span>
            <span class="legend-pill" style="background:#7f1d1d;">⚫ 401+: Severe (Dangerous)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

@st.cache_data(ttl=1800)
def fetch_city_coordinates(city_name):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city_name, "count": 1, "language": "en", "format": "json"}
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    if not data.get("results"):
        return None
    top = data["results"][0]
    return {
        "name": top.get("name", city_name),
        "admin1": top.get("admin1", ""),
        "country": top.get("country", ""),
        "lat": top["latitude"],
        "lon": top["longitude"]
    }

@st.cache_data(ttl=1800)
def fetch_global_forecast(lat, lon, forecast_days=5):
    aq_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    aq_params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone",
        "forecast_days": forecast_days,
        "timezone": "auto"
    }
    wx_url = "https://api.open-meteo.com/v1/forecast"
    wx_params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,surface_pressure",
        "forecast_days": forecast_days,
        "timezone": "auto"
    }

    aq_resp = requests.get(aq_url, params=aq_params, timeout=15)
    aq_resp.raise_for_status()
    aq_hourly = aq_resp.json()["hourly"]

    wx_resp = requests.get(wx_url, params=wx_params, timeout=15)
    wx_resp.raise_for_status()
    wx_hourly = wx_resp.json()["hourly"]

    df_aq = pd.DataFrame(aq_hourly)
    df_wx = pd.DataFrame(wx_hourly)
    df = pd.merge(df_aq, df_wx, on="time", how="inner")
    df["Date"] = pd.to_datetime(df["time"]).dt.date

    df["CO_mg"] = df["carbon_monoxide"] / 1000.0
    df["Pressure_mmHg"] = df["surface_pressure"] * 0.750062

    daily = df.groupby("Date", as_index=False).agg({
        "pm2_5": "mean",
        "pm10": "mean",
        "sulphur_dioxide": "mean",
        "CO_mg": "mean",
        "ozone": "mean",
        "nitrogen_dioxide": "mean",
        "precipitation": "sum",
        "temperature_2m": "mean",
        "relative_humidity_2m": "mean",
        "Pressure_mmHg": "mean"
    })

    daily.rename(columns={
        "pm2_5": "PM2.5",
        "pm10": "PM10",
        "sulphur_dioxide": "SO2",
        "CO_mg": "CO",
        "ozone": "O3",
        "nitrogen_dioxide": "NO2",
        "precipitation": "Precipitation",
        "temperature_2m": "Temperature",
        "relative_humidity_2m": "Humidity",
        "Pressure_mmHg": "Pressure"
    }, inplace=True)

    daily["Latitude"] = lat
    daily["Longitude"] = lon
    return daily

def build_feature_matrix(df_input, trained_model):
    default_features = [
        "PM2.5", "PM10", "SO2", "CO", "O3", "NO2",
        "Precipitation", "Temperature", "Humidity", "Pressure",
        "Latitude", "Longitude"
    ]
    if hasattr(trained_model, "feature_names_in_"):
        expected_cols = list(trained_model.feature_names_in_)
    else:
        expected_cols = default_features

    X = pd.DataFrame(index=df_input.index)
    col_map_lower = {c.lower().strip(): c for c in df_input.columns}

    aliases = {
        "pm2.5": ["pm2.5", "pm2_5", "pm25"],
        "pm10": ["pm10", "pm_10"],
        "so2": ["so2", "sulphur_dioxide", "sulfur_dioxide"],
        "co": ["co", "carbon_monoxide"],
        "o3": ["o3", "ozone"],
        "no2": ["no2", "nitrogen_dioxide"],
        "precipitation": ["precipitation", "rainfall", "rain", "precip"],
        "temperature": ["temperature", "temp", "temperature_2m", "at"],
        "humidity": ["humidity", "rh", "relative_humidity", "relative_humidity_2m"],
        "pressure": ["pressure", "bp", "bar_pressure", "surface_pressure"],
        "latitude": ["latitude", "lat"],
        "longitude": ["longitude", "lon", "lng"]
    }

    for col in expected_cols:
        key = col.lower().strip()
        matched = None
        if key in col_map_lower:
            matched = col_map_lower[key]
        else:
            for _, alt_list in aliases.items():
                if key in alt_list:
                    for alt in alt_list:
                        if alt in col_map_lower:
                            matched = col_map_lower[alt]
                            break
        if matched is not None:
            X[col] = pd.to_numeric(df_input[matched], errors="coerce").fillna(0.0)
        else:
            X[col] = 0.0
    return X

def to_excel_bytes(df_export):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df_export.to_excel(writer, index=False, sheet_name="VayuPragya_Forecast")
    return output.getvalue()

# ---------------------------------------------------------
# 5. SIDEBAR: STANDARD AQI SCALE & TEAM CREDITS
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 🌿 VayuPragya AI")
    st.caption("Global Atmospheric Foresight & AQI Intelligence Engine")
    st.divider()

    st.markdown("### 📊 CPCB Standard AQI Scale")
    st.markdown("""
    - **0 – 50:** 🟢 Good
    - **51 – 100:** 🟡 Satisfactory
    - **101 – 200:** 🟠 Moderate
    - **201 – 300:** 🔴 Poor
    - **301 – 400:** 🟣 Very Poor
    - **401+:** ⚫ Severe (Dangerous)
    """)
    st.divider()

    st.markdown("### 🏆 Invented & Developed By")
    st.markdown("""
    - **Priyanshu Sanjay Borde** *(Lead Developer & ML/DL Architect)*
    - **Tanvi S Wadhekar** *(Data Engineering & Validation)*
    - **Vaishnavi N Bhagat** *(Environmental Modeling & Analytics)*
    - **Tanmay R Ravate** *(System Integration & Testing)*
    """)

    st.markdown("### 🎓 Project Guidance & Institution")
    st.markdown("""
    - **Guide:** Dr. Sushant Waghmare *(Department of Civil Engineering)*
    - **Institution:** D.Y. Patil College of Engineering, Akurdi, Pune
    """)

# ---------------------------------------------------------
# 6. HERO BANNER & GREEN ACTION CARDS
# ---------------------------------------------------------
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">🌿 GLOBAL ATMOSPHERIC FORESIGHT & ECO-INTELLIGENCE</div>
    <div class="hero-title">VayuPragya AI</div>
    <p class="hero-sub">Next-Generation Global City Future AQI Forecasting, Health Shield & Urban Green Action Engine</p>
</div>
""", unsafe_allow_html=True)

col_c1, col_c2, col_c3 = st.columns(3)
with col_c1:
    st.markdown("""
    <div class="eco-card">
        <h4>🏭 Emission Surveillance</h4>
        <p style="font-size:0.9rem; color:#cbd5e1;">Real-time tracking of NO₂, SO₂, and CO prevents industrial and vehicular pollution spikes.</p>
    </div>
    """, unsafe_allow_html=True)
with col_c2:
    st.markdown("""
    <div class="eco-card-green">
        <h4>🌱 One Citizen, One Tree</h4>
        <p style="font-size:0.9rem; color:#ecfdf5;">A single mature tree absorbs ~22 kg of CO₂ annually and cools urban heat islands.</p>
    </div>
    """, unsafe_allow_html=True)
with col_c3:
    st.markdown("""
    <div class="eco-card">
        <h4>🌳 Urban Forest Canopy</h4>
        <p style="font-size:0.9rem; color:#cbd5e1;">Native trees like Banyan, Peepal & Neem act as natural bio-filters trapping PM2.5 and PM10.</p>
    </div>
    """, unsafe_allow_html=True)

green_quotes = [
    "A single mature tree can absorb up to 22 kg of carbon dioxide per year and trap harmful particulate matter. Save Trees, Breathe Clean.",
    "Clean air is a fundamental right—every vehicle switched to public transit lowers urban PM2.5 and NO₂ concentrations.",
    "Planting native green buffers along highways reduces roadside particulate pollution by up to 40%."
]
st.markdown(f"""
<div class="quote-box">
    🌿 <strong>Green Thought of the Moment:</strong> "{random.choice(green_quotes)}"
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 7. MAIN WORKSPACE TABS
# ---------------------------------------------------------
tab_global, tab_excel = st.tabs([
    "🌍 Live Global City Forecast (Auto-Fetch)",
    "📂 Upload Station Excel (.xlsx)"
])

# === TAB 1: LIVE GLOBAL CITY FORECAST ===
with tab_global:
    st.subheader("🌍 Predict Future AQI for Any City Worldwide")
    st.caption("Powered by VayuPragya AI Random Forest Engine + Live Global Atmospheric & Weather APIs")

    g_col1, g_col2, g_col3 = st.columns([3, 1.5, 1.2])
    with g_col1:
        city_query = st.text_input("Enter City Name (e.g., Pune, Mumbai, Buldhana, Tokyo, London, New York)", value="Pune")
    with g_col2:
        horizon_days = st.selectbox("Forecast Horizon", options=[3, 5, 7], index=1, format_func=lambda d: f"{d}-Day Forecast")
    with g_col3:
        st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        run_global = st.button("🚀 Forecast Live AQI", use_container_width=True, type="primary")

    if run_global and model is not None:
        if not city_query.strip():
            st.warning("Please enter a valid city name.")
        else:
            with st.spinner(f"Fetching live satellite & atmospheric telemetry for '{city_query}'..."):
                try:
                    geo = fetch_city_coordinates(city_query.strip())
                    if geo is None:
                        st.error(f"Could not find coordinates for '{city_query}'. Try a nearby major city name.")
                    else:
                        df_forecast = fetch_global_forecast(geo["lat"], geo["lon"], forecast_days=horizon_days)
                        X_features = build_feature_matrix(df_forecast, model)
                        preds = model.predict(X_features)
                        df_forecast["Predicted_AQI"] = np.round(preds, 1)
                        df_forecast["Category"] = df_forecast["Predicted_AQI"].apply(lambda v: get_aqi_category(v)[1])

                        location_label = ", ".join([p for p in [geo["name"], geo["admin1"], geo["country"]] if p])
                        st.success(f"📍 **Target Location:** {location_label} (Lat: `{geo['lat']:.4f}`, Lon: `{geo['lon']:.4f}`)")

                        today_row = df_forecast.iloc[0]
                        today_aqi = today_row["Predicted_AQI"]
                        cat_name, cat_badge, cat_color, cat_bg, health_msg = get_aqi_category(today_aqi)

                        m1, m2, m3, m4 = st.columns(4)
                        m1.metric("Today's Predicted AQI", f"{today_aqi:.1f}", cat_badge)
                        m2.metric("PM2.5 (µg/m³)", f"{today_row['PM2.5']:.1f}")
                        m3.metric("PM10 (µg/m³)", f"{today_row['PM10']:.1f}")
                        m4.metric("Temp / Humidity", f"{today_row['Temperature']:.1f}°C / {today_row['Humidity']:.0f}%")

                        st.markdown(f"""
                        <div style="background:{cat_bg}; border-left:6px solid {cat_color}; padding:1rem 1.2rem; border-radius:10px; margin:1rem 0; color:#1e293b;">
                            <strong style="color:{cat_color}; font-size:1.08rem;">🛡️ VayuPragya Health Shield ({cat_badge} — AQI {today_aqi:.1f}):</strong><br/>
                            <span>{health_msg}</span>
                        </div>
                        """, unsafe_allow_html=True)

                        # Day-by-Day Color-Coded Status Cards
                        st.markdown("#### 📅 Day-by-Day Air Quality Status Cards")
                        day_cols = st.columns(len(df_forecast))
                        for idx, row in df_forecast.iterrows():
                            _, d_badge, d_color, _, _ = get_aqi_category(row["Predicted_AQI"])
                            with day_cols[idx]:
                                st.markdown(f"""
                                <div class="day-card" style="background:{d_color};">
                                    <div style="font-size:0.8rem; opacity:0.9;">{row['Date']}</div>
                                    <div style="font-size:1.45rem; font-weight:800; margin:0.15rem 0;">{row['Predicted_AQI']:.1f}</div>
                                    <div style="font-size:0.85rem; font-weight:700;">{d_badge}</div>
                                </div>
                                """, unsafe_allow_html=True)

                        # Full-Width Chart Section
                        st.markdown("#### 📈 Multi-Day Future AQI Trajectory")
                        chart_df = df_forecast[["Date", "Predicted_AQI"]].set_index("Date")
                        st.line_chart(chart_df, height=320)

                        # Full-Width Large Monitoring Map
                        st.markdown(f"#### 🗺️ Monitoring Station Map — {location_label}")
                        st.map(pd.DataFrame({"lat": [geo["lat"]], "lon": [geo["lon"]]}), zoom=10, height=420)

                        # Detailed Color-Coded Breakdown Table
                        st.markdown("#### 📋 Detailed Atmospheric & Predicted AQI Breakdown")
                        display_cols = [
                            "Date", "Predicted_AQI", "Category", "PM2.5", "PM10",
                            "NO2", "SO2", "CO", "O3", "Temperature", "Humidity", "Precipitation", "Pressure"
                        ]
                        df_display = df_forecast[display_cols].round(2)
                        styled_df = df_display.style.map(style_category_cell, subset=["Category"]).format({
                            "Predicted_AQI": "{:.1f}",
                            "PM2.5": "{:.2f}",
                            "PM10": "{:.2f}",
                            "NO2": "{:.2f}",
                            "SO2": "{:.2f}",
                            "CO": "{:.2f}",
                            "O3": "{:.2f}",
                            "Temperature": "{:.1f}",
                            "Humidity": "{:.0f}",
                            "Precipitation": "{:.1f}",
                            "Pressure": "{:.2f}"
                        })
                        st.dataframe(styled_df, use_container_width=True)

                        # Bottom AQI Severity Legend Banner
                        render_aqi_legend_banner()

                        excel_bytes = to_excel_bytes(df_display)
                        st.download_button(
                            label="📥 Download VayuPragya AI Forecast Report (.xlsx)",
                            data=excel_bytes,
                            file_name=f"VayuPragya_AI_{geo['name']}_Forecast.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )
                except Exception as exc:
                    st.error(f"Error fetching live data: {exc}")

# === TAB 2: STATION EXCEL UPLOAD ===
with tab_excel:
    st.subheader("📂 Station Excel Batch Prediction (.xlsx)")
    st.caption("Upload CPCB / monitoring station Excel files with pollutant & meteorological columns.")

    ex_c1, ex_c2, ex_c3 = st.columns(3)
    with ex_c1:
        station_name = st.text_input("Monitoring Station Name", value="Pune_CPCB_Station")
    with ex_c2:
        override_lat = st.number_input("Station Latitude", value=18.5204, format="%.4f")
    with ex_c3:
        override_lon = st.number_input("Station Longitude", value=73.8567, format="%.4f")

    apply_coords = st.checkbox("Override Latitude & Longitude in uploaded file with values above", value=True)
    uploaded_file = st.file_uploader("Upload Station Excel File (.xlsx)", type=["xlsx"])

    if uploaded_file is not None and model is not None:
        try:
            df_up = pd.read_excel(uploaded_file)
            if apply_coords:
                df_up["Latitude"] = override_lat
                df_up["Longitude"] = override_lon

            X_up = build_feature_matrix(df_up, model)
            df_up["Predicted_AQI"] = np.round(model.predict(X_up), 1)
            df_up["AQI_Category"] = df_up["Predicted_AQI"].apply(lambda v: get_aqi_category(v)[1])

            avg_aqi = df_up["Predicted_AQI"].mean()
            max_aqi = df_up["Predicted_AQI"].max()
            cat_name, cat_badge, cat_color, cat_bg, health_msg = get_aqi_category(avg_aqi)

            s1, s2, s3 = st.columns(3)
            s1.metric("Records Processed", len(df_up))
            s2.metric("Mean Predicted AQI", f"{avg_aqi:.1f}", cat_badge)
            s3.metric("Peak Predicted AQI", f"{max_aqi:.1f}")

            st.markdown(f"""
            <div style="background:{cat_bg}; border-left:6px solid {cat_color}; padding:1rem 1.2rem; border-radius:10px; margin:1rem 0; color:#1e293b;">
                <strong style="color:{cat_color};">🛡️ Station Health Advisory ({station_name} — {cat_badge}):</strong><br/>
                <span>{health_msg}</span>
            </div>
            """, unsafe_allow_html=True)

            styled_up = df_up.style.map(style_category_cell, subset=["AQI_Category"])
            st.dataframe(styled_up, use_container_width=True)

            render_aqi_legend_banner()

            out_bytes = to_excel_bytes(df_up)
            st.download_button(
                label="📥 Download Station AQI Predictions (.xlsx)",
                data=out_bytes,
                file_name=f"VayuPragya_AI_{station_name}_Predictions.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        except Exception as exc:
            st.error(f"Failed to process uploaded Excel file: {exc}")

st.divider()
st.caption("© 2026 VayuPragya AI — Department of Civil Engineering, D.Y. Patil College of Engineering, Akurdi, Pune.")

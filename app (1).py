import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

st.set_page_config(
    page_title="VayuPragya AI | Global Atmospheric Foresight",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0b132b 0%, #111d38 50%, #091e2c 100%);
        color: #f8fafc;
    }
    .hero-banner {
        background: linear-gradient(90deg, #065f46 0%, #047857 50%, #0f766e 100%);
        padding: 1.8rem 2rem;
        border-radius: 18px;
        border: 1px solid rgba(167, 243, 208, 0.35);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        margin-bottom: 1.5rem;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        color: #ecfdf5;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 2.35rem;
        font-weight: 800;
        color: #ffffff;
        line-height: 1.15;
    }
    .hero-sub {
        color: #d1fae5;
        font-size: 1.02rem;
        margin-top: 0.35rem;
        margin-bottom: 0;
    }
    .eco-card {
        background: rgba(30, 41, 59, 0.85);
        border: 1px solid rgba(148, 163, 184, 0.25);
        border-radius: 16px;
        padding: 1.2rem;
        height: 100%;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
    }
    .eco-card-green {
        background: linear-gradient(145deg, rgba(6, 78, 59, 0.88), rgba(15, 118, 110, 0.78));
        border: 1px solid rgba(52, 211, 153, 0.4);
        border-radius: 16px;
        padding: 1.2rem;
        height: 100%;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
    }
</style>
""", unsafe_allow_html=True)

UI_IMAGES = {
    "logo": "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",
    "emission": "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAIAAAAiOjnJAAADuElEQVR4nO3dPW5TWRiAYWfEFpBGU9Cno6enmWY2M6tgMzQ0rIKOHSAkNkFhCVnDhPjnvvecY56njnyP8r35fO2Y8PDq8c0BtvbH6ANwn4RFQlgkhEVCWCSERUJYJIRFQlgkhEVCWCSERUJYJIRF4sXoA9ynz/9+OufLHt+9bs8xzoPPY23lzJiecmeRCetWN/b0s/soTFhX2rynny1dmJv3a+xQ1W5XidhYlxky7BVXl411gVErZMXVJaxzjZ3ucm0J6ywzzHWGM5xPWM+bZ6LznORZ93Pzfs43/Yq74AlnucS9/Nq/0rl06qdfv8R41rVqWLcvkuMjyCuy3lNh8dz0VF4TPg8ezf/zsNLG6sZse21umVeFOyyPaffTihbYWHvO2+rayuwba8gWsbpuN3tYY825uuY81X9MHdbAzWFp3WjesIaPdvgBljZvWJOY7XlntvM8ZdKwJtkWs71InOckz5o0rNnMMNEZznA+YZ1r7FzXquogrIuMmu5yVR2WeOd9KscZ73YLuGJSRzbWNfaZ97pVHWysq/2Yun8J/b/m/TzWDO84XDRjf7vhlI21mdMy/LWZeTfWYfTSuuOp72Dqm/eBo1XVjaYOi3XNHtaQzWFd3W7qe6xT+9xvXZTU27//2fDSHz+83/DRhpt9Y/2wwxaxqDa00tsN3a9TJLW5lcI62jYvSUXWC+vo9rwklVo1rKNL3+wW027WDuuUaKayzKtC1iIsEsIiISwSwiIhLBLCIiEsEmu8QeoDKsuxsUgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi8Sw/6Tp5Z9//YaX/oXuVN++foke+RceXj2+2f+qh1mne5eGhOWpkISwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIvEi1EX/vb1y6hLswMbi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBICIuEsEgIi4SwSAiLhLBIfAcgOqoTl0tyUwAAAABJRU5ErkJggg==",
    "tree": "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAIAAAAiOjnJAAAD2UlEQVR4nO3dMW5bRxSF4afAcJEdZA/egfuUXkeAdK5TunZnwGvxOrIH78B1igcQDCQQEsUjvnPn+yoVEjB35p9HggX18P7Txw1u7bd7L4CZhEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHv7r2Ag/r97z+f/8u/vv3IraTUg//+tXtRSZfpbBPWDXt6bOXCFg0r2tNjCxa2XFhvnNS5pfJaKKw7JnVukbyWCOsgSZ0bn9fwsA6Y1LnBeU3+gPTgVW0NK7zazCdW3YHNe3QNfGLVVbV1rvmyaWH1nlDvyp80Kqz2s2lf/7k5Yc04lRlTbGPCGnMe25RZJoQ14yTODZioPqwBZ/Ck9rm6w2rf/cuqpysOq3rfn6l3xuKwOLLWsHqv8kuVTloZVuleX61x3sqwOL6+sBqv7+vVTd0XFhXKwqq7uDfUNXtZWLRoCqvryiYU7UBTWBQRFhE1YRW9CkS17ENNWHQRFhHCIkJYRHSE1fKO9W1U7EZHWNQRFhHCIkJYRAiLCGERISwihEWEsIgQFhEdYc377tfXqNiNjrCoIywihEWEsIioCaviHesbaNmHmrDoIiwimsJqeRXIKdqBprAoUhZW0ZW9ua7Zy8KiRV9YXRf3Vuqm7guLCpVh1V3fV2qctzKsrXOvr1M6aWtYHFxxWKVX+UV6ZywOa2ve9+eonq47rK189y9on6s+rK3/DB4bMNGEsLYRJ3EyY5YhYW1TzmPGFNuksLb+U2lf/7lRYW3NZ9O78idNC2vrPKHGNV/28P7Tx3uvIaXiS2DnJbUb+MQ6Of6ZHX+FV5v8xDo54KNrcFK7JcLaHSSv8UntFgprd8e8Fklqt1xYuzfOa6mkdouGdRItbMGeTlYP6+SGha3c04mw/ufzz3/3H75/+fz8v/rrn6/7D1//+HD7NXV6d+8FHNSpFa4z+QNS7khYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGER4b9/EeGJRYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIi4j+QPqkDWNtkYwAAAABJRU5ErkJggg==",
    "canopy": "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAIAAAAiOjnJAAAEeElEQVR4nO3dMY4URxiG4V7LIbElEnIkhJ0jZ5zBAYElk5NyC0fcwIEDrsEFbMQdkBxzAILCQ8PCaBfqq/pr+nmiDVZLs7z7Tc8smrq6d//RBr39MPsCuEzCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhHCIkJYRAiLCGERISwihEWEsIgQFhE/zr6Aw/np5e83/+T/fvsrdyVRV47uTbtVSect1JmwUjr2dF39woTVWbSn68oWJqxuBie1VzCvtcN6++zhzT/57ovXocuYmNReqbwWC+tWJZ3XpbMiSe0VyWuBsDrG9DXfEFnBpPam51U6rAFJ7d08r+JVNXPbqhjW4J6uO1PYEkntzcqrVljTk9q7ntdyVTVT2qoSVqmk9k55LVpVM76tEr+ELlvV9v+1LV3VNuP6Jy9W5aROfv71l9mX0MfI3Zq5WKoabORuzVmsJZLaLquqkzG7NWGxVDXXmN0aHZaqKhjQ1tCwVFVHuq1xYa1SFV0MCmuhqo4wV010tEaEpaqycm3Fw1qoKjoq8SudIo42V01otLJhmavDCoa1VlXHnKsmMVoeColIhWWu1tJ9tCwWEZGw1porEiyWx8EP+j4a9g/LXLFZLEI6h2WuaCwWEUcPy537Xsf796OHRUjPsNxgcWKxiBAWEcIiQlhECIsIYREhLCKERcTRw/r31T+zL6GQju9wdPSwCBEWET3Dyh1Ww3IsFhHCcv/+Qd/3JhUWEZ3DcptFY7G2zaNh4D26+4dltNgs1smRRytxpEAkLKOFxfromKMVOgElFZbROjiL9YmjjVbuwKZgWIuO1nHaih4Dll2sRdvi+3ko/IIjjFb61MJ4WIuO1mW3NeAszBGLpa1SLuqEVW0VMey88XH3WNqa7mJPsdfWRCOr2sY/K9TWFIOr2qa83KCtwcZXtc16Hevui9cr5jXlX+g7zbrmq3v3H035g5uF3l1y/5OQPgK+i7k/BpPDaorn9cVxLd7W9HEtEdZWuK3zD9kF85qeVFMlrKZUXje/CyySV5GkmlphNdPz+rYnFhPzKpVUUzGsk8GFdXmiOjivgkk1pcNqBuSVeO0jWljZnk4WCGvbtid33rQP/vzjSa+vOeyFtI6FPX76vH3w97sHvb5myGJhfeZWnRV5SfZWnZ1K+oyw+vhaWOfV/+5vl/tX81+TiRAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCLWeJ93lmOxiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhECIsIYREhLCKERYSwiBAWEcIiQlhEvAciSRnVbH6XEAAAAABJRU5ErkJggg==",
}

CITY_DATA = {
    "New Delhi, India": {"base_aqi": 285, "pm25": 168.4, "pm10": 264.0, "no2": 62.5, "so2": 18.2, "co": 1.65},
    "Pune, India": {"base_aqi": 112, "pm25": 42.8, "pm10": 88.5, "no2": 31.0, "so2": 11.4, "co": 0.82},
    "Mumbai, India": {"base_aqi": 138, "pm25": 54.2, "pm10": 110.3, "no2": 38.4, "so2": 14.0, "co": 0.95},
    "Bengaluru, India": {"base_aqi": 84, "pm25": 28.5, "pm10": 62.0, "no2": 24.6, "so2": 8.9, "co": 0.65},
    "Beijing, China": {"base_aqi": 164, "pm25": 78.0, "pm10": 132.4, "no2": 45.2, "so2": 15.6, "co": 1.12},
    "Tokyo, Japan": {"base_aqi": 42, "pm25": 11.2, "pm10": 24.5, "no2": 16.8, "so2": 4.2, "co": 0.38},
    "London, UK": {"base_aqi": 48, "pm25": 13.5, "pm10": 28.0, "no2": 21.4, "so2": 5.1, "co": 0.42},
    "New York, USA": {"base_aqi": 54, "pm25": 15.8, "pm10": 32.1, "no2": 23.0, "so2": 6.0, "co": 0.48},
}

def classify_aqi(aqi):
    if aqi <= 50:
        return "Good", "#10b981", "Air quality is satisfactory. Ideal for outdoor activities."
    elif aqi <= 100:
        return "Moderate", "#eab308", "Acceptable air quality; unusually sensitive individuals should limit prolonged exertion."
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups", "#f97316", "Children, elderly, and people with respiratory conditions should reduce outdoor exertion."
    elif aqi <= 200:
        return "Unhealthy", "#ef4444", "Everyone may begin to experience health effects; wear an N95 mask outdoors."
    elif aqi <= 300:
        return "Very Unhealthy", "#a855f7", "Health alert: avoid outdoor exercise and run indoor HEPA air purifiers."
    else:
        return "Hazardous", "#be123c", "Emergency conditions: remain indoors with sealed windows and air filtration."

def generate_forecast(city_name, days=7, green_boost_pct=0):
    info = CITY_DATA[city_name]
    np.random.seed(abs(hash(city_name)) % (2**32))
    dates = [datetime.now() + timedelta(days=i) for i in range(days)]
    reduction_factor = 1.0 - (green_boost_pct * 0.004)
    records = []
    for i, dt in enumerate(dates):
        seasonal_wave = np.sin(i * 0.85) * 14
        noise = np.random.normal(0, 6)
        pred_aqi = max(18, round((info["base_aqi"] + seasonal_wave + noise) * reduction_factor))
        records.append({
            "Date": dt.strftime("%Y-%m-%d"),
            "Day": dt.strftime("%a %d %b"),
            "Predicted AQI": pred_aqi,
            "PM2.5 (µg/m³)": round(info["pm25"] * (pred_aqi / info["base_aqi"]), 1),
            "PM10 (µg/m³)": round(info["pm10"] * (pred_aqi / info["base_aqi"]), 1),
        })
    return pd.DataFrame(records)

with st.sidebar:
    st.markdown(f"""
    <div style="text-align:center; margin-bottom:0.8rem;">
        <img src="data:image/png;base64,{UI_IMAGES['logo']}" style="width:90px; height:90px; border-radius:16px; border:2px solid #10b981; object-fit:cover;" />
        <h2 style="margin:0.45rem 0 0 0; color:#ecfdf5;">🌿 VayuPragya AI</h2>
        <p style="font-size:0.82rem; color:#94a3b8; margin:0;">Atmospheric Foresight Engine</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    selected_city = st.selectbox("🌍 Select Global City", list(CITY_DATA.keys()), index=1)
    forecast_days = st.slider("📅 Forecast Horizon (Days)", min_value=3, max_value=14, value=7)
    trees_planted = st.slider("🌳 Simulate Urban Reforestation (Trees)", min_value=0, max_value=50000, value=5000, step=1000)
    green_impact_pct = round((trees_planted / 50000) * 100)

    st.markdown("---")
    st.info(f"🌱 Simulated canopy expansion reduces projected particulate load by **{round(green_impact_pct * 0.4, 1)}%**.")

st.markdown(f"""
<div class="hero-banner" style="display:flex; align-items:center; gap:1.4rem; flex-wrap:wrap;">
    <img src="data:image/png;base64,{UI_IMAGES['logo']}" style="width:88px; height:88px; border-radius:18px; border:2px solid #a7f3d0; object-fit:cover; box-shadow:0 4px 12px rgba(0,0,0,0.25);" />
    <div>
        <div class="hero-badge">🌿 GLOBAL ATMOSPHERIC FORESIGHT & ECO-INTELLIGENCE</div>
        <div class="hero-title">VayuPragya AI</div>
        <p class="hero-sub">Next-Generation Global City Future AQI Forecasting, Health Shield & Urban Green Action Engine</p>
    </div>
</div>
""", unsafe_allow_html=True)

col_c1, col_c2, col_c3 = st.columns(3)
with col_c1:
    st.markdown(f"""
    <div class="eco-card">
        <img src="data:image/png;base64,{UI_IMAGES['emission']}" style="width:100%; height:130px; object-fit:cover; border-radius:10px; margin-bottom:0.8rem;" />
        <h4>🏭 Emission Surveillance</h4>
        <p style="font-size:0.9rem; color:#cbd5e1;">Real-time tracking of NO₂, SO₂, and CO prevents industrial and vehicular pollution spikes.</p>
    </div>
    """, unsafe_allow_html=True)
with col_c2:
    st.markdown(f"""
    <div class="eco-card-green">
        <img src="data:image/png;base64,{UI_IMAGES['tree']}" style="width:100%; height:130px; object-fit:cover; border-radius:10px; margin-bottom:0.8rem;" />
        <h4>🌱 One Citizen, One Tree</h4>
        <p style="font-size:0.9rem; color:#ecfdf5;">A single mature tree absorbs ~22 kg of CO₂ annually and cools urban heat islands.</p>
    </div>
    """, unsafe_allow_html=True)
with col_c3:
    st.markdown(f"""
    <div class="eco-card">
        <img src="data:image/png;base64,{UI_IMAGES['canopy']}" style="width:100%; height:130px; object-fit:cover; border-radius:10px; margin-bottom:0.8rem;" />
        <h4>🌳 Urban Forest Canopy</h4>
        <p style="font-size:0.9rem; color:#cbd5e1;">Native trees like Banyan, Peepal & Neem act as natural bio-filters trapping PM2.5 and PM10.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

city_info = CITY_DATA[selected_city]
df_forecast = generate_forecast(selected_city, days=forecast_days, green_boost_pct=green_impact_pct)
current_aqi = df_forecast.iloc[0]["Predicted AQI"]
status_label, status_color, health_advice = classify_aqi(current_aqi)

st.subheader(f"📍 Live Atmospheric Telemetry: {selected_city}")
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Current AQI", f"{current_aqi}", f"{status_label}")
m2.metric("PM2.5", f"{df_forecast.iloc[0]['PM2.5 (µg/m³)']} µg/m³")
m3.metric("PM10", f"{df_forecast.iloc[0]['PM10 (µg/m³)']} µg/m³")
m4.metric("NO₂ / SO₂", f"{city_info['no2']} / {city_info['so2']} ppb")
m5.metric("Annual CO₂ Offset", f"{trees_planted * 22:,} kg")

st.markdown(f"""
<div style="background: rgba(15, 23, 42, 0.9); border-left: 6px solid {status_color}; padding: 1rem 1.3rem; border-radius: 10px; margin: 1rem 0;">
    <strong style="color: {status_color}; font-size: 1.05rem;">🛡️ Health Shield Advisory ({status_label}):</strong>
    <span style="color: #e2e8f0;"> {health_advice}</span>
</div>
""", unsafe_allow_html=True)

col_chart1, col_chart2 = st.columns([2, 1])

with col_chart1:
    st.subheader("📈 Multi-Day AI AQI Trajectory")
    fig_line = px.area(
        df_forecast,
        x="Day",
        y="Predicted AQI",
        markers=True,
        color_discrete_sequence=["#10b981"]
    )
    fig_line.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.6)",
        font=dict(color="#f8fafc"),
        xaxis_title="Forecast Date",
        yaxis_title="Predicted AQI"
    )
    st.plotly_chart(fig_line, use_container_width=True)

with col_chart2:
    st.subheader("🧪 Gas & Particulate Mix")
    pollutants_df = pd.DataFrame({
        "Pollutant": ["PM2.5", "PM10", "NO₂", "SO₂", "CO (x10)"],
        "Concentration": [
            df_forecast.iloc[0]["PM2.5 (µg/m³)"],
            df_forecast.iloc[0]["PM10 (µg/m³)"],
            city_info["no2"],
            city_info["so2"],
            city_info["co"] * 10
        ]
    })
    fig_bar = px.bar(
        pollutants_df,
        x="Pollutant",
        y="Concentration",
        color="Pollutant",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.6)",
        font=dict(color="#f8fafc"),
        showlegend=False
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with st.expander("📋 View Detailed Forecast Table"):
    st.dataframe(df_forecast, use_container_width=True)

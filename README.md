# 🌿 VayuPragya AI — Global Atmospheric Foresight & AQI Forecasting Engine

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://vayupragya-ai.streamlit.app)

**VayuPragya AI** (*Vayu* = Air, *Pragya* = Foresight / Wisdom) is an end-to-end Machine Learning web application built to forecast multi-day **Air Quality Index (AQI)** levels, deliver real-time health advisories, and support data-driven environmental action.

---

## 🌐 Live Web Application
* **Primary Link:** [https://vayupragya-ai.streamlit.app](https://vayupragya-ai.streamlit.app)
* **Backup Deployment Link:** [https://vayudrishti-ai-88wcrmydwq7bnzgh48s3du.streamlit.app](https://vayudrishti-ai-88wcrmydwq7bnzgh48s3du.streamlit.app)

---

## 🚀 Key Features
1. **🌍 Live Global City AQI Forecast (Zero API Keys Required):**
   * Enter **any city name worldwide** (e.g., *Pune*, *Mumbai*, *Delhi*, *Tokyo*, *London*, *New York*) to automatically fetch verified coordinates, real-time pollutants (`PM2.5`, `PM10`, `SO2`, `CO`, `O3`, `NO2`), and meteorological parameters (`Temperature`, `Humidity`, `Precipitation`, `Surface Pressure`) via Open-Meteo's Copernicus CAMS & weather APIs.
   * Predicts **3-, 5-, and 7-day future AQI trajectories** using our trained Random Forest regression engine.
2. **📂 Station Excel Batch Prediction (`.xlsx`):**
   * Supports offline Central Pollution Control Board (CPCB) and regional monitoring station Excel uploads with coordinate overrides and automated batch scoring.
3. **🛡️ VayuPragya Health Shield & CPCB Severity Indicators:**
   * Classifies air quality across all 6 standard CPCB categories (**Good**, **Satisfactory**, **Moderate**, **Poor**, **Very Poor**, **Severe**) with color-coded daily cards and targeted respiratory precautions.
4. **📥 One-Click Excel Reporting:**
   * Exports clean, formatted `.xlsx` prediction reports for research documentation and environmental assessment.

---

## 🧠 Methodology & Technical Architecture
* **Training Dataset:** Historical air quality and meteorological monitoring records from **CPCB Pune**.
* **Machine Learning Model:** Random Forest Regressor (`CPCB_Pune_RF_AQI_Model.pkl`) trained on 12 atmospheric and geospatial features (`PM2.5`, `PM10`, `SO2`, `CO`, `O3`, `NO2`, `Precipitation`, `Temperature`, `Humidity`, `Pressure`, `Latitude`, `Longitude`).
* **Tech Stack:** Python, Streamlit, Scikit-Learn, Pandas, NumPy, Joblib, OpenPyXL, Open-Meteo Global APIs.

---

## 🏆 Invented & Developed By
* **Priyanshu Sanjay Borde** — *Lead Developer & ML/DL Architect*
* **Tanvi S Wadhekar** — *Data Engineering & Validation*
* **Vaishnavi N Bhagat** — *Environmental Modeling & Analytics*
* **Tanmay R Ravate** — *System Integration & Testing*

### 🎓 Project Guidance & Institution
* **Project Guide:** Dr. Sushant Waghmare *(Department of Civil Engineering)*
* **Institution:** D.Y. Patil College of Engineering, Akurdi, Pune, Maharashtra, India

---

## 🛠️ Run Locally
```bash
git clone https://github.com/priyanshuborde1601-dotcom/vayudrishti-ai.git
cd vayudrishti-ai
pip install -r requirements.txt
streamlit run app.py
```

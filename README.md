# WaterWise 💧🌱
A Smart Greywater & Rainwater Management System using IoT, ML, and Real-Time Dashboards.

This project showcases a **software-only IoT + ML system** for managing and monitoring greywater & rainwater sources in rural/urban contexts. It is designed to highlight **backend engineering, data pipelines, anomaly detection, forecasting, and dashboards** — all crucial skills for top-tier software engineering roles (FAANG-level).

---

## 🚀 Features
- **Backend (FastAPI + MongoDB):** Real-time data ingestion, anomaly detection, and forecasting APIs.
- **Simulator:** Generates synthetic IoT sensor data (water levels, quality, flow rates) and sends it to the backend.
- **Dashboard (Streamlit):** Live monitoring, anomaly alerts, trend visualization, and simple predictive forecasts.
- **ML Models:** Detect anomalies and forecast water availability using time-series models.
- **Deployment Ready:** Works both locally (Python + virtualenv) and with Docker (optional).

---

## 🛠️ Setup Without Docker (Recommended for Students/Freshers)
### 1. Install Requirements
- [Python 3.9+](https://www.python.org/downloads/)
- [MongoDB Community Server](https://www.mongodb.com/try/download/community) or a free [MongoDB Atlas](https://www.mongodb.com/atlas/database) cluster

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Components
#### Backend API
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```
👉 Open API docs at: http://localhost:8000/docs

#### Simulator
```bash
cd simulator
python simulator.py
```

#### Dashboard
```bash
cd dashboard
streamlit run app.py
```
👉 Open dashboard at: http://localhost:8501

---

## 🌍 Resume Highlights
By adding this project to your resume, you can highlight:
- **Backend Development**: Designed scalable REST APIs with FastAPI.  
- **Data Engineering**: Built pipelines for ingesting and analyzing IoT data.  
- **Machine Learning**: Implemented anomaly detection and forecasting on time-series data.  
- **Visualization**: Created an interactive dashboard for real-time monitoring.  
- **System Design**: Architected modular, production-ready services.  

This makes the project **FAANG-ready** and demonstrates both **software engineering depth and applied AI/IoT knowledge**.

---

## 🔮 Optional: Run with Docker (if available)
```bash
docker compose up --build
```

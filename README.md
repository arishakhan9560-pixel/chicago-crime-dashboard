# 🚔 Chicago Crimes Dashboard

**Course:** Exploratory Data Analysis  
**Instructor:** Ali Hassan Sherazi  
**Submission Date:** 05-June-2026  

---

## 📋 Project Overview
An interactive data visualization dashboard analyzing the Chicago Crimes dataset (2001–Present) built with Streamlit, Pandas, Matplotlib, and Seaborn.

---

## 🗂️ Folder Structure
```
dashboard_project/
├── data/
│   └── Crimes_-_2001_to_Present.csv   ← Dataset (exact filename preserved)
├── app.py          ← Main Streamlit dashboard
├── charts.py       ← All 10 chart functions
├── filters.py      ← Data loading & filter logic
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### Step 1 — Install Python dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run the dashboard
```bash
streamlit run app.py
```

The app will open automatically at **http://localhost:8501**

---

## 📊 Charts Included
| # | Chart Type | Purpose |
|---|-----------|---------|
| 1 | Pie Chart | Crime type proportional distribution |
| 2 | Histogram | Crime frequency by hour of day |
| 3 | Line Chart | Total crimes per year trend |
| 4 | Bar Chart | Top 10 crime types |
| 5 | Scatter Plot | Beat vs District relationship |
| 6 | Box Plot | Monthly crime count spread |
| 7 | Heatmap | Feature correlation matrix |
| 8 | Area Chart | Arrests vs non-arrests over years |
| 9 | Count Plot | Top location types |
| 10 | Violin Plot | Monthly crime distribution |

---

## 🔍 Filters Available
- **Year Range Slider** — Filter by date range
- **Crime Type Multi-Select** — Select one or more crime categories
- **Location Type Multi-Select** — Filter by location description
- **Arrest Dropdown** — All / Yes / No
- **Domestic Dropdown** — All / Yes / No
- **District Range Slider** — Numerical range filter
- **Text Search** — Search block address or description
- **Reset Button** — Clear all filters

All charts update dynamically when any filter is changed.

---

## 💡 Key Insights
- Theft and Battery are consistently the most common crime types.
- Crime frequency peaks around midnight and in the afternoon (3–5 PM).
- Overall crime has shown a declining trend since ~2002.
- Arrest rates vary significantly by crime type and district.
- Street, Residence, and Apartment are the top 3 crime locations.

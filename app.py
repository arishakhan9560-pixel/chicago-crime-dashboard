import streamlit as st
import pandas as pd
import numpy as np

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Chicago Crimes Dashboard",
    page_icon="🚔",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;600;700&family=Source+Sans+3:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Source Sans 3', sans-serif;
        background-color: #0F1117;
        color: #E0E0E0;
    }
    .main { background-color: #0F1117; }
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }

    /* KPI Cards */
    .kpi-row { display: flex; gap: 16px; margin-bottom: 1.5rem; }
    .kpi-card {
        background: linear-gradient(135deg, #1A1D27 0%, #22253A 100%);
        border: 1px solid #2E3150;
        border-radius: 12px;
        padding: 18px 24px;
        flex: 1;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    }
    .kpi-value {
        font-family: 'Rajdhani', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #E63946;
        line-height: 1;
    }
    .kpi-label {
        font-size: 0.78rem;
        color: #8892A4;
        margin-top: 4px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    /* Section headers */
    .section-header {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        color: #A8DADC;
        border-left: 4px solid #E63946;
        padding-left: 10px;
        margin: 1.5rem 0 0.8rem 0;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #13151F;
        border-right: 1px solid #2E3150;
    }
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stMultiSelect label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stTextInput label {
        color: #A8DADC !important;
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .stButton>button {
        background: #E63946;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        width: 100%;
        padding: 0.5rem;
    }
    .stButton>button:hover { background: #c1121f; }
    div[data-testid="stMetric"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ── Imports (after page config) ────────────────────────────────────────────────
from filters import load_data, apply_filters
import charts as ch

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner="Loading dataset…")
def get_data():
    return load_data()

df_raw = get_data()

# ── SIDEBAR FILTERS ────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔍 FILTERS")
    st.markdown("---")

    # 1. Year range
    min_year = int(df_raw['Year'].min())
    max_year = int(df_raw['Year'].max())
    year_range = st.slider("📅 Year Range", min_year, max_year, (2015, max_year))

    st.markdown("---")

    # 2. Primary Type multi-select
    crime_types = sorted(df_raw['Primary Type'].dropna().unique().tolist())
    selected_types = st.multiselect("🏷️ Crime Type (Multi-Select)", crime_types, default=[])

    st.markdown("---")

    # 3. Location Description
    loc_types = sorted(df_raw['Location Description'].dropna().unique().tolist())
    selected_locs = st.multiselect("📍 Location Type", loc_types, default=[])

    st.markdown("---")

    # 4. Arrest filter
    arrest_filter = st.selectbox("🔒 Arrest Made?", ["All", "Yes", "No"])

    # 5. Domestic filter
    domestic_filter = st.selectbox("🏠 Domestic Incident?", ["All", "Yes", "No"])

    st.markdown("---")

    # 6. District range slider
    district_range = st.slider("🏛️ District Range", 1, 31, (1, 31))

    st.markdown("---")

    # 7. Text search
    search_text = st.text_input("🔎 Search Block / Description", placeholder="e.g. MICHIGAN AVE")

    st.markdown("---")

    # 8. Reset button
    if st.button("🔄 Reset All Filters"):
        st.rerun()

# ── Apply Filters ─────────────────────────────────────────────────────────────
df = apply_filters(
    df_raw,
    year_range=year_range,
    primary_types=selected_types,
    location_types=selected_locs,
    arrest_filter=arrest_filter,
    domestic_filter=domestic_filter,
    search_text=search_text,
    district_range=district_range,
)

# ── HEADER ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 1rem 0 0.5rem 0;'>
    <h1 style='font-family: Rajdhani, sans-serif; font-size: 2.8rem; font-weight: 700;
               color: #E63946; letter-spacing: 4px; margin:0;'>🚔 CHICAGO CRIMES DASHBOARD</h1>
    <p style='color: #8892A4; font-size: 0.9rem; margin-top: 4px;'>
        Exploratory Data Analysis · 2001–Present · Use filters on the left to explore
    </p>
</div>
<hr style='border-color:#2E3150; margin: 0.5rem 0 1rem 0;'>
""", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
total = len(df)
arrest_rate = (df['Arrest'].sum() / total * 100) if total > 0 else 0
domestic_pct = (df['Domestic'].sum() / total * 100) if total > 0 else 0
top_crime = df['Primary Type'].value_counts().idxmax() if total > 0 else "N/A"
unique_types = df['Primary Type'].nunique()

st.markdown(f"""
<div class="kpi-row">
    <div class="kpi-card">
        <div class="kpi-value">{total:,}</div>
        <div class="kpi-label">Total Records</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-value">{arrest_rate:.1f}%</div>
        <div class="kpi-label">Arrest Rate</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-value">{domestic_pct:.1f}%</div>
        <div class="kpi-label">Domestic Incidents</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-value">{unique_types}</div>
        <div class="kpi-label">Crime Types</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-value" style='font-size:1.1rem; padding-top:4px;'>{top_crime[:18]}</div>
        <div class="kpi-label">Top Crime Type</div>
    </div>
</div>
""", unsafe_allow_html=True)

if total == 0:
    st.warning("⚠️ No data matches the selected filters. Please adjust your filters.")
    st.stop()

# ── SECTION 1: Distribution Charts ────────────────────────────────────────────
st.markdown('<div class="section-header">📊 Distribution & Composition</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.pyplot(ch.pie_chart(df), use_container_width=True)
with col2:
    st.pyplot(ch.histogram(df), use_container_width=True)

# ── SECTION 2: Trend Charts ────────────────────────────────────────────────────
st.markdown('<div class="section-header">📈 Trends Over Time</div>', unsafe_allow_html=True)
st.pyplot(ch.line_chart(df), use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.pyplot(ch.area_chart(df), use_container_width=True)
with col4:
    st.pyplot(ch.bar_chart(df), use_container_width=True)

# ── SECTION 3: Location & Category ────────────────────────────────────────────
st.markdown('<div class="section-header">📍 Location & Category Analysis</div>', unsafe_allow_html=True)
col5, col6 = st.columns(2)
with col5:
    st.pyplot(ch.count_plot(df), use_container_width=True)
with col6:
    st.pyplot(ch.scatter_plot(df), use_container_width=True)

# ── SECTION 4: Statistical Analysis ───────────────────────────────────────────
st.markdown('<div class="section-header">📐 Statistical Analysis</div>', unsafe_allow_html=True)
col7, col8 = st.columns(2)
with col7:
    st.pyplot(ch.box_plot(df), use_container_width=True)
with col8:
    st.pyplot(ch.violin_plot(df), use_container_width=True)

st.pyplot(ch.heatmap(df), use_container_width=True)

# ── SECTION 5: Raw Data Preview ────────────────────────────────────────────────
st.markdown('<div class="section-header">🗃️ Filtered Data Preview</div>', unsafe_allow_html=True)
show_cols = ['Date', 'Primary Type', 'Description', 'Location Description',
             'Block', 'District', 'Ward', 'Arrest', 'Domestic', 'Year']
available_cols = [c for c in show_cols if c in df.columns]
st.dataframe(
    df[available_cols].head(500).reset_index(drop=True),
    use_container_width=True,
    height=320,
)
st.caption(f"Showing top 500 of {total:,} filtered records.")

# ── FOOTER ─────────────────────────────────────────────────────────────────────
st.markdown("""
<hr style='border-color:#2E3150; margin-top: 2rem;'>
<p style='text-align:center; color:#555; font-size:0.8rem;'>
    Chicago Crimes Dashboard · EDA Project · Instructor: Ali Hassan Sherazi
</p>
""", unsafe_allow_html=True)

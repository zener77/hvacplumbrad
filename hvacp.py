import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# --- 1. CONFIG & STYLING ---
st.set_page_config(page_title="HVAC & Plumbing Health Check Analysis", layout="wide", page_icon="🏗️")

st.markdown("""
    <style>
    .main-title { font-size: 38px; font-weight: 900; color: #1e3a8a; text-align: center; border-bottom: 5px solid #3b82f6; padding-bottom: 15px; }
    .section-header { font-size: 26px; font-weight: 800; color: #1e3a8a; border-left: 8px solid #3b82f6; padding-left: 15px; margin: 25px 0; }
    .action-card { padding: 30px; border-radius: 15px; margin-bottom: 20px; color: #ffffff; }
    .plumbing-card { background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%); }
    .hvac-card { background: linear-gradient(135deg, #d97706 0%, #9a3412 100%); }
    .price-big { font-size: 28px; font-weight: 900; color: #ffd700; }
    </style>
""", unsafe_allow_html=True)

# --- 2. INITIALIZE SESSION STATE (FIXES THE NAMEERROR) ---
if 'p_risk' not in st.session_state:
    st.session_state['p_risk'] = 0.0
if 'h_risk' not in st.session_state:
    st.session_state['h_risk'] = 0.0
if 'analyzed' not in st.session_state:
    st.session_state['analyzed'] = False

# --- 3. SIDEBAR ---
with st.sidebar:
    st.title("🏢 Admin Portal")
    biz_name = st.text_input("Company Name", "BuildAI Metro Services")
    vendors = st.multiselect("Active Vendors", ["Ferguson", "Grainger", "Home Depot", "Carrier"], default=["Ferguson", "Grainger"])

# --- 4. MAIN INTERFACE ---
st.markdown(f"<div class='main-title'>{biz_name}: HVAC & Plumbing Health Check Analysis</div>", unsafe_allow_html=True)

tab_audit, tab_vendors, tab_cost = st.tabs(["🩺 Professional Audit", "🏪 Parts & Vendors", "📈 120-Day Projection"])

with tab_audit:
    st.markdown("<div class='section-header'>Step 1: Metric & Evidence Intake</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("💧 Plumbing Assessment")
        p_psi = st.slider("Water Pressure (PSI)", 20, 120, 80)
        p_age = st.number_input("Pipe Age (Years)", 0, 80, 20)
        p_img = st.file_uploader("Upload Leak Image", type=['jpg','png'])
    with c2:
        st.subheader("🌬️ HVAC Assessment")
        h_age = st.number_input("Unit Age (Years)", 0, 30, 10)
        h_split = st.slider("Temp Split (°F)", 0, 30, 15)
        h_img = st.file_uploader("Upload Filter Image", type=['jpg','png'])

    if st.button("🚀 RUN FULL HEALTH ANALYSIS"):
        # Logic Calculation
        st.session_state['p_risk'] = min(((p_psi - 50) * 0.9) + (p_age * 1.2), 98.0)
        st.session_state['h_risk'] = min(((h_age * 4.0) + (25 if h_split < 15 else 0)), 98.0)
        st.session_state['analyzed'] = True

    if st.session_state['analyzed']:
        st.markdown("<div class='section-header'>Step 2: Analysis Results</div>", unsafe_allow_html=True)
        r1, r2 = st.columns(2)
        
        # Risk Gauges
        for col, val, lab, col_hex in zip([r1, r2], [st.session_state['p_risk'], st.session_state['h_risk']], ["PLUMBING RISK", "HVAC STRAIN"], ["#2563eb", "#f59e0b"]):
            fig = go.Figure(go.Indicator(
                mode="gauge+number", value=val,
                title={'text': lab, 'font': {'size': 20, 'weight': 'bold'}},
                gauge={'axis': {'range': [0, 100]}, 'bar': {'color': col_hex},
                       'steps': [{'range': [0, 40], 'color': "#dcfce7"}, {'range': [70, 100], 'color': "#fee2e2"}]}))
            fig.update_layout(height=250, margin=dict(l=20, r=20, t=40, b=20))
            col.plotly_chart(fig, use_container_width=True)

        st.markdown("<div class='section-header'>Step 3: Professional Action Plan</div>", unsafe_allow_html=True)
        pa, ha = st.columns(2)
        with pa:
            st.markdown(f"""<div class='action-card plumbing-card'>
                <h3>💧 Plumbing Finding</h3>
                Diagnosis: Pressure at {p_psi} PSI requires stabilization.<br>
                Parts: Commercial PRV, Expansion Tank.<br>
                Vendor: {", ".join(vendors[:1])}<hr>
                <b>Estimate Flat Fee: <span class='price-big'>$750.00</span></b>
            </div>""", unsafe_allow_html=True)
            



        with ha:
            st.markdown(f"""<div class='action-card hvac-card'>
                <h3>🌬️ HVAC Finding</h3>
                Diagnosis: Thermal split of {h_split}°F indicates coil restriction.<br>
                Parts: MERV 13 Filter, Coil Cleaner.<br>
                Vendor: {", ".join(vendors[-1:])}<hr>
                <b>Estimate Flat Fee: <span class='price-big'>$780.00</span></b>
            </div>""", unsafe_allow_html=True)
            

with tab_vendors:
    st.markdown("<div class='section-header'>🏪 Supply Chain Data</div>", unsafe_allow_html=True)
    v_df = pd.DataFrame({
        "Vendor": ["Ferguson", "Grainger", "Home Depot", "Carrier"],
        "Service Fee": ["$150", "$185", "$99", "$210"],
        "Hourly Labor": ["$150", "$165", "$95", "$180"]
    })
    st.table(v_df)
    
    

with tab_cost:
    st.markdown("<div class='section-header'>📈 Future Cost Projections</div>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("Daily Wear Cost", "$8.75")
    m2.metric("Weekly Reserve", "$61.25")
    m3.metric("Monthly System Budget", "$262.50")
    
    # NOW SAFE: Using Session State to prevent NameError
    dates = pd.date_range(start="2025-12-01", periods=120, freq='D')
    chart_df = pd.DataFrame({
        "Date": dates,
        "Trend": [st.session_state['p_risk'] + (x*0.05) for x in range(120)]
    })
    st.plotly_chart(px.area(chart_df, x="Date", y="Trend", title="Infrastructure Risk Curve (2025-2026)"), use_container_width=True)
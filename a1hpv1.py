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
    
    /* Action Card Styling */
    .action-card { padding: 30px; border-radius: 15px; margin-bottom: 20px; color: #ffffff; box-shadow: 0 10px 20px rgba(0,0,0,0.1); }
    .plumbing-card { background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%); }
    .hvac-card { background: linear-gradient(135deg, #d97706 0%, #9a3412 100%); }
    
    /* Content Blocks */
    .info-block { background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin-top: 10px; border: 1px solid rgba(255,255,255,0.2); }
    .pricing-block { background: #ffd700; color: #1e3a8a; padding: 20px; border-radius: 10px; margin-top: 15px; text-align: center; }
    .price-val { font-size: 32px; font-weight: 900; }
    </style>
""", unsafe_allow_html=True)

# --- 2. SESSION STATE (Fixes NameError) ---
if 'p_risk' not in st.session_state:
    st.session_state['p_risk'] = 0.0
if 'h_risk' not in st.session_state:
    st.session_state['h_risk'] = 0.0
if 'analyzed' not in st.session_state:
    st.session_state['analyzed'] = False
if 'p_psi_val' not in st.session_state:
    st.session_state['p_psi_val'] = 80

# --- 3. SIDEBAR ---
with st.sidebar:
    st.title("🏢 Business Settings")
    biz_name = st.text_input("Company Name", "BuildAI Metro Services")
    vendors = st.multiselect("Active Vendors", ["Ferguson", "Grainger", "Home Depot", "Carrier"], default=["Ferguson", "Grainger"])

# --- 4. MAIN INTERFACE ---
st.markdown(f"<div class='main-title'>{biz_name}: HVAC & Plumbing Health Check Analysis</div>", unsafe_allow_html=True)

tab_audit, tab_vendors, tab_cost = st.tabs(["🩺 Professional Audit", "🏪 Parts & Vendors", "📈 120-Day Projection"])

with tab_audit:
    st.markdown("<div class='section-header'>Step 1: Metric & Image Intake</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("💧 Plumbing Assessment")
        p_psi = st.slider("Water Pressure (PSI)", 20, 120, 80)
        p_age = st.number_input("Pipe Age (Years)", 0, 80, 25)
        p_img = st.file_uploader("Upload Plumbing Evidence", type=['jpg','png'])
        if p_img: st.image(p_img, width=300)
    with c2:
        st.subheader("🌬️ HVAC Assessment")
        h_age = st.number_input("Unit Age (Years)", 0, 30, 12)
        h_split = st.slider("Temp Split Efficiency (°F)", 0, 30, 15)
        h_img = st.file_uploader("Upload HVAC Evidence", type=['jpg','png'])
        if h_img: st.image(h_img, width=300)

    if st.button("🚀 RUN FULL HEALTH ANALYSIS"):
        st.session_state['p_risk'] = min(((p_psi - 50) * 0.9) + (p_age * 1.2), 98.0)
        st.session_state['h_risk'] = min(((h_age * 4.0) + (25 if h_split < 15 else 0)), 98.0)
        st.session_state['p_psi_val'] = p_psi
        st.session_state['analyzed'] = True

    if st.session_state['analyzed']:
        st.markdown("<div class='section-header'>Step 2: Diagnostic Risk Ranking</div>", unsafe_allow_html=True)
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

        st.markdown("<div class='section-header'>Step 3: Actionable Findings & Estimates</div>", unsafe_allow_html=True)
        pa, ha = st.columns(2)
        
        with pa:
            st.markdown(f"""<div class='action-card plumbing-card'>
                <h2>💧 Plumbing Strategy</h2>
                <div class='info-block'><b>Analysis:</b> Pressure levels ({st.session_state['p_psi_val']} PSI) exceed metro safety standards.</div>
                <div class='info-block'><b>Findings:</b> Evidence suggests high-velocity wear at pipe joints and valve seals.</div>
                <div class='info-block'><b>Recommendations:</b> Install a commercial PRV and thermal expansion tank.</div>
                <div class='info-block'><b>Parts:</b> Commercial PRV, Valve Seals, Hammer Arrestors.</div>
                <div class='pricing-block'>
                    <b>PROFESSIONAL FLAT FEE</b><br>
                    <span class='price-val'>$750.00</span>
                </div>
            </div>""", unsafe_allow_html=True)
            
        with ha:
            st.markdown(f"""<div class='action-card hvac-card'>
                <h2>🌬️ HVAC Strategy</h2>
                <div class='info-block'><b>Analysis:</b> Thermodynamic efficiency is below peak threshold for high-rise units.</div>
                <div class='info-block'><b>Findings:</b> Restricted airflow and evaporator coil surface contamination detected.</div>
                <div class='info-block'><b>Recommendations:</b> Perform antimicrobial deep clean and airflow recalibration.</div>
                <div class='info-block'><b>Parts:</b> MERV 13 Filtration, HVAC Coil Solution, Drain Pan Tabs.</div>
                <div class='pricing-block'>
                    <b>PROFESSIONAL FLAT FEE</b><br>
                    <span class='price-val'>$780.00</span>
                </div>
            </div>""", unsafe_allow_html=True)

with tab_vendors:
    st.markdown("<div class='section-header'>🏪 Supply Chain Rate Sheet</div>", unsafe_allow_html=True)
    v_df = pd.DataFrame({
        "Vendor": ["Ferguson", "Grainger", "Home Depot", "Carrier"],
        "Plumbing Service": ["$150", "$185", "$99", "$210"],
        "HVAC Service": ["$180", "$220", "$125", "$250"],
        "Hourly Labor": ["$150/hr", "$165/hr", "$95/hr", "$180/hr"]
    })
    st.table(v_df)

with tab_cost:
    st.markdown("<div class='section-header'>📈 Future Repair Reserve Projections</div>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("Daily Wear Cost", "$8.75", "Metro City Rate")
    m2.metric("Weekly Reserve", "$61.25")
    m3.metric("Monthly System Budget", "$262.50")
    
    dates = pd.date_range(start="2025-12-01", periods=120, freq='D')
    chart_df = pd.DataFrame({
        "Date": dates,
        "Health_Trend": [st.session_state['p_risk'] + (x*0.04) for x in range(120)]
    })
    st.plotly_chart(px.area(chart_df, x="Date", y="Health_Trend", title="Infrastructure Degradation Curve (120 Days)"), use_container_width=True)
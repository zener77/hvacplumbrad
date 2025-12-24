import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# --- 1. THEME & BRANDING ---
st.set_page_config(page_title="HVAC & Plumbing Health Check", layout="wide", page_icon="🏗️")

st.markdown("""
    <style>
    .main-title { font-size: 40px; font-weight: 900; color: #1e3a8a; text-align: center; border-bottom: 5px solid #3b82f6; padding-bottom: 15px; }
    .section-header { font-size: 28px; font-weight: 800; color: #1e3a8a; border-left: 8px solid #3b82f6; padding-left: 15px; margin: 30px 0; }
    .action-card { padding: 30px; border-radius: 20px; margin-bottom: 25px; color: #ffffff; box-shadow: 0 10px 30px rgba(0,0,0,0.1); }
    .plumbing-card { background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%); }
    .hvac-card { background: linear-gradient(135deg, #d97706 0%, #9a3412 100%); }
    .vendor-tag { background: #ffd700; color: #000; padding: 3px 10px; border-radius: 10px; font-size: 12px; font-weight: bold; margin-right: 5px; }
    .price-display { font-size: 30px; font-weight: 900; color: #ffd700; }
    </style>
""", unsafe_allow_html=True)

# --- 2. SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.title("🏢 Business Manager")
    biz_name = st.text_input("Service Company Name", "Metro BuildAI Pro")
    biz_license = st.text_input("License Number", "LIC-PH-2025-99")
    
    st.divider()
    st.subheader("📦 Preferred Supply Chain")
    selected_vendors = st.multiselect("Vendors", ["Ferguson", "Grainger", "Home Depot", "Carrier"], default=["Ferguson", "Grainger"])

# --- 3. DASHBOARD MAIN ---
st.markdown(f"<div class='main-title'>{biz_name}: Health Check Analysis</div>", unsafe_allow_html=True)

tab_audit, tab_vendors, tab_cost = st.tabs(["🩺 Professional Audit", "🏪 Parts & Vendors", "📈 120-Day Projection"])

# --- TAB 1: THE AUDIT ---
with tab_audit:
    st.markdown("<div class='section-header'>Step 1: System Vitals & Photo Intake</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("💧 Plumbing Assessment")
        p_psi = st.slider("Water Pressure (PSI)", 20, 120, 85)
        p_age = st.number_input("Main Pipe Age (Years)", 0, 80, 30)
        p_img = st.file_uploader("Upload Leak/Corrosion Photo", type=['jpg', 'png'], key="p_up")
        if p_img: st.image(p_img, width=350, caption="User Uploaded Plumbing Evidence")

    with c2:
        st.subheader("🌬️ HVAC Assessment")
        h_age = st.number_input("HVAC System Age (Years)", 0, 35, 12)
        h_split = st.slider("Thermal Temp Split (°F)", 0, 30, 14)
        h_img = st.file_uploader("Upload Filter/Unit Photo", type=['jpg', 'png'], key="h_up")
        if h_img: st.image(h_img, width=350, caption="User Uploaded HVAC Evidence")

    if st.button("🚀 EXECUTE FULL INFRASTRUCTURE ANALYSIS"):
        p_risk = min(((p_psi - 50) * 0.9) + (p_age * 1.1), 98)
        h_risk = min(((h_age * 3.8) + (25 if h_split < 15 else 0)), 98)

        st.markdown("<div class='section-header'>Step 2: Risk Scoring & Diagnostics</div>", unsafe_allow_html=True)
        r1, r2 = st.columns(2)
        
        # Gauge Logic
        for col, val, lab, col_hex in zip([r1, r2], [p_risk, h_risk], ["PLUMBING RISK", "HVAC STRAIN"], ["#2563eb", "#f59e0b"]):
            fig = go.Figure(go.Indicator(
                mode="gauge+number", value=val,
                title={'text': lab, 'font': {'size': 20, 'weight': 'bold'}},
                gauge={'axis': {'range': [0, 100]}, 'bar': {'color': col_hex},
                       'steps': [{'range': [0, 40], 'color': "#dcfce7"}, {'range': [70, 100], 'color': "#fee2e2"}]}))
            fig.update_layout(height=250, margin=dict(l=20, r=20, t=40, b=20))
            col.plotly_chart(fig, use_container_width=True)

        st.markdown("<div class='section-header'>Step 3: Professional Findings & Action Plan</div>", unsafe_allow_html=True)
        
        pa, ha = st.columns(2)
        with pa:
            st.markdown(f"""
            <div class='action-card plumbing-card'>
                <h3>💧 Plumbing Analysis</h3>
                <b>Finding:</b> Pressure of {p_psi} PSI is critical. High risk of 'Water Hammer' damage.<br>
                <b>Diagnosis:</b> Aging lines ({p_age} yrs) require immediate stabilization.<br><br>
                <b>Required Parts:</b><br>
                • Commercial PRV Valve ($260)<br>
                • Gauge Kit ($45)<br>
                <span class='vendor-tag'>Sourced: {", ".join(selected_vendors[:1])}</span>
                <hr>
                <b>Estimated Flat Fee: <span class='price-big'>$750.00</span></b>
            </div>
            """, unsafe_allow_html=True)
            




        with ha:
            st.markdown(f"""
            <div class='action-card hvac-card'>
                <h3>🌬️ HVAC Analysis</h3>
                <b>Finding:</b> Thermal split of {h_split}°F indicates evaporator coil restriction.<br>
                <b>Diagnosis:</b> Inefficient heat exchange causing high energy burn.<br><br>
                <b>Required Parts:</b><br>
                • MERV 13 Filter ($75)<br>
                • Coil Cleaner ($40)<br>
                <span class='vendor-tag'>Sourced: {", ".join(selected_vendors[-1:])}</span>
                <hr>
                <b>Estimated Flat Fee: <span class='price-big'>$780.00</span></b>
            </div>
            """, unsafe_allow_html=True)
            

# --- TAB 2: VENDORS ---
with tab_vendors:
    st.markdown("<div class='section-header'>🏪 Supply Chain & Vendor Rates</div>", unsafe_allow_html=True)
    v_df = pd.DataFrame({
        "Vendor": ["Ferguson", "Grainger", "Home Depot", "Carrier"],
        "Service Entry": ["$150", "$185", "$99", "$210"],
        "Hourly Labor": ["$150", "$165", "$95", "$180"],
        "Parts Quality": ["Commercial", "Industrial", "Consumer", "OEM"]
    })
    st.table(v_df)
    
    

# --- TAB 3: COSTING ---
with tab_cost:
    st.markdown("<div class='section-header'>📈 Predicted Repair Reserves (2025-2026)</div>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("Daily Wear Cost", "$8.75", "Metro Surcharge")
    m2.metric("Weekly Reserve", "$61.25")
    m3.metric("Monthly Critical Budget", "$262.50")
    
    dates = pd.date_range(start="2025-12-01", periods=120, freq='D')
    chart_df = pd.DataFrame({
        "Date": dates,
        "System_Risk_Trend": [p_risk + (x*0.05) for x in range(120)]
    })
    st.plotly_chart(px.area(chart_df, x="Date", y="System_Risk_Trend", title="Infrastructure Degradation Curve"), use_container_width=True)
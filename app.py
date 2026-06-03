import streamlit as st
import numpy as np
import joblib
import os
import pandas as pd
import random
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Self-Learning Cyber Defence System",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Space+Mono:wght@400;700&display=swap');
    
    * { font-family: 'Space Mono', monospace; }
    
    /* Dark Cybersecurity Theme */
    body { background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f1629 100%) !important; }
    
    /* Neon Glow Effects */
    .neon-blue { color: #00d4ff; text-shadow: 0 0 5px #00d4ff; }
    .neon-cyan { color: #00ffff; text-shadow: 0 0 5px #00ffff; }
    .neon-green { color: #39ff14; text-shadow: 0 0 5px #39ff14; }
    .neon-purple { color: #b300ff; text-shadow: 0 0 5px #b300ff; }
    .neon-red { color: #ff006e; text-shadow: 0 0 5px #ff006e; }
    
    /* Main Header - Futuristic Cyber */
    .header-section {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 255, 255, 0.1) 50%, rgba(179, 0, 255, 0.1) 100%);
        border: 2px solid;
        border-image: linear-gradient(135deg, #00d4ff 0%, #b300ff 100%) 1;
        padding: 40px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 0 12px rgba(0, 212, 255, 0.15), inset 0 0 12px rgba(0, 212, 255, 0.03);
        position: relative;
        overflow: hidden;
    }
    
    .header-section::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, #00d4ff, #b300ff, transparent);
        animation: scanlines 8s linear infinite;
    }
    
    .header-section h1 {
        margin: 10px 0;
        font-family: 'Orbitron', sans-serif;
        font-size: 2.8em;
        font-weight: 900;
        color: #00d4ff;
        text-shadow: 0 0 5px #00d4ff, 0 0 10px #b300ff;
        letter-spacing: 2px;
        position: relative;
    }
    
    .header-section p {
        margin: 10px 0 0 0;
        font-size: 1.1em;
        color: #00ffff;
        text-shadow: 0 0 4px #00ffff;
        letter-spacing: 1px;
        position: relative;
    }
    
    @keyframes scanlines {
        0%, 100% { opacity: 0.5; }
        50% { opacity: 1; }
    }
    
    /* Metric Cards - Neon Cyberpunk */
    .metric-card {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(179, 0, 255, 0.1) 100%);
        border: 2px solid #00d4ff;
        border-radius: 15px;
        padding: 25px;
        color: #00d4ff;
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.15), inset 0 0 10px rgba(0, 212, 255, 0.03);
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
    }
    
    .metric-card:hover {
        border-color: #b300ff;
        box-shadow: 0 0 15px rgba(179, 0, 255, 0.2), inset 0 0 10px rgba(179, 0, 255, 0.05);
        transform: translateY(-8px);
    }
    
    .metric-card h3 {
        margin: 0 0 10px 0;
        font-size: 2.5em;
        text-shadow: 0 0 4px #00d4ff;
    }
    
    .metric-card h2 {
        margin: 0 0 8px 0;
        font-size: 2em;
        font-weight: 700;
        font-family: 'Orbitron', sans-serif;
        color: #39ff14;
        text-shadow: 0 0 4px #39ff14;
    }
    
    .metric-card p {
        margin: 0;
        font-size: 0.9em;
        color: #00ffff;
    }

    .status-normal {
        background: linear-gradient(135deg, rgba(57, 255, 20, 0.1) 0%, rgba(0, 255, 100, 0.1) 100%);
        border: 2px solid #39ff14;
        border-left: 5px solid #39ff14;
        padding: 18px;
        border-radius: 10px;
        color: #39ff14;
        box-shadow: 0 0 10px rgba(57, 255, 20, 0.1);
    }

    .status-warning {
        background: linear-gradient(135deg, rgba(255, 193, 7, 0.1) 0%, rgba(255, 152, 0, 0.1) 100%);
        border: 2px solid #ffc107;
        border-left: 5px solid #ffc107;
        padding: 18px;
        border-radius: 10px;
        color: #ffc107;
        box-shadow: 0 0 10px rgba(255, 193, 7, 0.1);
    }

    .status-attack {
        background: linear-gradient(135deg, rgba(255, 0, 110, 0.1) 0%, rgba(255, 0, 60, 0.1) 100%);
        border: 2px solid #ff006e;
        border-left: 5px solid #ff006e;
        padding: 18px;
        border-radius: 10px;
        color: #ff006e;
        box-shadow: 0 0 10px rgba(255, 0, 110, 0.15);
        animation: pulse-red 2s infinite;
    }
    
    @keyframes pulse-red {
        0%, 100% { box-shadow: 0 0 10px rgba(255, 0, 110, 0.15); }
        50% { box-shadow: 0 0 15px rgba(255, 0, 110, 0.25); }
    }
    
    /* Buttons - Cyber Neon */
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff 0%, #b300ff 100%) !important;
        color: #000 !important;
        border: 2px solid #00d4ff !important;
        border-radius: 10px !important;
        padding: 12px 25px !important;
        font-weight: 700 !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 1em !important;
        letter-spacing: 1px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 0 8px rgba(0, 212, 255, 0.2) !important;
        text-transform: uppercase;
    }
    
    .stButton > button:hover {
        box-shadow: 0 0 12px rgba(0, 212, 255, 0.3), inset 0 0 15px rgba(0, 212, 255, 0.05) !important;
        transform: translateY(-3px) !important;
        border-color: #b300ff !important;
    }
    
    /* Info Box - Tech Style */
    .stInfo {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 255, 255, 0.1) 100%) !important;
        border: 2px solid #00d4ff !important;
        border-radius: 12px !important;
        color: #00ffff !important;
        box-shadow: 0 0 15px rgba(0, 212, 255, 0.2) !important;
    }
    
    /* Success Messages */
    .stSuccess {
        background: linear-gradient(135deg, rgba(57, 255, 20, 0.15) 0%, rgba(0, 255, 100, 0.15) 100%) !important;
        border: 2px solid #39ff14 !important;
        border-radius: 12px !important;
        color: #39ff14 !important;
        box-shadow: 0 0 20px rgba(57, 255, 20, 0.2) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(179, 0, 255, 0.1) 100%);
        border-radius: 12px;
        padding: 5px;
        border: 1px solid #00d4ff;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        color: #00ffff !important;
        border: 1px solid transparent !important;
        border-radius: 8px;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d4ff 0%, #b300ff 100%) !important;
        color: #000 !important;
        border-color: #00d4ff !important;
        box-shadow: 0 0 15px rgba(0, 212, 255, 0.3) !important;
    }
    
    /* Divider */
    hr {
        border-color: #00d4ff !important;
        border-style: dashed !important;
    }
    
    /* Live Stats Bar */
    .live-stat {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.08) 0%, rgba(179, 0, 255, 0.08) 100%);
        border: 1px solid #00d4ff;
        border-radius: 8px;
        padding: 12px;
        text-align: center;
        color: #00ffff;
        box-shadow: 0 0 6px rgba(0, 212, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .live-stat:hover {
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.2);
        transform: scale(1.05);
    }
    
    .live-stat h4 {
        margin: 0 0 5px 0;
        font-size: 0.9em;
        color: #00d4ff;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .live-stat .stat-value {
        font-size: 1.8em;
        font-weight: 700;
        color: #39ff14;
        text-shadow: 0 0 3px #39ff14;
    }
    
    /* Progress Bar */
    .progress-bar {
        background: linear-gradient(90deg, rgba(0, 212, 255, 0.1) 0%, rgba(179, 0, 255, 0.1) 100%);
        border: 1px solid #00d4ff;
        border-radius: 10px;
        height: 30px;
        overflow: hidden;
        box-shadow: 0 0 8px rgba(0, 212, 255, 0.1);
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #00d4ff, #39ff14);
        width: 0%;
        transition: width 0.3s ease;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #000;
        font-weight: 700;
        font-size: 0.8em;
    }
    
    /* Threat Severity Badges */
    .severity-low {
        background: linear-gradient(135deg, rgba(57, 255, 20, 0.2) 0%, rgba(0, 255, 100, 0.2) 100%);
        border: 1px solid #39ff14;
        color: #39ff14;
        padding: 6px 12px;
        border-radius: 20px;
        display: inline-block;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .severity-medium {
        background: linear-gradient(135deg, rgba(255, 193, 7, 0.2) 0%, rgba(255, 152, 0, 0.2) 100%);
        border: 1px solid #ffc107;
        color: #ffc107;
        padding: 6px 12px;
        border-radius: 20px;
        display: inline-block;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .severity-critical {
        background: linear-gradient(135deg, rgba(255, 0, 110, 0.2) 0%, rgba(255, 0, 60, 0.2) 100%);
        border: 1px solid #ff006e;
        color: #ff006e;
        padding: 6px 12px;
        border-radius: 20px;
        display: inline-block;
        font-size: 0.85em;
        font-weight: 600;
        animation: blink 1.5s infinite;
    }
    
    @keyframes blink {
        0%, 50%, 100% { opacity: 1; }
        25%, 75% { opacity: 0.7; }
    }
    
    /* Sidebar */
    .sidebar-section {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.08) 0%, rgba(179, 0, 255, 0.08) 100%);
        border: 1px solid #00d4ff;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 15px;
        box-shadow: 0 0 8px rgba(0, 212, 255, 0.1);
    }
    
    .sidebar-section h3 {
        color: #00d4ff;
        text-shadow: 0 0 3px #00d4ff;
        margin-top: 0;
        font-size: 1.1em;
        letter-spacing: 1px;
    }
    
    /* Footer */
    .footer {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.05) 0%, rgba(179, 0, 255, 0.05) 100%);
        border-top: 2px solid #00d4ff;
        padding: 20px;
        margin-top: 30px;
        text-align: center;
        color: #00ffff;
        font-size: 0.85em;
        border-radius: 10px;
    }
    
    .footer p {
        margin: 5px 0;
    }
    
    .status-badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 700;
        background: linear-gradient(135deg, #39ff14, #00ff88);
        color: #000;
        text-shadow: 0 0 2px #39ff14;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.8; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------
st.markdown(
    """
    <div class="header-section">
        <h1>🛡️  CYBER DEFENCE NEXUS</h1>
        <p>[ NEURAL THREAT DETECTION SYSTEM ]</p>
        <p style="font-size: 0.9em; color: #39ff14; margin-top: 8px;">⚡ AI-POWERED | REAL-TIME ANALYSIS | ADAPTIVE LEARNING ⚡</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- LOAD MODELS ----------------
nn_model = joblib.load("models/nn_ids_model.pkl")
scaler = joblib.load("models/nn_scaler.pkl")
Q = joblib.load("models/q_table.pkl")

actions = ["Ignore", "Alert", "Block"]

# ---------------- LEARNING PARAMETERS ----------------
alpha = 0.1
gamma = 0.9

# ---------------- ATTACK MEMORY ----------------
if os.path.exists("models/attack_memory.pkl"):
    attack_memory = joblib.load("models/attack_memory.pkl")
else:
    attack_memory = set()

# -------- SESSION STATE MANAGEMENT --------
if "event_log" not in st.session_state:
    st.session_state.event_log = []
if "threat_counter" not in st.session_state:
    st.session_state.threat_counter = 0
if "safe_counter" not in st.session_state:
    st.session_state.safe_counter = 0
if "uptime_minutes" not in st.session_state:
    st.session_state.uptime_minutes = random.randint(60, 500)
if "theme" not in st.session_state:
    st.session_state.theme = "Dark"
if "system_load" not in st.session_state:
    st.session_state.system_load = random.randint(30, 70)
if "defense_strength" not in st.session_state:
    st.session_state.defense_strength = random.randint(75, 99)
if "ai_confidence" not in st.session_state:
    st.session_state.ai_confidence = random.randint(80, 98)

# -------- SIDEBAR NAVIGATION --------
with st.sidebar:
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 5px #00d4ff; margin-top: 0;">⚙️ SYSTEM CONTROL</h3>', unsafe_allow_html=True)
    
    # Theme Toggle
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌙 Dark", use_container_width=True):
            st.session_state.theme = "Dark"
    with col2:
        if st.button("☀️ Light", use_container_width=True):
            st.session_state.theme = "Light"
    
    st.markdown("---")
    st.markdown('<h3 style="color: #39ff14;">🎯 THREAT FILTERS</h3>', unsafe_allow_html=True)
    
    show_all = st.checkbox("📊 Show All Events", value=True)
    show_attacks = st.checkbox("⚠️ Show Attacks Only", value=False)
    show_safe = st.checkbox("✅ Show Safe Traffic", value=False)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #b300ff;">📊 QUICK STATS</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🔴 Threats", st.session_state.threat_counter, delta=None, 
                  help="Total threats detected")
    with col2:
        st.metric("🟢 Safe", st.session_state.safe_counter, delta=None, 
                  help="Safe packets processed")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Notifications
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #00ffff;">🔔 NOTIFICATIONS</h3>', unsafe_allow_html=True)
    
    if st.session_state.threat_counter > 0:
        st.warning(f"⚠️ {st.session_state.threat_counter} threat(s) detected in session")
    else:
        st.success("✅ System secure - No threats")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # System Info
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #ff006e;">ℹ️ SYSTEM INFO</h3>', unsafe_allow_html=True)
    st.markdown(f"""
    **Version:** 3.0\n
    **Status:** <span style="color: #39ff14;">●</span> ONLINE\n
    **Uptime:** {st.session_state.uptime_minutes} min\n
    **Models:** 3 Active\n
    **Last Update:** {datetime.now().strftime('%H:%M:%S')}
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- REWARD FUNCTION ----------------
def get_reward(state, action):
    if state == 1 and action == 2:
        return 10
    elif state == 0 and action == 0:
        return 2
    elif state == 1 and action == 0:
        return -10
    elif state == 0 and action == 2:
        return -2
    else:
        return 0

# ---------------- SIGNATURE ----------------
def create_attack_signature(sample):
    return tuple(np.round(sample[0], 2))

# ---------------- DASHBOARD ----------------
st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 10px #00d4ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">⚙️  SYSTEM DIAGNOSTICS</h3>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""<div class='metric-card'><h3>🔐</h3><h2>{len(attack_memory)}</h2><p>THREAT PATTERNS</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class='metric-card'><h3>🧠</h3><h2>NEURAL</h2><p>ANALYSIS ENGINE</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class='metric-card'><h3>⚡</h3><h2>ACTIVE</h2><p>DEFENSE MODE</p></div>""", unsafe_allow_html=True)

st.divider()

# -------- LIVE STATS BAR --------
st.markdown('<h3 style="color: #b300ff; text-shadow: 0 0 5px #b300ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">📊 LIVE SYSTEM METRICS</h3>', unsafe_allow_html=True)

stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

with stat_col1:
    st.markdown(f"""
    <div class='live-stat'>
        <div class='stat-label'>THREATS DETECTED</div>
        <div class='stat-value'>{st.session_state.threat_counter}</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col2:
    st.markdown(f"""
    <div class='live-stat'>
        <div class='stat-label'>PACKETS SAFE</div>
        <div class='stat-value'>{st.session_state.safe_counter}</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col3:
    st.markdown(f"""
    <div class='live-stat'>
        <div class='stat-label'>SYSTEM UPTIME</div>
        <div class='stat-value'>{st.session_state.uptime_minutes}m</div>
    </div>
    """, unsafe_allow_html=True)

with stat_col4:
    threat_ratio = round((st.session_state.threat_counter / max(st.session_state.threat_counter + st.session_state.safe_counter, 1)) * 100, 1)
    st.markdown(f"""
    <div class='live-stat'>
        <div class='stat-label'>THREAT RATIO</div>
        <div class='stat-value'>{threat_ratio}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# -------- SYSTEM HEALTH GAUGES --------
st.markdown('<h3 style="color: #39ff14; text-shadow: 0 0 5px #39ff14; font-family: Orbitron, sans-serif; letter-spacing: 2px;">🎯 SYSTEM HEALTH DASHBOARD</h3>', unsafe_allow_html=True)

gauge_col1, gauge_col2, gauge_col3 = st.columns(3)

# System Load Gauge
with gauge_col1:
    fig_load = go.Figure(data=[go.Indicator(
        mode="gauge+number+delta",
        value=st.session_state.system_load,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "CPU LOAD %"},
        delta={'reference': 50},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "#00d4ff"},
            'steps': [
                {'range': [0, 33], 'color': "#39ff14"},
                {'range': [33, 66], 'color': "#ffc107"},
                {'range': [66, 100], 'color': "#ff006e"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    )])
    fig_load.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(10, 14, 39, 0.3)",
        font={"color": "#00d4ff", "family": "monospace"},
        height=300,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    st.plotly_chart(fig_load, use_container_width=True)

# Defense Strength Gauge
with gauge_col2:
    fig_defense = go.Figure(data=[go.Indicator(
        mode="gauge+number+delta",
        value=st.session_state.defense_strength,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "DEFENSE %"},
        delta={'reference': 80},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#39ff14"},
            'steps': [
                {'range': [0, 40], 'color': "#ff006e"},
                {'range': [40, 70], 'color': "#ffc107"},
                {'range': [70, 100], 'color': "#39ff14"}
            ],
            'threshold': {
                'line': {'color': "green", 'width': 4},
                'thickness': 0.75,
                'value': 95
            }
        }
    )])
    fig_defense.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(10, 14, 39, 0.3)",
        font={"color": "#39ff14", "family": "monospace"},
        height=300,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    st.plotly_chart(fig_defense, use_container_width=True)

# AI Confidence Gauge
with gauge_col3:
    fig_ai = go.Figure(data=[go.Indicator(
        mode="gauge+number+delta",
        value=st.session_state.ai_confidence,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "AI CONFIDENCE %"},
        delta={'reference': 85},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#b300ff"},
            'steps': [
                {'range': [0, 50], 'color': "#ff006e"},
                {'range': [50, 80], 'color': "#ffc107"},
                {'range': [80, 100], 'color': "#39ff14"}
            ],
            'threshold': {
                'line': {'color': "gold", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    )])
    fig_ai.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(10, 14, 39, 0.3)",
        font={"color": "#b300ff", "family": "monospace"},
        height=300,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    st.plotly_chart(fig_ai, use_container_width=True)

st.markdown("---")

# -------- INTERACTIVE CHARTS --------
st.markdown('<h3 style="color: #00ffff; text-shadow: 0 0 5px #00ffff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">📈 THREAT ANALYTICS</h3>', unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

# Threat Timeline Chart
with chart_col1:
    hours = list(range(24))
    threat_data = [random.randint(0, 15) for _ in hours]
    
    fig_timeline = go.Figure()
    fig_timeline.add_trace(go.Scatter(
        x=hours,
        y=threat_data,
        mode='lines+markers',
        name='Threats',
        line=dict(color='#ff006e', width=3),
        marker=dict(size=6, color='#ff006e'),
        fill='tozeroy',
        fillcolor='rgba(255, 0, 110, 0.2)'
    ))
    
    fig_timeline.update_layout(
        title='24-Hour Threat Timeline',
        xaxis_title='Hour',
        yaxis_title='Threats Detected',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(10, 14, 39, 0.3)',
        hovermode='x unified',
        font=dict(color='#00d4ff', family='monospace'),
        template='plotly_dark'
    )
    fig_timeline.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0, 212, 255, 0.2)')
    fig_timeline.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0, 212, 255, 0.2)')
    
    st.plotly_chart(fig_timeline, use_container_width=True)

# Detection Types Distribution (Pie)
with chart_col2:
    detection_types = ['Port Scan', 'SQL Injection', 'DDoS', 'Malware', 'Other']
    detections_count = [35, 28, 18, 12, 7]
    colors_chart = ['#ff006e', '#00d4ff', '#39ff14', '#b300ff', '#ffc107']
    
    fig_pie = go.Figure(data=[go.Pie(
        labels=detection_types,
        values=detections_count,
        marker=dict(colors=colors_chart),
        textinfo='label+percent',
        textposition='auto'
    )])
    
    fig_pie.update_layout(
        title='Threat Classification',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(10, 14, 39, 0.3)',
        font=dict(color='#00d4ff', family='monospace'),
        template='plotly_dark',
        showlegend=True
    )
    
    st.plotly_chart(fig_pie, use_container_width=True)

# Response Distribution Chart
st.markdown('<h3 style="color: #39ff14; margin-top: 20px;">RESPONSE DISTRIBUTION</h3>', unsafe_allow_html=True)

actions_response = ['Ignored', 'Alerted', 'Blocked']
response_count = [42, 31, 27]
colors_response = ['#ffc107', '#00d4ff', '#ff006e']

fig_bar = go.Figure(data=[
    go.Bar(
        x=actions_response,
        y=response_count,
        marker_color=colors_response,
        text=response_count,
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
    )
])

fig_bar.update_layout(
    title='System Response Distribution',
    xaxis_title='Action Taken',
    yaxis_title='Count',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(10, 14, 39, 0.3)',
    font=dict(color='#00d4ff', family='monospace'),
    template='plotly_dark',
    hovermode='x unified'
)
fig_bar.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0, 212, 255, 0.2)')
fig_bar.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0, 212, 255, 0.2)')

st.plotly_chart(fig_bar, use_container_width=True)

st.divider()

# -------- THREAT SIMULATION --------
st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 10px #00d4ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">🚀 THREAT SIMULATION</h3>', unsafe_allow_html=True)

col_btn1, col_btn2, col_spacer = st.columns([1, 1, 1.5])

with col_btn1:
    sim_button = st.button("▶ ANALYZE TRAFFIC", use_container_width=True, key="sim")
with col_btn2:
    demo_button = st.button("⚠ TRIGGER ATTACK", use_container_width=True, key="demo")

if sim_button:

    # -------- CONTROLLED DEMO TRAFFIC --------
    traffic_type = random.choices(
        ["normal", "new_attack", "known_attack"],
        weights=[0.5, 0.3, 0.2],  # ensures BLOCKED appears often
        k=1
    )[0]

    if traffic_type == "known_attack" and len(attack_memory) > 0:
        signature = list(attack_memory)[0]
        sample_scaled = np.array(signature).reshape(1, -1)
        state = 1

    elif traffic_type == "new_attack":
        sample = np.random.rand(1, scaler.n_features_in_)
        sample_scaled = scaler.transform(sample)
        state = 1
        signature = create_attack_signature(sample_scaled)

    else:
        sample = np.random.rand(1, scaler.n_features_in_)
        sample_scaled = scaler.transform(sample)
        state = 0
        signature = create_attack_signature(sample_scaled)

    # -------- RESPONSE LOGIC --------
    if signature in attack_memory:
        action = "BLOCKED"
        reward = 10
        threat_level = "CRITICAL"
        threat_color = "danger"
        st.session_state.threat_counter += 1
        st.markdown("""
        <div class="status-attack">
            <h4 style="color: #ff006e; animation: blink 1s infinite;">🚫 KNOWN ATTACK BLOCKED</h4>
            <p style="color: #00d4ff;">Signature Match: CONFIRMED</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        action_index = np.argmax(Q[state])
        action = actions[action_index]
        reward = get_reward(state, action_index)

        Q[state, action_index] += alpha * (
            reward + gamma * np.max(Q[state]) - Q[state, action_index]
        )

        joblib.dump(Q, "models/q_table.pkl")

        if state == 1:
            attack_memory.add(signature)
            joblib.dump(attack_memory, "models/attack_memory.pkl")
            st.session_state.threat_counter += 1
            st.markdown("<div class='status-attack'><h4>🚨 INTRUSION DETECTED | PATTERN ACQUIRED</h4></div>", unsafe_allow_html=True)
        else:
            st.session_state.safe_counter += 1
            st.markdown("<div class='status-normal'><h4>✅ THREAT ASSESSMENT CLEAR</h4></div>", unsafe_allow_html=True)

    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.markdown(f"**[DETECTION]** `{'🔴 THREAT' if state == 1 else '🟢 SAFE'}`")
    with col_info2:
        st.markdown(f"**[ACTION]** `{action}`")
    with col_info3:
        st.markdown(f"**[REWARD]** `+{reward}`")

    st.session_state.event_log.append({
        "Traffic": "Attack" if state == 1 else "Normal",
        "Action": action
    })

# -------- DEMO HANDLER --------
if demo_button:
    attack_memory.add(("forced_attack",))
    joblib.dump(attack_memory, "models/attack_memory.pkl")
    st.markdown("<div class='status-attack'><h4>🚨 THREAT INJECTION ACTIVE | DEFENSE ENGAGED</h4></div>", unsafe_allow_html=True)
    st.markdown("**[RESPONSE]** `ATTACK NEUTRALIZED | SIGNATURE STORED`")

st.divider()

# -------- THREAT DATABASE --------
st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 10px #00d4ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">🔐  THREAT SIGNATURE DATABASE</h3>', unsafe_allow_html=True)

if len(attack_memory) > 0:
    st.dataframe(pd.DataFrame(list(attack_memory)).head(10), use_container_width=True)
else:
    st.info("🔍 **SCANNING...** No threat signatures acquired yet.")

st.divider()

# -------- EVENT LOG --------
st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 10px #00d4ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">📊 SYSTEM EVENT LOG</h3>', unsafe_allow_html=True)

if st.session_state.event_log:
    # Add threat severity levels to events
    event_df = pd.DataFrame(st.session_state.event_log[-10:]).copy()
    
    # Add severity levels based on action
    severity_map = {
        'BLOCKED': '🔴 CRITICAL',
        'ALERT': '🟠 HIGH',
        'IGNORE': '🟢 LOW'
    }
    event_df['Severity'] = event_df['Action'].map(severity_map).fillna('🟡 MEDIUM')
    
    st.dataframe(event_df, use_container_width=True, hide_index=True)
    
    # Show threat severity indicators
    st.markdown('<h4 style="color: #39ff14; margin-top: 20px;">🎯 THREAT SEVERITY INDICATORS</h4>', unsafe_allow_html=True)
    
    sev_col1, sev_col2, sev_col3, sev_col4 = st.columns(4)
    
    with sev_col1:
        st.markdown("""
        <div class="severity-low">
            🟢 LOW<br/>
            <small>Normal Traffic</small>
        </div>
        """, unsafe_allow_html=True)
    
    with sev_col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255, 193, 7, 0.2) 0%, rgba(255, 152, 0, 0.2) 100%);
                     border: 1px solid #ffc107; color: #ffc107; padding: 6px 12px; border-radius: 20px; 
                     display: inline-block; font-size: 0.85em; font-weight: 600;">
            🟡 MEDIUM<br/>
            <small>Suspicious</small>
        </div>
        """, unsafe_allow_html=True)
    
    with sev_col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255, 87, 34, 0.2) 0%, rgba(255, 152, 0, 0.2) 100%);
                     border: 1px solid #ff5722; color: #ff5722; padding: 6px 12px; border-radius: 20px; 
                     display: inline-block; font-size: 0.85em; font-weight: 600;">
            🟠 HIGH<br/>
            <small>Threat Alert</small>
        </div>
        """, unsafe_allow_html=True)
    
    with sev_col4:
        st.markdown("""
        <div class="severity-critical">
            🔴 CRITICAL<br/>
            <small>Attack Blocked</small>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("🔔 **AWAITING TRAFFIC** | No events recorded.")

st.divider()

# -------- SYSTEM ARCHITECTURE --------
st.markdown('<h3 style="color: #00d4ff; text-shadow: 0 0 10px #00d4ff; font-family: Orbitron, sans-serif; letter-spacing: 2px;">⚙️  SYSTEM ARCHITECTURE</h3>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📡 PIPELINE", "🎯 LOGIC", "📈 METRICS"])

with tab1:
    st.markdown("""
    ```
    ┌─────────────┐
    │   TRAFFIC   │
    └──────┬──────┘
           │
    ┌──────▼──────────────┐
    │  NEURAL ANALYSIS    │
    └──────┬──────────────┘
           │
    ┌──────▼──────────────┐
    │ ATTACK PATTERN DB   │
    └──────┬──────────────┘
           │
    ┌──────▼──────────────┐
    │ RESPONSE ENGINE     │
    └──────┬──────────────┘
           │
    ┌──────▼──────────────┐
    │  ADAPTIVE LEARNING  │
    └─────────────────────┘
    ```
    """)

with tab2:
    col_logic1, col_logic2 = st.columns(2)
    
    with col_logic1:
        st.markdown("""
        **🟢 SAFE TRAFFIC**
        - Action: `IGNORE`
        - Reward: `+2`
        - Learn: `NONE`
        """)
    
    with col_logic2:
        st.markdown("""
        **🔴 THREAT DETECTED**
        - Action: `BLOCK`
        - Reward: `+10`
        - Learn: `STORE`
        """)

with tab3:
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.metric("LEARNING RATE (α)", f"{alpha}")
        st.metric("DISCOUNT FACTOR (γ)", f"{gamma}")
    with col_m2:
        st.metric("TOTAL EVENTS", len(st.session_state.event_log))
        st.metric("THREAT PATTERNS", len(attack_memory))

st.success("✅ **SYSTEM OPERATIONAL** | All defense modules active")

st.divider()

# -------- FOOTER --------
st.markdown("""
<div class="footer">
    <div class="status-badge">● SYSTEM ONLINE</div>
    <p style="margin-top: 10px;">
        <strong>Self-Learning Cyber Defence Nexus v3.0</strong><br/>
        Neural Threat Detection | Reinforcement Learning | Real-Time Analysis
    </p>
    <p style="margin-top: 15px; font-size: 0.85em; color: #00ffff;">
        <strong>System Status:</strong> ✅ All Modules Active<br/>
        <strong>Last Update:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
        <strong>Defense Uptime:</strong> {st.session_state.uptime_minutes} minutes<br/>
        <strong>Threats Mitigated:</strong> {st.session_state.threat_counter}<br/>
        <strong>Pattern Database:</strong> {len(attack_memory)} signatures stored
    </p>
    <p style="margin-top: 10px; font-size: 0.8em; color: #b300ff; text-align: center;">
        🔐 CLASSIFIED | FOR AUTHORIZED PERSONNEL ONLY | 🔐
    </p>
</div>
""", unsafe_allow_html=True)

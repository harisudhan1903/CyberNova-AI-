import streamlit as st
import pandas as pd
import joblib
import time
import numpy as np
import plotly.graph_objects as go
from streamlit_option_menu import option_menu

# Load models
incident_model = joblib.load("models/incident_model.pkl")
threat_model = joblib.load("models/threat_model.pkl")
green_model = joblib.load("models/green_model.pkl")

st.set_page_config(page_title="Central hub for intelligent IT operations", layout="wide")

# -------- Hacker Theme CSS with Matrix Background --------
st.markdown("""
    <style>
        body {
            background-color: #000000;
            color: #00ffea;
            font-family: 'Consolas';
        }
        .title-text {
            font-size: 38px;
            text-align: center;
            color: #00ffea;
            text-shadow: 0px 0px 15px #00ffea;
        }
        .matrix-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: url('https://i.gifer.com/7VE.gif') repeat;
            opacity: 0.05;
            z-index: -1;
        }
        .info-card {
            padding: 15px;
            border-radius: 8px;
            background: rgba(0, 255, 150, 0.05);
            border: 1px solid #00ffea;
            margin-bottom: 8px;
        }
    </style>
    <div class="matrix-bg"></div>
""", unsafe_allow_html=True)

st.markdown('<p class="title-text">Central hub for intelligent IT operations</p>', unsafe_allow_html=True)
st.markdown("<hr style='border:1px solid #00ffea;'>", unsafe_allow_html=True)

# ---------- Navigation Bar ----------
selected_tab = option_menu(
    None,
    ["Incident Monitoring", "Cybersecurity Threats", "Green Cloud Optimization"],
    icons=["tools", "shield-lock", "cloud-upload"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"background-color": "#111"},
        "icon": {"color": "#00ffea", "font-size": "20px"},
        "nav-link": {"color": "#00ffea", "font-size": "16px"},
        "nav-link-selected": {"background-color": "#00ffea", "color": "black"},
    },
)

# ---------------- INCIDENT MONITORING ----------------
if selected_tab == "Incident Monitoring":
    st.subheader("🛠 Real-Time IT Incident Monitoring")
    logs_df = pd.read_csv("data/server_logs.csv")
    log_container = st.empty()
    chart_container = st.empty()

    cpu_vals, mem_vals, disk_vals = [], [], []

    for _ in range(20):
        row = logs_df.sample(1)
        cpu = row["cpu_usage"].values[0]
        mem = row["memory_usage"].values[0]
        disk = row["disk_io"].values[0]
        features = row[["cpu_usage", "memory_usage", "disk_io", "network_latency"]]
        prediction = incident_model.predict(features)[0]

        cpu_vals.append(cpu)
        mem_vals.append(mem)
        disk_vals.append(disk)

        with log_container.container():
            st.markdown('<div class="info-card">📥 Incoming Server Log</div>', unsafe_allow_html=True)
            st.dataframe(row)

        fig = go.Figure(data=[go.Scatter3d(
            x=cpu_vals, y=mem_vals, z=disk_vals,
            mode='markers+lines',
            marker=dict(size=6, color=cpu_vals, colorscale='Viridis', opacity=0.8)
        )])
        fig.update_layout(scene=dict(
            xaxis_title='CPU Usage %',
            yaxis_title='Memory Usage %',
            zaxis_title='Disk I/O'),
            template="plotly_dark", height=400)
        chart_container.plotly_chart(fig, use_container_width=True)

        if prediction == 1:
            st.error("🚨 Incident Predicted! Auto-Healing triggered...")
        else:
            st.success("✅ System Healthy. No issues detected.")
        time.sleep(1)

# ---------------- CYBERSECURITY THREATS ----------------
elif selected_tab == "Cybersecurity Threats":
    st.subheader("🔐 Real-Time Cyber Threat Detection")
    threat_df = pd.read_csv("data/threat_logs.csv")
    log_container = st.empty()
    chart_container = st.empty()

    attack_counts = {"Failed Logins":0, "Port Scan":0, "Data Theft":0, "Suspicious Files":0}

    for _ in range(20):
        row = threat_df.sample(1)
        features = row[["failed_logins", "unusual_port_access", "file_changes", "data_exfiltration"]]
        prediction = threat_model.predict(features)[0]

        if row["failed_logins"].values[0] > 10:
            attack_counts["Failed Logins"] += 1
        if row["unusual_port_access"].values[0] == 1:
            attack_counts["Port Scan"] += 1
        if row["data_exfiltration"].values[0] > 500:
            attack_counts["Data Theft"] += 1
        if row["file_changes"].values[0] > 5:
            attack_counts["Suspicious Files"] += 1

        with log_container.container():
            st.markdown('<div class="info-card">📥 Incoming Network Log</div>', unsafe_allow_html=True)
            st.dataframe(row)

        fig = go.Figure(data=[go.Bar(
            x=list(attack_counts.keys()),
            y=list(attack_counts.values()),
            marker_color='red'
        )])
        fig.update_layout(template="plotly_dark", title="Live Attack Types Frequency", height=400)
        chart_container.plotly_chart(fig, use_container_width=True)

        if prediction == 1:
            st.error("🚨 Cybersecurity Threat Detected! Auto-response executed...")
        else:
            st.success("✅ No current threats detected.")
        time.sleep(1)

# ---------------- GREEN CLOUD OPTIMIZATION ----------------
else:
    st.subheader("🌱 AI-Powered Green Cloud Optimization")
    green_df = pd.read_csv("data/green_cloud_logs.csv")
    log_container = st.empty()
    chart_container = st.empty()

    power_vals, carbon_vals = [], []

    for _ in range(20):
        row = green_df.sample(1)
        features = row[["server_cpu_usage", "server_memory_usage", "active_users"]]
        predicted_power = green_model.predict(features)[0]
        predicted_carbon = predicted_power * 0.0007

        power_vals.append(predicted_power)
        carbon_vals.append(predicted_carbon)

        with log_container.container():
            st.markdown('<div class="info-card">📥 Cloud Usage Log</div>', unsafe_allow_html=True)
            st.dataframe(row)

        fig = go.Figure(data=[go.Scatter3d(
            x=list(range(len(power_vals))),
            y=power_vals,
            z=carbon_vals,
            mode='markers+lines',
            marker=dict(size=5, color=power_vals, colorscale='Electric', opacity=0.9)
        )])
        fig.update_layout(scene=dict(
            xaxis_title='Time',
            yaxis_title='Power Usage (W)',
            zaxis_title='Carbon Emission (kg CO2)'
        ), template="plotly_dark", height=400)
        chart_container.plotly_chart(fig, use_container_width=True)

        if row["server_cpu_usage"].values[0] < 30 and row["active_users"].values[0] < 100:
            st.success("💡 Suggestion: Scale down unused VMs to save energy.")
        else:
            st.warning("⚙️ System running at normal capacity.")
        time.sleep(1)

import os
import requests
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="OceanEmbed-NIO", page_icon="🌊", layout="wide")
API_URL = os.getenv("OCEANEMBED_API_URL", "http://127.0.0.1:8000")

st.title("🌊 OceanEmbed-NIO")
st.subheader("Multimodal Ocean Intelligence & Subsurface Temperature Prototype")
st.caption("North Indian Ocean • SIH26066")

st.warning(
    "DEMO MODE: The current backend model is trained on synthetic data. "
    "It is not an operational forecast, validated cyclone warning, or real ARGO evaluation."
)

with st.sidebar:
    st.header("Ocean input conditions")
    sst = st.slider("SST (°C)", 20.0, 35.0, 29.0, 0.1)
    ssh = st.slider("SSH anomaly (m)", -0.50, 0.60, 0.15, 0.01)
    chl = st.slider("Chlorophyll-a", 0.01, 2.00, 0.45, 0.01)
    sss = st.slider("SSS (PSU)", 30.0, 38.0, 34.2, 0.1)
    depth = st.selectbox("Target depth (m)", [50, 100, 150, 200], index=1)
    run = st.button("Run prediction", type="primary")

payload = {"sst": sst, "ssh": ssh, "chl": chl, "sss": sss, "depth": depth}

try:
    health = requests.get(f"{API_URL}/health", timeout=3).json()
    st.sidebar.success(f"Backend: {health['status']}")
except requests.RequestException:
    st.error(f"Cannot connect to backend at {API_URL}. Start it with: uvicorn backend.main:app --reload")
    st.stop()

if "result" not in st.session_state or run:
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=30)
        response.raise_for_status()
        st.session_state.result = response.json()
    except requests.RequestException as exc:
        st.error(f"Prediction request failed: {exc}")
        st.stop()

result = st.session_state.result
st.markdown("### Current input conditions")
cols = st.columns(5)
for col, label, value in zip(cols, ["SST", "SSH", "CHL", "SSS", "Depth"],
                             [f"{sst:.1f} °C", f"{ssh:.2f} m", f"{chl:.2f}", f"{sss:.1f} PSU", f"{depth} m"]):
    col.metric(label, value)

st.markdown("### Backend prediction")
cols = st.columns(4)
cols[0].metric(f"Temperature at {depth} m", f"{result['predicted_temperature_c']:.2f} °C")
cols[1].metric("Cyclone/ocean risk", f"{result['cyclone_ocean_risk']:.0f}/100", result["cyclone_risk_label"])
cols[2].metric("SST anomaly", f"{result['sst_anomaly_c']:+.2f} °C")
cols[3].metric("Ecosystem risk", f"{result['ecosystem_risk']:.0f}/100", result["ecosystem_risk_label"])
st.caption(f"Model: {result['model_type']} • Tree spread: {result['model_tree_spread_c']:.3f} °C")

profile_response = requests.post(f"{API_URL}/profile", json={**payload, "depths": [0, 50, 100, 150, 200, 300, 500]}, timeout=30)
profile_response.raise_for_status()
profile = profile_response.json()["profile"]
df = pd.DataFrame(profile)

st.markdown("### Temperature–depth profile")
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["temperature_c"], y=df["depth_m"], mode="lines+markers", name="Demo profile"))
fig.update_yaxes(autorange="reversed", title="Depth (m)")
fig.update_xaxes(title="Temperature (°C)")
fig.update_layout(height=430)
st.plotly_chart(fig, use_container_width=True)
st.dataframe(df, use_container_width=True, hide_index=True)

st.markdown("### Ocean indicators")
ind = requests.post(f"{API_URL}/indicators", json=payload, timeout=30).json()
a, b, c = st.columns(3)
a.metric("Marine heatwave index", f"{ind['marine_heatwave_index']:.1f}/100")
b.metric("Upper-ocean heat content", "Not calculated" if ind["upper_ocean_heat_content"] is None else ind["upper_ocean_heat_content"])
c.metric("Thermocline depth", "Not calculated" if ind["thermocline_depth_m"] is None else ind["thermocline_depth_m"])
st.info(ind["note"])

with st.expander("Synthetic validation demonstration"):
    val = requests.post(f"{API_URL}/validate", json={"n_samples": 40, "noise_std": 0.35}, timeout=30).json()
    st.write(val)
    st.warning(val["warning"])

st.caption("OceanEmbed-NIO • Frontend: Streamlit • Backend: FastAPI • Baseline: synthetic-data Random Forest")

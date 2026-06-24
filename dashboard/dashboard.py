import streamlit as st
import json
import os
from collections import Counter
import pandas as pd
import plotly.express as px
import glob


from streamlit_autorefresh import st_autorefresh
# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="AutoCortex AI",
    page_icon="🚗",
    layout="wide"
)

st_autorefresh(
    interval=3000,
    key="autocortex_refresh"
)

# ---------------------------------
# LOAD EVENTS
# ---------------------------------

EVENT_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "memory",
    "events.json"
)

# Agar root se run ho raha ho
if not os.path.exists(EVENT_FILE):
    EVENT_FILE = "memory/events.json"

with open(EVENT_FILE, "r") as f:
    events = json.load(f)

if len(events) == 0:
    st.warning("No hazard data found.")
    st.stop()

# ---------------------------------
# DATA PROCESSING
# ---------------------------------

hazards = [e["hazard"] for e in events]
risk_scores = [e["risk_score"] for e in events]

counter = Counter(hazards)

latest_event = events[-1]

avg_risk = sum(risk_scores) / len(risk_scores)

high_risk_events = len(
    [r for r in risk_scores if r >= 85]
)

if avg_risk >= 85:
    route_risk = "HIGH"
    risk_color = "🔴"

elif avg_risk >= 75:
    route_risk = "MEDIUM"
    risk_color = "🟠"

else:
    route_risk = "LOW"
    risk_color = "🟢"

# ---------------------------------
# HEADER
# ---------------------------------

st.title("🚗 AutoCortex AI")

st.markdown(
"""
### Road Hazard Intelligence Platform

**Edge AI • Connected Vehicles • Predictive Safety**
"""
)

st.divider()

# ---------------------------------
# KPI CARDS
# ---------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Total Hazards",
        len(events)
    )

with c2:
    st.metric(
        "Average Risk",
        round(avg_risk, 1)
    )

with c3:
    st.metric(
        "High Risk Events",
        high_risk_events
    )

with c4:
    st.metric(
        "Route Risk",
        route_risk
    )

st.divider()

# ---------------------------------
# AI CONFIDENCE + RISK GAUGE
# ---------------------------------

st.subheader("🧠 AI Risk Assessment")

confidence = 90

g1, g2 = st.columns(2)

with g1:

    st.metric(
        "AI Confidence",
        f"{confidence}%"
    )

with g2:

    st.metric(
        "Risk Score",
        f"{avg_risk:.1f}/100"
    )

st.progress(int(avg_risk))

# ---------------------------------
# RISK PANEL
# ---------------------------------

left, right = st.columns([2,1])

with left:

    st.subheader("🚨 Latest Shared Hazard")

    st.success(
        f"{latest_event['hazard']} | Risk Score : {latest_event['risk_score']}"
    )

    st.subheader("🧠 AI Recommendation")

    latest_hazard = latest_event["hazard"]

    if latest_hazard == "Waterlogging":

        recommendation = (
            "Avoid sudden braking and reduce speed."
        )

    elif latest_hazard == "Pothole":

        recommendation = (
            "Maintain lane and reduce speed."
        )

    elif latest_hazard == "Sharp Curve":

        recommendation = (
            "Slow down before entering curve."
        )

    elif latest_hazard == "Speed Breaker":

        recommendation = (
            "Reduce speed below 20 km/h."
        )

    else:

        recommendation = (
            "Drive cautiously."
        )

    st.info(recommendation)

with right:

    st.subheader("⚠ Route Risk")

    st.markdown(
        f"""
# {risk_color} {route_risk}
"""
    )

    st.write(
        f"Average Risk Score : {avg_risk:.1f}"
    )

# ---------------------------------
# CHARTS
# ---------------------------------

st.divider()

colA, colB = st.columns(2)

chart_df = pd.DataFrame({
    "Hazard": list(counter.keys()),
    "Count": list(counter.values())
})

with colA:

    st.subheader("📊 Hazard Distribution")

    bar_fig = px.bar(
        chart_df,
        x="Hazard",
        y="Count"
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True
    )

with colB:

    st.subheader("🥧 Hazard Share")

    pie_fig = px.pie(
        chart_df,
        names="Hazard",
        values="Count"
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

# ---------------------------------
# CONNECTED VEHICLE STATUS
# ---------------------------------

st.divider()

st.subheader("🚗 Connected Vehicle Network")

v1, v2, v3 = st.columns(3)

with v1:
    st.success(
        "Vehicle A\n\nHazard Detection Active"
    )

with v2:
    st.success(
        "Vehicle B\n\nReceiving Road Intelligence"
    )

with v3:
    st.success(
        "Synchronization\n\nSuccessful"
    )


# ---------------------------------
# HAZARD TIMELINE
# ---------------------------------

st.divider()

st.subheader("⏱ Hazard Timeline")

timeline_df = pd.DataFrame(events)

timeline_columns = []

if "timestamp" in timeline_df.columns:
    timeline_columns.append("timestamp")

if "hazard" in timeline_df.columns:
    timeline_columns.append("hazard")

if "risk_score" in timeline_df.columns:
    timeline_columns.append("risk_score")

if len(timeline_columns) > 0:

    st.dataframe(
        timeline_df[timeline_columns],
        use_container_width=True
    )


# ---------------------------------
# HAZARD IMAGE GALLERY
# ---------------------------------

st.divider()

st.subheader("📸 Captured Hazard Gallery")

images = glob.glob("assets/*.jpg")

if len(images) > 0:

    cols = st.columns(3)

    for i, img in enumerate(images[:6]):

        with cols[i % 3]:
            st.image(
                img,
                use_container_width=True
            )

else:

    st.info("No hazard images found.")


# ---------------------------------
# EVENT HISTORY
# ---------------------------------

st.divider()

st.subheader("📂 Hazard Memory")

df = pd.DataFrame(events)

st.dataframe(
    df,
    use_container_width=True
)


st.divider()

st.subheader("🏗 AutoCortex System Pipeline")

st.code("""
Vehicle A
   ↓
Hazard Detection
   ↓
Road Memory Storage
   ↓
AI Analytics Engine
   ↓
Route Risk Prediction
   ↓
Connected Vehicle Network
   ↓
Vehicle B Warning System
""")
# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AutoCortex AI • Edge AI for Connected Vehicles"
)
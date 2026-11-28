import streamlit as st
import pandas as pd
import random

st.set_page_config(
    page_title="Smart Water Tank Monitoring",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Smart Water Tank Monitoring System")
st.caption("IoT Based Water Level Monitoring Simulation")

st.sidebar.header("Tank Control")

capacity = 1000

water = st.sidebar.slider(
    "Adjust Water Level (Litres)",
    min_value=0,
    max_value=1000,
    value=750,
    step=10
)

percentage = (water / capacity) * 100

if percentage < 30:
    status = "LOW"
    pump = "ON"
    alert = "⚠️ Low Water Level Alert!"
elif percentage >= 80:
    status = "FULL"
    pump = "OFF"
    alert = "✅ Tank is Almost Full!"
else:
    status = "MEDIUM"
    pump = "OFF"
    alert = "Water Level Normal"

st.subheader("Dashboard Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Tank Capacity", "1000 L")
c2.metric("Current Water", f"{water} L")
c3.metric("Water Level", f"{percentage:.1f}%")
c4.metric("Pump Status", pump)

st.divider()

st.subheader("Water Tank Status")

st.progress(int(percentage))

col1, col2 = st.columns(2)

with col1:
    st.info(f"Tank Status: {status}")

with col2:
    st.success(f"System Alert: {alert}") if percentage >= 30 else st.error(alert)

st.divider()

st.subheader("Water Level Visualization")

chart_data = pd.DataFrame({
    "Water Level": [water, capacity - water]
}, index=["Filled", "Empty"])

st.bar_chart(chart_data)

st.subheader("Simulated Water History")

history = pd.DataFrame({
    "Reading": range(1, 11),
    "Water Level (Litres)": [
        random.randint(100, 1000) for i in range(10)
    ]
})

st.line_chart(
    history.set_index("Reading")
)

st.download_button(
    "Download Water Report",
    data=history.to_csv(index=False),
    file_name="Water_Tank_Report.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Smart Water Tank Monitoring System | "
    "Developed using Python and Streamlit"
)

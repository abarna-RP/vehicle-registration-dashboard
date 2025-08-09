
import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("sample_vehicle_data.csv")
    df["Month"] = pd.to_datetime(df["Month"])
    df["Year"] = df["Month"].dt.year
    df["Quarter"] = df["Month"].dt.to_period("Q")
    grouped = df.groupby(["Year", "Quarter", "Vehicle_Type", "Manufacturer"]).agg(
        Total_Registrations=("Registration_Count", "sum")
    ).reset_index()
    grouped["QoQ_Growth"] = grouped.groupby(
        ["Vehicle_Type", "Manufacturer"]
    )["Total_Registrations"].pct_change() * 100
     # 🔹 Convert Quarter from Period to String
    grouped["Quarter"] = grouped["Quarter"].astype(str)
    return grouped

data = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filter Options")
vehicle_types = st.sidebar.multiselect("Select Vehicle Type", options=data["Vehicle_Type"].unique(), default=data["Vehicle_Type"].unique())
manufacturers = st.sidebar.multiselect("Select Manufacturer", options=data["Manufacturer"].unique(), default=data["Manufacturer"].unique())

# Filter data
filtered_data = data[
    (data["Vehicle_Type"].isin(vehicle_types)) &
    (data["Manufacturer"].isin(manufacturers))
]

st.title("🚗 Vehicle Registration Dashboard")
st.markdown("### 📊 Quarterly Registrations & QoQ Growth")

# Line chart for total registrations
fig1 = px.line(
    filtered_data,
    x="Quarter",
    y="Total_Registrations",
    color="Manufacturer",
    markers=True,
    title="Total Vehicle Registrations by Quarter"
)
st.plotly_chart(fig1)

# Bar chart for QoQ Growth
fig2 = px.bar(
    filtered_data,
    x="Quarter",
    y="QoQ_Growth",
    color="Manufacturer",
    barmode="group",
    title="QoQ Growth (%) by Manufacturer"
)
st.plotly_chart(fig2)


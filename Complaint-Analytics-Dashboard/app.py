import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(
    page_title="Complaint Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ==========================
# Load Data from FastAPI
# ==========================
try:
    response = requests.get("http://127.0.0.1:8000/complaints")
    df = pd.DataFrame(response.json())
except:
    st.error("❌ FastAPI Server is not running.")
    st.stop()

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# ==========================
# Title
# ==========================
st.title("📊 Complaint Analytics Dashboard")

# ==========================
# Sidebar Filters
# ==========================
st.sidebar.header("Filters")

selected_area = st.sidebar.selectbox(
    "Select Area",
    ["All"] + sorted(df["area"].unique().tolist())
)

selected_status = st.sidebar.selectbox(
    "Select Status",
    ["All"] + sorted(df["status"].unique().tolist())
)

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["date"].max()
)

# ==========================
# Apply Filters
# ==========================
filtered_df = df.copy()

filtered_df = filtered_df[
    (filtered_df["date"] >= pd.to_datetime(start_date)) &
    (filtered_df["date"] <= pd.to_datetime(end_date))
]

if selected_area != "All":
    filtered_df = filtered_df[
        filtered_df["area"] == selected_area
    ]

if selected_status != "All":
    filtered_df = filtered_df[
        filtered_df["status"] == selected_status
    ]

# ==========================
# KPI Cards
# ==========================
total = len(filtered_df)

closed = len(
    filtered_df[filtered_df["status"] == "Closed"]
)

open_count = len(
    filtered_df[filtered_df["status"] == "Open"]
)

pending = len(
    filtered_df[filtered_df["status"] == "Pending"]
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Complaints", total)

with col2:
    st.metric("Closed", closed)

with col3:
    st.metric("Open", open_count)

with col4:
    st.metric("Pending", pending)

# ==========================
# Charts
# ==========================
chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("Complaints by Area")

    area_data = (
        filtered_df.groupby("area")
        .size()
        .reset_index(name="Total Complaints")
    )

    fig1 = px.bar(
        area_data,
        x="area",
        y="Total Complaints",
        color="Total Complaints",
        text="Total Complaints"
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart2:

    st.subheader("Complaint Status")

    status_data = (
        filtered_df.groupby("status")
        .size()
        .reset_index(name="Count")
    )

    fig2 = px.pie(
        status_data,
        names="status",
        values="Count"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ==========================
# Complaint Table
# ==========================
st.subheader("Complaint Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ==========================
# Download Button
# ==========================
st.download_button(
    label="📥 Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="complaints.csv",
    mime="text/csv"
)
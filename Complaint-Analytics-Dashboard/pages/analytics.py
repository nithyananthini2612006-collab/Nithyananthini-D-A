import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Analytics",
    page_icon="📈",
    layout="wide"
)

# -------------------------------
# Load CSS
# -------------------------------
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("data.csv")

st.title("📈 Complaint Analytics")

# =====================================
# Charts Row 1
# =====================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Complaints by Area")

    area_data = (
        df.groupby("area")
        .size()
        .reset_index(name="Total")
    )

    fig = px.bar(
        area_data,
        x="area",
        y="Total",
        color="Total",
        text="Total"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("Complaints by Priority")

    priority_data = (
        df.groupby("priority")
        .size()
        .reset_index(name="Count")
    )

    fig = px.pie(
        priority_data,
        names="priority",
        values="Count"
    )

    st.plotly_chart(fig, use_container_width=True)

# =====================================
# Charts Row 2
# =====================================

col3, col4 = st.columns(2)

with col3:

    st.subheader("Complaint Status")

    status_data = (
        df.groupby("status")
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        status_data,
        x="status",
        y="Count",
        color="status",
        text="Count"
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:

    st.subheader("Complaints by Priority")

    fig = px.histogram(
        df,
        x="priority",
        color="priority"
    )

    st.plotly_chart(fig, use_container_width=True)

# =====================================
# Summary
# =====================================

st.subheader("Dataset Summary")

st.dataframe(df, use_container_width=True)
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# Application configuration
st.set_page_config(
    page_title="Manufacturing Quality Intelligence",
    page_icon="📊",
    layout="wide"
)

# Load manufacturing data
root = Path(__file__).resolve().parents[1]

df = pd.read_csv(root / "data/incidents.csv")

df["Month"] = df["Date"].str[:7]

df["Value GBP"] = (
    df["Quantity"] * df["Unit Price GBP"]
)

# Interactive sidebar filters
st.sidebar.header("Filters")

for field in [
    "Programme",
    "Station",
    "Issue Type",
    "Month"
]:

    options = ["All"] + sorted(df[field].unique())

    choice = st.sidebar.selectbox(field, options)

    if choice != "All":
        df = df[df[field] == choice]

# Dashboard heading
st.title("Manufacturing Quality Intelligence")

st.caption(
    "Assembly overview · Synthetic data · 2025"
)

st.divider()

# Executive performance indicators
a, b, c, d = st.columns(4)

a.metric(
    "Total Incidents",
    f"{len(df):,}"
)

b.metric(
    "Affected Units",
    f"{df['Quantity'].sum():,}"
)

c.metric(
    "Material Value",
    f"£{df['Value GBP'].sum():,.2f}"
)

sla = (df["Resolution Minutes"] <= 120).mean()

d.metric(
    "Resolved Within 2 Hours",
    f"{sla:.2%}"
)

st.divider()

# Monthly incident analysis
monthly = (
    df.groupby(["Month", "Issue Type"])
    .size()
    .reset_index(name="Incidents")
)

fig = px.bar(
    monthly,
    x="Month",
    y="Incidents",
    color="Issue Type",
    color_discrete_map={
        "Missing": "#2878CC",
        "Damaged": "#E48925",
        "NCP": "#8656BF"
    }
)

fig.update_xaxes(type="category")

fig.update_layout(
    legend_title_text="",
    height=340
)

st.subheader("Monthly Incident Trends")

st.plotly_chart(fig)

st.divider()

# Component intelligence
st.subheader("Top 10 Recurring Components")

parts = df.groupby(
    ["Part Number", "Description"],
    as_index=False
).agg(
    Incidents=("Incident ID", "size"),
    Units=("Quantity", "sum"),
    Value_GBP=("Value GBP", "sum")
).sort_values(
    "Incidents",
    ascending=False
)

st.dataframe(
    parts.head(10),
    hide_index=True,
    width="stretch"
)

st.divider()

# Individual component investigation
st.subheader("Component Investigation")

part = st.selectbox(
    "Select Part Number",
    parts["Part Number"].tolist()
)

detail = df[df["Part Number"] == part]

counts = detail["Station"].value_counts()

st.info(
    f"{counts.index[0]} accounts for "
    f"{counts.iloc[0]} of {len(detail)} "
    f"selected incidents for {part} "
    f"({counts.iloc[0]/len(detail):.1%})."
)

# Root cause breakdown
st.subheader("Root Cause Breakdown")

st.dataframe(
    detail["Root Cause"]
    .value_counts()
    .rename_axis("Root cause")
    .reset_index(name="Incidents"),
    hide_index=True,
    width="stretch"
)

# Export selected component data
st.download_button(
    "Download Component Report",
    detail.to_csv(index=False),
    file_name=f"{part}.csv",
    mime="text/csv"
)
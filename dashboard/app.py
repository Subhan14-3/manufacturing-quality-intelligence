from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================================
# MANUFACTURING QUALITY INTELLIGENCE
# VERSION 1.1
# ==========================================================

st.set_page_config(
    page_title="Manufacturing Quality Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# APPLICATION DESIGN
# ==========================================================

st.markdown("""
<style>

.stApp {
    background-color: #091425;
}

[data-testid="stHeader"] {
    background-color: #091425;
}

[data-testid="stSidebar"] {
    background-color: #101f36;
    border-right: 1px solid #253853;
}

.block-container {
    padding-top: 4rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #edf5ff !important;
}

h1 {
    font-weight: 700 !important;
    letter-spacing: -1px;
}

[data-testid="stMetric"] {
    background-color: #142740;
    padding: 16px;
    border-radius: 14px;
    border: 1px solid #283f59;
    border-top: 3px solid #44d5ba;
    color: #edf5ff !important;
    min-height: 118px;
}

[data-testid="stMetricValue"] {
    font-size: clamp(18px, 2vw, 32px);
    font-weight: 700;
    color: #ffffff;
}

[data-testid="stMetricLabel"] {
    color: #b6cbe0 !important;
    font-size: 15px;
}

[data-testid="stSidebar"] label {
    color: #edf5ff !important;
}

[data-testid="stCaptionContainer"] {
    color: #b6cbe0 !important;
}

[data-testid="stRadio"] p {
    color: #edf5ff !important;
}

[data-testid="stRadio"] label {
    padding: 5px 8px;
    border-radius: 8px;
}

[data-testid="stRadio"] label:has(input:checked) {
    background-color: #214361;
}

[data-testid="stSelectbox"] label {
    color: #edf5ff !important;
}

[data-testid="stDownloadButton"] button {
    background-color: #147465;
    color: white;
    border-radius: 8px;
    border: none;
}

[data-testid="stDownloadButton"] button:hover {
    background-color: #118675;
    color: white;
}

hr {
    border-color: #253853 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# DATA LOADING AND PREPARATION
# ==========================================================

root = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    root / "data/incidents.csv"
)

df["Month"] = df["Date"].str[:7]

df["GBP"] = (
    df["Quantity"] * df["Unit Price GBP"]
)

df["Late"] = df["Resolution Minutes"] > 120


# ==========================================================
# DASHBOARD PAGES
# ==========================================================

pages = [
    "Executive Overview",
    "Manufacturing Quality",
    "Component Intelligence",
    "Root Cause Analysis",
    "Financial Intelligence",
    "Assembly Performance",
    "Risk & Anomaly Detection"
]


# ==========================================================
# COLOUR PALETTE
# ==========================================================

colors = {
    "Missing": "#46d6b4",
    "Damaged": "#ffad67",
    "NCP": "#a99afa"
}


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.title("MQI")

st.sidebar.caption(
    "MANUFACTURING QUALITY INTELLIGENCE"
)

page = st.sidebar.radio(
    "Workspace",
    pages
)

st.sidebar.divider()

st.sidebar.subheader("Data Filters")


# ==========================================================
# INTERACTIVE FILTERS
# ==========================================================

for field in [
    "Programme",
    "Station",
    "Issue Type",
    "Month"
]:

    options = ["All"] + sorted(
        df[field].unique()
    )

    choice = st.sidebar.selectbox(
        field,
        options
    )

    if choice != "All":
        df = df[df[field] == choice]

st.sidebar.divider()

st.sidebar.caption("Version 1.1")

st.sidebar.caption("Synthetic Manufacturing Data")

st.sidebar.caption("Muhammad Subhan Shafiq")


# ==========================================================
# PAGE HEADER
# ==========================================================

st.caption(
    "MANUFACTURING QUALITY INTELLIGENCE  /  "
    "SYNTHETIC DATA  /  2025"
)

st.title(page)


# ==========================================================
# EXECUTIVE KPI CARDS
# ==========================================================

sla = 1 - df["Late"].mean()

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
    f"£{df['GBP'].sum():,.2f}"
)

d.metric(
    "SLA Performance",
    f"{sla:.2%}",
    help=(
        f"{df['Late'].sum():,} incidents "
        "exceeded two hours."
    )
)

st.divider()


# ==========================================================
# REUSABLE CHART FORMATTING
# ==========================================================

def chart(fig):

    fig.update_layout(
        paper_bgcolor="#10213a",
        plot_bgcolor="#10213a",
        font=dict(
            color="#e3edff",
            size=13
        ),
        height=420,
        margin=dict(
            l=80,
            r=55,
            t=55,
            b=65
        ),
        legend=dict(
            orientation="h",
            y=1.04,
            yanchor="bottom",
            title_text=""
        )
    )

    fig.update_xaxes(
        automargin=True,
        gridcolor="#253853",
        title_standoff=16
    )

    fig.update_yaxes(
        automargin=True,
        gridcolor="#253853",
        title_standoff=16
    )

    st.plotly_chart(
        fig,
        theme=None
    )


# ==========================================================
# REUSABLE BAR CHART
# ==========================================================

def bars(data, field):

    counts = (
        data.groupby([field, "Issue Type"])
        .size()
        .reset_index(name="Incidents")
    )

    fig = px.bar(
        counts,
        x=field,
        y="Incidents",
        color="Issue Type",
        color_discrete_map=colors
    )

    fig.update_xaxes(
        type="category",
        title=None
    )

    chart(fig)


# ==========================================================
# REUSABLE TABLE FORMATTING
# ==========================================================

def table(data):

    st.dataframe(
        data.round(2),
        hide_index=True,
        width="stretch"
    )


# ==========================================================
# COMPONENT PERFORMANCE CALCULATIONS
# ==========================================================

parts = df.groupby("Part Number").agg(
    Description=("Description", "first"),
    Incidents=("Date", "size"),
    Units=("Quantity", "sum"),
    GBP=("GBP", "sum"),
    Late=("Late", "sum")
).sort_values(
    "Incidents",
    ascending=False
)

parts["Late %"] = (
    100 * parts["Late"] / parts["Incidents"]
)

stations = pd.crosstab(
    df["Part Number"],
    df["Station"]
)

parts["Station"] = stations.idxmax(axis=1)

parts["Share %"] = (
    100 * stations.max(axis=1) / parts["Incidents"]
)

export = df


# ==========================================================
# PAGE 1 - EXECUTIVE OVERVIEW
# ==========================================================

if page == pages[0]:

    left, right = st.columns([2, 1])

    with left:

        st.subheader("Monthly Incident Trends")

        bars(df, "Month")

    with right:

        st.subheader("Issue Distribution")

        fig = px.pie(
            df,
            names="Issue Type",
            color="Issue Type",
            color_discrete_map=colors,
            hole=0.62
        )

        chart(fig)

    st.divider()

    st.subheader("Operational Insights")

    top = parts.iloc[0]

    st.info(
        f"Most reported component · "
        f"{parts.index[0]} · "
        f"{top['Description']} · "
        f"{top['Incidents']} incidents · "
        f"{top['Share %']:.1f}% at {top['Station']}"
    )

    st.subheader("Top 10 Recurring Components")

    table(
        parts.head(10).reset_index()
    )


# ==========================================================
# PAGE 2 - MANUFACTURING QUALITY
# ==========================================================

elif page == pages[1]:

    st.subheader("Component Category Analysis")

    bars(df, "Category")

    st.divider()

    st.subheader("Kit and Non-Kit Incidents")

    kits = pd.crosstab(
        df["Issue Type"],
        df["Part of Kit"],
        margins=True
    )

    kits = kits.rename(
        columns={
            "Yes": "Kit",
            "No": "Non-kit"
        }
    )

    table(
        kits.reset_index()
    )

    st.divider()

    st.subheader("Manufacturing Issue Breakdown")

    issue_summary = df.groupby(
        "Issue Type"
    ).agg(
        Incidents=("Date", "size"),
        Units=("Quantity", "sum"),
        GBP=("GBP", "sum"),
        Breaches=("Late", "sum")
    ).reset_index()

    table(issue_summary)


# ==========================================================
# PAGE 3 - COMPONENT INTELLIGENCE
# ==========================================================

elif page == pages[2]:

    part = st.selectbox(
        "Select Component",
        parts.index.tolist()
    )

    export = df[df["Part Number"] == part]

    st.subheader(
        f"{parts.loc[part, 'Description']} · {part}"
    )

    x, y, z = st.columns(3)

    x.metric(
        "Component Incidents",
        f"{len(export):,}"
    )

    y.metric(
        "Component Units",
        f"{export['Quantity'].sum():,}"
    )

    z.metric(
        "Component Value",
        f"£{export['GBP'].sum():,.2f}"
    )

    st.divider()

    st.subheader("Assembly Station Distribution")

    bars(export, "Station")

    st.divider()

    st.subheader("Root Cause Breakdown")

    root_causes = (
        export["Root Cause"]
        .value_counts()
        .reset_index(name="Incidents")
    )

    table(root_causes)

    st.divider()

    st.subheader("Component Incident History")

    table(export)


# ==========================================================
# PAGE 4 - ROOT CAUSE ANALYSIS
# ==========================================================

elif page == pages[3]:

    st.subheader("Root Cause Pareto Analysis")

    counts = df["Root Cause"].value_counts()

    cumulative = (
        100 * counts.cumsum() / len(df)
    )

    fig = px.bar(
        x=counts.index,
        y=counts.values,
        color_discrete_sequence=["#46d6b4"]
    )

    fig.add_scatter(
        x=counts.index,
        y=cumulative,
        yaxis="y2",
        name="Cumulative %",
        line_color="#ffad67",
        mode="lines+markers"
    )

    fig.update_layout(
        xaxis_title=None,
        yaxis_title="Incidents",
        yaxis2=dict(
            overlaying="y",
            side="right",
            range=[0, 105],
            ticksuffix="%",
            showgrid=False
        )
    )

    chart(fig)

    st.divider()

    st.subheader("Leading Root Cause")

    st.info(
        f"Leading cause · "
        f"{counts.index[0]} · "
        f"{counts.iloc[0]:,} incidents · "
        f"{counts.iloc[0] / len(df):.2%} "
        "of selected incidents"
    )

    st.subheader("Root Cause Contribution")

    export = pd.DataFrame({
        "Incidents": counts,
        "Cumulative %": cumulative.round(2)
    }).reset_index()

    table(export)


# ==========================================================
# PAGE 5 - FINANCIAL INTELLIGENCE
# ==========================================================

elif page == pages[4]:

    st.subheader("Financial Exposure Analysis")

    st.caption(
        "Material value is calculated using quantity multiplied "
        "by unit price. Actual financial losses may differ."
    )

    foc = df[df["FOC"] == "Yes"]

    x, y, z = st.columns(3)

    x.metric(
        "FOC Incidents",
        f"{len(foc):,}"
    )

    y.metric(
        "FOC Units",
        f"{foc['Quantity'].sum():,}"
    )

    z.metric(
        "Average Incident Value",
        f"£{df['GBP'].mean():,.2f}"
    )

    st.divider()

    st.subheader("Top 10 Components by Material Value")

    export = parts.sort_values(
        "GBP",
        ascending=False
    ).reset_index()

    fig = px.bar(
        export.head(10).iloc[::-1],
        x="GBP",
        y="Part Number",
        orientation="h",
        hover_name="Description",
        color_discrete_sequence=["#ffad67"]
    )

    chart(fig)

    st.divider()

    st.subheader("Component Financial Ranking")

    table(export)


# ==========================================================
# PAGE 6 - ASSEMBLY PERFORMANCE
# ==========================================================

elif page == pages[5]:

    st.subheader("Assembly Station Heatmap")

    matrix = pd.crosstab(
        df["Station"],
        df["Month"]
    )

    # Convert months to readable labels
    matrix.columns = pd.to_datetime(
        matrix.columns,
        format="%Y-%m"
    ).strftime("%b")

    # Create heatmap
    fig = px.imshow(
        matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale=[
            "#142740",
            "#164e63",
            "#0e7490",
            "#14b8a6",
            "#5eead4"
        ],
        labels=dict(
            color="Incidents"
        )
    )

    # Display every available month
    fig.update_xaxes(
        type="category",
        title=None,
        tickmode="array",
        tickvals=matrix.columns.tolist(),
        ticktext=matrix.columns.tolist()
    )

    # Improve station label visibility
    fig.update_yaxes(
        type="category",
        title=None,
        tickfont=dict(
            size=13
        )
    )

    # Add spacing between heatmap cells
    fig.update_traces(
        xgap=3,
        ygap=3,
        textfont=dict(
            size=13
        )
    )

    chart(fig)

    st.divider()

    st.subheader("Station Performance")

    bars(df, "Station")

    st.divider()

    st.subheader("Build-Level Performance")

    export = df.groupby(
        ["Station", "Build Number"]
    ).agg(
        Incidents=("Date", "size"),
        Breaches=("Late", "sum"),
        Avg_minutes=("Resolution Minutes", "mean")
    ).reset_index()

    export["SLA %"] = (
        100 * (
            1 - export["Breaches"] / export["Incidents"]
        )
    )

    table(export)


# ==========================================================
# PAGE 7 - RISK AND ANOMALY DETECTION
# ==========================================================

elif page == pages[6]:

    st.subheader("Component Investigation Centre")

    st.caption(
        "Risk scores use the full 2025 dataset. "
        "Filters select which components appear below."
    )

    path = root / "reports/component_risk.csv"

    # Check whether the risk report exists
    if not path.exists():

        st.warning(
            "Risk report unavailable. Run "
            "python3 src/detect_anomalies.py "
            "in the terminal and refresh."
        )

        st.stop()

    risk = pd.read_csv(path)

    # Apply selected component scope
    risk = risk[
        risk["Part Number"].isin(parts.index)
    ]

    # Risk classification labels
    labels = {
        "Critical": "🔴 Critical",
        "High": "🟠 High",
        "Medium": "🟡 Medium",
        "Low": "🟢 Low"
    }

    # Display investigation priority cards
    for box, (level, label) in zip(
        st.columns(4),
        labels.items()
    ):

        box.metric(
            label,
            int(risk["Priority"].eq(level).sum())
        )

    st.divider()

    st.subheader("Critical Component Alerts")

    critical = risk[
        risk["Priority"] == "Critical"
    ]

    if critical.empty:

        st.success(
            "No critical components found "
            "in the selected scope."
        )

    for _, row in critical.iterrows():

        st.error(
            f"**CRITICAL INVESTIGATION — "
            f"{row['Part Number']} · "
            f"{row['Description']}**  \n\n"
            f"Total incidents: "
            f"{row['Incidents']:,}  \n\n"
            f"Primary station: "
            f"{row['Top_station']}  \n\n"
            f"Station concentration: "
            f"{row['Station_pct']:.2f}%  \n\n"
            f"Material value: "
            f"£{row['Value_GBP']:,.2f}  \n\n"
            f"SLA breach rate: "
            f"{row['Late_pct']:.2f}%"
        )

    st.divider()

    # Create investigation queue
    export = risk[
        risk["Signals"] > 0
    ].copy()

    st.subheader(
        f"Investigation Queue · {len(export)} Components"
    )

    queue = export.copy()

    queue["Priority"] = (
        queue["Priority"].map(labels)
    )

    table(
        queue[
            [
                "Priority",
                "Part Number",
                "Description",
                "Incidents",
                "Top_station",
                "Station_pct",
                "Late_pct",
                "Value_GBP"
            ]
        ]
    )

    st.caption(
        "These priorities guide analytical investigation only. "
        "They do not represent engineering safety classifications. "
        "Refresh the risk report whenever the dataset changes."
    )


# ==========================================================
# REPORT EXPORT
# ==========================================================

st.divider()

st.download_button(
    label="Download Report CSV",
    data=export.round(2).to_csv(index=False),
    file_name=f"MQI_Report_{pages.index(page)+1}.csv",
    mime="text/csv"
)


# ==========================================================
# APPLICATION FOOTER
# ==========================================================

st.divider()

st.caption(
    "Manufacturing Quality Intelligence | "
    "Muhammad Subhan Shafiq | "
    "Version 1.1 | "
    "Synthetic Data Demonstration"
)
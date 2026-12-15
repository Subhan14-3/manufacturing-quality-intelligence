from pathlib import Path
import pandas as pd

# Define project directories
root = Path(__file__).resolve().parents[1]

out = root / "reports"
out.mkdir(exist_ok=True)

# Load manufacturing incidents
df = pd.read_csv(root / "data/incidents.csv")

# Calculate additional performance metrics
df["Month"] = df["Date"].str[:7]

df["Value"] = (
    df["Quantity"] * df["Unit Price GBP"]
)

df["OnTime"] = df["Resolution Minutes"] <= 120

df["Free"] = df["FOC"] == "Yes"

df["KitShort"] = (
    df["Root Cause"] == "Missing from kit"
)


# Generate analytical reports
def report(name, keys):

    table = df.groupby(keys).agg(
        Incidents=("Incident ID", "size"),
        Units=("Quantity", "sum"),
        Value_GBP=("Value", "sum"),
        FOC_incidents=("Free", "sum"),
        Kit_shortages=("KitShort", "sum"),
        SLA_pct=("OnTime", "mean"),
        Avg_response_min=("Response Minutes", "mean"),
        Avg_resolution_min=("Resolution Minutes", "mean"),
    )

    table["SLA_pct"] *= 100

    table["Share_pct"] = (
        100 * table["Incidents"] / len(df)
    )

    if name != "monthly":
        table = table.sort_values(
            "Incidents",
            ascending=False
        )

    table.to_csv(
        out / f"{name}.csv",
        float_format="%.2f"
    )

    return table


# Generate reports
issues = report(
    "issues",
    ["Issue Type"]
)

parts = report(
    "parts",
    ["Part Number", "Description"]
)

report(
    "causes",
    ["Issue Type", "Root Cause"]
)

report(
    "monthly",
    ["Month"]
)

report(
    "stations",
    ["Station"]
)

report(
    "station_parts",
    ["Station", "Part Number", "Description"]
)


# Display executive summary
print(f"Incidents: {len(df):,}")

print(
    f"Material value: £{df['Value'].sum():,.2f}"
)

print(
    f"Within two hours: {df['OnTime'].mean():.2%}"
)

print(
    issues[
        ["Incidents", "Share_pct", "Value_GBP"]
    ].round(2)
)

print("Top 10 parts by incident count")

print(
    parts[
        ["Incidents", "Units"]
    ].head(10)
)
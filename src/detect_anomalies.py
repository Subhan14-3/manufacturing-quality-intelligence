from pathlib import Path
import pandas as pd

# Load manufacturing data
root = Path(__file__).resolve().parents[1]

df = pd.read_csv(root / "data/incidents.csv")

# Calculate financial exposure and SLA breaches
df["Value"] = df["Quantity"] * df["Unit Price GBP"]

df["Late"] = df["Resolution Minutes"] > 120

# Aggregate component performance
parts = df.groupby("Part Number").agg(
    Description=("Description", "first"),
    Incidents=("Incident ID", "size"),
    Value_GBP=("Value", "sum"),
    Breaches=("Late", "sum"),
)

# Repeat occurrences
parts["Repeats"] = parts["Incidents"] - 1

# Financial exposure ranking
parts["Value_rank"] = parts["Value_GBP"].rank(
    ascending=False,
    method="min"
).astype(int)

# SLA breach percentage
parts["Late_pct"] = (
    100 * parts["Breaches"] / parts["Incidents"]
)

# Assembly station concentration
stations = pd.crosstab(
    df["Part Number"],
    df["Station"]
)

parts["Top_station"] = stations.idxmax(axis=1)

parts["Station_count"] = stations.max(axis=1)

parts["Station_pct"] = (
    100 * parts["Station_count"] / parts["Incidents"]
)


# Statistical outlier detection using IQR
def upper_limit(values):

    q1, q3 = values.quantile([0.25, 0.75])

    return q3 + 1.5 * (q3 - q1)


# Identify abnormal incident frequency
parts["Frequent"] = (
    parts["Incidents"] > upper_limit(parts["Incidents"])
)

# Minimum sample size
enough = parts["Incidents"] >= 20

# Identify station concentration
parts["Concentrated"] = (
    enough & (parts["Station_pct"] >= 50)
)

# Identify excessive SLA breaches
parts["High_delay"] = (
    enough & (parts["Late_pct"] >= 35)
)

# Identify top financial exposures
parts["High_value"] = parts["Value_rank"] <= 10

# Calculate investigation priority
flags = [
    "Frequent",
    "Concentrated",
    "High_delay",
    "High_value"
]

parts["Signals"] = parts[flags].sum(axis=1)

parts["Priority"] = parts["Signals"].map({
    0: "Low",
    1: "Medium",
    2: "High",
    3: "Critical",
    4: "Critical"
})

# Escalate frequent, concentrated incidents
parts.loc[
    parts["Frequent"] & parts["Concentrated"],
    "Priority"
] = "Critical"

# Sort by investigation priority
order = {
    "Critical": 0,
    "High": 1,
    "Medium": 2,
    "Low": 3
}

parts["Order"] = parts["Priority"].map(order)

parts = parts.sort_values(
    ["Order", "Incidents"],
    ascending=[True, False]
)

parts = parts.drop(columns="Order").round(2)

# Export analytical reports
out = root / "reports"
out.mkdir(exist_ok=True)

parts.to_csv(out / "component_risk.csv")

alerts = parts[parts["Signals"] > 0]

alerts.to_csv(out / "alerts.csv")

# Display results
print(f"{len(parts)} parts checked, {len(alerts)} flagged")

print(parts["Priority"].value_counts())

print(
    alerts[
        [
            "Top_station",
            "Station_count",
            "Station_pct",
            "Priority"
        ]
    ].head()
)
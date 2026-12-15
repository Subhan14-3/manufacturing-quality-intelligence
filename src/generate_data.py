import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Reproducible synthetic dataset
rng = random.Random(42)

output = Path(__file__).resolve().parents[1] / "data" / "incidents.csv"
output.parent.mkdir(exist_ok=True)

# Component master data
parts = [
    ("Retaining Washer", "Washer", 1.25),
    ("Sealing Ring", "Seal", 4.50),
    ("Mounting Bracket", "Bracket", 85.00),
    ("Locking Nut", "Nut", 2.75),
    ("Guide Bush", "Bush", 32.00),
    ("Spacer Sleeve", "Spacer", 18.50),
]

# Manufacturing issue classifications
causes = {
    "Missing": [
        "Picking discrepancy",
        "Missing - Was Supplied",
        "Incorrect quantity supplied"
    ],
    "Damaged": [
        "Handling damage",
        "Packaging failure",
        "Storage damage"
    ],
    "NCP": [
        "Dimensional deviation",
        "Incorrect specification",
        "Serial number discrepancy"
    ],
}

# Dataset structure
columns = [
    "Incident ID",
    "Date",
    "Programme",
    "Build Number",
    "Station",
    "Part Number",
    "Description",
    "Category",
    "Issue Type",
    "Root Cause",
    "Part of Kit",
    "Kit Number",
    "Quantity",
    "Unit Price GBP",
    "FOC",
    "Response Minutes",
    "Resolution Minutes",
    "SLA Status",
    "Responsible Department",
]

# Generate manufacturing incidents
with output.open("w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)
    writer.writerow(columns)

    for i in range(10000):

        day = date(2025, 1, 1) + timedelta(
            days=i * 365 // 10000
        )

        build = (
            (day.timetuple().tm_yday - 1) // 7 * 10
            + rng.randrange(10)
        )

        station = rng.randint(1, 6)
        part = rng.randrange(120)

        # Simulate a recurring component issue
        if station == 4 and rng.random() < 0.35:
            part = 0

        name, category, price = parts[part % len(parts)]

        # Customer-supplied components
        foc = part % 11 == 7

        # Kit association
        kit = rng.random() < 0.55

        # Issue distribution
        weights = [85, 10, 5] if part == 0 else [50, 30, 20]

        issue = rng.choices(
            list(causes),
            weights=weights
        )[0]

        cause = rng.choice(causes[issue])

        if kit and issue == "Missing" and rng.random() < 0.5:
            cause = "Missing from kit"

        team = {
            "Missing": "Logistics",
            "Damaged": "Handling",
            "NCP": "Quality"
        }[issue]

        # Response and resolution performance
        response = rng.randint(5, 60)

        resolution = response + rng.randint(
            5, 150 if issue == "NCP" else 105
        )

        writer.writerow([
            f"INC-{i+1:05}",
            day,
            "ABC"[build % 3],
            f"BLD-{1000+build}",
            f"ST-{station:02}",
            f"CMP-{100001+part}",
            name,
            category,
            issue,
            cause,
            "Yes" if kit else "No",
            f"KIT-{200+part//6}" if kit else "",
            rng.randint(1, 4),
            f"{0 if foc else price:.2f}",
            "Yes" if foc else "No",
            response,
            resolution,
            "Within target" if resolution <= 120 else "Over target",
            team,
        ])

print(f"Created 10,000 incidents in {output}")

import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data" / "incidents.csv"

seen = set()
count = 0

with path.open(encoding="utf-8-sig", newline="") as file:
    rows = csv.DictReader(file)

    if len(set(rows.fieldnames or [])) != 19 or len(rows.fieldnames) != 19:
        raise SystemExit("FAIL - expected 19 distinct columns")

    for count, row in enumerate(rows, 1):

        def check(ok, message):
            if not ok:
                raise SystemExit(
                    f"FAIL at row {count + 1} - {message}"
                )

        # Dataset structure
        check(
            None not in row and None not in row.values(),
            "wrong column count"
        )

        # Mandatory fields
        check(
            all(v.strip() for k, v in row.items()
                if k != "Kit Number"),
            "blank field"
        )

        try:
            # Duplicate detection
            key = row["Incident ID"].strip()
            check(key not in seen, "duplicate incident ID")
            seen.add(key)

            # Date validation
            date.fromisoformat(row["Date"])

            # Issue classification
            check(
                row["Issue Type"] in ("Missing", "Damaged", "NCP"),
                "unknown issue"
            )

            # Quantity validation
            check(int(row["Quantity"]) > 0, "invalid quantity")

            # Financial validation
            price = Decimal(row["Unit Price GBP"])

            check(
                price.is_finite() and price >= 0,
                "invalid price"
            )

            check(
                row["FOC"] == ("Yes" if price == 0 else "No"),
                "FOC mismatch"
            )

            # Kit validation
            kit = bool(row["Kit Number"].strip())

            check(
                row["Part of Kit"] == ("Yes" if kit else "No"),
                "kit mismatch"
            )

            check(
                kit or row["Root Cause"] != "Missing from kit",
                "missing kit number"
            )

            # Response and resolution validation
            response = int(row["Response Minutes"])
            resolution = int(row["Resolution Minutes"])

            check(
                0 <= response <= resolution,
                "invalid times"
            )

            # SLA validation
            expected = (
                "Within target"
                if resolution <= 120
                else "Over target"
            )

            check(
                row["SLA Status"] == expected,
                "incorrect SLA status"
            )

        except (KeyError, ValueError, InvalidOperation) as error:
            raise SystemExit(
                f"FAIL at row {count + 1} - {error}"
            )

if count != 10000:
    raise SystemExit(
        f"FAIL - expected 10000 incidents, found {count}"
    )

print(f"PASS - {count:,} incidents checked")
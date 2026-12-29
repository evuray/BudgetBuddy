import csv
from decimal import Decimal

# Data Cleaning Function
def clean_desc(desc: str) -> str:
    return desc.strip().lower()

# Money Conversion Function
def clean_amount(amount: str) -> int:
    # TODO: Account for exceptions
    return int(Decimal(amount) * 100)

# Read CSV & Process Transactions & Display Total
with open("Data/first.csv", encoding="utf-8", newline="") as f:
    data = list(csv.DictReader(f))

    total_cents = 0
    for row in data:
        row["merchant"] = clean_desc(row["description"])
        cents = clean_amount(row["amount"])
        row["cents"] = cents
        total_cents += cents
        print(row["id"], row["description"], row["merchant"], row["cents"])
    print(total_cents)


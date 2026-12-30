import csv
from decimal import Decimal
from datetime import date

# Check Date & Currency & Amount
def valid_date(text: str) -> bool:
    try:
        return date.fromisoformat(text).isoformat() == text
    except ValueError:
        return False

def valid_currency(currency: str) -> bool:
    return currency == "EUR"

def valid_amount(text: str, kind: str) -> bool:
    pieces = text.removeprefix("-").split(".")
    if not (text.isascii()
            and len(pieces) == 2
            and pieces[0].isdigit()
            and pieces[1].isdigit()
            and len(pieces[1]) == 2):
        return False

    amount = Decimal(text)

    if kind == "income":
        return amount > 0
    if kind == "purchase":
        return amount < 0
    return False

def validate_row(row: dict) -> str | None:
    if not valid_date(row["date"]):
        return "invalid date"
    if not valid_currency(row["currency"]):
        return "invalid currency"
    if not valid_amount(row["amount"], row["kind"]):
        return "invalid amount"
    return None

# Data Cleaning Function
def clean_desc(desc: str) -> str:
    return desc.strip().lower()

# Money Conversion Function
def clean_amount(amount: str) -> int:
    return int(Decimal(amount) * 100)

def clean_row(row: dict) -> dict:
    return {
        **row,
        "merchant": clean_desc(row["description"]),
        "cents": clean_amount(row["amount"]),
    }

# Main
def main():
    error_log = []

    with open("Data/checks.csv", encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
        new_data = []

        for row in data:
            reason = validate_row(row)
            if reason is None:
                new_data.append(clean_row(row))
            else:
                error_log.append((row["id"], reason))

        print(f"accepted: {len(new_data)}")
        print(f"rejected: {len(error_log)}")
        for row_id, reason in error_log:
            print(f"  {row_id}: {reason}")
        print(f"total cents: {sum(row['cents'] for row in new_data)}")

if __name__ == "__main__":
    main()

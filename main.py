import csv
with open("Data/first.csv", encoding="utf-8", newline="") as f:
    data = list(csv.DictReader(f))
    print(f"Record Count: {len(data)}")
    print(f"First Desc: {data[0]["description"]}")
    for row in data:
        print(row["id"], row["amount"])

import csv

total = 0
with open("data/transactions.csv") as f:
    for row in csv.DictReader(f):
        if row["status"] == "APPROVED":
            total += float(row["amount"])
print(f"Approved total: {total:.2f}")

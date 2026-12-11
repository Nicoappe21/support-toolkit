import csv
from collections import Counter

merchants = Counter()
with open("data/transactions.csv") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    merchants[row["merchant"]] += 1
for merchant, n in merchants.most_common():
    print(n, merchant)

print("--- Top 3 by amount")
top = sorted(rows, key=lambda r: float(r["amount"]), reverse=True)[:3]
for r in top:
    print(r["txn_id"], r["merchant"], r["amount"], r["status"])

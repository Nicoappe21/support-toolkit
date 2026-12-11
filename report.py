import csv
import json
import sys
from collections import Counter

log_path = sys.argv[1] if len(sys.argv) > 1 else "logs/app.log"
csv_path = "data/transactions.csv"

levels = Counter()
declines = []
errors = []
with open(log_path) as f:
    for line in f:
        parts = line.split()
        levels[parts[1]] += 1
        if parts[1] == "ERROR":
            errors.append(line.strip())
        if "mti=0100" in line and "code=00" not in line:
            fields = dict(p.split("=", 1) for p in parts if "=" in p)
            declines.append({"txn": fields["txn"], "code": fields["code"], "amount": fields["amount"]})

approved_total = 0
with open(csv_path) as f:
    for row in csv.DictReader(f):
        if row["status"] == "APPROVED":
            approved_total += float(row["amount"])

# NEW: count the declines with code 91
count_91 = 0
for d in declines:
    if d["code"] == "91":
        count_91 += 1

summary = {
    "log": log_path,
    "levels": dict(levels),
    "declines": declines,
    "errors": len(errors),
    "approved_total": round(approved_total, 2),
    "code_91_declines": count_91,   # NEW: also in the JSON report
}

with open("reports/summary.json", "w") as f:
    json.dump(summary, f, indent=2)

with open("reports/summary.txt", "w") as f:
    f.write(f"Daily summary for {log_path}\n")
    f.write("=" * 30 + "\n")
    for level, n in levels.most_common():
        f.write(f"{level}: {n}\n")
    f.write(f"Approved total: {approved_total:.2f}\n")
    f.write(f"Code 91 declines: {count_91}\n")   # NEW
    f.write("Declines:\n")
    for d in declines:
        f.write(f"  {d['txn']} code={d['code']} amount={d['amount']}\n")

print("Report written to reports/summary.txt and reports/summary.json")

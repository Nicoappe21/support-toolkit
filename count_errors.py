count = 0
with open("logs/app.log") as f:
    for line in f:
        if "ERROR" in line:
            count += 1
print(f"logs/app.log has {count} errors")


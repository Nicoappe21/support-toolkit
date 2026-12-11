txn = "TX1007"
with open("logs/app.log") as f:
    for line in f:
        if txn in line:
            print(line.strip())


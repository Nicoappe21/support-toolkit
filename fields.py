with open("logs/app.log") as f:
    for line in f:
        if "mti=0100" in line:
            fields = {}
            for part in line.split():
                if "=" in part:
                    key, value = part.split("=", 1)
                    fields[key] = value
            if fields["code"] != "00":
                print(fields["txn"], fields["code"], fields["amount"])


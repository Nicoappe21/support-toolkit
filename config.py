import json

config = {}
with open("config/app.conf") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, value = line.split("=", 1)
        config[key] = value

print(config["environment"])
print(config["late_fee_exemption"])
print(json.dumps(config, indent=2))

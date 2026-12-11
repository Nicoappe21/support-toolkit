codes = ["00", "51", "91", "00", "61"]
print(len(codes))
print(codes[0])
meanings = {"00": "approved", "51": "insufficient funds", "61": "over limit", "91": "issuer unavailable"}
for code in codes:
    if code == "00":
        print(code, "->", meanings[code])
    else:
        print(code, "->", meanings[code], "(declined)")

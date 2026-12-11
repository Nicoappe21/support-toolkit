from collections import Counter 

codes = Counter()
with open("logs/app.log") as f:
    for line in f: 
        for part in line.split():
            if part.startswith("code="):
                codes[part.split("=")[1]] +=1



for code, n in codes.most_common(): 
    print (n, f"code={code}")

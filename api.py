import json
import urllib.request

url = "https://api.github.com/repos/python/cpython"
request = urllib.request.Request(url, headers={"User-Agent": "linux-workbook"})

with urllib.request.urlopen(request, timeout=10) as response:
    print("Status:", response.status)
    data = json.load(response)

print("Name:", data["full_name"])
print("Language:", data["language"])
print("Stars:", data["stargazers_count"])

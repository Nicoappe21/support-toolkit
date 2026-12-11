import urllib.request
import urllib.error

def check(url):
    request = urllib.request.Request(url, headers={"User-Agent": "linux-workbook"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status
    except urllib.error.HTTPError as e:
        return e.code
    except urllib.error.URLError as e:
        return f"unreachable ({e.reason})"

urls = [
    "https://api.github.com/repos/python/cpython",
    "https://api.github.com/repos/python/this-repo-does-not-exist",
    "https://no-such-host.invalid/",
]
for url in urls:
    print(check(url), url)

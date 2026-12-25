"""Check a list of URLs and report UP/DOWN with response time.
Usage: python3 checker.py urls.txt (one URL per line)
"""
import sys, time, urllib.request, urllib.error

def check(url):
    start = time.time()
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return r.status, round((time.time()-start)*1000)
    except Exception as e:
        return getattr(e, "code", "DOWN"), round((time.time()-start)*1000)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "urls.txt"
    for line in open(path, encoding="utf-8"):
        url = line.strip()
        if url:
            status, ms = check(url)
            print(f"{status} {ms}ms {url}")

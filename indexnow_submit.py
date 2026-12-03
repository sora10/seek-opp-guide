# -*- coding: utf-8 -*-
import json
import pathlib
import urllib.request

GUIDE_DIR = pathlib.Path(r"C:\Users\ryosh\Documents\seek-opp-guide")
KEY = "a8f3d9e2c1b44f7a9e6c2d5b8a1f3e7c"
HOST = "sora10.github.io"
KEY_LOCATION = f"https://{HOST}/seek-opp-guide/{KEY}.txt"

# 1. Write IndexNow key file
(GUIDE_DIR / f"{KEY}.txt").write_text(KEY, encoding="utf-8")
print("Wrote IndexNow key file:", GUIDE_DIR / f"{KEY}.txt")

URLS = [
    "https://sora10.github.io/seek-opp-guide/",
    "https://sora10.github.io/seek-opp-guide/lotto-hummel.html",
    "https://sora10.github.io/seek-opp-guide/ellesse-keith.html",
    "https://sora10.github.io/seek-opp-guide/puma-umbro.html",
    "https://sora10.github.io/seek-opp-guide/george-steuart-tea.html",
    "https://sora10.github.io/seek-opp-guide/drip-coffee.html",
    "https://sora10.github.io/seek-opp-guide/llms.txt",
    "https://sora10.github.io/seek-opp-guide/llms-full.txt",
    "https://sora10.github.io/seek-opp-guide/sitemap.xml",
]

def submit_indexnow():
    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": URLS,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            print("IndexNow API Response:", r.status, r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        print("IndexNow HTTP Error:", e.code, e.read().decode("utf-8", errors="replace"))
    except Exception as e:
        print("IndexNow Error:", e)

if __name__ == "__main__":
    submit_indexnow()

#!/usr/bin/env python3
"""Download every photo listed in tools/old-site.json from Adobe's CDN.

Files land in <dest>/<album>/NNN.jpg, in album order, plus <dest>/_home/ for the
home page photos, <dest>/_backgrounds/ for the full-screen backgrounds
(home, then each region in nav order) and <dest>/_covers/<album>.jpg for the
album covers shown on the region pages. Existing files are skipped, so it can be re-run safely.
Keep <dest> outside the repo: these are source images, not site assets.

Usage: python3 tools/fetch-old-photos.py <dest> [album ...]
"""
import json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def get(url, path):
    if os.path.exists(path):
        return False
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            with open(path + ".part", "wb") as f:
                f.write(data)
            os.replace(path + ".part", path)
            return True
        except Exception as e:
            if attempt == 3:
                raise
            print(f"  retry {url}: {e}")
            time.sleep(2 ** attempt)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dest, only = sys.argv[1], set(sys.argv[2:])
    site = json.load(open(os.path.join(HERE, "old-site.json")))
    numbered = lambda urls: [(f"{i:03d}.jpg", u) for i, u in enumerate(urls, 1)]
    jobs = [(a["url"].strip("/"), numbered([p["src"] for p in a["photos"]])) for a in site["albums"]]
    jobs.append(("_home", numbered(site["home"]["photos"])))
    bgs = [site["home"]["background"]] + [r["background"] for r in site["regions"] if r.get("background")]
    jobs.append(("_backgrounds", numbered(bgs)))
    covers = [(a["url"].strip("/") + ".jpg", a["cover"]) for r in site["regions"] for a in r["albums"]]
    jobs.append(("_covers", covers))
    for name, files in jobs:
        if only and name not in only:
            continue
        os.makedirs(os.path.join(dest, name), exist_ok=True)
        got = sum(get(u, os.path.join(dest, name, f)) for f, u in files)
        print(f"{name}: {len(files)} photos ({got} downloaded)")


if __name__ == "__main__":
    main()

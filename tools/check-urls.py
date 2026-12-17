#!/usr/bin/env python3
"""Check that every URL the site has always had still works.

  python3 tools/check-urls.py _site                    after `bundle exec jekyll build`
  python3 tools/check-urls.py https://jamers99.com

With a folder, looks for the file GitHub Pages would serve for each URL. With a
web address, requests each URL and expects it to load (redirects are fine).
Exits non-zero if any URL is missing.
"""
import os, sys, urllib.request

# Every URL the site had before it moved to GitHub Pages. Links to these exist out
# in the world, so each must keep working.
URLS = [
    "/", "/home", "/about-me",
    "/washington", "/asia", "/europe", "/more",
    "/rainier-sunset", "/baker-sunset", "/colchuck", "/lake-diablo", "/monte-cristo", "/elk-sighting",
    "/alauddin", "/kayrakkum", "/iskanderkul", "/switzerland", "/france", "/elk", "/el-salvador", "/van",
]


def served_file(root, path):
    p = path.strip("/")
    for cand in ([p + ".html", os.path.join(p, "index.html")] if p else ["index.html"]):
        if os.path.isfile(os.path.join(root, cand)):
            return cand
    return None


def fetch(base, path):
    req = urllib.request.Request(base.rstrip("/") + path, headers={"User-Agent": "jamers99-url-check"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return str(e)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    target = sys.argv[1]
    bad = 0
    for path in URLS:
        if target.startswith("http"):
            status = fetch(target, path)
            ok = status == 200
        else:
            status = served_file(target, path)
            ok = status is not None
        bad += not ok
        print(f"{'ok ' if ok else 'BAD'} {path} {status or ''}")
    print(f"{len(URLS) - bad}/{len(URLS)} URLs work")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

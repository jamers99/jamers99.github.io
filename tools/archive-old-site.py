#!/usr/bin/env python3
"""Crawl the old Adobe Portfolio site and record its structure in tools/old-site.json.

Records every page URL, the nav, home and region text, and each album's photos
in order, with captions and the largest image URL Adobe serves. Images are not
downloaded; see tools/fetch-old-photos.py.

Usage: python3 tools/archive-old-site.py [out.json]
"""
import json, re, sys, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

BASE = "https://jamers99.com"
HOSTS = {"jamers99.com", "www.jamers99.com"}
REGIONS = ["/washington", "/asia", "/europe", "/more"]

# Full-screen background photos. Adobe applies these as CSS backgrounds from
# script, so they never appear in the page HTML. Captured from the rendered
# pages in Dec 2026. /more has no background photo.
BACKGROUNDS = {
    "/home": "https://cdn.myportfolio.com/515ae0e3-2a52-41e2-8be7-986b131e4216/d1eb5502-ca78-4e49-87ef-4f3b56c53fbf_rwc_0x22x4000x5988x4096.jpg?h=10ec839d5f57ac9707b2833ca9189523",
    "/washington": "https://cdn.myportfolio.com/515ae0e3-2a52-41e2-8be7-986b131e4216/71d886e3-39ca-474c-b455-93e7969b4dba_rwc_700x300x12300x5100x4096.jpg?h=25f473566d8ddaa4003f6e4a0e0b8739",
    "/asia": "https://cdn.myportfolio.com/515ae0e3-2a52-41e2-8be7-986b131e4216/323e41ee-eeb3-4711-af12-30dcb39e34fa_rwc_0x0x6000x4000x4096.jpg?h=dd5b3d7f68ff9840bd7b2c90a86d7107",
    "/europe": "https://cdn.myportfolio.com/515ae0e3-2a52-41e2-8be7-986b131e4216/e9067090-2bdf-485f-a280-32a2c2e2934b_rwc_0x0x6000x2647x4096.jpg?h=52d9569a26988f30a414662bdfbb7742",
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


class Page(HTMLParser):
    """Collects page text in order, with [IMG n] markers where images appear."""

    def __init__(self):
        super().__init__()
        self.links, self.imgs, self.text, self.meta = [], [], [], {}
        self.title, self._in_title, self._skip = "", False, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "svg", "nav", "header", "footer"):
            self._skip.append(tag)
        if tag == "title":
            self._in_title = True
        if tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[a.get("name") or a.get("property")] = a.get("content", "")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img":
            src = a.get("data-src") or a.get("src") or ""
            srcset = a.get("data-srcset") or a.get("srcset") or ""
            if "myportfolio" not in src + srcset:
                return
            best = src
            if srcset:
                cands = []
                for part in srcset.split(","):
                    bits = part.strip().split()
                    if bits:
                        w = int(bits[1][:-1]) if len(bits) > 1 and bits[1].endswith("w") else 0
                        cands.append((w, bits[0]))
                best = max(cands)[1]
            self.imgs.append({"src": best, "alt": a.get("alt", "")})
            if not self._skip:
                self.text.append(f"[IMG {len(self.imgs)}]")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if self._skip and tag == self._skip[-1]:
            self._skip.pop()

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self._skip and data.strip():
            self.text.append(data.strip())


def crawl():
    pages, queue = {}, ["/"]
    while queue:
        path = queue.pop(0)
        if path in pages:
            continue
        p = Page()
        p.feed(fetch(BASE + path))
        pages[path] = p
        for href in p.links:
            u = urlparse(urljoin(BASE + path, href))
            if u.netloc in HOSTS and not re.search(r"\.\w{2,4}$", u.path):
                if (u.path or "/") not in pages and (u.path or "/") not in queue:
                    queue.append(u.path or "/")
    return pages


def img_index(token):
    m = re.fullmatch(r"\[IMG (\d+)\]", token)
    return int(m.group(1)) - 1 if m else None


def body(p):
    """Page text before the 'You may also like' footer block."""
    t = p.text
    return t[: t.index("You may also like")] if "You may also like" in t else t


def main(out):
    pages = crawl()

    # Album years come from the "You may also like" blocks (title, then year).
    years = {}
    for p in pages.values():
        t = p.text
        if "You may also like" in t:
            rel = t[t.index("You may also like") + 1 :]
            for i in range(len(rel) - 2):
                if img_index(rel[i]) is not None and re.fullmatch(r"\d{4}", rel[i + 2]):
                    years[rel[i + 1]] = int(rel[i + 2])

    def strip_title(t):
        return t.replace("jamers99 - ", "").strip()

    # Region pages: heading, description, then (cover image, album title, optional description) per album.
    regions, album_region = [], {}
    for path in REGIONS:
        p = pages[path]
        t = body(p)
        heading, desc, albums, cur = None, [], [], None
        for tok in t:
            i = img_index(tok)
            if i is not None:
                if i == 0:
                    continue  # site logo
                cur = {"cover": p.imgs[i]["src"]}
                albums.append(cur)
            elif cur is None:
                if heading is None:
                    heading = tok
                else:
                    desc.append(tok)
            elif "title" not in cur:
                cur["title"] = tok
            else:
                cur["description"] = (cur.get("description", "") + " " + tok).strip()
        # Match album titles to URLs via the region's links.
        regions.append({"url": path, "title": heading, "description": " ".join(desc),
                        "background": BACKGROUNDS.get(path), "albums": albums})

    title_to_url = {strip_title(p.title): path for path, p in pages.items()}
    for r in regions:
        for a in r["albums"]:
            a["url"] = title_to_url.get(a["title"])
            album_region[a["url"]] = r["url"]

    albums = []
    for path, p in pages.items():
        if path in REGIONS or path in ("/", "/home"):
            continue
        photos, intro = [], []
        for tok in body(p):
            i = img_index(tok)
            if i is not None:
                if i == 0:
                    continue
                photos.append({"src": p.imgs[i]["src"], "caption": ""})
            elif photos:
                photos[-1]["caption"] = (photos[-1]["caption"] + " " + tok).strip()
            else:
                intro.append(tok)
        title = strip_title(p.title)
        albums.append({
            "url": path,
            "title": title,
            "region": album_region.get(path),
            "year": years.get(title),
            "intro": " ".join(intro),
            "photos": photos,
        })

    home = pages["/home"]
    home_text = [t for t in body(home) if img_index(t) is None]
    home_photos = [home.imgs[img_index(t)]["src"] for t in body(home) if img_index(t)]

    site = {
        "source": BASE,
        "meta": {k: home.meta.get(k) for k in ("description", "keywords", "og:image")},
        "logo": home.imgs[0]["src"],
        "nav": ["/home"] + REGIONS,
        "social": sorted({h for h in home.links if urlparse(h).netloc not in HOSTS | {""}}),
        "footer": "© James Esh",
        "home": {"text": home_text, "background": BACKGROUNDS["/home"], "photos": home_photos},
        "regions": regions,
        "albums": albums,
        "all_urls": sorted(pages),
    }
    with open(out, "w") as f:
        json.dump(site, f, indent=2, ensure_ascii=False)
        f.write("\n")
    n = sum(len(a["photos"]) for a in albums)
    print(f"{len(pages)} pages, {len(albums)} albums, {n} album photos -> {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tools/old-site.json")

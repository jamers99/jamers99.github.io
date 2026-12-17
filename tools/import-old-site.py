#!/usr/bin/env python3
"""One-off: build the albums, regions and hero photos from the old site.

Reads tools/old-site.json and the photos that tools/fetch-old-photos.py
downloaded to <src>, then writes photos/, _albums/ and _regions/. Re-running it
rebuilds the photos and keeps any titles, captions or text edited since.

Usage: python3 tools/import-old-site.py <src> [album ...]
"""
import importlib.machinery, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
bp = importlib.machinery.SourceFileLoader("build_photos", os.path.join(HERE, "build-photos")).load_module()

# Albums told as a story: each captioned photo gets the full width.
STORIES = {"el-salvador", "van"}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src, only = sys.argv[1], set(sys.argv[2:])
    site = json.load(open(os.path.join(HERE, "old-site.json")))
    descs = {a["url"]: a.get("description") for r in site["regions"] for a in r["albums"]}

    for a in site["albums"]:
        slug = a["url"].strip("/")
        if slug == "about-me" or (only and slug not in only):
            continue
        meta = {"title": a["title"], "region": a["region"].strip("/"), "year": a["year"]}
        if descs.get(a["url"]):
            meta["description"] = descs[a["url"]]
        if slug in STORIES:
            meta["story"] = True
        captions = {i: p["caption"] for i, p in enumerate(a["photos"], 1) if p["caption"]}
        bp.build_album(slug, os.path.join(src, slug), meta, captions,
                       cover_path=os.path.join(src, "_covers", slug + ".jpg"), quiet=True)
    if only:
        return

    # Heroes: the old full-screen backgrounds. "More" never had one, so it uses
    # the El Salvador cover.
    heroes = {"home": "_backgrounds/001.jpg", "washington": "_backgrounds/002.jpg",
              "asia": "_backgrounds/003.jpg", "europe": "_backgrounds/004.jpg",
              "more": "_covers/el-salvador.jpg"}
    palettes, widths = {}, {}
    for name, rel in heroes.items():
        im, icc = bp.load(os.path.join(src, rel))
        bp.save_sizes(im, icc, os.path.join(bp.ROOT, "photos", "heroes"), name + ".jpg")
        # The home page's region tiles are 3:4 and most heroes are wide panoramas, so a tile
        # shows only a narrow middle slice. A centre crop from the full image keeps it sharp.
        w, h = im.size
        cw, ch = min(w, round(h * 3 / 4)), min(h, round(w * 4 / 3))
        tile = im.crop(((w - cw) // 2, (h - ch) // 2, (w - cw) // 2 + cw, (h - ch) // 2 + ch))
        bp.save_sizes(tile, icc, os.path.join(bp.ROOT, "photos", "heroes"), name + ".jpg", {"tile": 1200})
        palettes[name] = bp.palette(im)
        widths[name] = [min(w, round(w * edge / max(w, h))) for edge in bp.SIZES.values()]
        print(f"hero {name}: {palettes[name]}")
    with open(os.path.join(bp.ROOT, "_data", "heroes.yml"), "w") as f:
        f.write("# The real pixel widths of each hero size (sm, md, lg), for the hero's srcset. Written by\n"
                "# tools/import-old-site.py; a hero that's taller than wide, like home, is narrower than its size name.\n")
        for name in sorted(widths):
            f.write(f"{name}: [{', '.join(map(str, widths[name]))}]\n")

    for i, r in enumerate(site["regions"], 1):
        slug = r["url"].strip("/")
        path = os.path.join(bp.ROOT, "_regions", slug + ".md")
        meta, body = bp.read_doc(path)
        meta.setdefault("title", r["title"] or slug.title())
        meta.setdefault("description", r["description"] or "")
        meta["order"] = i
        meta["albums"] = [a["url"].strip("/") for a in r["albums"] if a["url"] != "/about-me"]
        if not meta.get("palette_locked"):
            meta["palette"] = palettes[slug]
        bp.write_doc(path, meta, body)

    # The About page photo (credit: Doniyor).
    about = next(a for a in site["albums"] if a["url"] == "/about-me")
    im, icc = bp.load(os.path.join(src, "about-me", "001.jpg"))
    w, h = bp.save_sizes(im, icc, os.path.join(bp.ROOT, "photos", "about-me"), "001.jpg")
    print(f"about photo {w}x{h}: {about['photos'][0]['caption']} palette {bp.palette(im)}")


if __name__ == "__main__":
    main()

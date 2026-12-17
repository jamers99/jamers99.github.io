# What's left

The site is built and live at [jamers99.github.io](https://jamers99.github.io). What remains is moving jamers99.com over from Adobe Portfolio.

jamers99.com is registered at Namecheap and still points at Adobe.

## Go live

- [ ] Review the site at jamers99.github.io, on a phone too
- [ ] Verify jamers99.com under GitHub account settings → Pages, which protects the domain from takeover
- [ ] A day ahead, lower the DNS TTL at Namecheap
- [ ] Set the custom domain in the repo's Pages settings, then point DNS at GitHub Pages: 4 A and 4 AAAA records for the apex, and a `www` CNAME to jamers99.github.io. Setting the domain adds a `CNAME` file; don't add one earlier, or jamers99.github.io redirects to the old site.
- [ ] Turn on "Enforce HTTPS" once the certificate is issued
- [ ] Run `python3 tools/check-urls.py https://jamers99.com` to confirm every old URL works

## Later

- A sharper home photo: the largest copy is 1336px wide, soft on big or high-resolution screens. The original from OneDrive would fix it.
- Albums: maybe drop or merge the small ones (Iskanderkul has 2 photos, Monte Cristo 5).
- Biblia Chronos's "Covers" fact (3,067 people, 1,296 places, 493 events, from bibliachronos.org in Dec 2026) needs updating by hand when the data grows.
- Once the domain has moved, delete the one-off scripts that copied the old site (`tools/archive-old-site.py`, `fetch-old-photos.py`, `import-old-site.py`); git history keeps them. Keep `check-urls.py` and `old-site.json`, which it reads.

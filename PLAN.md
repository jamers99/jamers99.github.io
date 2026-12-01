# Portfolio site plan

Replace the Adobe Portfolio site at jamers99.com with a site on GitHub Pages, then cancel Adobe. This updates the Notion plan "Portfolio site plan". It is not a straight rebuild: the site becomes a personal site where photography is the biggest section, not the only one.

## The one real deadline

The Portfolio site disappears when Adobe is cancelled, and with it the album order, captions, intro text and URLs. Nothing in OneDrive records those. So step 1 is archiving the live site. Everything else can move at whatever pace suits.

## Shape of the new site

```
/                 Home: who I am in two lines, a few strong photos, links into each section
/photography      All regions and albums (new page; the old site had no single index)
/washington …     Region pages, same URLs as now
/rainier-… …      Album pages, same URLs as now
/projects         Things I've built or worked on (new)
/about            A real About page (currently "//TODO")
```

Possible later section: **/notes** for trip write-ups or short posts. With Jekyll (below) this costs almost nothing to add, so it can wait until there is something to put in it.

The top navigation becomes Photography · Projects · About, instead of the region menu. Region and album pages keep their old URLs so existing links still work.

What goes in Projects and About is the main open question (see the end).

## Technical approach

**Jekyll, built by GitHub Pages itself.** Pages builds Jekyll sites on push with no Actions or local tooling. This beats hand-written HTML plus a custom generator:

- Each album is one file in `_albums/` with front matter: title, region, URL, cover photo, and its list of photos and captions. One layout renders every album.
- Regions, Projects and Notes use the same pattern.
- `permalink:` in front matter keeps each old URL exactly. Any URL that has to change gets a redirect with `jekyll-redirect-from`, which Pages supports.
- `jekyll-sitemap` and `jekyll-seo-tag` give a sitemap and Open Graph tags for free.

**Front end:** one stylesheet and a small lightbox script with keyboard, swipe and next/previous. No framework. Light and dark themes, explicit image sizes so the layout does not jump, and `loading="lazy"` on grids.

**Images:** three JPEG widths per photo, served with `srcset` so phones do not download desktop images:

| name | long edge | approx. size |
|------|-----------|--------------|
| sm   | 600px     | 50KB         |
| md   | 1200px    | 200KB        |
| lg   | 2000px    | 400KB        |

That is about 650KB per photo, so 260 to 450MB for 400 to 700 photos. GitHub Pages allows a 1GB site, 100MB per file and about 100GB of traffic a month, so there is room. GPS data is stripped. Camera and lens details are kept in the album data in case they are worth showing. No Git LFS (Pages will not serve it) and no originals in the repo.

**Keep the repo from bloating:** git keeps every version of every image forever. The resize script therefore skips photos that already have output files, and settings (sizes, quality) are fixed before the first bulk commit. Each album goes in its own commit.

## Getting the photos

The photos are in OneDrive, which rclone reaches on James's Linux machine. This cloud container cannot reach OneDrive, and also cannot reach jamers99.com.

**Recommendation: attach the Linux machine to a Claude session for the photo work.** Finding the right OneDrive folders, matching them to what is actually on the site and checking the output is exploratory. It goes much faster if Claude can look around directly than if James runs scripts blind and reports back. The site code can still be written in a cloud session.

The pipeline:

1. **Archive** the live site with `wget --mirror` (pages and the images Adobe serves) into a folder outside the repo. This captures album order, captions, intro text and the exact URL list.
2. **Locate** the source JPEGs in OneDrive and copy them down with `rclone copy`, one folder per album.
3. **Match** each photo on the site to its source file. This uses filenames if Adobe kept them, otherwise an image-similarity check against the archived copies. Any photo with no source in OneDrive falls back to the Adobe-served copy, which is about 1920px and good enough.
4. **Resize** with `tools/build-photos` (libvips), which writes the three sizes into `photos/<album>/` and the photo list into the album's front matter.
5. **Review, commit and push** one album at a time.

## Steps

### 1. Preserve (do first)
- [ ] Mirror jamers99.com to a local folder and keep it with the originals in OneDrive
- [ ] From the mirror, list every URL, album, photo order and caption in `tools/old-site.json`

### 2. Decide
- [ ] Projects and About content (see open questions)
- [ ] Visual direction: a quick mockup of the home page and one album page before building everything

### 3. Build the site (cloud session is fine)
- [ ] Jekyll skeleton: config, layouts, nav, footer, styles, lightbox
- [ ] Home, Photography index, region and album layouts, using one album with placeholder images
- [ ] Projects and About pages
- [ ] 404 page, favicon, `CNAME`
- [ ] A check that every URL in `old-site.json` exists in the built site

### 4. Photos (on James's machine)
- [ ] Find the OneDrive folders and copy them down with rclone
- [ ] Match photos to the site, then run `tools/build-photos`
- [ ] Commit album by album and check each one in the preview

### 5. Go live
- [ ] Turn on Pages for `main` and review the whole site at jamers99.github.io
- [ ] Verify jamers99.com under GitHub account settings → Pages, which protects the domain from takeover
- [ ] A day ahead, lower the DNS TTL at the registrar
- [ ] Set the custom domain in repo settings and point DNS at GitHub Pages (4 A and 4 AAAA records for the apex, a `www` CNAME to jamers99.github.io)
- [ ] Turn on "Enforce HTTPS" once the certificate is issued
- [ ] Run the old-URL check against the live domain

### 6. Wrap up
- [ ] Disconnect the domain from Adobe Portfolio
- [ ] Tick off the Notion task so the Adobe cancellation can go ahead

## Open questions

1. **What else should the site cover?** Projects could be software, things built, the van build, or something else entirely. Each entry would be a title, one line, an image and a link. Which items, and is any of it private or work-confidential?
2. **About page:** how personal? Short bio and contact, or more?
3. **Notes or trip write-ups:** wanted now, later or never?
4. Which OneDrive folders hold the Portfolio photos?
5. Where is the domain registered?
6. Social links: keep Twitter/X? Add email or LinkedIn?
7. Any albums to drop, merge, rename or reorder? Renamed albums get redirects.

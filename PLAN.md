# Portfolio site plan

Replace the Adobe Portfolio site at jamers99.com with a site on GitHub Pages, then cancel Adobe. This updates the Notion plan "Portfolio site plan". It is not a straight rebuild: the old site describes James as "a photographer by hobby and a software developer by trade", but only shows the photography. The new site shows both.

## What the old site has (surveyed Dec 2026)

The full inventory is in [`tools/old-site.json`](tools/old-site.json), made by `tools/archive-old-site.py`. It records every URL, album, photo order, caption, year and text block.

- **Nav:** Home, Washington, Asia, Europe, More. Social links to Twitter (`_jamers99`), Instagram, YouTube and GitHub. Footer "© James Esh". The logo is a PNG of the name.
- **Home:** "Welcome …to where I share a few of the photos I've captured along the way", a line of faith and gratitude citing I Corinthians 13, and 12 featured photos.
- **Regions**, each with a one-line blurb:
  - Washington ("I could work from anywhere, so why not work from somewhere cool for a bit?"): Rainier 70, Baker 59, Colchuck 32, Diablo 25, Monte Cristo 5, Elk Sighting 19 (all 2020)
  - Asia ("More photos coming soon..."): Alauddin 63 (2021), Kayrakkum 26 and Iskanderkul 2 (2017)
  - Europe ("More photos coming... eventually"): Switzerland 14, France 14 (2022)
  - More: Elk Country PA 34 (2022), El Salvador 44 (2022), Van 17 (2021), About
- **425 album photos.** Captions: El Salvador 33 (it reads as a trip story), Van 17 (a build log), Rainier 10, Switzerland 5, a few elsewhere.
- **About** (`/about-me`): "Hey, I'm James. //TODO 😬", with one photo credited to Doniyor (instagram.com/doniyorniazov).
- **URLs:** `/home`, `/washington`, `/asia`, `/europe`, `/more`, `/rainier-sunset`, `/baker-sunset`, `/colchuck`, `/lake-diablo`, `/monte-cristo`, `/elk-sighting`, `/alauddin`, `/kayrakkum`, `/iskanderkul`, `/switzerland`, `/france`, `/elk`, `/el-salvador`, `/van`, `/about-me`.

## Photos: take them from the live site

Adobe serves each photo at a fixed set of sizes, and the original filenames are gone, so matching against OneDrive would be slow and error-prone. The copies on the site are good enough to use directly:

- 12 albums are served at 1920px wide (about 850KB each, high quality).
- Switzerland, France, Van and the home page photos are served at 3840px.
- EXIF data is already stripped, so there is no location data to worry about.

`tools/fetch-old-photos.py` downloads every photo in album order, outside the repo. It has been tested on two albums. Its output is the source for the site. OneDrive is now only needed to swap in a sharper original for an occasional favourite, and for new albums.

Every photo is committed at three widths, made by `tools/build-photos` (ImageMagick or libvips, quality about 82) and served with `srcset`:

| name | long edge                    | approx. size |
|------|------------------------------|--------------|
| sm   | 600px                        | 50KB         |
| md   | 1200px                       | 200KB        |
| lg   | 2000px, or the source if smaller | 400KB    |

That is about 280MB in total, well inside the GitHub Pages limits (1GB site, 100MB per file, about 100GB of traffic a month). There is no Git LFS (Pages will not serve it). Sizes and quality are fixed before the first bulk commit, because git keeps every version of every image forever. Each album goes in its own commit.

## Design direction (chosen Dec 2026)

Mockups: https://claude.ai/artifact/1qctBcN3XPq3tpR2XYPKR5 (earlier rounds are in its version history).

The current site, finished properly, with colours taken from the photos:

- **Kept from the old site:** charcoal background (#1f1f1f), full-screen dusk hero with "Welcome" (the photo stays still behind the whole page and dims as you scroll, with no gradient edge; square tiles), the `jamers99` wordmark centred in the header, edge-to-edge photo mosaics, the footer note.
- **Type and logo (Dec 2026):** headings in Fraunces with its soft, rounded ends (SOFT 100), body in Inter. The logo is redrawn in the same face as a vector (`assets/img/logo.svg`): Fraunces Black, packed tight like the old PNG, the 99 dropped and squeezed, with thin cut-out gaps where letters nest. The favicon is its j in pink.
- **Colours from photos:** each region, album and project page samples a palette from its lead photo or screenshot (a dark ground, a readable accent, a soft text colour) and sets three CSS variables. No colour codes are shown on the page. Any page can override its palette in front matter.
- **Home:** hero, then "By trade" / "By hobby", then Projects and Photography as matching rows of tall tiles, each tinted by its image. Projects is a carousel when there are more than four.
- **Projects:** a project page template with a header, a one-line description, links, a fact strip and James's write-up. The header is a banner (the project's logo on its own colours, with a tile and share image to match) or a screenshot. Every project has a banner; only Benevia uses the dot grid and a second glow (its own look), the rest one soft glow.
  - Featured: **Biblia Chronos** (bibliachronos.org), **Benevia** (day job), **jamers99.com** (this site: leaving Adobe after moving to Linux).
  - Also listed: Lectio and Ned. The GIF picker and Hill Chart are left off.
- **URLs:** every old URL is kept. The nav becomes Home · Photography · Projects · About, and `/home` redirects to `/`.

```
/                         Home
/photography              Index of every region and album
/washington …             Region pages, same URLs
/rainier-sunset …         Album pages, same URLs
/projects                 Project index
/projects/<name>          Project pages
/about-me                 A real About page, same URL
```

## Technical approach

- **Jekyll, built by GitHub Pages.** No Actions and no local build is needed to deploy.
- **Content:** albums are files in `_albums/` with front matter (title, region, year, cover, photos and captions), generated from `old-site.json`. One layout renders every album. Regions and projects use the same pattern.
- **URLs and metadata:** `permalink:` keeps every old URL. `jekyll-redirect-from` handles anything renamed. `jekyll-sitemap` and `jekyll-seo-tag` provide the sitemap and Open Graph tags.
- **Front end:** one stylesheet and a small lightbox (keyboard, swipe, next and previous). No framework. Dark theme, explicit image sizes, `loading="lazy"`.
- **Palettes:** `tools/build-photos` samples them (median cut), lightens the accent until it reads clearly on the ground, and writes them into front matter.
- **Check:** a script confirms that every URL in `old-site.json` exists in the built site.

## Steps

### 1. Preserve (urgent part done)
- [x] Inventory of the live site committed (`tools/old-site.json`)
- [x] Download all photos with `tools/fetch-old-photos.py` (477MB)
- [ ] James: run it on your machine too and keep the copy in OneDrive as the archive of what was published

### 2. Decide
- [x] Visual direction (see "Design direction")
- [x] Featured projects: Biblia Chronos, Benevia, jamers99.com
- [x] James writes the project pages and About (Dec 2026)
- [x] Other projects: Lectio and Ned are listed; the other repos stay off

### 3. Build (done Dec 2026)
- [x] `tools/build-photos`: resize into `photos/<album>/{sm,md,lg}/`, sample the palette, write the album front matter
- [x] Jekyll skeleton: config, layouts, nav, footer, styles, lightbox
- [x] Home, Photography index, region pages, album grid and story layouts (El Salvador and Van)
- [x] Projects (Biblia Chronos, Benevia, jamers99.com, Lectio, Ned) and About pages, with writing prompts
- [x] 404 page, favicon, old-URL check (`tools/check-urls.py`: 21 of 21)
- [x] Photos committed album by album (218MB)
- [x] Merge the build branch into `main`
- [x] Polish (Dec 2026): project banners and matching tiles, LinkedIn in the header, a quieter footer pinned to the bottom, region blurbs under their titles

### 4. Go live
- [x] Make the repo public and turn on Pages for `main`
- [ ] Review the site at jamers99.github.io
- [x] Replace the writing prompts
- [ ] Verify jamers99.com under GitHub account settings → Pages, which protects the domain from takeover
- [ ] A day ahead, lower the DNS TTL at the registrar
- [ ] Set the custom domain in repo settings (this adds a `CNAME` file; don't add it earlier, or jamers99.github.io redirects to the old site) and point DNS at GitHub Pages (4 A and 4 AAAA records for the apex, a `www` CNAME to jamers99.github.io)
- [ ] Turn on "Enforce HTTPS" once the certificate is issued
- [ ] Run the old-URL check against the live domain

### 5. Wrap up
- [ ] Disconnect the domain from Adobe Portfolio
- [ ] Tick off the Notion task so the Adobe cancellation can go ahead

## Open questions

1. **Home text:** keep the current welcome and I Corinthians 13 lines, or rewrite for the broader site? "By trade" still says "Software developer at Benevia", while About and the Benevia page say CTO.
2. **Social links:** the header has Instagram, YouTube, GitHub and LinkedIn; Twitter/X is left off. Add it back? (No email on the site.)
3. **Albums:** any to drop, merge or reorder? Iskanderkul has only 2 photos and Monte Cristo has 5.
4. Where is the domain registered?

Settled (Dec 2026): Ned is listed and the other repos stay off; the Benevia page covers the company and the CTO role; About is a short personal bio (family, faith, home, work, photography) with no contact details beyond the header links; no email on the site; the logo is redrawn in Fraunces as a vector, replacing the PNG.

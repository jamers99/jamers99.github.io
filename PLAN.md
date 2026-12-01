# Portfolio site plan

Goal: replace the Adobe Portfolio site at jamers99.com with a static site on GitHub Pages, so Adobe can be cancelled. This plan builds on the Notion plan "Portfolio site plan" and adds a broader scope than a plain rebuild.

## Direction: more than a photo dump

The old site is only photo albums. The new one keeps the albums and adds a bit around them.

- **Home:** a short intro, a few featured photos, and links into each area.
- **Photography:** the same 15 albums and region pages, with the old URLs kept.
- **Elsewhere on the site:** a small number of extra sections, to be confirmed (see Open questions). Candidates are projects and code (GitHub), trips and hiking write-ups, and a contact or links page.
- **About:** a real page, replacing the current "//TODO".
- **Footer:** copyright line and social links (Instagram, YouTube, GitHub). Twitter/X stays only if still used.

## Design principles

- Plain HTML, CSS and a little JS. No framework and no build step needed to deploy.
- Fast: thumbnails in grids, `loading="lazy"`, explicit image dimensions.
- Photos first: large images, minimal chrome, a simple lightbox with keyboard and swipe support.
- Responsive, with light and dark support.
- Accessible: alt text on photos, readable contrast, keyboard navigation.
- Same URLs as the old site (`/washington`, `/rainier-sunset`, etc.) so old links keep working. Each album is a folder with an `index.html`.

## Current content to carry over

- **Washington:** Mount Rainier, Mount Baker, Lake Colchuck, Lake Diablo, Monte Cristo, Elk Sighting
- **Asia:** Alauddin, Kayrakkum, Iskanderkul (Tajikistan)
- **Europe:** Switzerland, France
- **More:** Elk Country PA, El Salvador, Van, About
- 15 albums, roughly 400 to 700 photos. Save the captions (Rainier and any others) before Adobe goes away.

## Getting the photos

The photos live in OneDrive, which is configured through rclone on James's Linux machine. The cloud session where this repo is being worked on cannot reach OneDrive.

Recommended approach:

1. Claude writes the scripts in `tools/` and the page templates in the cloud session.
2. On James's machine, `rclone` copies the chosen OneDrive folders to a local working folder, one folder per album.
3. A script in `tools/` (libvips or ImageMagick) makes the two sizes per photo and writes a photo list for each album.
4. The resized output is committed and pushed. Originals never enter the repo.

Alternative: attach the Linux machine to a session so Claude runs the rclone and resize steps directly. This is quicker for iterating, but needs the machine online and approval for the attach.

Image sizes:

- full: about 2000px long edge, JPEG quality about 82 (300 to 500KB)
- thumb: about 600px (about 50KB)

Expected total is 200 to 350MB. GitHub Pages limits are 1GB for the site, 100MB per file, and about 100GB of traffic per month. Avoid Git LFS (Pages does not serve it) and full-resolution files. Strip location EXIF from the resized copies unless it is wanted.

## Steps

### 1. Foundations (this repo)
- [ ] Commit this plan and the README to `main`
- [ ] Decide the extra sections (see Open questions)
- [ ] Choose a visual style: type, colours, grid and lightbox behaviour

### 2. Photos
- [ ] Find the OneDrive folders with the JPEGs used on the current site
- [ ] `rclone` them into one folder per album
- [ ] Capture captions and album order from the live Adobe site
- [ ] Write the resize script and generate full and thumb sizes
- [ ] Generate a photo list (JSON) per album with filename, dimensions and caption

### 3. Build the site
- [ ] Shared CSS and a small JS lightbox
- [ ] Home, region pages, album pages and about page
- [ ] A small script that generates album pages from the photo lists, so adding an album is one folder plus one command
- [ ] The extra sections
- [ ] Write the About page
- [ ] Add `CNAME`, a 404 page, a favicon, Open Graph tags, `sitemap.xml` and `robots.txt`

### 4. Go live
- [ ] Turn on GitHub Pages for `main` and preview at jamers99.github.io
- [ ] Check every page and old URL against the live Adobe site
- [ ] Add jamers99.com as the custom domain in the repo settings
- [ ] At the registrar, point DNS at GitHub Pages (A/AAAA records for the apex, CNAME for www)
- [ ] Turn on "Enforce HTTPS" once the certificate is issued

### 5. Done
- [ ] Disconnect the domain from Adobe Portfolio
- [ ] Tick off the Notion task so cancelling the Adobe storage plan can proceed

Do not cancel Adobe until step 4 is verified. The Portfolio site goes down when the plan ends.

## Open questions

- Which OneDrive folder holds the Portfolio photos?
- Where is the domain registered?
- Which extra sections should the site have besides photography?
- Run rclone and the resize on James's machine, or attach it to a session?
- Keep Twitter/X in the social links?
- Do any albums need to be dropped, renamed or reordered?

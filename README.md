# jamers99.github.io

Source for [jamers99.com](https://jamers99.com): a personal site with photography, projects and an about page. It replaces the old Adobe Portfolio site. See [PLAN.md](PLAN.md) for what's left before it goes live.

## How it works

- A [Jekyll](https://jekyllrb.com) site that GitHub Pages builds on every push to `main`. There is no CI.
- **Albums** are files in `_albums/`. Their front matter lists the photos, with captions, and the page's colours. **Regions** (`_regions/`) list their albums in order. **Projects** are Markdown files in `_projects/`.
- **Photos** are resized copies in `photos/<album>/{sm,md,lg}/`, with long edges of 600, 1200 and 2000px. Originals never go in this repo.
- **Colours:** every album, region and project has a `palette` (ground, accent, soft) sampled from its photo. Each page turns it into three CSS variables. To pick colours by hand, edit them and add `palette_locked: true`.
- Every old Adobe URL still works: `python3 tools/check-urls.py _site` checks them.

## Local preview

```bash
bundle install
```

```bash
bundle exec jekyll serve
```

Then open http://localhost:4000.

## Writing

Lines ending in `{: .todo}` are prompts for writing still to do. They show as dashed, italic notes on the page. Replace each with your own words and delete the `{: .todo}` line.

## Adding an album

1. Put the photos in a folder, named so they sort in order. Optionally add a `cover.jpg`.
2. Run `tools/build-photos <album> <folder>`. It writes the resized photos to `photos/<album>/` and the photo list and colours to `_albums/<album>.md`. Re-running it keeps the title and captions.
3. In `_albums/<album>.md`, set the `title`, `region` and `year`, and add any `caption:` text. Add `story: true` to show captioned photos large, one at a time.
4. Add the album to its region's `albums:` list in `_regions/<region>.md`.
5. Commit and push.

`tools/build-photos --palette <image>` prints the colours for any image, for example a project screenshot.

## Adding a project

Copy one of the files in `_projects/`. The front matter sets the title, the one-line description, the links, the facts strip, the screenshot (in `assets/projects/`), the tile on the home page and its colours. A project without a `tile` image shows its initial.

## Old site

`tools/old-site.json` records the Adobe Portfolio site: every URL, album, photo order, caption and text block. `tools/archive-old-site.py` regenerates it. `tools/fetch-old-photos.py <dest>` downloads its photos to a folder outside the repo, and `tools/import-old-site.py <dest>` built the albums, regions and hero photos from them.

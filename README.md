# jamers99.github.io

Source for [jamers99.com](https://jamers99.com): a personal site with photography, projects and an about page. It replaces the old Adobe Portfolio site.

**Status:** planning. See [PLAN.md](PLAN.md).

## How it works

- A [Jekyll](https://jekyllrb.com) site that GitHub Pages builds on every push to `main`. There is no CI or local build step.
- Albums are files in `_albums/` whose front matter lists the album's photos. One layout renders them all.
- Photos are resized copies (600, 1200 and 2000px) in `photos/<album>/`, made by `tools/build-photos`. Originals stay in OneDrive and never go in this repo.

## Old site

`tools/old-site.json` records the Adobe Portfolio site: every URL, album, photo order, caption and text block. `tools/archive-old-site.py` regenerates it. `tools/fetch-old-photos.py <dest>` downloads its photos to a folder outside the repo.

## Local preview

```bash
bundle exec jekyll serve
```

## Adding an album

1. Copy the originals into a local folder.
2. Run `tools/build-photos <album> <folder>`. It writes the resized images and the album's photo list.
3. Add a title and captions in `_albums/<album>.md`, then commit and push.

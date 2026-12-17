# jamers99.github.io

Source for [jamers99.com](https://jamers99.com), a Jekyll site that GitHub Pages builds from `main`.

```bash
bundle install && bundle exec jekyll serve
```

- **Writing:** pages are Markdown in `_projects/` and `about-me.md`.
- **New album:** run `tools/build-photos <album> <folder>`, set `title`, `region` and `year` in `_albums/<album>.md`, then add the album to its `_regions/` file.
- **Permanent URLs:** `python3 tools/check-urls.py _site` checks that every URL the site has always had still works.

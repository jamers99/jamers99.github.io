# jamers99.github.io

Source for [jamers99.com](https://jamers99.com), a Jekyll site that GitHub Pages builds from `main`. See [PLAN.md](PLAN.md) for what's left.

```bash
bundle install && bundle exec jekyll serve
```

- **Writing:** pages are Markdown in `_projects/` and `about-me.md`. Lines ending `{: .todo}` are prompts to replace.
- **New album:** run `tools/build-photos <album> <folder>`, edit `_albums/<album>.md`, then add the album to its `_regions/` file.
- **Old URLs:** `python3 tools/check-urls.py _site` checks every old Adobe URL still works.

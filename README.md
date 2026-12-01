# jamers99.github.io

Source for [jamers99.com](https://jamers99.com): a static, dependency-free portfolio site hosted on GitHub Pages. It replaces the Adobe Portfolio site.

Photography is still the centrepiece, but the site also covers other things I do (see [PLAN.md](PLAN.md)).

## Status

Planning. Nothing is built yet. [PLAN.md](PLAN.md) has the scope, the photo workflow, and the build and go-live steps.

## Planned layout

```
index.html            home
about/                about page
<region>/             one page per region (washington, asia, europe, more)
<album>/              one page per album, URLs match the old site
assets/               CSS, JS, fonts
photos/<album>/       resized copies only (full and thumb)
tools/                scripts that build the resized photos and photo lists
```

Original photos stay in OneDrive and never go in this repo.

## Photos

Each photo is committed at two sizes, made by a script in `tools/`:

- full: about 2000px long edge, JPEG quality about 82
- thumb: about 600px

See [PLAN.md](PLAN.md) for how photos get from OneDrive into the repo.

## Deploying

GitHub Pages serves the `main` branch from the repo root. The custom domain is set by the `CNAME` file.

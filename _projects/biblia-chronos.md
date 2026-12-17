---
title: Biblia Chronos
order: 1
tag: Featured
line: "Explore the story of Scripture: an interactive timeline, a story map, and a page for every person, place and event."
short: The story of Scripture on a timeline and a map
description: An interactive timeline and story map of the Bible, with a page for every person, place and event.
tile: /assets/projects/biblia-chronos-tile.jpg
image: /assets/projects/biblia-chronos-share.jpg
palette: {ground: "#1a1915", accent: "#d2b48c", soft: "#b9b0a3"}
# The app's own colours: dark paper, a soft gold glow, a rust glow, and its icon drawn out as a timeline.
banner: {logo: /assets/projects/biblia-chronos-logo.svg, art: /assets/projects/biblia-chronos-banner.svg, ground: "#1d1b18", glow: "#c9a46a4d", glow2: "#8f3a22d4"}
links:
  - {label: Visit bibliachronos.org, url: "https://bibliachronos.org"}
  - {label: Source on GitHub, url: "https://github.com/jamers99/biblia-chronos"}
facts:
  Started: 2026
  Built with: Astro, Svelte, TypeScript
  Works on: Laptops, phones, any browser
  Covers: 3,068 people, 1,299 places, 451 events
---

As I was reading the Old Testament of the Bible chronologically, I noticed the many things happening and thought it would be nice to have a visual of it... it was early in the AI agent era, and I wanted to see what I could do with the latest tooling. As I did early research, I found a lovely dataset that was almost exactly what I needed, and allowed me to do even more: [Theographic Bible Metadata](https://github.com/robertrouse/theographic-bible-metadata)

Building a visualization from this data turned out quite a bit better than I thought initially possible, there's lots of fun little features throughout I found nice.

## What it does

- A zoomable timeline from Creation to the early church, with the kings of Israel and Judah drawn by ruling house.
- A story map that walks through each era's places, journeys and people.
- Connections: pick any two people, places or events and see the shortest chain between them.
- "How we know": every fact shows the verse behind it.

![The Biblia Chronos timeline, from the patriarchs to the early church, with the kingdoms of Israel and Judah](/assets/projects/biblia-chronos-timeline.jpg)

![The Biblia Chronos story map of the places of Scripture](/assets/projects/biblia-chronos-map.jpg)

## How it's built

A static site with no server and no runtime database, built from Theographic Bible metadata with a few hand-made additions overlayed on top. It's amazing what's possible just in the browser anymore.
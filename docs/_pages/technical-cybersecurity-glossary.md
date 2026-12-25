---
title: "Technical cybersecurity glossary: where to find it"
description: "Where to find the SANS and DShield technical cybersecurity glossary, and how to convert its JSON data to Markdown with jq."
categories: ["glossary", "cybersecurity"]
tags: ["glossary", "cybersecurity", "json", "jq"]
last_modified_at: 2026-12-25
redirect_from:
  - "/cyber/2026-04-08-technical-cybersecurity-glossary-info/"
---

The best place to read this glossary is its source, where it is kept up to date: <https://dshield.org/tools/glossary/>. It is published by [SANS](https://www.sans.edu/) and [DShield](https://dshield.org/).

This page used to hold a full copy. It now links to the original and keeps only my notes on how I converted it.

## How the source page works

The website sends the full glossary to the browser as a JSON file. JavaScript then builds the search and shows each definition when you move the mouse over a term:

```js
addEventListener("mouseover", (event) => { })

onmouseover = (event) => { }
```

I found that hard to read on a wide screen, so I converted the file to Markdown for my own use.

## Convert the JSON to Markdown with jq

```bash
cat glossary-v1.json | jq -r -R '.| fromjson' >> glossary-v2.json

jq -r '.[] | "## \(.term)\n\n> \(.definition)\n"' glossary-v2.json
```

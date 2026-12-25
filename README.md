# www-antoniofeijao-com

Source of [www.antoniofeijao.com](https://www.antoniofeijao.com), built with [Hugo](https://gohugo.io) and hosted on GitHub Pages. It has no theme, plugins or package dependencies.

## Structure

- `content/blog/`: articles. Each one sets a topic from `content/topics/`.
- `content/cyber/`, `content/crypto/`, `content/pages/`: news summaries, crypto notes and reference pages.
- `layouts/`, `assets/`: design, metadata and structured data.
- `static/`: images and other files served as they are.
- `hugo.toml`: site settings, author details and menus.
- `scripts/check_site.py`: checks links, metadata and images in the built site.

## Write an article

Create `content/blog/<year>/<date>-<slug>.md`. The file name sets the date and the address, so `2026-01-31-my-post.md` becomes `/blog/my-post/`.

```yaml
---
title: "A clear, unique title"
description: "One sentence that says what the reader will learn."
topics: [aws]
tags: [aws, iam]
---
```

Add `lastmod: 2026-02-28` when you review or change it, and `ai_assisted: true` if an AI model generated or summarised it. If you rename an article, add its old address under `aliases` so that it redirects.

## Preview and check locally

```bash
./serve.sh                              # Docker, http://localhost:1313
hugo --panicOnWarning                   # or build with a local Hugo
python3 scripts/check_site.py public    # the check that gates deployment
```

## Deployment

`.github/workflows/site.yml` builds and checks every branch. A push to `main` also deploys, but only if the checks pass.
This needs **Settings > Pages > Source: GitHub Actions**.

To update Hugo, change the version and the `linux-amd64.tar.gz` checksum in `hugo.env`. Both are on the [Hugo releases page](https://github.com/gohugoio/hugo/releases). Dependabot proposes monthly updates for the pinned GitHub Actions.

## Other branches

- `www-standalone-theme-v01`: the previous Jekyll site, including the parked timeline and games.
- `www-mkdocs-material-v01` and `gh-pages`: the older MkDocs site.

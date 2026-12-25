# www-antoniofeijao-com

Source of [www.antoniofeijao.com](https://www.antoniofeijao.com), a Jekyll site with its source in `docs/`.

## Structure

- `docs/_posts/`: articles. Each one sets a `topic` from `docs/_data/topics.yml`.
- `docs/_cyber/`, `docs/_crypto/`, `docs/_pages/`: news summaries, crypto notes and reference pages.
- `docs/_layouts/`, `docs/_includes/`, `docs/assets/`: design, metadata and structured data.
- `scripts/check_site.py`: checks links, metadata and images in the built site.

## Write an article

Create `docs/_posts/<year>/<date>-<slug>.md`:

```yaml
---
title: "A clear, unique title"
description: "One sentence that says what the reader will learn."
date: 2026-01-31
topic: aws
tags: [aws, iam]
---
```

Add `last_modified_at` when you review or change it, and `ai_assisted: true` if an AI model generated or summarised it.

## Preview and check locally

```bash
./serve-jekyll.sh                          # Docker, http://localhost:4000
python3 scripts/check_site.py docs/_site   # the check that gates deployment
```

## Deployment

`.github/workflows/site.yml` builds and checks every branch. A push to `main` also deploys, but only if the checks pass.
This needs **Settings > Pages > Source: GitHub Actions**.

Dependabot proposes monthly updates for the Ruby gems and the pinned GitHub Actions.

## Other branches

- `www-standalone-theme-v01`: the previous site, including the parked timeline.
- `www-mkdocs-material-v01` and `gh-pages`: the older MkDocs site.

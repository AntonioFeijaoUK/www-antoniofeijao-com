# AGENTS.md

## Working style

- Use British English.
- Be concise, precise, and technical.
- Prefer minimal, high-confidence changes over broad refactors.
- Work one file at a time where practical; when a small coherent change requires multiple files, keep the edit set minimal and explain why.
- Before editing, inspect the current file and preserve existing working behaviour.
- Do not rename, move, or delete files unless explicitly instructed.
- Do not introduce new dependencies unless explicitly justified and approved.
- Prefer maintainability, readability, and low operational risk.

## Safety and change control

- Treat this repository as a production-style static website codebase.
- Make narrowly scoped edits.
- Show or describe the intended change before making large edits.
- Preserve existing URLs, permalinks, and working navigation unless explicitly asked to change them.
- Do not overwrite working layouts, includes, or content structures with speculative alternatives.
- Do not remove front matter fields unless they are clearly obsolete for Hugo and the change is intentional.
- Preserve `aliases`, `slug` and `topics` front matter unless intentionally changing page behaviour.
- Do not make hidden assumptions; state them clearly.

## Architecture expectations

- This is a Hugo site. It has no theme, modules or package dependencies: keep it that way.
- The Hugo version and its checksum are pinned in `hugo.env`. Change them only as a deliberate, tested update.
- GitHub Actions builds, checks and deploys the site from `main` (`.github/workflows/site.yml`).
- Prefer Hugo's built-in features over scripts or third-party components.
- Content:
  - `content/blog/<year>/<date>-<slug>.md` = blog posts, published at `/blog/<slug>/`
  - `content/cyber/` = cyber notes
  - `content/crypto/` = crypto notes
  - `content/pages/` = reference pages, published at `/<name>/`
  - `content/topics/<key>/_index.md` = topics; every post sets `topics: [<key>]`
- When an address changes, add the old one to `aliases` so that it redirects.
- The timeline and games are parked on the `www-standalone-theme-v01` branch. Do not add them to `main`.
- Layouts are in `layouts/`: `baseof.html` is the shell, `page.html` is articles and pages.
- Metadata and structured data: `layouts/_partials/head.html` and `layouts/_partials/structured-data.html`
- External links in Markdown open in a new tab automatically (`layouts/_markup/render-link.html`). In raw HTML, add `target="_blank" rel="noopener"`.
- Navigation, author details and site settings: `hugo.toml`
- CSS and JavaScript are in `assets/`. Images and files served as they are go in `static/`.

## Coding and markup preferences

- Keep code simple and explicit.
- Prefer clear comments when writing scripts or non-obvious logic.
- Preserve existing formatting unless there is a reason to normalise it.
- For Markdown front matter, prefer stable and explicit keys such as:
  - `title` (required, unique)
  - `date`, and `lastmod` when the content really changes
  - `description` (required)
  - `topics` (posts)
  - `ai_assisted: true` when an AI model generated or summarised the content
  - `image` (social preview)
  - `tags`
- Do not use reserved Hugo keys incorrectly.

## CSS and UI preferences

- Keep the site lightweight and dependency-free.
- Prefer local CSS over external frameworks.
- Avoid flashy UI changes.
- Keep typography readable but not oversized.
- Preserve the current visual direction unless explicitly asked to redesign.
- For listing pages, prefer compact, professional card layouts.
- For article pages, prefer moderate reading width and readable spacing.

## Validation expectations

- After changes, validate that the site still builds with Hugo.
- Prefer checking the smallest relevant surface first.
- For build-only validation, prefer:

  `hugo --panicOnWarning`

- Then run the same check that gates deployment:

  `python3 scripts/check_site.py public`

- Do not claim something works unless it has been verified from the available evidence.
- If something cannot be verified, say so explicitly.

## Local build context

- `./serve.sh` previews the site with Docker at `http://localhost:1313`, using the pinned Hugo version.
- `public/` is build output, not source. Never edit or commit it.

## Preferred workflow for complex tasks

When a task is non-trivial:

1. Summarise the current state briefly.
2. Identify the smallest safe change.
3. Apply the change.
4. Explain what changed and what still needs verification.

## Done when

A change is done when:

- it respects the existing architecture
- it keeps URLs and working behaviour stable
- it avoids unnecessary dependency or structure changes
- it is easy to review
- it is technically correct and appropriately cautious
- the relevant `git diff` has been inspected before finalising and only intentional changes are summarised

## Assets

- Optimise new images before adding them. Prefer WebP, at most 1600 px wide; the check fails above 500 KB.
- Prefer existing assets where suitable.
- Avoid large media files unless explicitly approved.
- For article images, prefer a modern cinematic 3D enterprise infographic style: strong depth, polished glass-like interface panels, subtle cyan/blue/teal lighting, realistic professional workspace or security context, clean icon-led workflow, minimal readable text, and a calm trustworthy AI/security aesthetic.
- Use visual storytelling rather than dense labels. Avoid clutter, brand logos, cartoon style, stock-photo feel, tiny unreadable text, fear imagery, and humanoid robot cliches unless explicitly requested.

## Task prompt pattern

For non-trivial tasks, prefer this structure:

- Goal: what should change
- Context: which files, folders, examples, or errors matter
- Constraints: architecture, safety, style, and dependency rules to follow
- Done when: what must be true before the task is complete

For larger or riskier changes:

- inspect first
- summarise the current state briefly
- identify the smallest safe change
- then implement

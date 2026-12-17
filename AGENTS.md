# AGENTS.md

Single source of truth for this Zensical site — layout, conventions, commands.

---

## Project

- **Type:** Zensical site published at <https://cosckoya.github.io> by GitHub Pages
- **Build engine:** `zensical` 0.1.6, pinned in `requirements.txt`
- **Python:** 3.14, managed with `uv` locally (env at `venv/`), `pip` in CI
- **Deploy:** `.github/workflows/deploy.yml` on `main` (Pages → workflow)
- **Branches:** `develop` for work, `main` for what is published, `main-backup` frozen copy of the pre-reset site

---

## Layout

```
docs/            # content only: index.md, resources/img, resources/css
templates/       # page.template.md (excluded from the build)
zensical.toml    # single [project] config: nav, theme, plugins, validation
Makefile         # serve, build, validate, lint, venv, deps, clean
scripts/         # (none yet — keep automation out unless CI needs it)
```

Every page must be listed in `nav` in `zensical.toml`; the build fails on a
dead path, anchor, or image.

---

## Commands

```bash
make serve      # uv run zensical serve  → localhost:8000
make validate   # uv run zensical build --strict
make build      # uv run zensical build
make lint       # codespell over docs/ templates/ README.md AGENTS.md
make venv && make deps
```

---

## Content Conventions

- **Frontmatter:** `title`, `description` (page meta description), optional `icon` (`lucide/...`)
- **Start from** `templates/page.template.md`; keep the 3-tab Quick Hits layout
- **Icons:** Lucide only (`:lucide-...:`); brand marks use `simple/<name>`
- **Footer:** `**Last Updated:** YYYY-MM-DD | **Vibe Check:** :lucide-globe: **Label** - sentence.`
- **Voice:** cynical, practical, imperative; no filler, no marketing
- **Links:** relative to `docs/` (or `.md` paths). Validation is on; no absolute site URLs inside content
- **English only** in files and commits

---

## CI and Repo Settings

- `deploy.yml`: `lint` (codespell) → `build` (`zensical build --clean --strict`) → `deploy` (push to `main` only)
- Required checks on `main`: `lint`, `build`. `sha_pinning_required` is on: every `uses:` needs a full commit SHA plus a `# vX.Y.Z` comment
- `requirements.txt` is the only place versions are pinned; workflows install it
- Dependabot (`.github/dependabot.yml`): pip weekly, github-actions monthly, grouped per ecosystem

---

**Last Updated:** 2026-12-17

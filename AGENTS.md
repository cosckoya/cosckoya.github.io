# AGENTS.md

Single source of truth for this Zensical documentation site — all project state, conventions, commands, and agent instructions.

---

## Project

- **Type:** Zensical documentation site hosted at https://cosckoya.github.io
- **Deploy:** GitHub Pages, auto-deploys `main` branch via GitHub Actions (`.github/workflows/gh-pages.yml`)
- **Python:** 3.14 only — pinned in `pyproject.toml` (`requires-python`) and CI workflow. Managed via **uv** (`uv venv` + `uv pip install`, env at `venv/`).
- **Theme variant:** `modern` — auto light/dark mode (Lucide toggle: `lucide/sun-moon`), scheme: `default`/`slate`, primary: `blue-grey` (light) / `green` (dark), accent: `green` (light) / `light-green` (dark)
- **Icon system:** All icons unified under Lucide (`:lucide-...:`) for inline content. Brand icons in theme config use `simple/` (github, gitlab, x, devdotto, docker) or `material/linkedin` where no Simple/Lucide SVG exists in the theme bundle.
- **Zero FontAwesome references** in the entire repository — fully migrated.

---

## Critical Commands

```bash
make venv                         # Create Python 3.14 venv via uv
make deps                         # Install pinned deps (zensical, ruff, codespell, ...) via uv
uv run zensical serve             # Dev server with live reload at localhost:8000
uv run zensical build --strict    # Build with strict mode (warnings = errors)
make validate                     # Same as zensical build --strict
make build                        # Build without strict mode
make clean                        # Remove site/ directory
make lint                         # ruff, codespell (non-blocking)
make health                       # Run health check script (placeholders, orphans, Vibe Checks)
```

> **uv:** All commands run through `uv run` (uses `venv/` via `UV_PROJECT_ENVIRONMENT`). Never create a separate `.venv`.

---

## Repository Structure

```
.
├── AGENTS.md                 # ← You are here. Single source of truth.
├── CLAUDE.md                 # DELETED — fully consolidated into this file.
├── CONTRIBUTING.md           # Human contributor guide
├── zensical.toml                # Full Zensical config (theme, nav, extensions, plugins)
├── requirements.txt          # zensical pinned with rationale comments
├── pyproject.toml            # Python 3.14 pin
├── Makefile                  # Targets: serve, build, validate, clean, lint, health
├── .yamllint.yml             # yamllint config
├── scripts/
│   └── health.py             # Health check (orphans, placeholders, Vibe Checks, dead links)
├── templates/
│   ├── page.template.md      # Active template — use for all new pages
│   └── README.md             # Template documentation and placeholder reference
└── docs/
    ├── index.md              # Home page
    ├── tools/                # Toolbox: index + mise, nuclei, github (CLI tools)
    ├── api/                  # spectral only — no section landing page
    ├── devsecops/            # terraform.tool.md — core plus tflint, checkov, terraform-docs sections
    ├── awesome/              # Curated lists (sword-and-sorcery, bestiary/)
    └── resources/            # CSS and images
```

---

## Navigation Architecture

- **System:** Explicit `nav = [...]` in `zensical.toml` (33 lines, 25 pages including home, 3 top-level sections)
- **Landing pages:** only where a section nests — `docs/tools/index.md` and `docs/awesome/bestiary/index.md`; home is `docs/index.md`
- **Structure:** 3-level hierarchy max, expandable sections

**When adding new pages:**

1. Create `.md` file in the appropriate directory (`docs/<category>/`)
2. Use `templates/page.template.md` as starting point
3. Add entry to the `nav:` block in `zensical.toml` (not `SUMMARY.md` — those no longer exist)
4. Test: `make validate`

---

## Content Standards

### File Naming

`{name}.tool.md` | Tools, CLIs, utilities (Terraform, Docker)
`{name}.service.md` | Services, APIs (GitHub REST API)
`{name}.os.md` | Operating systems (Linux, macOS, Windows)
`{name}.ai.md` | AI platforms (Bedrock, Vertex AI)
`{name}.1337.md` | Security/penetration testing
`{name}.md` | General pages (index)

### Icons

- **ALWAYS** use Lucide inline syntax: `:lucide-globe:`
- **NEVER** use plain emojis
- **NEVER** use FontAwesome (`:fontawesome-...:`) — all migrated
- Common icons:
  - `:lucide-list-check:` — Essential/basics tab
  - `:lucide-bolt:` — Common patterns tab
  - `:material-fire:` — Pro Tips & Gotchas tab
  - `:lucide-book:` — Documentation links
  - `:lucide-wrench:` — Tools/utilities
  - `:simple-github:` — GitHub links

**Theme config icons** (in `zensical.toml`):
- Admonitions: `lucide/info`, `lucide/list-check`, `lucide/lightbulb`, `lucide/circle-check`, `lucide/circle-help`, `lucide/alert-triangle`, `lucide/x-circle`, `lucide/skull`, `lucide/bug`, `lucide/flask-conical`, `lucide/text-quote`
- Social brands: `simple/github`, `simple/gitlab`, `simple/x`, `simple/devdotto`, `material/linkedin`, `simple/docker`
- Repo: `simple/github`
- Theme toggles: `lucide/sun-moon`, `lucide/sun`, `lucide/moon`

### Page Structure

Every content page follows the 3-tab Quick Hits format:

```
# Title

Intro paragraph (2-3 cynical, practical sentences)

!!! tip "2026 Update"
    What changed recently.

---

## Quick Hits

=== ":lucide-list-check: Essential <Topic>"
    Code examples with inline annotations `# (1)!`
    **Real talk:** Practical advice as bullets

=== ":lucide-bolt: Common Patterns"
    Implementation examples
    **Why this works:** Explanation bullets

=== ":material-fire: Pro Tips & Gotchas"
    **Tips:** Expert advice
    **Gotchas:** Common mistakes

---

## Reference

- :lucide-book: [Official Docs](url)
- :simple-github: [GitHub](url)
- :material-fire: __Related Topic 1__
- :lucide-wrench: __Related Topic 2__

---

**Last Updated:** YYYY-MM-DD | **Vibe Check:** :lucide-globe: **Label** - One-sentence assessment.
```

### Tone

- Cynical but helpful — realistic about trade-offs
- No marketing speak, no buzzwords
- Technical but accessible to juniors
- Active voice, present tense, imperative mood

### Footer Requirements

Every content page MUST end with:
1. **Vibe Check** — `**Vibe Check:** :lucide-globe: **Label** - Description.`
2. **Last Updated** — ISO date: `**Last Updated:** YYYY-MM-DD`

Tags were removed on 2026-12-03: the footer lines were plain text that the
theme never rendered, and the vocabulary was never defined. Do not add
`**Tags:**` footers or frontmatter `tags:` until [issue #127](https://github.com/cosckoya/cosckoya.github.io/issues/127)
settles the canonical list.

---

## Theme Configuration

Key configuration points in `zensical.toml`:

- **variant:** `modern` — Zensical modern theme
- **palette:** tri-mode (auto / light / dark) with Lucide toggles
- **features:** 23 features enabled — navigation.sections, expand, breadcrumbs, instant, search.suggest, code.copy, content.tooltips, header.autohide, etc.
- **extensions:** 19 markdown extensions — toc (permalink), admonition, pymdownx.superfences (mermaid), pymdownx.tabbed (alternate), pymdownx.highlight, pymdownx.emoji (twemoji), attr_list, md_in_html, def_list, footnotes, magiclink, snippets, tasklist, etc.
- **plugins:** `glightbox` (image lightbox), `macros` (template macros)
- **validation:** `invalid_links: true`, `invalid_link_anchors: true`
- **extra_css:** `resources/css/images.css`, `resources/css/snape.css`

---

## Template System

- **Deprecated templates removed:** 2026-07-09 (`tool-reference`, `tech-reference`) — unified into `page.template.md`
- **Full documentation:** `templates/README.md` — complete placeholder reference table

### Creating a New Page

1. Copy template: `cp templates/page.template.md docs/<section>/<name>.<ext>.md`
2. Replace all `{{PLACEHOLDER}}` values
3. Optionally remove unused sections (Installation, Configuration)
4. Add entry to `nav:` in `zensical.toml`
5. Validate: `make validate`

---

## Linting

```bash
ruff check docs/
codespell docs/ --skip='*.png,*.jpg,*.svg'
# Config is TOML format (no yamllint needed)
```

---

## Health Check

Run `make health` (or `uv run python scripts/health.py`):

Checks for:
- **Orphaned files** — `.md` files in `docs/` not referenced in `nav:` in `zensical.toml`
- **Placeholder leaks** — `{{PLACEHOLDER}}` still present in content (outside code blocks)
- **Vibe Check compliance** — every content page has a Vibe Check footer
- **Dead internal links** — `https://cosckoya.github.io/...` URLs that resolve to no page
- **Dead relative links** — directory-style (`page.tool/`) and asset links, which Zensical's link validation skips

Note: `index.md`, `showcase.md`, and `robots.txt` are ignored; `templates/` is excluded. Tag validation is pending the vocabulary decision in [issue #127](https://github.com/cosckoya/cosckoya.github.io/issues/127); missing-page checks are not implemented.

---

## CI/CD Pipeline

Workflows in `.github/workflows/`:

- **`gh-pages.yml`** — triggers: push to `main`, pull request to `main`, `workflow_dispatch`
- **`security.yml`** — CodeQL (Python) on push/PR, dependency review on PRs
- **`automerge.yml`** — enables auto-merge (squash) on Dependabot PRs labelled `dependencies`

```
gh-pages.yml jobs:
1. lint:  pip install -r requirements.txt, codespell docs/
2. build: health check (python3 scripts/health.py), zensical build --clean --strict,
          upload Pages artifact (push to main only)
3. deploy: actions/deploy-pages (push to main only, environment github-pages)
```

- **Single source of versions:** `requirements.txt`. Workflows install it and never pin
  versions inline; a Dependabot bump there is what CI actually builds with.
- **Actions are pinned to full commit SHAs** with a `# vX.Y.Z` comment so Dependabot can
  still bump them. `sha_pinning_required` is enabled on the repository.
- **Branch model:** `main` only. Direct pushes are allowed; deletion and force-push are
  blocked by the `main-protection` ruleset, and PRs need the `lint` and `build` checks.
- **Deployment URL:** https://cosckoya.github.io
- **Page build time:** ~20s (lint: 12s, build: 4s, deploy: 8s)

---

## Recent Modernisation (2026-07-08)

| Change | Details |
|--------|---------|
| **Theme variant** | Switched to `modern` (was default) — Lucide icons, auto light/dark, new features |
| **Navigation** | Replaced 16 `SUMMARY.md` files with explicit `nav:` in `zensical.toml` (47 lines, 25 pages) |
| **Icon unification** | 785 FontAwesome → Lucide replacements across 63 files (55 content pages + 8 meta/template files) |
| **Theme icon fixes** | 11 admonition icons mapped to existing Lucide SVGs; brand icons migrated to `simple/` set |
| **Health check** | Updated to parse `nav:` instead of `SUMMARY.md` |
| **Build fix** | yamllint warning fixed (missing document start `---`) |
| **MkDocs-isms cleaned** | All MkDocs-specific references removed from zensical.toml, index.md, AGENTS.md |
| **Disco search** | Enabled Zensical's built-in Disco search (no external search plugin) |
| **Link validation** | Enabled `invalid_links` + `invalid_link_anchors` |
| **Tags with icons** | 5 tag icons defined in `[theme.icon.tag]` — removed 2026-12-03 ([#127](https://github.com/cosckoya/cosckoya.github.io/issues/127)) |
| **GLightbox** | Image lightbox via `zensical.extensions.glightbox` |
| **Macros** | Template macros via `zensical.extensions.macros` |

---

## Recent Additions

| Date | Change |
|------|--------|
| 2026-12-12 | **CI repair**: workflows install `requirements.txt` instead of pinning `zensical==0.0.56` inline (they had drifted from the 0.1.3 already declared), pages actions pinned to commit SHAs, job timeouts, `automerge` guarded on `pull_request.user.login`, Dependabot retargeted to `main` after `develop` was removed; `mtg-black` frontmatter quoted so Zensical 0.1.3 can parse it |
| 2026-12-03 | **Tags removed site-wide**: the `**Tags:**` footers were plain text the theme never rendered, and the vocabulary was never defined. `[theme.icon.tag]`, `[extra.tags]`, template placeholders and the footer rule dropped with them; canonical vocabulary tracked in [#127](https://github.com/cosckoya/cosckoya.github.io/issues/127) |
| 2026-12-03 | **Toolbox cleanup**: landing rebuilt with all four tools, absolute internal links replaced by validated relative ones, Nuclei flags corrected (`-jsonl`, Interactsh default), GitHub page extended to Actions/rulesets, dead `python-api` reference removed; `scripts/health.py` now fails on dead internal and relative links |
| 2026-08-22 | New **DevSecOps** section: `index.md` landing + Terraform core page (incl. OpenTofu comparison), tflint, checkov, terraform-docs — nested nav under `DevSecOps > Terraform`; new `iac` tag registered |
| 2026-08-22 | New **Tools** section (first in nav) starting with **mise**; DevSecOps flattened to single `Terraform (IaC)` group (no subcategories); all install instructions standardized on mise/Linux-only |

---

## Configuration Files

| File | Purpose |
|------|---------|
| `zensical.toml` | Theme, navigation, extensions, validation — primary config |
| `opencode.json` | OpenCode permissions, skills, agent definitions |
| `.opencodeignore` | Exclusion patterns for OpenCode context |
| `pyproject.toml` | Python 3.14 constraint |
| `requirements.txt` | `zensical` pinned with rationale comments |
| `Makefile` | Targets: serve, build, validate, clean, lint, health, venv, deps |
| `.yamllint.yml` | yamllint rules (legacy; not used in CI) |
| `scripts/health.py` | Documentation health checker |

---

## OpenCode Configuration

- **`opencode.json`** — Project-level OpenCode config (permissions, skills, instructions)
- **`.opencodeignore`** — Exclusion patterns for OpenCode context
- **Global config:** `~/.config/opencode/opencode.json` (symlinked to `.agentic/opencode.json`)
- **Global skills:** `/home/cosckoya/.agentic/skills/`

---

## Global Skills

Located at `/home/cosckoya/.agentic/skills/`:

| Skill | Purpose |
|-------|---------|
| `mkdocs-material` | Zensical theme config, navigation, icons, templates (compat) |
| `color-theory` | Color schemes, WCAG compliance, palette analysis |
| `markdown-redacter` | Document generation for the `.agentic` ecosystem |
| `janitor` | Documentation audits, health scores, structure validation |
| `github-expert` | GitHub administration, Actions, security, API |
| `python-architect` | Python architecture reviews, DRY/KISS/SOLID |
| `find-skills` | Skill discovery and installation |
| `skill-development` | Skill creation best practices |
| `agent-development` | Agent creation and system prompts |
| `claude-code-expert` | Claude Code skills compliance review |
| `token-optimizer` | Token consumption auditing |
| `report-forge` | JSON data → rendered reports |
| `flutter-expert` | Flutter/Material Design 3 reviews |
| `github-actions-docs` | Grounded GitHub Actions documentation |

## Installed Skills

At `~/.agents/skills/`:
- `github-actions-docs` — Grounded GitHub Actions documentation, workflow YAML, runners, CI/CD

---

## Agents

This project has dedicated agents for documentation tasks:

- **`@mcdoc`** — Documentation Publisher. Invoke for content creation, health audits, CI/CD management, theme configuration, and deployment. Knows all project conventions (Vibe Check, Lucide icons, nav: architecture, template system).

- **`@atticus`** — Documentation Architect. Invoke for content audits, style enforcement, Diátaxis compliance, and documentation health assessments across any Markdown project.

- **`@zendoc`** — Zensical + GitHub Pages Expert. Project-agnostic Zensical specialist — config audits, design reviews, CI/CD health. Reads the actual config first, always researches current Zensical docs before recommending.

---

## See Also

- **`zensical.toml`** — Full theme, plugin, extension configuration (221 lines)
- **`templates/README.md`** — Template placeholder reference
- **`CONTRIBUTING.md`** — Human contributor guide
- **`scripts/health.py`** — Documentation health checker source

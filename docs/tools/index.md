---
title: Tools
description: Polyglot version management, vulnerability scanning, GitHub operations and API linting — the CLI tools worth keeping installed
---

# :lucide-wrench: Toolbox

Four command-line tools that earn their disk space: `mise` to pin every toolchain in one file, Nuclei to scan what you are actually authorized to scan, the `gh` CLI to script GitHub, and Spectral to lint API contracts before anyone implements them. Each page is a quick-hits reference — commands first, war stories second.

!!! tip "2026 Update"
    `mise` now ships calendar-versioned releases (2026.x.x) and can retire nvm, pyenv and tfenv at once. Nuclei templates remain the fastest path from "known CVE" to confirmed finding, and GitHub recommends rulesets over classic branch protection.

---

## The Lineup

| Tool | Reach for it when | Runs on |
|------|-------------------|---------|
| [mise](mise.tool/) | You need three languages and Terraform at different versions, per project | Native Rust binary |
| [Nuclei](nuclei.tool/) | You have authorization and need to check known CVEs and exposures at scale | Go binary + YAML templates |
| [GitHub CLI](github.tool/) | Repos, PRs, releases and rulesets belong in a script, not a browser | Go binary |
| [Spectral](../api/spectral.tool/) | An OpenAPI spec is about to become someone's contract | Node |

---

## Reference

- :lucide-boxes: [mise](mise.tool/) — one config file, zero version drift
- :lucide-scan: [Nuclei](nuclei.tool/) — template-based vulnerability scanning
- :simple-github: [GitHub CLI](github.tool/) — the platform, scriptable
- :lucide-shield-check: [Spectral](../api/spectral.tool/) — OpenAPI linting in CI

---

**Last Updated:** 2026-12-03 | **Vibe Check:** :lucide-globe: **Toolbox** - four binaries, no dashboards, no licenses to renew.

**Tags:** tool, cli

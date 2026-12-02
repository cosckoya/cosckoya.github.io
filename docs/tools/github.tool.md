---
title: GitHub
description: GitHub platform reference — repos, pull requests, Actions, rulesets and the gh CLI that makes it all scriptable
---

# :simple-github: GitHub

Where the code lives. Repos, pull requests, Actions, security features, and the `gh` CLI that turns any of it into a one-liner. The web UI is fine for reading; anything you do twice belongs in `gh` or a workflow.

!!! tip "2026 Update"
    Rulesets are the recommended mechanism for branch and tag protection — classic branch protection still works but is legacy. Dependabot and code scanning ship with the platform, so "we have no security tooling" is now a configuration choice.

---

## Quick Hits

=== ":lucide-list-check: Essential CLI"

    ```bash
    # Authenticate (use a fine-grained token, not a password)
    gh auth login

    # Clone and open a PR
    gh repo clone owner/repo
    gh pr create --base main --head feature

    # See what is waiting on you
    gh pr list
    gh pr checks 123
    ```

    **Real talk:**

    - `gh` is the fastest way to script GitHub: no token juggling, no pagination code.
    - `--json` plus `--jq` turns any `gh` command into a data source.
    - Push a branch first; `gh pr create` does not invent commits for you.

=== ":lucide-bolt: Common Patterns"

    Script the boring parts:

    ```bash
    # Machine-readable PR list for reports
    gh pr list --json number,title,author --jq '.[] | "\(.number) \(.title)"'

    # Merge when required checks pass
    gh pr merge 123 --auto --squash

    # Release notes generated from merged PRs
    gh release create v1.0.0 --generate-notes

    # Rulesets have no first-class subcommand — go through the REST API
    gh api repos/{owner}/{repo}/rulesets --jq '.[].name'
    ```

    And the workflow that runs it all:

    ```yaml
    # .github/workflows/ci.yml
    name: ci
    on: [push, pull_request]

    permissions:
      contents: read              # explicit; the default is broader than you need

    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@<full-commit-sha>
          - run: make validate
    ```

    **Why this works:**

    - `--generate-notes` builds the changelog from PR titles and labels, so the release writes itself.
    - `--auto --squash` waits for required checks instead of merging on vibes.
    - `permissions: contents: read` means a compromised dependency in your pipeline cannot push to the repo.

=== ":material-fire: Pro Tips & Gotchas"

    **Tips:**

    - Pin Actions to a full commit SHA. Tags are mutable; a hijacked tag is a supply-chain incident.
    - Use rulesets for branch and tag rules; they support bypass lists and apply across repos, unlike classic protection.
    - Run `gh auth status` first when a command "mysteriously" fails with 404 — scopes, not permissions on the repo.

    **Gotchas:**

    - `GITHUB_TOKEN` permissions default to the repository setting, and many orgs leave it write-all. Set `permissions:` explicitly in every workflow.
    - Fork PRs do not receive secrets, by design. Do not "fix" it by switching to `pull_request_target` — that hands secrets to unreviewed code.
    - Deleting a branch does not delete its ruleset; orphaned rulesets keep blocking reused branch names.

---

## Reference

**Documentation:**

- :lucide-book: [GitHub Docs](https://docs.github.com)
- :lucide-book: [GitHub CLI Manual](https://cli.github.com/manual/)
- :lucide-book: [REST API — Rulesets](https://docs.github.com/en/rest/repos/rules)

**Related:**

- :lucide-wrench: [Toolbox](index.md) — the rest of the CLI stack
- :lucide-wrench: [mise](mise.tool/) — pin the toolchain your workflows run
- :lucide-scan: [Nuclei](nuclei.tool/) — pair scans with code scanning in Actions

---

**Last Updated:** 2026-12-03 | **Vibe Check:** :lucide-globe: **Default Home** - the platform everything else orbits.

**Tags:** github, platform, tool

---
title: Nuclei
description: fast, template-based vulnerability scanner by ProjectDiscovery — YAML templates, JSONL output, safe rate limits
---

# :lucide-scan: Nuclei

Template-based vulnerability scanner. Point it at a target you are authorized to test, get findings in seconds. The community template repository is the real product — the binary is just the runner. The YAML is where the knowledge lives, so learn to read it before you trust a "critical".

!!! tip "2026 Update"
    Nuclei templates are the de-facto standard for quick web vuln checks. JSON output is now `-jsonl` (JSON Lines, one object per line), and Interactsh-based out-of-band detection is enabled by default — no flag needed. Keep templates current: `nuclei -update-templates`.

---

## Quick Hits

=== ":lucide-list-check: Essential Usage"

    ```bash
    # Scan a single target with all templates
    nuclei -u https://example.com

    # Scan a list of targets, write findings to a file
    nuclei -l targets.txt -o results.txt

    # Only critical/high severity
    nuclei -u https://example.com -severity critical,high
    ```

    **Real talk:**

    - Templates are the value; keep them updated or you are scanning for last year's CVEs.
    - Rate-limit with `-rl` (default 150 req/s) to avoid knocking over shared infrastructure.
    - Always get written authorization before scanning. "It was public" is not a defense.

=== ":lucide-bolt: Common Patterns"

    Filter by tags, keep output machine-readable:

    ```bash
    # Tag-based targeting keeps noise down
    nuclei -u https://example.com -tags cve,exposure

    # JSONL output feeds triage pipelines
    nuclei -u https://example.com -jsonl -o findings.jsonl

    # Slow and polite against production-adjacent hosts
    nuclei -l targets.txt -rl 20 -c 10 -severity high,critical
    ```

    Write your own template when the community does not cover your stack:

    ```yaml
    # templates/exposed-env.yaml
    id: exposed-env-file

    info:
      name: Exposed .env file
      severity: high
      tags: exposure,config

    http:
      - method: GET
        path:
          - "{{BaseURL}}/.env"
        matchers:
          - type: word
            words:
              - "APP_KEY="
              - "DB_PASSWORD="
            condition: or
    ```

    ```bash
    nuclei -u https://staging.example.com -t templates/exposed-env.yaml
    ```

    **Why this works:**

    - Tags select a slice of ~10k templates instead of all of them — faster and readable.
    - `-jsonl` is one JSON object per line, so `jq`, Splunk and BigQuery all eat it without parsing tricks.
    - A custom template is a reviewable artifact: matchers document exactly what "exposed" means, and `-t` runs only the checks you meant.

=== ":material-fire: Pro Tips & Gotchas"

    **Tips:**

    - Out-of-band detection (Interactsh) is on by default; point `-iserver` at a self-hosted instance when findings must not leave your infrastructure, and use `-no-interactsh` when OOB is noise.
    - Pin the template version in CI (`git clone` a tagged `nuclei-templates` and pass `-t`) for reproducible runs.
    - `-stats` shows progress and request counts on long scans; useful when a target rate-limits you quietly.

    **Gotchas:**

    - Running all templates against production without `-rl` = self-inflicted outage. The scanner is fast; that is the danger.
    - `-jsonl` (`-j`) emits JSON Lines; a single JSON file is `-json-export`. The `-json` flag in older write-ups does not exist in current releases.
    - False positives happen, especially with generic word matchers. Verify every finding before it reaches a report.

---

## Reference

**Documentation:**

- :lucide-book: [Nuclei Docs](https://docs.projectdiscovery.io/tools/nuclei)
- :simple-github: [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei)
- :simple-github: [nuclei-templates](https://github.com/projectdiscovery/nuclei-templates)

**Related:**

- :lucide-wrench: [Toolbox](index.md) — the rest of the CLI stack
- :simple-github: [GitHub CLI](github.tool/) — scripting scans and SARIF upload in Actions

---

**Last Updated:** 2026-12-03 | **Vibe Check:** :lucide-globe: **Template Hunter** - fast scans, noisy if unfiltered.

**Tags:** security, tool, scanner

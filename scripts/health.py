#!/usr/bin/env python3
"""Documentation health check: placeholders, orphans, Vibe Check, dead internal links."""

import os
import re
import sys

DOCS = "docs"
IGNORED = {"index.md", "showcase.md", "robots.txt"}
EXCLUDE_DIRS = {"__pycache__", "templates"}
PLACEHOLDER_EXEMPT = {"index.md"}  # Documents template syntax intentionally
SUMMARY_ONLY = "SUMMARY.md"

# Absolute links to our own site: strict link validation only covers relative
# paths, so these rot silently and deploy as 404s.
INTERNAL_URL_RE = re.compile(r"https?://cosckoya\.github\.io(/[^\s)\]\"'<>]*)?")

# Markdown links and images; the target is the first capture group.
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*([^)\s]+)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "ftp://")


def iter_markdown(docs_dir=DOCS):
    """Yield (relative path, absolute path) for every Markdown file in docs/."""
    for root, dirs, files in os.walk(docs_dir):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for name in sorted(files):
            if name.endswith(".md") and name != SUMMARY_ONLY:
                path = os.path.join(root, name)
                yield os.path.relpath(path, docs_dir).replace(os.sep, "/"), path


def resolve_site_path(url_path, pages):
    """Map a site-absolute URL path to the Markdown file that serves it, else None."""
    path = (url_path or "/").split("#")[0].split("?")[0].strip("/")
    if path.endswith(".html"):
        path = path[: -len(".html")]
    if not path:
        return "index.md"
    for candidate in (path, f"{path}.md", f"{path}/index.md"):
        if candidate in pages:
            return candidate
    return None


def iter_files(docs_dir=DOCS):
    """Yield (relative path, absolute path) for every file in docs/."""
    for root, dirs, files in os.walk(docs_dir):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for name in sorted(files):
            path = os.path.join(root, name)
            yield os.path.relpath(path, docs_dir).replace(os.sep, "/"), path


def resolve_relative_link(page_rel, link, files):
    """Resolve a relative link from page_rel against docs/ and report whether it exists."""
    target = link.split("#")[0].split("?")[0]
    if not target:
        return None, True  # Pure anchor: covered by invalid_link_anchors.
    if target.startswith("/"):
        resolved = target.strip("/")
    else:
        resolved = os.path.join(os.path.dirname(page_rel), target)
        resolved = os.path.normpath(resolved).replace(os.sep, "/")
    if resolved == ".":
        resolved = ""
    if resolved.startswith(".."):
        return resolved, False
    candidates = [resolved]
    if resolved in ("", "."):
        candidates.append("index.md")
    else:
        candidates.extend([f"{resolved}.md", f"{resolved}/index.md"])
    return resolved, any(c and c in files for c in candidates)


def main():
    issues = 0
    print("=== Documentation Health Check ===\n")

    # --- Placeholder check ---
    print("--- Checking for unresolved placeholders ---")
    count = 0
    for root, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if not f.endswith(".md") or f == SUMMARY_ONLY:
                continue
            path = os.path.join(root, f)
            rel_path = os.path.relpath(path, DOCS)
            if rel_path in PLACEHOLDER_EXEMPT:
                continue
            content = open(path, encoding="utf-8").read()
            if "{{" not in content:
                continue
            lines = content.split("\n")
            inside_code_block = False
            for i, line in enumerate(lines):
                stripped = line.strip()
                if stripped.startswith("```"):
                    inside_code_block = not inside_code_block
                    continue
                if inside_code_block:
                    continue
                # Only flag uppercase {{PLACEHOLDER}} patterns, not {{.Values}} template syntax
                if re.search(r"\{\{[A-Z_]+}}", stripped):
                    rel = os.path.relpath(path, DOCS)
                    print(f"  PLACEHOLDER: {rel}:{i+1}")
                    issues += 1
                    count += 1
                    break
    if count == 0:
        print("  No unresolved placeholders found.")
    print()

    # --- Orphan check ---
    print("--- Checking for orphaned pages (not in nav:) ---")
    all_pages = set()
    for root, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if not f.endswith(".md") or f == SUMMARY_ONLY:
                continue
            rel = os.path.relpath(os.path.join(root, f), DOCS)
            if rel in IGNORED:
                continue
            all_pages.add(rel)

    referenced = set()
    nav_file = os.path.join(os.getcwd(), "zensical.toml")
    with open(nav_file, encoding="utf-8") as f:
        for line in f:
            # Match TOML nav entries:
            #   { "Title" = "path/to/page.md" }  — dict entry
            #   "path/to/page.md"                 — bare string (index pages)
            m = re.search(r'"([\w/.-]+\.md)"', line)
            if m:
                referenced.add(m.group(1))

    orphaned = sorted(all_pages - referenced)
    if orphaned:
        for p in orphaned:
            print(f"  ORPHAN: {p}")
            issues += 1
    else:
        print("  No orphaned pages found.")
    print()

    # --- Vibe Check check ---
    print("--- Checking Vibe Check presence ---")
    count = 0
    for root, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if not f.endswith(".md") or f == SUMMARY_ONLY or f in IGNORED:
                continue
            path = os.path.join(root, f)
            content = open(path, encoding="utf-8").read()
            if "Vibe Check" not in content:
                rel = os.path.relpath(path, DOCS)
                print(f"  MISSING Vibe Check: {rel}")
                issues += 1
                count += 1
    if count == 0:
        print("  All content pages have Vibe Check.")
    print()

    # --- Dead internal link check ---
    # Absolute self-links rot silently (strict validation ignores them) and
    # directory-style relative links slip past it too, so resolve both here.
    print("--- Checking internal links ---")
    pages = {rel for rel, _ in iter_markdown()}
    files = {rel for rel, _ in iter_files()}
    count = 0
    for rel, path in iter_markdown():
        inside_code_block = False
        with open(path, encoding="utf-8") as fh:
            for i, line in enumerate(fh.read().split("\n")):
                if line.strip().startswith("```"):
                    inside_code_block = not inside_code_block
                    continue
                if inside_code_block:
                    continue
                text = re.sub(r"`[^`]*`", "", line)
                for match in INTERNAL_URL_RE.finditer(text):
                    if resolve_site_path(match.group(1), pages) is None:
                        print(f"  DEAD ABSOLUTE LINK: {rel}:{i + 1} -> {match.group(0)}")
                        issues += 1
                        count += 1
                for match in LINK_RE.finditer(text):
                    link = match.group(1)
                    if link.startswith(EXTERNAL_PREFIXES):
                        continue
                    target, ok = resolve_relative_link(rel, link, files)
                    if target is not None and not ok:
                        print(f"  DEAD RELATIVE LINK: {rel}:{i + 1} -> {link}")
                        issues += 1
                        count += 1
    if count == 0:
        print("  No dead internal links found.")
    print()

    print(f"=== Health check complete: {issues} issue(s) found ===")
    return 0 if issues == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

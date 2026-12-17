# It's dangerous to go alone!

Personal knowledge base published at <https://cosckoya.github.io> with
[Zensical](https://zensical.org) and GitHub Pages.

```bash
make venv      # Python 3.14 virtualenv (uv)
make deps      # install requirements.txt
make serve     # localhost:8000
make validate  # strict build: warnings are errors
```

Layout: `docs/` is content, `templates/` is the page skeleton, `zensical.toml`
is the whole configuration. Deployment is `develop` → pull request → `main`;
`main` deploys to Pages from `.github/workflows/deploy.yml`.

Contributor and agent conventions live in [AGENTS.md](AGENTS.md).

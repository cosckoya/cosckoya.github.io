.PHONY: help serve build validate clean venv deps lint

PYTHON ?= 3.14
export UV_PROJECT_ENVIRONMENT := venv

help:
	@echo "Zensical site (uv + Python 3.14)"
	@echo ""
	@echo "  make serve     - Dev server with live reload on localhost:8000"
	@echo "  make build     - Build to site/"
	@echo "  make validate  - Strict build: warnings are errors"
	@echo "  make lint      - codespell"
	@echo "  make venv      - Create the Python 3.14 virtualenv in venv/"
	@echo "  make deps      - Install requirements.txt into venv/"
	@echo "  make clean     - Remove site/"

serve:
	@uv run zensical serve

build:
	@uv run zensical build

validate:
	@uv run zensical build --strict

lint:
	@uv run codespell docs/ templates/ README.md AGENTS.md --skip='*.png,*.jpg,*.svg,*.ico,*.webp'

clean:
	@rm -rf site

venv:
	@uv venv --python $(PYTHON) venv

deps:
	@uv pip install --python venv/bin/python -r requirements.txt

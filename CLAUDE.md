# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Bienen App is a hobby project for a small-scale beekeeper to track their hives. The `.gitignore` is configured for a Python project with Django as the primary framework.

## Stack

- **Language:** Python (venv-based, no global pip installs)
- **Framework:** Django (SQLite database)
- **Frontend:** Vanilla HTML/CSS/JS (no external frontend frameworks unless explicitly added)

## Development Setup

Once the project is bootstrapped, typical Django commands will apply:

```bash
python manage.py migrate          # apply migrations
python manage.py runserver        # start dev server
python manage.py test             # run all tests
python manage.py test <app.TestClass.test_method>  # run a single test
```

Install dependencies into the active venv:

```bash
pip install -r requirements.txt
```

## Architecture Notes

- Follow Django's **fat models, skinny views** pattern: business logic belongs in models or service modules, not in `views.py`.
- Use `select_related()` / `prefetch_related()` proactively to avoid N+1 queries.
- Configuration via environment variables or `.env` file; never hardcode secrets.

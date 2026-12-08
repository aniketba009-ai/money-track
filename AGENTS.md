# Repository Guidelines

## Project Structure & Module Organization

Spendly is a Flask expense tracker scaffold. `app.py` defines routes and starts the development server. `templates/` holds Jinja pages for the landing page, login, and registration, with shared navigation and layout in `base.html`. Styles live in `static/css/style.css`; `static/js/main.js` is a placeholder for browser interactions. `database/db.py` outlines planned SQLite helpers (`get_db`, `init_db`, and `seed_db`). Database operations, authentication, and expense management remain unfinished. There is currently no test directory.

## Build, Test, and Development Commands

Run these commands from the repository root with Python installed. In PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

These commands create and activate a virtual environment, install pinned dependencies, and start Flask at `http://127.0.0.1:5001`. There is no separate frontend build step. The server enables debug mode for local development.

Use `python -m pytest` to run tests once they are added. With the current scaffold, pytest will collect no tests.

## Coding Style & Naming Conventions

Use four spaces for indentation, matching existing Python, HTML, and CSS files. Use `snake_case` for Python functions and variables, lowercase template filenames, and hyphenated CSS classes. Extend `base.html` for shared page structure and reuse existing CSS variables. Prefer `url_for()` for internal links and asset URLs. Keep database helpers in `database/`. No formatter or linter configuration is committed.

## Testing Guidelines

Dependencies include `pytest` and `pytest-flask`. Place future tests in `tests/test_*.py` and name test functions `test_*`. Use Flask's test client for route tests and temporary SQLite databases for persistence tests. Cover valid submissions, invalid input, and authorization as features are implemented. No coverage threshold is configured.

## Commit & Pull Request Guidelines

Git history contains only `Inital commit`, so there is no established message convention. Use short, imperative commit subjects describing the change. Pull requests should explain affected behavior, list verification commands and results, and link relevant issues. Include screenshots for visible template or styling changes.

## Security & Configuration

Keep `.env`, `venv/`, and `expense_tracker.db` untracked, following `.gitignore`. Run debug mode only locally. When implementing authentication, hash passwords and keep session secrets outside source control.
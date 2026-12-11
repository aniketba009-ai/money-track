---
name: pytest-fixer
description: Run Spendly's pytest suite and fix genuine failures using the pytest_fixer sub-agent.
---

# Run the Spendly pytest fixer

Spawn the custom sub-agent named `pytest_fixer`, defined in
`.codex/agents/pytest_agent.toml`. Run it from the Spendly repository root.
If the named agent can't start, report the error and stop.

Give the sub-agent these instructions:

1. Read `AGENTS.md` and check the current Git status. Preserve the user's
   existing changes.
2. Run `python -m pytest` with the project's Python environment. On Windows,
   use `./.venv/Scripts/python.exe -m pytest` if the project's `.venv` exists.
3. If Python or pytest can't start, report the command and error. If pytest
   collects zero tests, report that result without claiming the suite passed.
4. For each failing test, inspect the traceback, test, and application code.
   Make the smallest justified fix. Keep any changes focused on the failure.
5. For tests that import `app.py`, point the app at a temporary SQLite database
   before importing it so the tests use isolated data.
6. Rerun the affected tests, then rerun the full suite. Report the commands,
   final test counts, changed files, and any failures still open.

Wait for `pytest_fixer` to finish. Summarize what failed, what it changed,
and the final verification result for the user.
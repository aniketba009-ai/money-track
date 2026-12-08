# Database Setup Implementation Plan

## Summary
Implement the SQLite foundation specified in `.codex/specs/01-database.md`, changing only `database/db.py` and `app.py`. Preserve existing routes and dependencies.

## Database Helpers
- Implement `get_db()`, `init_db()`, and `seed_db()` without required arguments.
- Resolve `expense_tracker.db` relative to the project root, independent of the working directory; this filename is already ignored by Git.
- Return fresh connections with `sqlite3.Row` and foreign keys enabled. Callers close their connections.
- Create both tables with `CREATE TABLE IF NOT EXISTS`, matching the specified columns, types, defaults, and constraints. Use `DEFAULT (datetime('now'))` for timestamps.
- Commit successful writes, roll back failed transactions, close helper-owned connections, and propagate SQLite errors.
- Use fixed SQL statements and bound parameters for data values.

## Demo Data and Startup
- Skip all seeding when any user exists.
- Otherwise insert Demo User (`demo@spendly.com`) with a Werkzeug hash of `demo123` and eight expenses linked using the inserted user ID, in one transaction.
- Seed Food twice and Transport, Bills, Health, Entertainment, Shopping, and Other once each, with fixed positive float amounts and descriptions.
- Use days 1, 4, 7, 10, 13, 16, 19, and 22 of the current local month, formatted as YYYY-MM-DD.
- Import all three helpers in `app.py`; call initialization and seeding in `app.app_context()` immediately after creating the app, covering direct startup and imports.

## Verification
Use temporary SQLite files and a standard-library test harness without adding test files to the repository:
- Verify schema, timestamps, row access, and foreign key enforcement on each connection.
- Repeat initialization and seeding; expect one user and eight expenses.
- Verify password hashing, all seven categories, ISO dates in the current month, float amounts, and user ownership.
- Verify duplicate email and invalid foreign key insertions fail.
- Verify an existing non-demo user prevents seeding.
- Force an expense insertion failure and verify the seed transaction rolls back.
- Import the app using a temporary database and smoke-test all existing routes.

## Assumptions and Boundaries
- No new implementation files, dependencies, authentication, routes, migrations, ORMs, or additional schema constraints.
- Preserve default SQLite foreign key deletion behavior without cascading deletes.
- Existing databases must be absent or compatible; initialization does not migrate schemas.

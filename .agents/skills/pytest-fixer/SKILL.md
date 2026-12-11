---
name: pytest-fixer
description: Run Spendly's pytest suite and fix genuine failures using the pytest_fixer sub-agent.
---

# Run the Spendly pytest fixer

From the Spendly repository root, spawn the `pytest_fixer` sub-agent defined in
`.codex/agents/pytest_agent.toml`. Pass along the user's request and any scope
limits. The sub-agent's configuration defines the testing workflow.

If the sub-agent cannot start, report the error and stop. Otherwise, wait for it
to finish and summarize its findings, fixes, and final test results for the user.

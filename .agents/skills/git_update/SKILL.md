---
name: git-update
description: Create a Git branch, stage changes, commit, push, and create a pull request. Merge into main and delete the branch only with explicit user approval.
---

# GitHub Workflow

Execute the following steps using Git and GitHub CLI (gh).
Do not merely suggest commands.

## 1. Inspect

- Verify repository, current branch, remote and authentication.
- Inspect staged, unstaged and untracked changes.
- Check for secrets, sensitive files and unrelated changes.
- Fetch origin and verify main exists.
- Stop if no changes exist or unexpected changes are found.

## 2. Branch

Create a unique, descriptive branch based on the changes.

Use prefixes: feature/, fix/, refactor/, docs/, test/, chore/.

Ensure the branch contains no unrelated commits.

```bash
git switch -c <branch-name>
```

## 3. Stage and Commit

From the repository root:

```bash
git add .
git diff --cached
```

Review changes and run relevant tests. Stop on failures.

Generate a meaningful commit message based on the actual
changes, following Conventional Commits.

```bash
git commit -m "<commit-message>"
```

## 4. Push

```bash
git push -u origin <branch-name>
```

Verify the push succeeded.

## 5. Pull Request

Create a PR targeting main with a descriptive title,
summary of changes and testing results.

```bash
gh pr create --base main --head <branch-name> --title "<title>" --body "<description>"
```

Record the PR number, URL, branch and head commit SHA.

## 6. User Approval

Display the PR details, test results and workflow summary.

Ask:
"Do you approve merging PR #<number> into main
and deleting the branch? (Yes/No)"

STOP and wait for explicit approval.

## 7. Handle Decision

### Approved

- Verify PR is open, targets main, head SHA is unchanged,
  and all required checks and reviews have passed.
- Use the repository's permitted merge strategy.

```bash
gh pr merge <number> --merge --delete-branch --match-head-commit <approved-SHA>
```

Use --squash or --rebase instead when required.

- Verify successful merge and branch deletion.
- Safely remove any remaining workflow-created branch.
- Switch to main and synchronize without discarding changes.

```bash
git switch main
git pull --ff-only origin main
```

### Denied

Leave the PR open and preserve both local and remote
branches. Do not modify main.

### Ambiguous

Request clarification. Do not merge or delete anything.

## 8. Summary

Always provide this table with actual verified results,
including when approval is denied or an operation fails.

| Step | Status | Description |
|---|---|---|
| Inspection | | |
| Branch creation | | |
| Staging | | |
| Commit | | |
| Push | | |
| Pull request | | |
| User approval | | |
| Merge | | |
| Branch deletion | | |
| Synchronization | | |

Include the PR URL, branch name and commit message.

Statuses: Completed, Failed, Skipped, Blocked,
Awaiting Approval, Denied, Preserved.

## Rules

- Never commit or push directly to main.
- Never merge without explicit approval for the specific PR.
- Never delete a branch before verifying successful merge.
- Never delete main or unrelated branches.
- Never force push, hard reset or discard user changes.
- Never commit credentials or sensitive files.
- Never bypass branch protection or required checks.
- Stop dependent operations on failure.
- Never fabricate results.
- GitHub MCP is optional when Git and gh are available.

---
trigger: always_on
---

# Antigravity Development Rules

## Planning and changes

- Inspect the repository structure before modifying files.
- For multi-file features or significant refactoring, present a concise plan first.
- Preserve existing code patterns and unrelated user changes.
- Do not create a new framework or project structure when one already exists.

## Commands and dependencies

- Use the repository's existing package manager and project scripts.
- Ask before installing or upgrading production dependencies.
- Do not install project dependencies globally.
- Ask before running database migrations, deployments, or destructive commands.
- Never rewrite Git history without explicit approval.

## Security

- Never display, copy, or commit secrets, credentials, tokens, or private keys.
- Do not modify or commit `.env` files.
- Update `.env.example` when a new environment variable is required.
- Do not submit external forms or modify external accounts without explicit approval.

## Verification

- Run the relevant tests after changing application behavior.
- Run the configured formatter and linter after modifying code.
- Run the frontend production build after significant frontend changes.
- Report the commands executed, results, and any checks that could not be completed.

## Working with Codex

- Do not assume another AI agent's uncommitted changes are safe to overwrite.
- Avoid modifying the same working tree concurrently with Codex.
- Use a separate Git branch or worktree for parallel agent tasks.
# Repository Guidelines

## Project Structure & Module Organization

This repository is currently an empty project workspace: no source, test, asset, or Git directories are present yet. As the project grows, keep application code under `src/`, automated tests under `tests/` (or alongside modules as `*.test.*`), and static files under `assets/` or `public/`. Group modules by feature rather than by file type when practical, and document any additional top-level directory here.

## Build, Test, and Development Commands

No build system or package manifest is configured yet, so there are no repository-specific commands to run. When tooling is added, document the canonical commands in this section—for example:

- `npm run dev` — start the local development server.
- `npm run build` — create a production build.
- `npm test` — run the full automated test suite.

Prefer project scripts over ad hoc commands so local and CI behavior stay consistent.

## Coding Style & Naming Conventions

Use the formatter and linter configured by the project once they are introduced; formatting and lint checks should pass before review. Use two or four spaces consistently according to the chosen language/tool defaults, avoid trailing whitespace, and keep functions and modules focused. Use `PascalCase` for types/components, `camelCase` for variables and functions, and `kebab-case` for feature directories unless the language ecosystem requires otherwise.

## Testing Guidelines

Add tests with each behavior change. Name tests after the behavior they verify, such as `user-profile.test.ts`, and keep unit tests close to the relevant module or in `tests/`. Include regression coverage for bug fixes and run the complete suite before opening a pull request. Add a documented coverage threshold when a test framework is selected.

## Commit & Pull Request Guidelines

Git history is not available yet, so no existing commit convention can be inferred. Use short, imperative commit subjects (for example, `Add project scaffolding`) and keep unrelated changes separate. Pull requests should explain the change, note validation commands and results, link relevant issues, and include screenshots or recordings for UI changes. Keep the request focused and call out follow-up work explicitly.

## Configuration and Security

Do not commit credentials, tokens, private keys, or local environment files. Provide a tracked `.env.example` for required settings once configuration is introduced, and document safe local setup without exposing secret values.

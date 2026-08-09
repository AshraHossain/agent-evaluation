# TASK.md

Backlog and in-flight work for the local SuperClaude Framework migration of
`agent-evaluation`. This tracks *this fork's* tasks, not upstream AWS Labs'
project board.

## In progress (current branch: `feat/docker-and-coverage`)

Mirrors `CHANGELOG.md`'s `[Unreleased]` section — this branch's work is
already partway done as of this migration:

- [x] Multi-stage `Dockerfile` (slim runtime image + test stage) with a
      `docker` CI job that builds both stages and smoke-tests the CLI.
- [x] Unit tests for `BaseEvaluator`, `CanonicalEvaluator` prompt-generation
      methods, `Plan._run_test`/`Plan._run_concurrent`, CLI directory
      validation, `Conversation`, and the markdown summary — coverage raised
      to 99% against a `fail_under = 95` gate (`setup.cfg`).
  - [x] Windows compatibility fixes (UTF-8 file reads, forward-slash Jinja
      template names, UTF-8 summary output).
- [x] Docs for running in a virtualenv and in Docker.

## Done — this migration (SuperClaude Framework + UV)

- [x] Add `PLANNING.md`, `TASK.md`, `plugins/README.md`.
- [x] Migrate packaging from setuptools-only (`setup.py` reading
      `requirements.txt`/`requirements-dev.txt`) to a `pyproject.toml`
      `[project]` table as the metadata/dependency source of truth.
      `setup.py` reduced to a back-compat shim to avoid setuptools'
      duplicate-static-and-dynamic-metadata error.
- [x] Archive `requirements.txt` / `requirements-dev.txt` as
      `requirements.txt.bak` / `requirements-dev.txt.bak` (originals kept in
      place — CI's `pip-audit -r requirements.txt` step still depends on
      the original file existing).
- [x] `uv sync --extra dev`, `uv run pytest`, `uv run python --version`
      verified locally (see commit messages / migration report for results).

## Backlog (not started — discovered while migrating, not invented)

- [ ] `setup.cfg`'s `[coverage:run]`/`[coverage:report]` (omits
      `src/agenteval/hook.py`, `fail_under = 95`) and `pyproject.toml`'s
      `[tool.coverage.run]` (omits `tests/*`) both configure `coverage.py`.
      `coverage.py`'s config-file discovery only honors one file — verify
      which currently wins and consolidate into a single location so the
      two don't silently drift.
- [ ] Decide whether to fully retire `setup.py`/`setup.cfg`'s flake8 config
      migrates to `.flake8` or stays in `setup.cfg` (flake8 has no native
      `pyproject.toml` support as of this writing).
- [ ] Regenerate/commit `uv.lock` on CI runners (Linux) to confirm
      cross-platform resolution matches the Windows-generated lock in this
      environment — this migration ran `uv sync` on Windows only.
- [ ] Update `CLAUDE.md` (existing repo file, not this migration's
      `PLANNING.md`) to mention `uv run pytest` / `uv sync --extra dev` as
      the setup path, once the team confirms UV is the adopted workflow
      (currently still documents `pip install -e ".[dev]"`).

## Explicitly out of scope for this migration

- **LICENSE is not touched.** This is a fork of an Apache-2.0 AWS Labs
  open-source project (`origin` = `awslabs/agent-evaluation`); changing the
  license would misrepresent code this fork doesn't solely own. Locked
  decision — do not create, modify, or delete any LICENSE file here.
- **No pushes to `origin` or `mine`.** This migration is local-commits-only;
  pushing to the fork (`mine`) happens in a later, separately confirmed
  phase. `origin` (upstream) is never pushed to at all.
- **No changes to `.github/workflows/*`.** CI still installs via
  `pip install '.[dev]'`, which works unchanged against the new
  `pyproject.toml` `[project.optional-dependencies].dev` extra; migrating
  CI itself to `uv` is a separate, not-yet-scoped task.

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Agent Evaluation (`agenteval`) is a Python framework for testing virtual agents. An LLM "evaluator" (running on Amazon Bedrock) orchestrates multi-turn conversations with a "target" agent (Bedrock Agent, Q Business, SageMaker endpoint, Lex V2, etc.) and judges whether expected results were observed. Package source lives in `src/agenteval/`; the CLI entry point is `agenteval` (`src/agenteval/cli.py`).

This fork (`AshraHossain/agent-evaluation`, remote `mine`) also carries a
**SuperClaude Framework** structure layered on top of AWS Labs' upstream
project (remote `origin`) — see [PLANNING.md](PLANNING.md) for an
architecture/AWS-integration summary that complements this file, and
[TASK.md](TASK.md) for this fork's local migration backlog. This file
remains the canonical, most detailed dev-agent reference. The project is
Apache 2.0 licensed open source (see [LICENSE](LICENSE)); the Framework
docs are additive local tooling and do not change that.

## Commands

Dependency management is UV-based (`pyproject.toml` + `uv.lock`):

```bash
# Setup (UV — installs dev extras: pytest, flake8, black, isort, bandit, mkdocs, ...)
uv sync --extra dev

# Lint/format (all three run in CI; black and isort exclude tests/)
uv run flake8 src/ && uv run black --check src/ && uv run isort src/ --check --diff

# Run all tests
uv run pytest .

# Run a single test file / test
uv run pytest tests/src/agenteval/plan/test_plan.py
uv run pytest tests/src/agenteval/plan/test_plan.py::test_name

# Security checks (also run in CI)
uv run bandit -r src/
uv run pip-audit -r requirements.txt

# Docs (MkDocs Material)
uv run mkdocs serve
```

Prefer plain pip? `pip install -e ".[dev]"` and `python -m pytest .` still
work against the same `pyproject.toml` — CI itself still installs via pip
(see TASK.md's "out of scope" notes).

CLI usage: `agenteval init` scaffolds an `agenteval.yml` test plan; `agenteval run` executes it (exit code 1 = tests failed, 2 = plan already exists).

## Architecture

The execution flow: `cli.py` → `Plan.load()` reads `agenteval.yml` → `Plan.run()` runs each test in a thread pool (one target + one evaluator instance per test, `defaults.MAX_NUM_THREADS` cap) → each evaluator drives a conversation loop against its target → results are aggregated into a markdown summary (`summary.py`) and per-test trace JSON (`trace.py`).

- **Targets** (`src/agenteval/targets/`): subclasses of `BaseTarget` implementing `invoke(prompt) -> TargetResponse`. Built-ins are registered in `_TARGET_MAP` in `target_factory.py`; a `type` not in the map is treated as a dotted path to a user's custom `BaseTarget` subclass (loaded via `utils/imports.py`). AWS-backed targets extend `Boto3Target`. To add a target: new subpackage under `targets/`, register in `_TARGET_MAP`, add docs page under `docs/targets/`.
- **Evaluators** (`src/agenteval/evaluators/`): subclasses of `BaseEvaluator`. The only implementation is `CanonicalEvaluator`, which runs a loop: generate initial prompt (or use `initial_prompt` from the test) → invoke target → check test status → generate next user response or final evaluation. Each LLM step renders a pair of Jinja templates from `src/agenteval/templates/evaluators/canonical/` (`system/` + `runtime/`) and extracts XML-tagged output from the completion.
- **Model configs** (`evaluators/model_config/`): `BedrockModelConfig` pairs a model ID with a request-body shape; preconfigured ones (claude-3, claude-3_5, llama-3_3-us, …) are registered in `_DEFAULT_MODEL_CONFIG_MAP` in `evaluator_factory.py`. `bedrock_request/bedrock_request_handler.py` builds request bodies and parses completions per provider.
- **Hooks** (`hook.py`): users subclass `Hook` with `pre_evaluate`/`post_evaluate` for setup/integration testing; referenced by dotted path in the test plan and loaded dynamically.
- Factory configs are plain dicts from the YAML; both factories pass through unrecognized keys as constructor kwargs (e.g. `aws_profile`, `aws_region` reach `BaseEvaluator`/`Boto3Target`).

Tests mirror the source tree under `tests/src/agenteval/` and mock boto3 clients; nothing hits AWS.

## Conventions

- Python >= 3.10. Version is set in `setup.py` (`VERSION`); Jinja templates ship as package data.
- Commits follow Conventional Commits; update `CHANGELOG.md` under `Unreleased` for notable changes.
- flake8 ignores E501 (line length); black/isort (profile=black) are the formatting source of truth.

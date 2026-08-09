# PLANNING.md

Framework-structure companion to the repo's own `CLAUDE.md` (which remains the
canonical dev-agent reference for this codebase). This file summarizes
architecture and AWS integration points for SuperClaude Framework tooling;
it does not replace `CLAUDE.md`, `README.md`, or the MkDocs site
(`docs/`, published at https://awslabs.github.io/agent-evaluation/).

## What this project is

Agent Evaluation (`agenteval`) is AWS Labs' open-source, PyPI-published
framework for testing virtual agents. An LLM **evaluator** (an Amazon
Bedrock model) orchestrates multi-turn conversations with a **target**
agent and judges whether each test's expected results were observed.
Distributed as `agent-evaluation` on PyPI; source lives under `src/agenteval/`;
CLI entry point is `agenteval` (`src/agenteval/cli.py`).

Upstream repo: https://github.com/awslabs/agent-evaluation (remote `origin`).
This fork's remote is `mine` (https://github.com/AshraHossain/agent-evaluation.git).
**Neither remote is pushed to as part of this migration** — see TASK.md.

## Execution flow

```
cli.py
  → Plan.load()        reads agenteval.yml
  → Plan.run()          runs each test in a thread pool
                         (one target + one evaluator instance per test,
                          capped at defaults.MAX_NUM_THREADS)
      → evaluator drives a conversation loop against its target
  → summary.py           aggregates results into a markdown summary
  → trace.py              writes per-test trace JSON
```

## AWS integration

- **Targets** (`src/agenteval/targets/`) — subclasses of `BaseTarget`
  implementing `invoke(prompt) -> TargetResponse`. Built-ins registered in
  `_TARGET_MAP` (`target_factory.py`) cover Amazon Bedrock Agents, Bedrock
  Flows, Bedrock Knowledge Bases, Amazon Q Business, Amazon SageMaker
  endpoints, and Amazon Lex V2. AWS-backed targets extend `Boto3Target`.
  A `type` not in `_TARGET_MAP` is treated as a dotted path to a user's own
  `BaseTarget` subclass (bring-your-own-agent), loaded via `utils/imports.py`.
- **Evaluators** (`src/agenteval/evaluators/`) — the only built-in is
  `CanonicalEvaluator`, which itself runs on a Bedrock model. Each step
  (initial prompt / next user turn / final evaluation) renders a Jinja
  template pair from `src/agenteval/templates/evaluators/canonical/`
  (`system/` + `runtime/`) and parses XML-tagged output from the completion.
- **Model configs** (`evaluators/model_config/`) — `BedrockModelConfig` pairs
  a Bedrock model ID with a request-body shape. Preconfigured entries
  (Claude 3 / 3.5 / 3.7, Llama 3.3, etc.) live in
  `_DEFAULT_MODEL_CONFIG_MAP` (`evaluator_factory.py`);
  `bedrock_request/bedrock_request_handler.py` builds/parses requests per
  provider.
- **Hooks** (`hook.py`) — users subclass `Hook` with `pre_evaluate` /
  `post_evaluate` (e.g. for integration-test setup/teardown), referenced by
  dotted path in the test plan.
- AWS credentials/region reach targets and the evaluator via pass-through
  kwargs (`aws_profile`, `aws_region`) from the plain-dict YAML config; no
  AWS calls happen at import time. Tests mirror `src/agenteval/` under
  `tests/src/agenteval/` and mock boto3 clients — nothing in the test suite
  hits real AWS.

## Eval patterns

- A **test plan** (`agenteval.yml`, or a custom filename passed to
  `Plan.load`) defines one or more tests, each with a target config, an
  optional `initial_prompt`, and expected results.
- The evaluator conversation loop: generate/consume an initial prompt →
  invoke the target → check test status → generate the next user turn or
  emit a final pass/fail evaluation with reasoning.
- Concurrency: tests run in a bounded thread pool (`Plan._run_concurrent`),
  one target + one evaluator instance per test — tests do not share target
  or evaluator state.
- Output: a markdown summary (`agenteval_summary.md`, via `summary.py`,
  Jinja-templated) plus a JSON trace per test (`trace.py`) for CI artifact
  capture. `agenteval run` exits 1 if any test failed, 2 if the plan file
  already exists (on `init`).
- CI/CD: designed to run in pipelines (`docs/cicd/`), typically via
  `pip install agent-evaluation && agenteval run` against a deployed
  target, gating deploys on the summary/exit code (see
  `.github/workflows/cicd-example.yml`, which is a documented sample, not
  this repo's own CI).

## Packaging (post-UV-migration)

- Source of truth for metadata/dependencies is now `pyproject.toml`
  (`[project]` table) — see TASK.md for the setuptools→UV migration record.
  `setup.py` is a minimal back-compat shim only.
- `setup.cfg` still owns `flake8` config (pyproject.toml has no native
  flake8 support) and the legacy `[coverage:*]` sections; `pyproject.toml`'s
  `[tool.coverage.run]` is a secondary, currently-shadowed config — see
  TASK.md backlog.
- Docs are built with MkDocs Material (`mkdocs.yml`); `docs/` mirrors the
  published site's nav (Installation, User Guide, Configuration, Targets,
  Hooks, CLI, CI/CD, Reference).

## Conventions

- Python >= 3.10 (`requires-python` in `pyproject.toml`).
- Commits follow Conventional Commits; update `CHANGELOG.md` under
  `[Unreleased]` for notable changes (Keep a Changelog format).
- flake8 ignores E501 (line length); `black`/`isort` (profile=black) are the
  formatting source of truth. Both exclude `tests/`.
- **LICENSE is Apache 2.0 and is never modified in this fork** — this repo
  tracks AWS Labs' upstream license terms; see TASK.md.

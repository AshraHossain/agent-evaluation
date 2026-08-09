# plugins/

This directory is a SuperClaude Framework convention placeholder — it does
not (yet) contain Claude Code plugins. `agent-evaluation` has no plugin
system of its own; nothing here changes the package's runtime behavior.

## This project's actual extension points

`agent-evaluation` is extended by subclassing, not by a plugin registry.
If you're looking for "how do I add capability X", these are the real
mechanisms (documented in full at
https://awslabs.github.io/agent-evaluation/):

- **Custom targets** (bring your own agent) — subclass `BaseTarget`
  (`src/agenteval/targets/base_target.py`), implement
  `invoke(prompt) -> TargetResponse`, and reference it from
  `agenteval.yml` by dotted import path (any `type:` value not in the
  built-in `_TARGET_MAP` in `target_factory.py` is resolved this way via
  `src/agenteval/utils/imports.py`). See
  `docs/targets/custom_targets.md`.
- **Hooks** — subclass `Hook` (`src/agenteval/hook.py`), override
  `pre_evaluate`/`post_evaluate`, and reference it by dotted path from the
  test plan for setup/integration-testing side effects. See
  `docs/hooks.md`.
- **Evaluator model configs** — register a `BedrockModelConfig` in
  `evaluator_factory.py`'s `_DEFAULT_MODEL_CONFIG_MAP` to add support for a
  new Bedrock-hosted model family; this currently requires a code change to
  the package itself (not plan-file configurable), so it's a contribution
  to upstream (`origin`), not a per-user plugin.

## If Claude Code plugins are added later

Should this fork adopt actual Claude Code plugins (skills/commands/hooks
under `.claude/`), document them here with: what each plugin does, which
commands/skills it exposes, and any repo-specific setup it needs. Nothing
currently in this directory should be assumed to exist elsewhere in the
codebase.

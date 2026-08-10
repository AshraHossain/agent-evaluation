![PyPI - Version](https://img.shields.io/pypi/v/agent-evaluation)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/agent-evaluation)
![GitHub License](https://img.shields.io/github/license/awslabs/agent-evaluation)
[![security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Built with Material for MkDocs](https://img.shields.io/badge/Material_for_MkDocs-526CFE?style=for-the-badge&logo=MaterialForMkDocs&logoColor=white)](https://squidfunk.github.io/mkdocs-material/)

# Agent Evaluation

Agent Evaluation is a generative AI-powered framework for testing virtual agents.

Internally, Agent Evaluation implements an LLM agent (evaluator) that will orchestrate conversations with your own agent (target) and evaluate the responses during the conversation.

## ✨ Key features

- Built-in support for popular AWS services including [Amazon Bedrock](https://aws.amazon.com/bedrock/), [Amazon Q Business](https://aws.amazon.com/q/business/), and [Amazon SageMaker](https://aws.amazon.com/sagemaker/). You can also [bring your own agent](https://awslabs.github.io/agent-evaluation/targets/custom_targets/) to test using Agent Evaluation.
- Orchestrate concurrent, multi-turn conversations with your agent while evaluating its responses.
- Define [hooks](https://awslabs.github.io/agent-evaluation/hooks/) to perform additional tasks such as integration testing.
- Can be incorporated into CI/CD pipelines to expedite the time to delivery while maintaining the stability of agents in production environments.

## 🚀 Quick start

Run in a virtual environment:

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install agent-evaluation
agenteval --help
```

Or in Docker (mount your test plan directory to `/eval` and provide AWS credentials via a read-only `~/.aws` mount or `-e AWS_*` environment variables):

```bash
docker build -t agenteval .
docker run --rm -v ~/.aws:/root/.aws:ro -v "$PWD":/eval agenteval run
```

See the [installation guide](https://awslabs.github.io/agent-evaluation/installation/) for details.

## 🧩 Framework

This fork (`AshraHossain/agent-evaluation`, remote `mine`) follows the
**SuperClaude Framework** structure on top of AWS Labs' upstream project
(remote `origin`, never pushed to as part of this work): see
[PLANNING.md](PLANNING.md) for an architecture and AWS-integration summary
(a companion to `CLAUDE.md`, not a replacement for it), [TASK.md](TASK.md)
for this fork's local migration backlog, and [plugins/README.md](plugins/README.md)
for this project's actual extension points (custom targets, hooks — it
has no plugin registry). This project remains **Apache 2.0 licensed open
source**; the Framework structure is additive local tooling and does not
change licensing, ownership, or upstream contribution flow.

## 🏗️ Architecture

See [PLANNING.md](PLANNING.md) for a quick-orientation summary of the
execution flow (`cli.py` → `Plan.load()` → `Plan.run()` → evaluator
conversation loop → summary/trace output) and AWS integration points
(targets, evaluators, model configs, hooks). The canonical, most detailed
architecture reference remains [CLAUDE.md](CLAUDE.md) and the
[full documentation site](https://awslabs.github.io/agent-evaluation/).

## 🛠️ Development

Contributor setup uses [UV](https://docs.astral.sh/uv/)
(`pyproject.toml` + `uv.lock`):

```bash
uv sync --extra dev
uv run pytest
```

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full development workflow,
linting, and PR process.

## 📚 Documentation

To get started, please visit the full documentation [here](https://awslabs.github.io/agent-evaluation/). To contribute, please refer to [CONTRIBUTING.md](./CONTRIBUTING.md)

## 👏 Contributors

Shout out to these awesome contributors:

<a href="https://github.com/awslabs/agent-evaluation/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=awslabs/agent-evaluation" />
</a>
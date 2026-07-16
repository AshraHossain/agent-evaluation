Agent Evaluation requires `python>=3.10`. Please make sure you have an acceptable version of Python before proceeding.

To install:

```bash
pip install agent-evaluation
```

You can also install from source by cloning the [repository](https://github.com/awslabs/agent-evaluation) and installing from the project root.

```bash
pip install .
```

## Virtual environment (recommended)

To keep Agent Evaluation isolated from other Python projects, install it into a virtual environment:

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

pip install agent-evaluation
agenteval --help
```

## Docker

The repository ships a multi-stage `Dockerfile` with a slim runtime image for running the `agenteval` CLI, and a test stage for running the test suite in a clean environment.

Build the runtime image from the project root:

```bash
docker build -t agenteval .
```

The image's working directory is `/eval` — mount the directory containing your `agenteval.yml` there. Test results and traces are written to the same mount.

Since the evaluator invokes models on Amazon Bedrock, the container needs AWS credentials. Either mount your AWS configuration read-only:

```bash
docker run --rm \
  -v ~/.aws:/root/.aws:ro \
  -v "$PWD":/eval \
  agenteval run
```

Or pass credentials as environment variables:

```bash
docker run --rm \
  -e AWS_ACCESS_KEY_ID \
  -e AWS_SECRET_ACCESS_KEY \
  -e AWS_SESSION_TOKEN \
  -e AWS_REGION \
  -v "$PWD":/eval \
  agenteval run
```

!!! note
    On Windows (PowerShell), replace `~/.aws` with `$HOME\.aws` and `"$PWD"` with `${PWD}`.

To run the test suite in a container:

```bash
docker build --target test -t agenteval:test .
docker run --rm agenteval:test
```

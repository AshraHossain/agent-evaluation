# syntax=docker/dockerfile:1

# Test stage: runs the full pytest suite (with the coverage gate) in a clean
# Linux environment. The editable install keeps "agenteval" resolving to
# /app/src so coverage is measured against the same files the tests import.
#
#   docker build --target test -t agenteval:test .
#   docker run --rm agenteval:test
FROM python:3.12-slim AS test

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -e ".[dev]"

CMD ["python", "-m", "pytest", "--cov=src", "-q"]

# Runtime stage (default): slim image that runs the agenteval CLI.
# /eval is the working directory — mount your test plan directory there.
#
#   docker build -t agenteval .
#   docker run --rm -v ~/.aws:/root/.aws:ro -v "$PWD":/eval agenteval run
FROM python:3.12-slim AS runtime

WORKDIR /app
COPY README.md setup.py setup.cfg pyproject.toml MANIFEST.in requirements.txt requirements-dev.txt ./
COPY src ./src
RUN pip install --no-cache-dir .

WORKDIR /eval
ENTRYPOINT ["agenteval"]
CMD ["--help"]

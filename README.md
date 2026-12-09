# GAR — Grounded Agentic Researcher

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[![CI](https://github.com/devansh1012007/AI-researcher_agent_local_llm/actions/workflows/ci.yml/badge.svg)](https://github.com/devansh1012007/AI-researcher_agent_local_llm/actions/workflows/ci.yml)
[![Release workflow](https://github.com/devansh1012007/AI-researcher_agent_local_llm/actions/workflows/.github/workflows/release.yml/badge.svg)](https://github.com/devansh1012007/AI-researcher_agent_local_llm/actions/workflows/.github/workflows/release.yml)

**GAR is a local-first, evidence-first research engine** for academic, technical, and startup/market investigations. It combines a deterministic research workflow with configurable LLM providers. Models can propose plans, hypotheses, extractions, and synthesis; deterministic services control state, budgets, evidence checks, persistence, and convergence.

GAR is designed around a practical question: **can a reader trace an important conclusion back to the source material that supports it—and see where the evidence is weak or contradictory?**

## CLI preview

The screenshot below is captured from the installed `research` CLI in CI.

![GAR research CLI help](docs/screenshots/research-cli.png)

## Why this project is different

- **Evidence-backed claims:** extracted claims are accepted only when a verbatim source quote is present and deterministic support verification confirms that the quote supports the claim.
- **Auditable rejection:** unsupported, contradictory, or unrelated claims remain recorded as rejected evidence instead of silently entering the final synthesis.
- **Deterministic orchestration:** state transitions, budgets, retries, review gates, and stop conditions are owned by application code rather than inferred from LLM conversation history.
- **Honest failure semantics:** provider outages and fetch failures are represented as degraded execution, not mistaken for successful research with no findings.
- **Privacy controls:** offline/local-only modes prevent construction of network-backed providers and enforce the configured egress policy.
- **Human review:** analyst decisions are stored in an append-only review overlay, preserving the original machine-generated record while allowing rejected claims to be excluded from reports.

## Research workflow

```mermaid
flowchart TD
    Q["Research question"] --> P["Plan and budget"]
    P --> S["Search and collect sources"]
    S --> E["Extract candidate claims"]
    E --> V["Verify quote and claim support"]
    V --> C["Check conflicts and evidence quality"]
    C --> R["Analyst review"]
    R --> Y["Synthesis and report"]
    V -->|unsupported| X["Retain as rejected evidence"]
    C -->|contradiction| X
```

The workflow is exposed through a CLI, REST API, and MCP stdio server. These adapters route through the same service layer and persistence model.

## Quick start

Requires Python 3.11 or newer (Python 3.12 is supported). The project uses `uv` for environment and dependency management.

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[dev]"
source .venv/bin/activate

# Optional: create a local configuration file.
cp gar.example.yaml gar.yaml

# Inspect the runtime and provider configuration.
research doctor

# Create and run a research project.
research new --mode academic "What are the failure modes of LLM planners?"
research run <project-id>

# Ask a grounded question and trace a claim to source evidence.
research ask <project-id> "What evidence supports the primary bottleneck?"
research trace-claim <project-id> <claim-id>

# Start the REST API or MCP adapter.
research serve --host 127.0.0.1 --port 8000
research mcp
```

Configuration is optional. Without a project-specific configuration file, GAR uses safe local defaults. See [`gar.example.yaml`](gar.example.yaml), [configuration](docs/configuration.md), and [security](docs/security.md) for provider selection, environment overrides, privacy modes, and API authentication.

## Verification and evaluation

The project includes offline tests, executable invariants, mutation checks, audit reproductions, package-distribution checks, and offline evaluation runners.

```bash
python -m pytest
python -m pytest tests/invariants
python scripts/mutation_check.py
python scripts/reaudit.py
python scripts/check_dist.py
python evals/runners/run_eval.py --offline
python evals/runners/run_goldset.py
```

The repository's [implementation and verification record](IMPLEMENTATION_STATUS.md) reports the following results for its **2026-10-26** verification snapshot:

| Gate | Recorded result |
|---|---:|
| Full pytest suite | 497 passed, 1 skipped |
| Mutation harness | 32/32 mutations detected |
| Audit reproductions | 14/14 passed |
| Offline evaluation tasks | 17/17 passed |
| Package distribution check | Passed |

These are dated repository records, not a claim that this README update re-ran the suite. Reproduce the commands above against the current checkout before relying on the results for a release.

## Documentation

| Area | Documentation |
|---|---|
| System design | [Architecture](docs/architecture.md) · [Invariants](docs/invariants.md) |
| Privacy and security | [Security model](docs/security.md) · [Configuration](docs/configuration.md) |
| Interfaces | [REST API](docs/api.md) · [MCP tools](docs/mcp.md) |
| Quality | [CI gates](docs/CI.md) · [Testing strategy](docs/testing-strategy.md) |
| Extensibility | [Research engines](docs/engines.md) · [Source trails](docs/source_trail.md) |

## Scope and limitations

GAR improves traceability and reviewability; it does not guarantee that sources are complete, current, unbiased, or authoritative. A verified quote can still be misinterpreted in context. Human review remains important for consequential research, and conclusions should be checked against original source material.

## Project governance

- [Contributing guidelines](CONTRIBUTING.md)
- [Security policy and private vulnerability reporting](SECURITY.md)

## License

This project is licensed under the **MIT License**. You may use, modify, distribute, and sublicense the project in accordance with the terms in [`LICENSE`](LICENSE).

Third-party dependencies, model weights, datasets, and other bundled assets may be governed by separate licenses. See their respective notices and terms.

## Repository metadata, releases, and deployment

- [GitHub About description and topic tags](.github/REPOSITORY_METADATA.md)
- [Release process](RELEASE.md) · [Changelog](CHANGELOG.md)
- [Deployment guide](DEPLOYMENT.md)
- [CI workflow](.github/workflows/)
- [Dependency update automation](.github/dependabot.yml)

# Contributing to GAR

GAR is an evidence-first research engine. Contributions should preserve traceability, deterministic control flow, privacy boundaries, and honest reporting of uncertainty.

## Before opening a pull request

For substantial changes, open an issue to discuss the research or engineering problem first. Keep each change focused and include tests for new behavior, especially at provider, persistence, orchestration, and evidence-verification boundaries.

## Local checks

Use Python 3.11 or newer and the development extra:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[dev]"
source .venv/bin/activate

python -m pytest
python -m pytest tests/invariants
python scripts/mutation_check.py
python scripts/reaudit.py
python scripts/check_dist.py
python evals/runners/run_eval.py --offline
python evals/runners/run_goldset.py
```

For a focused change, run the narrowest relevant test first, then the full relevant gate. Record any command that could not be run.

## Design expectations

- Keep orchestration state, budgets, retries, and convergence decisions deterministic.
- Never promote a claim solely because an LLM produced it; preserve quote verification and support checks.
- Distinguish provider failure from a successful empty result.
- Preserve offline/local-only egress guarantees and adapter-to-service boundaries.
- Keep human review decisions append-only and auditable.
- Add or update invariant documentation when a system guarantee changes.

## Data and secrets

Do not commit API keys, private research corpora, credentials, user documents, or generated workspaces containing sensitive material. Use synthetic or appropriately licensed fixtures in tests.

## Pull request checklist

Explain the problem, design choice, affected invariants, tests run, evaluation impact, and known limitations. When changing research quality behavior, include before/after evaluation evidence rather than relying on qualitative examples alone.
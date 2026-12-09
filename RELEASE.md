# Release process

1. Merge changes to `main`; confirm CI passes.
2. Run the test, invariant, mutation, re-audit, package, and offline-evaluation gates on the intended commit.
3. Review the evidence and update `CHANGELOG.md`.
4. Create and push an annotated SemVer tag:

   ```bash
   git tag -a v0.1.0 -m "GAR v0.1.0"
   git push origin v0.1.0
   ```

The release workflow reruns release gates, builds Python wheel/sdist distributions, publishes `ghcr.io/devansh1012007/gar-research-engine`, and creates the GitHub Release.

A release is not a promise that research conclusions are correct or that external providers are available. Review security, privacy mode, API authentication, and data-retention configuration before deploying.

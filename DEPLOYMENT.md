# Deployment guide

## Supported deployment shape

GAR can run as a containerized research API. The repository provides a Dockerfile and a local Compose example. A tagged release publishes:

```text
ghcr.io/devansh1012007/gar-research-engine:<version>
```

## Production checklist

1. Use a dedicated Linux host or private container platform.
2. Configure a strong API token and keep it in the host secret store, not in Git.
3. Persist the GAR data directory on an encrypted, backed-up volume.
4. Keep the API behind HTTPS termination and an access-controlled reverse proxy. Do not expose an unauthenticated API.
5. Configure provider selection deliberately. For local-only research, use offline/local modes and verify the egress boundary.
6. Configure Ollama or other approved providers, timeouts, and storage budgets.
7. Test backup/restore and reproduce the offline quality gates before upgrading.

The root `docker-compose.yml` is a starting point, not a complete production topology. The API and data directory can contain private research questions, source excerpts, and derived claims; set retention, access, backup, and deletion policies accordingly.

## Upgrade and rollback

Pull a specific versioned GHCR image rather than relying on `latest`. Back up the data directory before an upgrade and keep the previous image tag available. Validate the API and a small offline research task before accepting new workloads.

## Automated deployment

Image publishing is automated on SemVer tags. Host deployment remains an operator-controlled action because provider secrets, storage, reverse-proxy policy, and data residency depend on the target environment.

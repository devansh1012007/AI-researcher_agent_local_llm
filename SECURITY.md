# Security Policy

GAR can process private research material and connect to local or hosted model and search providers. Security reports may involve data egress, privacy-mode bypasses, API authentication, workspace isolation, unsafe source handling, provider credential exposure, or dependency vulnerabilities.

## Reporting

Do not report exploitable details, credentials, or private research material in a public issue.

Use GitHub **Private vulnerability reporting / Security Advisories** when enabled for this repository. If it is not enabled, contact the maintainer through the GitHub profile to arrange a private channel before sharing details.

Please include the affected commit, impact, prerequisites, a minimal reproduction using synthetic data, and any proposed mitigation.

## Security design expectations

- Preserve the offline/local-only egress boundary across providers, redirects, and HTTP call sites.
- Keep secrets out of configuration examples, logs, fixtures, and committed workspaces.
- Preserve authentication requirements for externally bound API deployments.
- Treat fetched source content as untrusted input.
- Do not describe evidence verification as a guarantee that a conclusion is true or complete.

## Supported versions

The default branch is the active development line. No separate release-support policy or response-time SLA is currently published.
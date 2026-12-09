#!/usr/bin/env python3
"""Synchronize GitHub About fields from each repository's metadata file.

Run from the portfolio automation repository. By default this is a dry run.
Set APPLY_CHANGES=true and REPOSITORY_ADMIN_TOKEN to write settings.
The token is read only from the Actions secret environment; never pass it as
a command-line argument or print it.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass

OWNER = "devansh1012007"
REPOSITORIES = (
    "VPN_GOlang",
    "AI-researcher_agent_local_llm",
    "Btc_trading_agents",
    "Long_Horizon_robotics",
    "linear_regression_assembly",
    "ALL-of-ML---DL",
    "Local-Wisper-Flow",
    "Debugging_humans-AI-corporate-therapist",
)
API_ROOT = "https://api.github.com"
RAW_ROOT = "https://raw.githubusercontent.com"


@dataclass(frozen=True)
class Metadata:
    repository: str
    description: str
    homepage: str
    topics: tuple[str, ...]


def get_section(markdown: str, heading: str) -> str:
    pattern = re.compile(
        rf"(?ms)^##\\s+{re.escape(heading)}\\s*\\n(.*?)(?=^##\\s+|\\Z)"
    )
    match = pattern.search(markdown)
    if not match:
        raise ValueError(f"Missing '## {heading}' section")
    return match.group(1).strip()


def load_metadata(repository: str) -> Metadata:
    url = f"{RAW_ROOT}/{OWNER}/{repository}/main/.github/REPOSITORY_METADATA.md"
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "portfolio-metadata-sync"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        markdown = response.read().decode("utf-8")

    description = get_section(markdown, "Description").splitlines()[0].strip()
    if not description or len(description) > 350:
        raise ValueError(f"{repository}: description must be 1-350 characters")

    topic_section = get_section(markdown, "Topics")
    topics = tuple(re.findall(r"`([^`]+)`", topic_section))
    if not topics:
        raise ValueError(f"{repository}: no topics found")
    if len(topics) > 20:
        raise ValueError(f"{repository}: GitHub allows at most 20 topics")

    website_section = get_section(markdown, "Website")
    website_match = re.search(r"https?://[^\\s)]+", website_section)
    homepage = website_match.group(0).rstrip(".,") if website_match else ""
    return Metadata(repository, description, homepage, topics)


def api_request(method: str, path: str, token: str, body: dict | None = None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(
        f"{API_ROOT}{path}",
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "portfolio-metadata-sync",
            **({"Content-Type": "application/json"} if data is not None else {}),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = response.read().decode("utf-8")
            return json.loads(payload) if payload else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"GitHub API {method} {path} failed ({exc.code}): {detail[:1200]}"
        ) from exc


def main() -> int:
    apply_changes = os.environ.get("APPLY_CHANGES", "false").lower() == "true"
    token = os.environ.get("REPOSITORY_ADMIN_TOKEN", "")
    if apply_changes and not token:
        print(
            "APPLY_CHANGES=true but REPOSITORY_ADMIN_TOKEN is missing. "
            "Add a fine-grained PAT as an Actions secret; do not paste it into chat.",
            file=sys.stderr,
        )
        return 2

    failed = False
    for repository in REPOSITORIES:
        try:
            metadata = load_metadata(repository)
            print(f"\\n{OWNER}/{repository}")
            print(f"  description: {metadata.description}")
            print(f"  website: {metadata.homepage or '(blank — no stable public site)'}")
            print(f"  topics ({len(metadata.topics)}): {', '.join(metadata.topics)}")

            if not apply_changes:
                print("  mode: preview only")
                continue

            api_request(
                "PATCH",
                f"/repos/{OWNER}/{repository}",
                token,
                {
                    "description": metadata.description,
                    "homepage": metadata.homepage,
                },
            )
            api_request(
                "PUT",
                f"/repos/{OWNER}/{repository}/topics",
                token,
                {"names": list(metadata.topics)},
            )
            current = api_request(
                "GET",
                f"/repos/{OWNER}/{repository}",
                token,
            )
            actual_topics = sorted(current.get("topics", []))
            expected_topics = sorted(metadata.topics)
            if (
                current.get("description") != metadata.description
                or (current.get("homepage") or "") != metadata.homepage
                or actual_topics != expected_topics
            ):
                raise RuntimeError("GitHub returned settings that did not match the requested metadata")
            print("  result: applied and verified")
        except Exception as exc:  # continue so one repo cannot hide later results
            failed = True
            print(f"  ERROR: {exc}", file=sys.stderr)

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

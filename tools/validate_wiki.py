#!/usr/bin/env python3
"""Fail-closed structural validation for the Qwertycoin GitHub Wiki tree."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE = re.compile(r"^```", re.MULTILINE)
H1 = re.compile(r"^# (?!#)", re.MULTILINE)
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
MANIFEST_ROW = re.compile(r"^\| `[^`]+` \| \[original\]", re.MULTILINE)
SPECIAL_PAGES_WITHOUT_H1 = {"_Sidebar", "_Footer"}


def markdown_pages() -> dict[str, Path]:
    pages: dict[str, Path] = {}
    for path in ROOT.glob("*.md"):
        if path.stem in pages:
            raise AssertionError(f"duplicate page stem: {path.stem}")
        pages[path.stem] = path
    return pages


def sidebar_targets(sidebar: str) -> set[str]:
    result = set()
    for raw in LINK.findall(sidebar):
        if "://" not in raw and not raw.startswith("#"):
            result.add(unquote(urlsplit(raw).path).removesuffix(".md"))
    return result


def github_anchor(text: str) -> str:
    """Approximate GitHub's stable heading fragment for our ASCII page titles."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text)


def page_anchors(text: str) -> set[str]:
    counts: dict[str, int] = {}
    anchors: set[str] = set()
    for heading in HEADING.findall(text):
        base = github_anchor(heading)
        index = counts.get(base, 0)
        counts[base] = index + 1
        anchors.add(base if index == 0 else f"{base}-{index}")
    return anchors


def internal_links(pages: dict[str, Path]) -> None:
    errors: list[str] = []
    for page in pages.values():
        text = page.read_text()
        if len(FENCE.findall(text)) % 2:
            errors.append(f"{page.name}: unbalanced code fence")
        if page.stem not in SPECIAL_PAGES_WITHOUT_H1 and len(H1.findall(text)) != 1:
            errors.append(f"{page.name}: expected exactly one H1")
        for raw in LINK.findall(text):
            raw = raw.strip().strip("<>")
            parsed = urlsplit(raw)
            if parsed.scheme or raw.startswith("mailto:"):
                continue
            target = unquote(parsed.path).removesuffix(".md")
            if not target:
                target = page.stem
            if "/" in target:
                # Repository support-file links are not GitHub Wiki page links.
                if not (ROOT / parsed.path).exists():
                    errors.append(f"{page.name}: missing local file {raw}")
            elif target not in pages:
                errors.append(f"{page.name}: missing page {raw}")
            if parsed.fragment and target in pages:
                fragment = unquote(parsed.fragment).lower()
                if fragment not in page_anchors(pages[target].read_text()):
                    errors.append(f"{page.name}: missing anchor {raw}")
    if errors:
        raise AssertionError("\n".join(errors))


def no_legacy_commands_in_current_code(pages: dict[str, Path], current: set[str]) -> None:
    forbidden = re.compile(
        r"\b(walletd|simplewallet|xmr-stak|cryptonight)\b|\b8070\b|"
        r"--service-node(?:\b|-key|-port)|register_service_node",
        re.IGNORECASE,
    )
    errors = []
    for stem in current:
        text = pages[stem].read_text()
        blocks = re.findall(r"```[^\n]*\n(.*?)\n```", text, re.DOTALL)
        for index, block in enumerate(blocks, 1):
            match = forbidden.search(block)
            if match:
                errors.append(f"{pages[stem].name}: legacy token in code block {index}: {match.group(0)}")
    if errors:
        raise AssertionError("\n".join(errors))


def migration_contract() -> None:
    text = (ROOT / "Migration-Manifest.md").read_text()
    assert len(MANIFEST_ROW.findall(text)) == 56, "migration manifest must contain 56 original rows"
    assert text.count("| Complete |") == 56, "every migration row must be complete"
    assert not list(ROOT.glob("*.mediawiki")), "MediaWiki source remains in publication tree"


def rpc_contract() -> None:
    data = json.loads((ROOT / "rpc-inventory.json").read_text())
    assert len(data["routes"]) == 203
    assert len(data["release_routes"]) == 201
    assert sum(row["surface"] == "daemon" for row in data["routes"]) == 107
    assert sum(row["surface"] == "wallet" for row in data["routes"]) == 96
    assert all(row["source_url"] and row["schema_url"] for row in data["routes"])
    development = {(row["surface"], row["transport"], row["endpoint"]) for row in data["routes"]}
    release = {(row["surface"], row["transport"], row["endpoint"]) for row in data["release_routes"]}
    assert development - release == {
        ("daemon", "json-http", "/get_epose_diagnostics"),
        ("daemon", "json-rpc", "get_epose_diagnostics"),
    }


def main() -> int:
    pages = markdown_pages()
    sidebar = (ROOT / "_Sidebar.md").read_text()
    current = sidebar_targets(sidebar)
    missing = current - pages.keys()
    assert not missing, f"sidebar pages missing: {sorted(missing)}"
    internal_links(pages)
    no_legacy_commands_in_current_code(pages, current)
    migration_contract()
    rpc_contract()
    assert (ROOT / "_Footer.md").stat().st_size > 0
    print(json.dumps({
        "markdown_pages": len(pages),
        "sidebar_pages": len(current),
        "migration_rows": 56,
        "rpc_registrations_development": 203,
        "rpc_registrations_release": 201,
        "status": "pass",
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

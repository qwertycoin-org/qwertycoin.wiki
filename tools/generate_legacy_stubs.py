#!/usr/bin/env python3
"""Generate compatibility notices and the complete legacy-page migration manifest."""

from __future__ import annotations

from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "eb89175fa4c732f6600032cdfb71039108dedf75"
WIKI_URL = "https://github.com/qwertycoin-org/qwertycoin/wiki/"

# filename, subject, disposition, destination page(s), evidence, replace_with_stub
ROWS = [
    ("A.-About-Qwertycoin.md", "Project history", "Rewrite", "About-Qwertycoin", "Current Core history/source", True),
    ("A01.-Contributing.md", "Contribution", "Merge", "Contributing", "Current repository policy", True),
    ("A02.-Getting-Started.md", "First use", "Rewrite", "Getting-Started", "Current releases", True),
    ("B.-Wallet.md", "Wallet index", "Merge", "Wallet-Overview", "Current binaries", True),
    ("B01.-Wallet-|-Generating-a-Qwertycoin-Wallet-Address.md", "Address creation", "Merge", "Wallet-Overview; CLI-Wallet", "Current wallet CLI/RPC", True),
    ("B02.-Wallet-|-Making-a-Paper-Wallet.md", "Online paper wallet", "Retire", "Retired-Features-Index; Backup-and-Restore", "No verified current generator", True),
    ("B03.-Wallet-|-Wallet-Backup.md", "Backup", "Rewrite", "Backup-and-Restore", "Current wallet formats", True),
    ("B04.-Wallet-|-Wallet-Recovery.md", "Recovery", "Rewrite", "Backup-and-Restore", "Current CLI/GUI", True),
    ("B05.-Wallet-|-Wallet-Update.md", "Update", "Rewrite", "Updates", "Core/GUI v2.0.2", True),
    ("B06.-Wallet-|-Using-CLI-Wallet.md", "Legacy simplewallet", "Retire/replace", "CLI-Wallet", "Current executable/help", True),
    ("B07.-Wallet-|-Using-RPC-Wallet.mediawiki", "Legacy walletd", "Retire/replace", "Wallet-RPC-Setup", "Current route/startup source", True),
    ("B08.-Wallet-|-Using-GUI-Wallet.md", "GUI", "Rewrite", "Desktop-GUI-Wallet", "GUI v2.0.2", True),
    ("B09.-Wallet-|-Using-Zero-Wallet.md", "Zero wallet", "Retire", "Retired-Features-Index", "No supported current release", True),
    ("B10.-Wallet-|-Using-Web-Wallet.md", "Web Wallet", "Rewrite", "Web-Wallet", "Current Web Wallet source", True),
    ("B11.-Wallet-|-Using-Mobile-Wallet.md", "Mobile wallet", "Retire", "Retired-Features-Index", "No verified current release", True),
    ("B12.-Wallet-|-RPC-Wallet-API.mediawiki", "Old wallet API", "Retire/replace", "Wallet-RPC-Reference", "Current wallet route map", True),
    ("B13.-Wallet-|-How-to-sign-and-verify-messages.md", "Signing", "Rewrite", "Message-Signing", "Current CLI/RPC", True),
    ("C.-Daemon.md", "Daemon index", "Rewrite", "Run-a-Full-Node", "Current daemon", True),
    ("C01.-Daemon-|-How-to-run-a-Qwertycoin-Masternode.md", "Legacy masternode", "Retire/replace", "EPoSE-Service-Node-Quickstart", "EPoSe v2 implementation", True),
    ("Cloud-Mining.md", "CryptoNight cloud mining", "Retire", "Retired-Features-Index", "RandomX current algorithm", True),
    ("Creating-a-mining-pool.md", "Old pool stack", "Retire/replace", "Pool-Operator-Integration", "Current pool source", True),
    ("D.-Mining.md", "Mining index", "Rewrite", "RandomX-Mining", "Current PoW", True),
    ("D01.-Mining-|-XMR-Stak-Guide.md", "XMR-Stak", "Retire", "RandomX-Mining", "Unsupported algorithm/software", True),
    ("D02.-Mining-|-XMR-Stak-Linux-Guide.md", "XMR-Stak Linux", "Retire", "RandomX-Mining", "Unsupported path", True),
    ("D03.-Mining-|-XMRIG-Guide.md", "Old XMRig settings", "Rewrite", "Pool-Mining", "Current RandomX/pool profile", True),
    ("D04.-Mining-with-SBC.md", "SBC CryptoNight", "Retire", "RandomX-Mining", "No validated current recipe", True),
    ("Daemon-|-HTTP-RPC-API.md", "Daemon path RPC", "Rewrite", "Daemon-HTTP-and-Binary-RPC", "Current route map", True),
    ("Daemon-|-JSON-RPC-API.md", "Daemon JSON-RPC", "Rewrite", "Daemon-JSON-RPC", "Current route map", True),
    ("E01.-Install-Cmake.md", "Obsolete CMake install", "Retire/replace", "Build-Overview", "Current release workflows", True),
    ("F02.-|-Fix-macOS-Qt-Install.md", "Old Qt workaround", "Retire/replace", "Build-macOS; GUI-Build", "Current GUI build", True),
    ("FAQ.md", "FAQ", "Rewrite", "FAQ", "Current implementation", False),
    ("Fix-Sync-Issues.md", "Sync troubleshooting", "Rewrite", "Synchronization-Troubleshooting", "Current daemon", True),
    ("Google-Breakpad-Integration.md", "Contributor crash tooling", "Retain historical", "Retired-Features-Index", "Not current operator workflow", True),
    ("Home.md", "Entry", "Rewrite", "Home", "Task-oriented IA", False),
    ("Hosting-Block-Explorer.md", "Historical explorer hosting", "Retire/replace", "Current-Explorer-and-Web-Wallet-Hosting", "Current explorer repository", True),
    ("Hosting-Faucet.md", "Legacy faucet", "Retire", "Retired-Features-Index", "No supported current recipe", True),
    ("Hosting-Web-Wallet.md", "Historical web wallet hosting", "Retire/replace", "Current-Explorer-and-Web-Wallet-Hosting", "Current Web Wallet repository", True),
    ("How-to-create-your-own-mining-pool.md", "Duplicate pool guide", "Merge/retire", "Pool-Operator-Integration", "Current pool stack", True),
    ("How-to-fork-Qwertycoin.md", "Obsolete fork recipe", "Retire", "Retired-Features-Index", "Current source differs", True),
    ("How-to-trade-QWC-on-Bisq.md", "Historical exchange", "Retire", "Exchanges-and-Network-Compatibility", "Current compatibility unverified", True),
    ("How-to-trade-QWC-on-Bitexlive.md", "Historical exchange", "Retire", "Exchanges-and-Network-Compatibility", "Current compatibility unverified", True),
    ("How-to-trade-QWC-on-CREX24.md", "Historical exchange", "Retire", "Exchanges-and-Network-Compatibility", "Current compatibility unverified", True),
    ("How-to-trade-Qwertycoin.md", "Exchange index", "Rewrite", "Exchanges-and-Network-Compatibility", "Current listing evidence", True),
    ("How-to-use-the-Qwertycoin-Faucet.md", "Historical faucet", "Retire", "Retired-Features-Index", "Historical service", True),
    ("I02.-|-Telegram-group-rules.md", "Chat rules", "Retain historical", "Qwertycoin-Community", "Community policy is not technical contract", True),
    ("Load-Checkpoints-from-CSV.md", "Old checkpoint import", "Retire/replace", "Upgrade-and-Recovery", "Current recovery model", True),
    ("Mining-with-XMR-Stak-FAQs.md", "XMR-Stak FAQ", "Retire", "RandomX-Mining", "Unsupported path", True),
    ("Mobile-Mining.md", "CryptoNight mobile mining", "Retire", "Retired-Features-Index", "Unsupported path", True),
    ("Qwertycoin-Community.md", "Community", "Rewrite", "Qwertycoin-Community", "Current project links", False),
    ("Qwertycoin-Forking-Guide.md", "Duplicate fork guide", "Retire", "Retired-Features-Index", "Obsolete source layout", True),
    ("Qwertycoin-Public-API.md", "Old public endpoints", "Rewrite", "API-Overview", "Current route map", True),
    ("Qwertycoin-Voting.md", "Historical voting", "Retain historical", "Retired-Features-Index", "No current protocol role", True),
    ("Using-a-Mining-Pool.md", "Pool mining", "Rewrite", "Pool-Mining", "Current RandomX pool", True),
    ("XMR-Stak-Guide.md", "Duplicate XMR-Stak", "Retire", "RandomX-Mining", "Unsupported path", True),
    ("_Sidebar.md", "Navigation", "Rewrite", "_Sidebar", "New IA", False),
    ("_Wallet-Questions-test.md", "Empty orphan page", "Retire", "Retired-Features-Index", "Empty at baseline", True),
]


def links(destinations: str) -> str:
    return ", ".join(f"[{slug.replace('-', ' ')}]({slug})" for slug in destinations.split("; "))


def stub(filename: str, subject: str, disposition: str, destinations: str) -> None:
    original = ROOT / filename
    target = original.with_suffix(".md") if original.suffix == ".mediawiki" else original
    if original.suffix == ".mediawiki" and original.exists():
        original.unlink()
    wording = {
        "Rewrite": "rewritten",
        "Merge": "merged",
        "Retire": "retired",
        "Retire/replace": "retired and replaced",
        "Merge/retire": "merged and retired",
        "Retain historical": "retained only as historical context",
    }[disposition]
    target.write_text(
        f"# Historical page: {subject}\n\n"
        f"> **Compatibility notice:** This page was {wording} during the 2026 current-Core documentation overhaul. "
        "Its former operational commands are intentionally not reproduced because they target an obsolete or unverified Qwertycoin generation.\n\n"
        f"Use {links(destinations)}.\n\n"
        f"The original content remains recoverable in [wiki history](https://github.com/qwertycoin-org/qwertycoin.wiki/tree/{BASELINE}).\n"
    )


for row in ROWS:
    if row[5]:
        stub(*row[:4])

manifest = [
    "# Wiki migration manifest",
    "",
    f"> **Original snapshot:** `{BASELINE}`, 56 tracked files (55 content pages plus `_Sidebar.md`).",
    "",
    "Every original URL has an intentional completed outcome. GitHub Wiki has no arbitrary redirects; compatibility pages link to replacements. The two MediaWiki files were converted to Markdown with the same page stems. No attachments or images existed in the baseline tree.",
    "",
    "| Original filename | Original URL | Subject | Disposition | Destination | Evidence | Status |",
    "| --- | --- | --- | --- | --- | --- | --- |",
]
for filename, subject, disposition, destinations, evidence, _ in ROWS:
    stem = Path(filename).stem
    original_url = WIKI_URL + quote(stem, safe=".-_~")
    manifest.append(
        f"| `{filename}` | [original]({original_url}) | {subject} | {disposition} | "
        f"{links(destinations)} | {evidence} | Complete |"
    )
manifest.extend([
    "",
    "## Counts",
    "",
    "- Before: 56 tracked Markdown/MediaWiki files; 55 content pages plus sidebar.",
    "- After: recorded by the publication validation report after generated support files and current pages are included.",
])
(ROOT / "Migration-Manifest.md").write_text("\n".join(manifest) + "\n")

print(f"rows={len(ROWS)} stubs={sum(row[5] for row in ROWS)}")

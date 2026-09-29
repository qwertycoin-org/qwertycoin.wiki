# Validation report

> **Validation baseline:** 2026-09-29 UTC. Validated content was published as `46742a250935fa62496ee97d289cd128df210641`.

## Matrix

| Gate | Revision/environment | Result | Evidence / limitation |
| --- | --- | --- | --- |
| Wiki baseline | Wiki `eb89175`, branch `master` | Pass | 56 tracked Markdown/MediaWiki files; separate recoverable clone/tag |
| Migration coverage | Overhaul branch | Pass | [Migration Manifest](Migration-Manifest): 56/56 complete; 52 compatibility stubs; two MediaWiki pages converted by stem |
| RPC inventory | Core `a71c0eb2` vs `54308d84` | Pass | `tools/extract_rpc_inventory.py`; 107/96 development and 105/96 release registrations; schema link for every row |
| Parameter contracts | Core headers, compiled EPoSe manifest/tests | Pass | Eight decimals, 120-second target, 60-block Coinbase unlock, ports, dynamic quorum and epoch boundaries checked |
| Core Linux package | Ubuntu 22.04 x86_64 workflow `35385285493` | Pass with release-evidence caveat | Public archive checksum passes; all three binaries report `v2.0.2-release`; embedded runtime smoke/test evidence passes |
| Core macOS package | macOS 15 arm64 workflow `35386523226` | Artifact integrity pass; not executed locally | Public archive checksum passes; release workflow is the exact documented recipe |
| Core Windows package | Windows 2025 MSYS2 x86_64 workflow `35387365062` | Artifact integrity pass; not executed locally | Public archive checksum passes; release workflow is the exact documented recipe |
| GUI | GUI `v2.0.2`, Core gitlink `54308d84` | Metadata/package evidence checked; GUI not interactively run in this Linux session | Linux/macOS/Windows release assets inspected; signing limitations stated beside instructions |
| Wallet/daemon auth | Core Linux release evidence | Pass | Embedded `RUNTIME-SMOKE.json`: wallet RPC digest auth, seed restore/address match, offline-mainnet daemon start/stop |
| EPoSe focused tests | Core release workflow | Pass as isolated tests | 239 C++ and 43 Python cases. This is not proof of a public node completing a live epoch |
| Public pool profile | Live site/source, 2026-09-29 | Pass | `rx/0`, current endpoints, 5% PPLNS and payout model verified; profitability not claimed |
| External exchange | Neoxa market page | Link pass only | `QWC_USDT` target reachable; deposits, withdrawals, liquidity and trading not tested |
| Internal links/anchors | Final wiki tree | Pass | `tools/validate_wiki.py`: 114 Markdown pages, 52 sidebar targets, balanced fences, unique stems and resolved page/fragment targets |
| Rendering | Pandoc 3.1.3, GFM input | Pass | All 114 Markdown pages rendered to HTML without an error |
| Stale content | Final wiki tree | Pass | Legacy operational terms remain only in labeled historical/migration context or current internal CMake target names; active code blocks fail closed in validation |
| External links | Final wiki tree | Pass before publication | `tools/check_external_links.py`: 443 links; 376 immutable Core permalinks resolved against pinned source trees and 67 network targets returned success/redirect responses |
| Page evidence headers | Final wiki tree | Pass | Every current task page names pinned evidence, Qwertycoin mainnet where applicable, and 2026-09-29 verification date |
| Publication | Wiki remote `master` | Pass | Fast-forward from `eb89175fa4c732f6600032cdfb71039108dedf75` to validated content `46742a250935fa62496ee97d289cd128df210641`; no force push |
| Visible GitHub rendering | Public wiki, 2026-09-29T20:21:19Z | Pass | Home, sidebar/footer, EPoSE quickstart, Wallet RPC reference, full RPC inventory, migration/validation pages and representative legacy compatibility URLs returned HTTP 200 with expected rendered content |

## Exact reproducible checks

```bash
python3 tools/extract_rpc_inventory.py \
  --development-core /path/to/core-a71c0eb2 \
  --development-revision a71c0eb2c5b5675f9664fde5738e9cd9ba2e1eac \
  --release-core /path/to/core-54308d84 \
  --release-revision 54308d8473dc5606d054c0ba428cfb2d64e758c1 \
  --output-directory .
python3 tools/generate_legacy_stubs.py
python3 tools/validate_wiki.py
python3 tools/check_external_links.py \
  --development-core /path/to/core-a71c0eb2 \
  --development-revision a71c0eb2c5b5675f9664fde5738e9cd9ba2e1eac \
  --release-core /path/to/core-54308d84 \
  --release-revision 54308d8473dc5606d054c0ba428cfb2d64e758c1

render_dir="$(mktemp -d)"
for page in *.md; do
  pandoc --from=gfm --to=html5 \
    --output="$render_dir/${page%.md}.html" "$page"
done
```

Core release checksum checks used the downloaded companion `.sha256` files with `sha256sum -c`. Linux executable checks used the artifact's bundled library directory and `--version`/`--help`. No production wallet, spend operation, EPoSe registration or service configuration was changed.

## Explicit limitations

- macOS and Windows build recipes are bound to their exact successful release workflows/artifacts; they were not re-executed on those operating systems in this Linux session.
- No new public EPoSe identity or funded mainnet transaction was created for documentation.
- A local protocol test is not represented as a live epoch result.
- Formal EPoSe release-gate metadata inside `v2.0.2` is inconsistent with an approved stable gate; see [Implementation Defects](Implementation-Defects).
- Public services and exchanges can change after the verification timestamp.

## Publication record

- Publication branch: `master`.
- Before: `eb89175fa4c732f6600032cdfb71039108dedf75`.
- Validated content: `46742a250935fa62496ee97d289cd128df210641`.
- Method: ordinary fast-forward push after a fresh fetch and ancestry check; no force push.
- Public verification time: `2026-09-29T20:21:19Z`.
- Public entry point: <https://github.com/qwertycoin-org/qwertycoin/wiki>.

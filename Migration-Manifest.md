# Wiki migration manifest

> **Original snapshot:** `eb89175fa4c732f6600032cdfb71039108dedf75`, 56 tracked files (55 content pages plus `_Sidebar.md`).

Every original URL remains represented by either rewritten current content or a short English retirement/compatibility page. GitHub Wiki does not provide arbitrary redirects; a compatibility page links to its replacement explicitly.

| Original filename | Subject | Disposition | Destination | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| `A.-About-Qwertycoin.md` | Project history | Rewrite | [About Qwertycoin](About-Qwertycoin) | Core history/current source | Planned |
| `A01.-Contributing.md` | Contribution | Merge | [Contributing](Contributing) | Repository contribution policy | Planned |
| `A02.-Getting-Started.md` | First use | Rewrite | [Getting Started](Getting-Started) | Current releases | Planned |
| `B.-Wallet.md` | Wallet index | Merge | [Wallet Overview](Wallet-Overview) | Current binaries | Planned |
| `B01.-Wallet-|-Generating-a-Qwertycoin-Wallet-Address.md` | Address creation | Merge | [Wallet Overview](Wallet-Overview), [CLI Wallet](CLI-Wallet) | Wallet CLI/RPC | Planned |
| `B02.-Wallet-|-Making-a-Paper-Wallet.md` | Online paper wallet | Retire | [Retired Features](Retired-Features-Index), [Backup and Restore](Backup-and-Restore) | No verified current generator | Planned |
| `B03.-Wallet-|-Wallet-Backup.md` | Backup | Rewrite | [Backup and Restore](Backup-and-Restore) | Current wallet formats | Planned |
| `B04.-Wallet-|-Wallet-Recovery.md` | Recovery | Rewrite | [Backup and Restore](Backup-and-Restore) | Current CLI/GUI | Planned |
| `B05.-Wallet-|-Wallet-Update.md` | Update | Rewrite | [Updates](Updates) | v2.0.2 packages | Planned |
| `B06.-Wallet-|-Using-CLI-Wallet.md` | Legacy simplewallet | Retire/replace | [CLI Wallet](CLI-Wallet) | Current executable/help | Planned |
| `B07.-Wallet-|-Using-RPC-Wallet.mediawiki` | Legacy walletd | Retire/replace | [Wallet RPC Setup](Wallet-RPC-Setup) | Current route/startup source | Planned |
| `B08.-Wallet-|-Using-GUI-Wallet.md` | GUI | Rewrite | [Desktop GUI Wallet](Desktop-GUI-Wallet) | GUI v2.0.2 | Planned |
| `B09.-Wallet-|-Using-Zero-Wallet.md` | Zero wallet | Retire | [Retired Features](Retired-Features-Index) | No supported current release | Planned |
| `B10.-Wallet-|-Using-Web-Wallet.md` | Web Wallet | Rewrite | [Web Wallet](Web-Wallet) | Web Wallet `master` | Planned |
| `B11.-Wallet-|-Using-Mobile-Wallet.md` | Mobile wallet | Retire | [Retired Features](Retired-Features-Index) | No verified current release | Planned |
| `B12.-Wallet-|-RPC-Wallet-API.mediawiki` | Old wallet API | Retire/replace | [Wallet RPC Reference](Wallet-RPC-Reference) | Current wallet route map | Planned |
| `B13.-Wallet-|-How-to-sign-and-verify-messages.md` | Signing | Rewrite | [Message Signing](Message-Signing) | Current CLI/RPC | Planned |
| `C.-Daemon.md` | Empty daemon index | Rewrite | [Run a Full Node](Run-a-Full-Node) | Current daemon | Planned |
| `C01.-Daemon-|-How-to-run-a-Qwertycoin-Masternode.md` | Legacy masternode | Retire/replace | [EPoSE Service Node Quickstart](EPoSE-Service-Node-Quickstart) | EPoSE v2 implementation | Planned |
| `Cloud-Mining.md` | CryptoNight cloud mining | Retire | [Retired Features](Retired-Features-Index) | RandomX current algorithm | Planned |
| `Creating-a-mining-pool.md` | Old pool stack | Retire/replace | [Pool Operator Integration](Pool-Operator-Integration) | Current pool/runtime evidence | Planned |
| `D.-Mining.md` | Mining index | Rewrite | [RandomX Mining](RandomX-Mining) | Current PoW | Planned |
| `D01.-Mining-|-XMR-Stak-Guide.md` | XMR-Stak | Retire | [RandomX Mining](RandomX-Mining) | Unsupported algorithm/software path | Planned |
| `D02.-Mining-|-XMR-Stak-Linux-Guide.md` | XMR-Stak Linux | Retire | [RandomX Mining](RandomX-Mining) | Unsupported path | Planned |
| `D03.-Mining-|-XMRIG-Guide.md` | Old XMRig settings | Rewrite | [Pool Mining](Pool-Mining) | Current RandomX settings | Planned |
| `D04.-Mining-with-SBC.md` | SBC CryptoNight | Retire | [RandomX Mining](RandomX-Mining) | No validated current recipe | Planned |
| `Daemon-|-HTTP-RPC-API.md` | Daemon path RPC | Rewrite | [Daemon HTTP and Binary RPC](Daemon-HTTP-and-Binary-RPC) | Current route map | Planned |
| `Daemon-|-JSON-RPC-API.md` | Daemon JSON-RPC | Rewrite | [Daemon JSON-RPC](Daemon-JSON-RPC) | Current route map | Planned |
| `E01.-Install-Cmake.md` | Obsolete CMake install | Retire/replace | [Build Overview](Build-Overview) | Current toolchain/workflows | Planned |
| `F02.-|-Fix-macOS-Qt-Install.md` | Old Qt workaround | Retire/replace | [Build macOS](Build-macOS) | Current GUI build | Planned |
| `FAQ.md` | FAQ | Rewrite | [FAQ](FAQ) | Current implementation | Planned |
| `Fix-Sync-Issues.md` | Sync troubleshooting | Rewrite | [Synchronization Troubleshooting](Synchronization-Troubleshooting) | Current daemon | Planned |
| `Google-Breakpad-Integration.md` | Contributor crash tooling | Retain historical | [Retired Features](Retired-Features-Index) | Not an operator workflow | Planned |
| `Home.md` | Entry | Rewrite | [Home](Home) | New task-oriented IA | Planned |
| `Hosting-Block-Explorer.md` | Historical explorer hosting | Retire/replace | [Current Explorer and Web Wallet Hosting](Current-Explorer-and-Web-Wallet-Hosting) | Current explorer repository | Planned |
| `Hosting-Faucet.md` | Legacy faucet | Retire | [Retired Features](Retired-Features-Index) | No supported current recipe | Planned |
| `Hosting-Web-Wallet.md` | Historical web wallet hosting | Retire/replace | [Current Explorer and Web Wallet Hosting](Current-Explorer-and-Web-Wallet-Hosting) | Current Web Wallet repository | Planned |
| `How-to-create-your-own-mining-pool.md` | Duplicate pool guide | Merge/retire | [Pool Operator Integration](Pool-Operator-Integration) | Current pool stack | Planned |
| `How-to-fork-Qwertycoin.md` | Obsolete fork recipe | Retire | [Retired Features](Retired-Features-Index) | Current Monero-derived source differs | Planned |
| `How-to-trade-QWC-on-Bisq.md` | Historical exchange | Retire | [Exchanges and Network Compatibility](Exchanges-and-Network-Compatibility) | Current compatibility unverified | Planned |
| `How-to-trade-QWC-on-Bitexlive.md` | Historical exchange | Retire | [Exchanges and Network Compatibility](Exchanges-and-Network-Compatibility) | Current compatibility unverified | Planned |
| `How-to-trade-QWC-on-CREX24.md` | Historical exchange | Retire | [Exchanges and Network Compatibility](Exchanges-and-Network-Compatibility) | Current compatibility unverified | Planned |
| `How-to-trade-Qwertycoin.md` | Exchange index | Rewrite | [Exchanges and Network Compatibility](Exchanges-and-Network-Compatibility) | Current website/listing evidence | Planned |
| `How-to-use-the-Qwertycoin-Faucet.md` | CREX24 faucet | Retire | [Retired Features](Retired-Features-Index) | Historical service | Planned |
| `I02.-|-Telegram-group-rules.md` | Chat rules | Retain historical | [Qwertycoin Community](Qwertycoin-Community) | Community policy, not technical contract | Planned |
| `Load-Checkpoints-from-CSV.md` | Old checkpoint import | Retire/replace | [Upgrade and Recovery](Upgrade-and-Recovery) | Current daemon help/source | Planned |
| `Mining-with-XMR-Stak-FAQs.md` | XMR-Stak FAQ | Retire | [RandomX Mining](RandomX-Mining) | Unsupported path | Planned |
| `Mobile-Mining.md` | CryptoNight mobile mining | Retire | [Retired Features](Retired-Features-Index) | Unsupported path | Planned |
| `Qwertycoin-Community.md` | Community | Rewrite | [Qwertycoin Community](Qwertycoin-Community) | Current project links | Planned |
| `Qwertycoin-Forking-Guide.md` | Duplicate fork guide | Retire | [Retired Features](Retired-Features-Index) | Obsolete source layout | Planned |
| `Qwertycoin-Public-API.md` | Old public endpoints | Rewrite | [API Overview](API-Overview) | Current routes; public endpoints are not contracts | Planned |
| `Qwertycoin-Voting.md` | Historical voting | Retain historical | [Retired Features](Retired-Features-Index) | No current protocol role | Planned |
| `Using-a-Mining-Pool.md` | Pool mining | Rewrite | [Pool Mining](Pool-Mining) | Current RandomX pool behavior | Planned |
| `XMR-Stak-Guide.md` | Duplicate XMR-Stak | Retire | [RandomX Mining](RandomX-Mining) | Unsupported path | Planned |
| `_Sidebar.md` | Navigation | Rewrite | `_Sidebar.md` | New IA | Planned |
| `_Wallet-Questions-test.md` | Empty orphan page | Retire | [Retired Features](Retired-Features-Index) | Empty at baseline | Planned |

The final publication gate changes every `Planned` row to `Complete` and checks every original slug.

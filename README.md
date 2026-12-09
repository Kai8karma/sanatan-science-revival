# sanatan-science-revival — Open-Source Proof & Multilingual Media Engine
**Owner:** Kai (100% Personal IP) | **License:** MIT / CC BY-SA 4.0 (Repo) + © All Rights Reserved (Videos)

## Core Thesis: Proof Is Open. Performance Is Owned.
Short-form historical/scientific claims fail when they rely on hype. Every 45-second video links to a reproducible Python verification script, primary Sanskrit/historical citations, and strict epistemic tags so skeptics become PR contributors instead of comment trolls.

## Epistemic Rules (Non-Negotiable)
- Every claim labeled `[MATH]` `[HISTORY]` `[MYTH]` or `[LAB-ONLY]`
- Every script marked `AI-DRAFT` until scholar-verified. Scholar PR merges change status to `SCHOLAR-VERIFIED`.
- `[MYTH]` means: narrative / cosmological / devotional story. It is NOT evidence for a physical claim. We present it as myth, with respect, not as lab proof.
- `[LAB-ONLY]` means: in-vitro or small trial evidence. Not clinical proof. No medical advice.
- `[HISTORY]` requires a primary source or peer-reviewed archaeology/history citation in `sources.md`.
- `[MATH]` requires a runnable `verify_*.py` that reproduces the number in <5 seconds.

## How to Verify Any Reel in 30 Seconds
```bash
python reels/001-aryabhata-year/verify_aryabhata_year.py
cat reels/001-aryabhata-year/sources.md
cat reels/001-aryabhata-year/meta.yaml
```

## Structure
- `catalog/topics_100.yaml` — 10 pillars x 10 reels
- `pipeline/` — scaffold, script generation, site index
- `docs/` — GitHub Pages Scripture & Pattern Explorer
- `reels/001-...` — meta.yaml + sources.md + verify_*.py + scripts/{en,hi-latn,hi}.md
- Exemplars: 001 Aryabhata Year · 041 Mercury Ion · 042 Pushpak → Falcon 9 · 101 Expanding Universe · 102 VP ≠ VNP · 103 Visvarupa MCP
- `brand/instagram/` — profile photo, highlight covers, profile copy
- `CLAUDE.md` — project context for AI assistants

## Live
- Explorer: https://kai8karma.github.io/sanatan-science-revival/
- Repo: https://github.com/Kai8karma/sanatan-science-revival

## Media CV Ledger
| Metric | Current | Target |
|---|---|---|
| Reel 001 (Aryabhata Year) | Recording (Day 0) | Live on IG / YT Shorts / X |
| GitHub Stars | 0 | 1k |
| Scholar-verified PRs merged | 0 | 25 |
| YouTube Partner Program | Not started | Monetized via proof-linked Shorts |
| GitHub Sponsors | Not set up | Funds scholar review bounties |

## License
Code/data: MIT / CC BY-SA 4.0. Videos: © All Rights Reserved. See LICENSE.

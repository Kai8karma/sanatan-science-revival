# CLAUDE.md: context for any Claude session working on this repo

## What this is
**sanatan-science-revival**: an open-source proof engine behind a short-form video channel.
Thesis: **Proof Is Open. Performance Is Owned.** Every 25–45s reel links to a runnable `verify_*.py`,
primary citations in `sources.md`, and exactly one epistemic tag. Owner: Kai (GitHub `Kai8karma`).
Code/data: MIT / CC BY-SA 4.0. Final videos: © All Rights Reserved (never commit media; CI blocks it).

## Epistemic tags (the brand: never blur them)
- `[MATH]`: reproducible number; needs `verify_*.py` that runs in <5s.
- `[HISTORY]`: needs a primary source or peer-reviewed citation in `sources.md`.
- `[MYTH]`: sacred / narrative story, told with respect, never presented as physical evidence.
- `[LAB-ONLY]`: in-vitro / small-trial evidence, never medical advice.
- Status `AI-DRAFT` until a scholar PR merges, then `SCHOLAR-VERIFIED`. Reel 102 also carries `HUMAN-UNCHECKED`.
- If a fact can't be traced to a primary source, remove it or mark it unverified. Do not "fix" it from memory.

## Layout
- `catalog/topics_100.yaml`: source of truth for reels 001–100 (10 pillars × 10).
- `reels/<id>-<slug>/`: `meta.yaml`, `sources.md`, `verify_*.py`, `scripts/{en,hi-latn,hi}.md`, optional `post-kit.md`.
  Folder name MUST equal `<id>-<slug>` from the catalog. Reels 101+ live only in their `meta.yaml` (with `hooks`).
- `pipeline/build_site_index.py`: builds `docs/catalog.json`; `--check` fails on drift (CI runs it).
- `pipeline/scaffold_reels.py`, `pipeline/generate_scripts.py`: scaffolding/script generation.
- `docs/`: GitHub Pages Explorer (`index.html` + `catalog.json`), served from `main` `/docs`.
- `brand/instagram/`: profile photo, highlight covers, paste-ready profile text.
- `.github/workflows/verify-proofs.yml`: blocks media, checks the catalog, runs every proof.

## Commands
```bash
pip install pyyaml
python3 pipeline/build_site_index.py --check     # catalog in sync?
python3 pipeline/build_site_index.py             # rebuild docs/catalog.json
for f in reels/*/verify_*.py; do python3 "$f" > /dev/null || echo "FAIL $f"; done
```

## Exemplar reels (fully built)
| ID | Slug | Tag |
|---|---|---|
| 001 | aryabhata-year | [MATH] |
| 041 | mercury-ion-engine | [LAB-ONLY] (+ [MYTH] split) |
| 042 | pushpak-to-falcon9 | [MYTH] vs [MATH] |
| 101 | expanding-universe-tiktok | [MYTH] |
| 102 | vp-vnp-alien-math | [MATH] AI-DRAFT HUMAN-UNCHECKED |
| 103 | visvarupa-mcp | [HISTORY] |
(041/042 were once numbered 002/003. The catalog's 002/003 are precession and eclipse-math.)

## Known open items
- Reel 001: scholar must confirm the Aryabhatiya verse reference (365.25868 d = 1,577,917,500 days / 4,320,000 revolutions).
- Reel 102: primary sources verified against `anthropics/formal-math/vp-vnp` and `openai/math` on 7 Dec 2026.
  The "Riemann" comparison was removed as unverified. Don't reintroduce it without a primary source.
- Visvarupa MCP (`https://visvarupa.vercel.app/api/mcp`) is a source dependency. Attribute CC BY 4.0, don't vendor its data.

## Launch status (8 Dec 2026)
- [ ] Repo `Kai8karma/sanatan-science-revival` created + pushed (not yet created)
- [ ] Pages live at https://kai8karma.github.io/sanatan-science-revival/
- [ ] Instagram profile: link → Explorer, name → `Kai M | Proof Is Open`, archive AI-news grid
- [ ] Reel 001 recorded + posted (see `reels/001-aryabhata-year/post-kit.md`), 3 scholar DMs sent
- Day 1: Reels 041, 103, 102

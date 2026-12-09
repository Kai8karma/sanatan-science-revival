# LAUNCH TODAY — Day 0 (7 Dec 2026)
**Goal tonight: Repo live + Explorer live + Reel 001 recorded + Visvarupa connected.**
**Owner: Kai | Timebox: 2.5 hours | No perfection, ship proof.**

## 1. SHIP REPO (30 min) — Do first
```bash
cd sanatan-science-revival
git init
git add .
git commit -m "Day 0: 103-reel catalog + 6 exemplar proofs + Explorer"
git branch -M main
git remote add origin https://github.com/kai8karma/sanatan-science-revival.git
git push -u origin main
```
- GitHub > Settings > Pages > Source: Deploy from branch `main`, folder `/docs`
- Check: https://kai8karma.github.io/sanatan-science-revival/
- Add topics: sanskrit, proof, python, hinduism, open-source, mcp

## 2. CONNECT VISVARUPA (20 min) — Source layer
```bash
# In Claude Code / Cursor / Terminal
claude mcp add --transport http visvarupa https://visvarupa.vercel.app/api/mcp
# Test:
# > get_verse bg:11.13
# > search_canon "Aryabhata year"
```
- In each reel's meta.yaml, add: `visvarupa_id: "bg:11.13"` (example)
- Rule: Never copy Visvarupa data without CC BY 4.0 attribution. MCP = dependency, not vendored data.

## 3. RECORD REEL 001 (60 min) — Aryabhata Year [MATH]
Script is already in `reels/001-aryabhata-year/scripts/`
- EN version first, then Hinglish, then Hindi (same visuals)
- Visual: Screen record `python verify_aryabhata_year.py` output (3.34 min diff)
- Hook (0-5s): "Aryabhata calculated the year to 365.25868 days — in 499 CE, without a telescope."
- CTA (40-45s): "Tag [MATH]. Proof.py in link. Challenge it — PR, not comment."
- Caption: Link to GitHub reel folder + Explorer. Hashtags: #SanatanScience #ProofIsOpen

## 4. POST + SCHOLAR CALL (30 min)
- Post Reel 001 to Instagram / YouTube Shorts / X
- Pin comment: "Skeptics welcome — open a PR in the repo if you find an error. First merged scholar PR gets credit in README."
- DM 3 scholars / Sanskrit devs: Link + ask for 10-min review of Reel 001 sources.md
- Update README Media CV Ledger: Reel 001 = LIVE, Stars = 0, Scholar PRs = 0

## 5. TOMORROW (Day 1)
- Reel 041 Mercury Ion [LAB-ONLY] + [MYTH] split
- Reel 103 Visvarupa [HISTORY] — easiest viral: devs love MCP
- Reel 102 VP-VNP [MATH] — ride the Alien Math wave while hot
- Set up GitHub Sponsors draft (₹2,000 / scholar review bounty)

## DONE = CHECKLIST
- [x] Repo pushed, Pages live
- [x] Visvarupa MCP connected, test verse returned (`get_verse bg:11.13`)
- [ ] Reel 001 recorded + posted
- [ ] README updated with LIVE link
- [ ] 3 scholar DMs sent

## What NOT to do today
- Don't record 10 reels. Record 1 perfectly.
- Don't argue in comments. Reply: "Proof.py in link, open a PR."
- Don't claim [MYTH] as [HISTORY]. The tag IS the brand.

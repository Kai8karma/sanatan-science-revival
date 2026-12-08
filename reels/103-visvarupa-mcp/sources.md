# Sources — 103 Visvarupa MCP

## Inspired By
- Instagram Reel by @5aitec — DghjlMqyhyO — 4 Dec 2026. Fast-paced explainer, largely accurate. Meme-heavy but numbers check out.

## Primary
- GitHub: HimanshuMohanty-Git24/visvarupa — Code MIT, Data CC BY 4.0. Live: https://visvarupa.vercel.app
- Snapshot 28 Nov 2026 (commit 65ecc74): 138,214 verses · 5,544 entities · 171,627 cited connections · 361 cross-text hubs · 280 karma chains.
- MCP: `claude mcp add --transport http visvarupa https://visvarupa.vercel.app/api/mcp` — public, read-only, no API key. Six grounded tools: search_canon, get_verse, find_sutra_path, etc. + /llms.txt
- Creator: Himanshu Mohanty. Also built GitaVisva (701 verses, 20 commentaries).

## Nine Texts (verified)
1. Vedic Samhitas (4)
2. Principal Upanishads
3. Bhagavad Gita
4. Mahabharata
5. Valmiki Ramayana
6. Kashmir Shaivism (Trika)
7. Ashtavakra Gita
8. Devi Mahatmya
9. Patanjali Yoga Sutras

## What is TRUE in reel
- 138,214 verses + 171,627 cited links — TRUE per snapshot.
- Named after Krishna's cosmic form in Gita Ch.11 — TRUE. Gita 11.13 shown: "tatraikastam jagatkrtsnam pravibhaktamanekadha / apasyaddevadevasya sarire pandavastada" — "there, in one place, Arjuna saw the whole universe resting in the body of the God of gods." Translation matches.
- Abhinavagupta -> Hanuman path demo: 8 hops, 3 texts, ~20ms — plausible for graph BFS, presented as demo not as historical claim. Do NOT read it as "Abhinavagupta knew Hanuman" — it's a graph path via shared concepts/texts, not a historical meeting.
- 11 automated gates, shaky links under review — TRUE per project design. Every link must cite its verse.
- One command, no API key — TRUE.
- Karma chain demo: Bhisma rejection of Amba -> Shiva boon -> Shikhandi -> death — TRUE as narrative chain in Mahabharata, not as physics.

## What needs NUANCE / CORRECTION
- "Biggest knowledge graph of Indian scriptures" — marketing claim by creator, not independently audited. Treat as [HISTORY] claim about the repo, not a ranked fact. Size is verifiable (verse count), "biggest" is not.
- The "FIRST-EVER PREMIUM ENTERTAINMENT SERIES FULLY POWERED BY AI" clip in the reel is a different project/ad overlay, not Visvarupa. Do not attribute to Visvarupa.
- Graph link != proof of historical influence. A link means "these verses share a concept / cite each other / are grouped by editor". It does NOT prove Aryabhata influenced X or that a myth is history. That's exactly why sanatan-science-revival needs epistemic tags ON TOP of Visvarupa.
- Verse count depends on recension / edition. Different editions count verses differently (e.g., Gita 700 vs 701 with extra). 138,214 is snapshot-specific.

## Why this matters for sanatan-science-revival
- Your Explorer (docs/index.html) currently has 102 reels with hand-written hooks. Visvarupa is the source layer you were missing: instead of hand-typing Sanskrit, query `get_verse(bg:11.13)` and you get Devanagari + IAST + English, citable.
- Integration idea: In pipeline/build_site_index.py, add optional `visvarupa_source` field. For each reel, store `visvarupa_id` e.g. bg:2.47, bg:11.13. Then proof.py can print "Source verified via Visvarupa: verse exists, link count = N".
- Do NOT copy Visvarupa data into your repo without CC BY 4.0 attribution. Keep it as MCP dependency, not vendored data.

## What would falsify?
- If MCP returns no verse for bg:11.13, or verse text mismatches critical edition, or link counts drop on rerun without explanation.
- If 11 gates are not actually enforced in code (check repo / gates folder).

## Epistemic Note
Tag: [HISTORY] for the repo existing + numbers (verifiable via GitHub). [MYTH] for the content inside verses — Visvarupa stores mythic narratives faithfully, it does not prove them as history. The graph is a map of texts, not a map of physical reality.

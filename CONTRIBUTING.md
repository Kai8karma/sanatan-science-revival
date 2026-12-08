# Contributing — Scholar & Dev PR Workflow
1. Pick a reel in `catalog/topics_100.yaml` with status `draft`.
2. Fork, create branch `verify/<reel-id>-<slug>`.
3. Add/ fix `verify_*.py` — must run with `python verify_*.py` and print PASS/FAIL + numbers.
4. Add primary sources to `sources.md` with full citation, page/verse, translation, and link. No secondary blog-only sources for [HISTORY].
5. Update `meta.yaml` verification from `AI-DRAFT` to `SCHOLAR-VERIFIED` only with reviewer approval + credentials in PR.
6. For [MYTH] reels: do not upgrade myth to history without new primary evidence. Downgrade hype, don't inflate it.
7. Run `python pipeline/build_site_index.py` before PR.
8. PR template must include: claim, tag justification, what would falsify it.

## What We Reject
- Claims without runnable proof or primary source.
- Medical claims implying treatment. Use [LAB-ONLY] + disclaimer.
- Nationalist hype: "India invented everything" is not a tag. Each claim stands alone.

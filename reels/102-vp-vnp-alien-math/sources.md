# Sources — 102 VP != VNP Alien Math

## Inspired By
- Instagram Reel by @aden_gomes — DgHGMRAJpwE — 23 Nov 2026, Day 5 Alien Mathematics, Case #074. Creator's framing is largely accurate and includes the honest caveats.

## Primary (checked against the repos on 7 Dec 2026)
- Anthropic: https://github.com/anthropics/formal-math/tree/main/vp-vnp — `paper.pdf` ("VP ≠ VNP over every field", by Claude (Anthropic)) + Lean 4 formalization. Counted in a clone: 324 `.lean` files, 72,932 lines, `Statement.lean` = 98 lines. README: CI re-checks with Comparator and the independent `nanoda` kernel.
- OpenAI: https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026 — separate preprint, border arithmetic circuit lower bound exp(Ω((log n)^{5/4})) for an explicit VNP family over every field; Lean proof at `lean/OAI/Computability/VPVNP/ClassSeparation.lean`. Its README says Nov 24 preprints subsume it.
- Anthropic formal-math GitHub repo, vp-vnp/ — Paper: "VP != VNP over every field", author: Claude (Anthropic), 70 pages. Lean 4 formalization: 324 files, 72,932 lines. Posted 23 Nov 2026, 20:04 UTC commit, merged 21:43 UTC.
- README verbatim (paraphrased): "Result discovered by internal research Claude model. Both paper and Lean formalization written by AI models, no human mathematician has checked the proof." + "This does not settle P vs NP."
- README Lean caveat: "Lean checks the proofs, but no machine checks that this file says what is claimed." Statement.lean states the claim, imports only Mathlib. Appendix Q lists Lean counterparts.

## Secondary / Independent Reporting
- Datacamp, Notebookcheck, CASRAI, ExplainX — all confirm: 324 files, 72,932 lines, no human checked, quasipolynomial lower bound m^{c (log m)^{1/3}} gates for m x m permanent (char !=2) and Hamiltonian cycle polynomial.
- OpenAI also posted a separate VP != VNP preprint + Lean proof the same day, 23 Nov 2026 (see Primary) — increases scrutiny, not decreases it.
- REMOVED (unverified): an earlier draft contrasted this with a "Riemann" formalization (20 Nov 2026, ~17M lines, Lean FRO + Mathlib endorsement). Not confirmed. The nearest artifact in anthropics/formal-math is `zeta23/` — Alpöge & Furman, "More than two thirds of the zeta zeros are simple and on the critical line" (326 Lean files). That is NOT a proof of the Riemann Hypothesis. Do not use this contrast unless a primary source is added.

## What is TRUE in reel
- 72,932 lines, 324 Lean files, sole author Claude, no human wrote/checked — TRUE per README.
- VP vs VNP = algebraic version of P vs NP, posed by Leslie Valiant 1979, 47 years old — TRUE.
- P vs NP = easy to check, hard to solve (Sudoku analogy) — good simplification.
- Lean kernel + second checker passed — TRUE that Lean checked steps; second checker is independent rerun / Nanoda kernel.
- Does NOT settle P vs NP — TRUE, Anthropic says so explicitly.

## What needs CORRECTION / NUANCE
- "Proved?" -> NOT YET. Correct tag is [MATH] + AI-DRAFT + HUMAN-UNCHECKED. Machine-checked steps != human-verified theorem.
- The crucial gap: Lean confirms EVERY STEP is valid, but nobody (human or machine) has confirmed the Lean STATEMENT is the RIGHT staircase — i.e., that formal statement = informal VP != VNP claim. Creator explains this well, keep it.
- Timeline "+3 hours after my post" is anecdote, not causation. Anthropic did not time release to creator's post. Do not imply causation.
- "Alien Mathematics" is branding, not a field. The math is human mathematics, just at machine scale.

## What would falsify / settle?
- Human mathematician audit finds: (a) Lean statement mismatch, (b) hidden axiom / sorry, (c) error in Appendix Q mapping. Any one kills the claim.
- Conversely, independent human review + Lean FRO / Mathlib-style confirmation that statement matches claim would upgrade to SCHOLAR-VERIFIED.

## Epistemic Note
This is the perfect example for sanatan-science-revival: Proof Is Open. The repo is public, anyone can rerun Lean. But open != understood. 72k lines is not a proof humans can read — it's a proof machines can check, humans must still audit the statement.

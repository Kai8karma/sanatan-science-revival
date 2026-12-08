# Reel 001 — Aryabhata's Year [MATH]: one-take kit

## Shot list (screen record + voice, ~35s)
| Time | On screen | Voice (EN) |
|---|---|---|
| 0–4s | Big text: **365.25868 days** · small: *Aryabhata, 499 CE* | "In 499 CE, Aryabhata measured the year at 365.25868 days. No telescope." |
| 4–14s | Text: **365 d 6 h 12 m 30 s** → **= 365.25868** | "His Aryabhatiya gives 365 days, 6 hours, 12 minutes, 30 seconds." |
| 14–26s | Terminal: `python verify_aryabhata_year.py`, output highlighted on **3.34 minutes** | "Modern sidereal year: 365.25636 days. I ran the numbers in Python. He's off by about 3 minutes and 20 seconds." |
| 26–31s | Tag card: **[MATH] · AI-DRAFT** | "That's [MATH]: a number you can re-run yourself. It doesn't prove telescopes or modern physics. Just careful astronomy." |
| 31–35s | Explorer URL + "Find an error? Open a PR." | "Proof's in the bio. Think I'm wrong? Don't comment. Open a PR." |

Tip: before recording, run the script once so the terminal output is already on screen. Then record and run it again on camera.

## Caption (EN first, Hinglish second)
```
Aryabhata, 499 CE: the year is 365 days, 6 hours, 12 minutes, 30 seconds.
Modern sidereal year: 365.25636 days.
Difference: ~3.3 minutes. No telescope.

Tag: [MATH] — you can re-run this yourself.
What it is NOT: proof of telescopes, aliens or modern physics. Just careful observation + arithmetic.

Proof (Python, 5 seconds) + sources → link in bio
Status: AI-DRAFT until a scholar reviews it.
Find an error? Open a PR, credit goes to you in the README.

—
Aryabhata ne 499 CE me saal ko 365.25868 din bataya. Aaj ka value 365.25636. Fark sirf ~3.3 minute.
Proof.py bio link me hai. Galti mile toh PR kholo, comment nahi.

#SanatanScience #Aryabhata #ProofIsOpen #IndianAstronomy #Python
```
(Instagram now allows max 5 hashtags. Use the same caption on FB, YT Shorts, X and Threads.)

## Pinned comment
```
Skeptics welcome 🙏 Every number here comes from proof.py: link in bio → reels/001-aryabhata-year.
Found an error in the source or the math? Open a PR. The first merged scholar PR gets credited in the README.
```

## Stock replies
- "Fake / propaganda" → "Fair to check. proof.py + sources in bio. If a number's wrong, open a PR and I'll credit you."
- "Greeks / others did it too" → "Good point. Hipparchus and others got close too. This reel is about one number, not 'who was first.'"
- "So he had telescopes?" → "No, and the reel says so. [MATH] covers the number, nothing more."

## Scholar DMs (send to 3 people: Sanskrit / history-of-astronomy / Indic-computing)
**1. Sanskrit scholar / Indologist**
```
Namaste [Name], I run a small open-source project that checks claims about Indian science with Python and primary sources, and tags each one [MATH]/[HISTORY]/[MYTH]/[LAB-ONLY].
My first reel is about Aryabhata's year length (365d 6h 12m 30s). Could you spare 10 minutes to check the verse citation and translation in sources.md?
https://github.com/kai8karma/sanatan-science-revival/tree/main/reels/001-aryabhata-year
If you're happy with it, you'd be credited as the first scholar reviewer. If it's wrong, I'd love to know where.
```
**2. History of astronomy / math**
```
Hi [Name], quick, specific ask. I compare Aryabhata's sidereal year (365.25868 d) with the modern 365.25636 d in a 20-line Python script, and explain how the number follows from the Aryabhatiya's yuga figures (1,577,917,500 days / 4,320,000 revolutions).
Is that the right reading, and is "sidereal" the right comparison? 10-minute review: [repo link]
Corrections go in by PR, with credit.
```
**3. Indic-computing / open-source dev**
```
Hey [Name], I'm building "proof is open" reels: every claim about ancient Indian science ships with a runnable verify_*.py, citations and an honesty tag, with CI on every PR. Repo: [link]
I'd love your eyes on the structure (catalog → Explorer → CI). A star or one issue would help a lot at Day 0.
```

## Before you post: one source fix
`sources.md` cites the year-length verse as "Kalakriya pada, verse 2". Most references derive 365.25868 from the
Gitikapada yuga counts: 1,577,917,500 civil days ÷ 4,320,000 solar revolutions = 365.258681 days
(I checked the arithmetic: it gives the same 3.34-minute gap). The verse number is for your scholar
reviewer to confirm. Until then, the on-screen text should say "Aryabhatiya", not a verse number.

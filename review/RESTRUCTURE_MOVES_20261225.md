# MOVES: CollapsingNorms (The Order of Collapsing Norms)

Word count: 11,746 -> 12,084 (+2.9%). File layout unchanged; tools/build.py updated (metadata only).

## Metadata change (Draft2Digital needs the same change)
- Author in tools/build.py: "CoCivium (written with AI help)" -> "rick Ballard, CoSteward the least, CoCivium".

## New order
Foreword | Before you start | 1-20 (one chapter per norm) | What we can still do together | If this book gave you something | Appendix A. Summary table | B. Sources | C. How this book was made

## Moves and heading changes
- The book was one level-1 heading, so the TOC showed a single entry. Each norm ("### N. …") is now a level-1 chapter; "Before you start" and "What we can still do together" are now level-1 too.
- Removed headings: "# The Order of Collapsing Norms" and "## Before the Crash We Can Still Avoid" (these repeat the title and subtitle, which come from the metadata) and "## The entries" (empty divider, replaced by the line "The twenty entries follow, in order.").
- Edition note -> Foreword (+ "Licensed CC BY-SA 4.0", taken from the existing licence paragraph) + Credits. Foreword: 215 words.
- "Before you start": the opening stays; the **Method** paragraph -> Appendix A, with a one-line pointer.
- Summary table (22 rows) -> Appendix A, with the Method paragraph. Sources -> Appendix B. How this book was made -> Appendix C (+ Credits and thanks).

## Cross-reference and continuity fixes
- Edition note: "at the back" -> "in Appendix C". "Steward. rick Ballard, co-steward of CoCivium" -> "rick Ballard, CoSteward the least, CoCivium". The norm and entry numbers are unchanged, so every "norm N" and "entry N" reference still resolves.

## Attribution (all four books)
- Foreword "Credits" section, the "How this book was made" appendix and the closing page ("If this book gave you something") now carry: "rick Ballard, CoSteward the least, CoCivium" and "All CoCivium fronts: github.com/CoCivium."
- Foreword and "How this book was made" thank Claude, ChatGPT, Gemini, Meta AI and other frontier models; open-source models and their communities; FU (Ficus Unbound, CoCivium's proto-IA); state "No single AI is ever the sole author" and leave the credit open; include "We owe it all to all"; thank the millions of past contributors (26.5+ years of R&D) and those still to come (models not yet made, people not yet reviewing or contributing, all beings who may wish to influence or change the work). No specific contributions invented; existing named credits kept word for word; no new personal names or email addresses; contact stays the existing image.

## Verification (scripted: restructure/_scripts/verify.py)
- Headings: none lost except as listed; code blocks: none lost; every Appendix/Chapter/Part/Article/entry cross-reference resolves; no "Preface", "at the back" or "next page" pointers left.
- Test build with cover/, tools/ and the new manuscript passes; EPUB nav reads Foreword, chapters, closing page, appendices.

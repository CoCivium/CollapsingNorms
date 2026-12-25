# REVIEW_G1: CollapsingNorms glossary pass

Reviewer: independent cold review, 25 December 2026.

**Majors: 0.**

## Findings
- Coverage: complete (CoCivium, CoSteward, CoVerse(s) in a title, FU, IA, Synth in a title).
- Definitions match; IA = Intelligent Alien. No invented claims.
- First-use note: one IA clause in Credits. Accurate and short.
- Privacy: clean. Diff: Credits clause and the new Appendix D only.
- Build: OK. Nav ends Appendix A to D; render OK.

## Method
- Pre-glossary state rebuilt as src/<Repo> overlaid with restructure/<Repo> (CognocartaConsenti: the three files the restructure renamed were dropped). Full diff against the merged copy; gloss and gloss_out compared byte for byte.
- Coverage by script: every atlas term and variant (coterm_atlas_r0.json, terms + long_tail), every Co[A-Z] coinage and every "+" coinage in the reader-facing text (glossary excluded, URLs excluded), checked against the glossary entries; companion terms also checked case-insensitively and read in context.
- Definitions read against the book's own uses and the atlas; steward-settled meanings checked (IA = Intelligent Alien; OE; CoLaws never "laws").
- Privacy: added text scanned for emails and two-word proper names.
- Build: tools/build.py, then pandoc with the workflow flags plus kit cobook.css and cobook.lua; nav read and every nav link resolved; glossary page rendered with kit/render.py.

## After reading GLOSS_CHANGES.md
- Its account matches what was found here. No new issues.

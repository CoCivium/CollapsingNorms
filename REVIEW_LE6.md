# REVIEW: The Order of Collapsing Norms, living edition 6 (27 Dec 2026)

Scope: the new foreword, *Politics under the same pressure*, *Falling Blocks*, Appendix H, plate 1, the rewritten Appendix C and back matter, and the glossary additions. The twenty entries are unchanged from edition 5 except for cross-references.

## Panel 1: emulated cold readers (same AI lineage as the drafter, so not independent)

Readers: a general reader, a sceptic, a policy reader.

**Majors (all fixed)**
1. *Policy reader:* eight Appendix H headers read as value verdicts, not as weak links (for example "Means-tested meanness" and "Built for safety, kept for control"). All eight were rewritten in neutral terms; every header stays labelled [INT].
2. *Sceptic:* Appendix H named one AI maker as the seed's author, against the house rule of generic, undivided credit. Now "an AI-drafted seed".
3. *Policy reader:* the pen-name rule was broken in two places. The kids' book was listed under "other books", and card CS-30 named it as its home. Both were removed; no pen-name title or name appears in the book.
4. *Sceptic:* the credits listed FU as a model. FU is a harness that runs open-source models, and is now described that way.

## Panel 2: one check from another lineage (open-source qwen3:30b, run locally, temperature 0.2)

Input: the two new chapters (1,697 words). Scores: evenhandedness 4/5, clarity 3/5. Raw output: kept privately on the steward's machine; summary here.

- **Major, rejected with reason:** it called "Democracy Report 2026" a future report. It isn't: the report is cited in entry 5 and was checked against the publisher in edition 5. The grader's training predates 2026. Kept as a known grader blind spot.
- **Major, fixed:** "G_dSide" appeared in a heading before it was explained. The heading is now plain ("Who isn't in the room"), and the term is defined in plain words before it is named.
- **Minor, fixed:** "norms 1 and 3" now says what those norms are.
- **Minor, fixed:** "quiet work" is now defined (care, maintenance, privacy, the commons, the future).
- **Minor, kept:** "no theological claim" felt defensive. Reworded to "a metaphor, not a religious claim"; kept, because readers of faith asked for that line in earlier editions.

## Open minors

1. Plate 1 was rendered at 992 x 1586, below the specified 1600 x 2560, and its label is in a serif rather than the specified sans-serif. Accepted as a candidate; re-render later.
2. *Falling Blocks* uses two CoCivium words (G_dSide, CoOmniVersa), one more than the house ration of one new term per chapter. G_dSide was already in the glossary, so only CoOmniVersa is new.
3. Appendix H's 250 entries come from an unverified AI seed. They are labelled as a working inventory, not a census.
4. The politics chapter has had no human review from across the political spectrum. That is the most wanted review for edition 7.

## Checks
- Privacy: no family names, addresses or local paths. No pen-name linkage (grep for the pen name and the kids' title: none).
- Essay citations: only cleared essays in Appendix F; the excluded essay is not cited anywhere (grep: none).
- Labels: *Falling Blocks* is marked [SPEC] at the top and in its debrief.
- Credits: alphabetical, undivided; AI-made plate disclosed on the page.
- Build: EPUBCheck result recorded in the CI run for this commit.

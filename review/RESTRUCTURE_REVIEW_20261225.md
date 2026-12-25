# REVIEW S1: The Order of Collapsing Norms (cold independent editor, 25 Dec 2026)

**Critical: 0. Major: 0. Minor: 3.** Verdict: **SHIP**.

## Checks
- (a) Integrity, by script: the 20 entries are verbatim (only heading level changed ### -> #, numbers and titles unchanged). The summary table and the Method paragraph moved intact to Appendix A, and the sources to Appendix B. The rest of the "How this book was made" text is verbatim. Additions: the Foreword credit, a pointer to Appendix A, a one-line bridge, and the licence in the edition note (matches the CC BY-SA 4.0 statement in How this book was made). Nothing lost.
- (b) Continuity: Before you start -> entries 1–20 -> What we can still do together. "Look back at the list" still makes sense, and the entry cross-numbers (norm 3, norm 5…) are stable.
- (c) CoTerms: only CoCivium and CoSteward, both glossed in Credits.
- (d) Cross-references: Appendix A/C pointers resolve. "above"/"below" uses are local to each entry.
- (e) The edition note ("read and edited by its human steward, and checked by AI reviewers") matches Appendix C: self-checks plus a separate AI editor, and no human expert yet. Honest.
- (f) No emails (contact image), no private persons. The entries keep their balanced "other risk" lines.
- (g) Build (`--toc --toc-depth=1 --split-level=2`): clean. Nav lists all 20 entries plus Appendix A–C. Rendered the Foreword and Appendix A.

## Minor findings
1. The summary table in Appendix A is wider than a phone screen: the Confidence column is clipped in the render. This was already so in src. Consider splitting it into two narrower tables, or into a list.
2. build.py still says author "CoCivium (written with AI help)". Consider the steward's form for consistency with the other books (the Foreword already has it).
3. The Method note (dates are judgement, entry 12 out of sequence) now sits in Appendix A. Entry 12 itself explains its dates, so no reader is misled.

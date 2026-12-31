Majors: 3. Minors: 5.

# REVIEW: The Order of Collapsing Norms, living edition 5 (W38, 26 Dec 2026)

Cold self-review by the drafting Claude session, re-reading the whole diff against base before writing this file. It is not an independent review. All three majors are fixed in this overlay.

## Majors (fixed)
1. **Assumptions read as facts.** Splitting the long "norm" sentence in *Before you start* first produced flat statements ("A photo is proof."), which a reader could take as the book's claims. Now: "We assume that a photo is proof…".
2. **False credit for the new edition.** The base Foreword and Appendix C said the steward had read "every edition, this draft included". Carried into edition 5, that would claim a reading that has not happened yet. Now: read every edition up to edition 4; edition 5 goes to him before release.
3. **Overclaim about sources.** Appendix B's new skip line said every source has a live and an archive link; two CoCivium entries give only a repository path. Now: "Every web link here is followed by an archive link."

## Minors (open)
1. The two CoCivium entries in Appendix B still have repository paths, not full links, so no archive link was added.
2. Substack titles in Appendix F come from the R0 harvest, where many titles were reconstructed; check them against the live pages.
3. Appendix G's verse keeps the source's line breaks inside italics, so the CoCivium verse filter does not set it as stanzas (no indent, but no orphan-word glue either). Left as is to keep the text verbatim.
4. WP05 has no public link yet; Appendix F says so. Add the link when the paper is posted.
5. Two main-text sentences remain over 35 words (an IPCC quotation in entry 4, and entry 14's "Knocks over next" list).

## Checks
- Club of Rome abstract: Appendix G contains the source file byte for byte (title demoted from # to ##); checked by script.
- Labels: the two new [HYP]s in *How authority falls* each have a falsifier and a review date (end of 2031); WP05 is described as an unreviewed draft 0.1.
- Living sources: only CITE and CITE-WITH-UPDATE entries used; each CITE-WITH-UPDATE entry says what is being updated. No DO-NOT-CITE post used.
- Privacy: no private names (public authors only), no family, no local paths. A. Zoic does not appear. The abstract names the steward's company, kept as part of the verbatim document.
- Readability (main chapters: Before you start, entries 1–20, How authority falls, What we can still do together): before avg 14.8 words, 5.3% over 35 (34 of 644); after avg 13.9, 0.3% (2 of 736).
- Build: tools/build.py, then pandoc with the workflow flags (--toc --toc-depth=1 --split-level=2) plus tools/cobook.css and tools/cobook.lua. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings, 0 infos. Nav opens with Reading paths, then Foreword.

## 30 December 2026: last read before release

Three open-source models from three makers (qwen3:14b, gemma3:12b, phi4:14b) each read the whole book in sections and answered "sound" or "fault", quoting the words. They flagged nearly every section, mostly because they took a chapter's title for a claim, a poem for an argument, or a hidden egg for a misprint. Every flag was read; those naming a number or a contradiction were checked against the text. None was a real fault. A useful result about the method: small models asked to find faults will find them.

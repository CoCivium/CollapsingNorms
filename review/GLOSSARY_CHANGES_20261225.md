# GLOSS_CHANGES: CollapsingNorms

CoTerm glossary pass. Sources: src/CollapsingNorms overlaid with restructure/CollapsingNorms (restructure wins).

**CoTerms used in the reader-facing text: 6.** CoCivium, CoSteward, CoVerse, FU, IA, Synth.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of IA: added parenthetical plain twin "(IA: Intelligent Alien, a mind not shaped like a human one)" after "proto-IA".
2. `manuscript/BOOK.md`: New last appendix "Appendix D. CoTerms in this book" (6 terms) appended after Appendix C.

## First-use check: no edit needed or possible

- Not edited, glossary only: Synth and CoVerse appear only in book titles in the closing page.

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix D. CoTerms in this book); last entries: Appendix B. Sources | Appendix C. How this book was made | Appendix D. CoTerms in this book.
- Register line present: yes.

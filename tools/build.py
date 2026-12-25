import pathlib
meta = """---
title: "The Order of Collapsing Norms"
subtitle: "Before the Crash We Can Still Avoid"
author: "rick Ballard, CoSteward the least, CoCivium"
lang: en-CA
rights: "Free living edition. Source and history: github.com/CoCivium/CollapsingNorms"
cover-image: cover/cover.jpg
---

"""
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(meta + body, encoding="utf-8")
print("ok")

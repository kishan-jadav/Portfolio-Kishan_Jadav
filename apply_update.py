#!/usr/bin/env python3
"""Usage: python apply_update.py index.html
Patches your portfolio with the pinned projects showcase.
Needs projects-update.txt next to this script. Writes index.updated.html and index.backup.html."""
import re, sys, shutil, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
here = pathlib.Path(__file__).parent
txt = (here / "projects-update.txt").read_text(encoding="utf-8")
html = src.read_text(encoding="utf-8")

if "pj-track" in html:
    sys.exit("Already patched.")

pat = r'#{20,}\n# STEP (\d):[^\n]*\n(?:#[^\n]*\n)*#{20,}\n(.*?)(?=\n#{20,}\n# STEP|\Z)'
steps = {m.group(1): m.group(2).strip("\n") for m in re.finditer(pat, txt, re.S)}
assert set(steps) == {"1", "2", "3"}, "could not parse projects-update.txt"

i = html.rfind("</style>")
assert i != -1, "no </style> found"
html = html[:i] + steps["1"] + "\n" + html[i:]

html, n = re.subn(r'<section id="projects">.*?</section>', lambda m: steps["2"], html, count=1, flags=re.S)
assert n == 1, "projects section not found"

j = html.rfind("</body>")
assert j != -1, "no </body> found"
html = html[:j] + steps["3"] + "\n" + html[j:]

shutil.copy(src, src.with_name("index.backup.html"))
out = src.with_name("index.updated.html")
out.write_text(html, encoding="utf-8")
print("Done ->", out)

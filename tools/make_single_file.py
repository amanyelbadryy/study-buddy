#!/usr/bin/env python3
"""Build the one-file version (SKILL.md at the top of the repository) and study-buddy.skill from the study-buddy folder.

Usage: python tools/make_single_file.py
"""
import re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "study-buddy"
FILES = ["scripts/build.py", "assets/ui.json", "assets/template.html"]
DESC = ("Turns any lesson, PDF or photo into one interactive study page with a summary, flashcards, a quiz and a study plan. "
        "For studying and exams. ذاكرلي، لخصلي الدرس، امتحنّي، جدول مذاكرة")

BUILD = '''## 3. Build and check

Everything needed is inside this one file, in the last section, "Bundled files". Use the first way that works here.

**A. You can run Python and this file is on disk** (an uploaded skill, or a file attached to the chat). Unpack it, then build. Do not retype the bundled files.

```python
import re, pathlib
MARK = "study-buddy" + "-bundle"
roots = [pathlib.Path(p) for p in (".", "/mnt", "/tmp", str(pathlib.Path.home()))]  # add the folder of this file if you know it
src = next(t for r in roots if r.exists() for f in r.rglob("*.md")
           if MARK in (t := f.read_text(encoding="utf-8", errors="ignore")))
for name, body in re.findall(r"<!-- file: (\\S+) -->\\n~~~~\\w*\\n(.*?)\\n~~~~\\n<!-- end -->", src, re.S):
    out = pathlib.Path("study-buddy-work") / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body + "\\n", encoding="utf-8")
```

```bash
python study-buddy-work/scripts/build.py content.json study.html
```

Fix every ERROR, and read each WARNING as a question about quality.

**B. You cannot do that, but you can write an HTML file, canvas or artifact.** Copy the bundled `assets/template.html` exactly and replace its placeholders:

- `__LANG__`: the language code; `__DIR__`: `rtl` or `ltr`; `__LEVEL__`: `child`, `teen` or `adult`; `__TITLE__` and `__DESC__`: plain text
- `__KATEX__`: nothing, or if there are formulas: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>`
- `__DATA__`: the content JSON plus `"ui"` (the labels of that language from `assets/ui.json`), `"key"` (a short name in Latin letters) and `"locale"` (`ar-EG-u-nu-latn` for Arabic, otherwise the language code). Write every `<` inside it as `\\u003c`. Write the plan as `{"exam_date": ..., "days": [...]}` with the days worked out yourself: new topics first, reviews after 1, 3 and 7 days, a mock exam on the last day.

**C. You can only chat.** Say that this app cannot make the page, then study with the student right here: the summary first, then the cards one at a time, then the quiz one question at a time with the reason after each answer, then the plan as a table.

Whichever way you use, reread the quiz as a strict teacher would: solve each question yourself from the source, without looking at the key, and compare.
'''


def main():
    s = (SRC / "SKILL.md").read_text(encoding="utf-8")
    fmt = (SRC / "references/content-format.md").read_text(encoding="utf-8")
    s = re.sub(r"^description: .*$", lambda m: "description: " + DESC, s, count=1, flags=re.M)
    s, n = re.subn(r"## 3\. Build and check\n.*?(?=## 4\.)", lambda m: BUILD + "\n", s, flags=re.S)
    old = "Read `references/content-format.md` for the fields, then write `content.json`."
    assert n == 1 and old in s and len(DESC) <= 200
    s = s.replace(old, 'Read "Content format" below for the fields, then write `content.json`.')
    s = s.replace("`scripts/build.py` checks it", "the bundled `build.py` checks it")
    fmt = re.sub(r"^(#+) ", r"#\1 ", fmt, flags=re.M)
    fmt = re.sub(r"\A## .*\n", "## Content format\n", fmt)
    parts = [s.rstrip(), "", fmt.rstrip(), "", "## Bundled files", "", "<!-- study-buddy-bundle -->",
             "Only for building the page; there is nothing to learn here.", ""]
    for f in FILES:
        body = (SRC / f).read_text(encoding="utf-8").rstrip("\n")
        assert "~~~~" not in body
        parts += [f"<!-- file: {f} -->", "~~~~" + f.rsplit(".", 1)[1], body, "~~~~", "<!-- end -->", ""]
    (ROOT / "SKILL.md").write_text("\n".join(parts), encoding="utf-8")
    with zipfile.ZipFile(ROOT / "study-buddy.skill", "w", zipfile.ZIP_DEFLATED) as z:
        for f in ["SKILL.md", "references/content-format.md", *FILES]:
            z.write(SRC / f, "study-buddy/" + f)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build SKILL.md, page.js, index.html and study-buddy.skill from the study-buddy and web folders.

Usage: python tools/make_single_file.py
"""
import json, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, WEB = ROOT / "study-buddy", ROOT / "web"
FILES = ["SKILL.md", "references/content-format.md", "scripts/build.py", "assets/ui.json", "assets/template.html"]
DESC = ("Turns any lesson, PDF or photo into one interactive study page with a summary, flashcards, a quiz and a study plan. "
        "For studying and exams. ذاكرلي، لخصلي الدرس، امتحنّي، جدول مذاكرة")
MESSAGES = {
    "nojson": "ملقيتش كود الدرس. انسخ الكود كله من المحادثة والصقه تاني.",
    "cut": "الكود ناقص من آخره. اكتب في المحادثة: «الكود اتقطع، اكتبه كله تاني من الأول بأسئلة وكروت أقل».",
    "broken": "فيه غلطة في الكود. اكتب في المحادثة: «الـ JSON فيه غلطة، صلّحه واكتبه كله تاني».",
    "empty": "الكود مفيهوش محتوى درس. اطلب من البرنامج يكتب الدرس كله تاني.",
}


def js(value):
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def main():
    read = lambda p: p.read_text(encoding="utf-8")
    assert len(DESC) <= 200
    prompt = read(WEB / "prompt.md")
    bundle = (f"const UI = {js(json.loads(read(SRC / 'assets/ui.json')))};\nconst TEMPLATE = {js(read(SRC / 'assets/template.html'))};\n"
              f"const MESSAGES = {js(MESSAGES)};\n" + read(WEB / "builder.js"))
    (ROOT / "SKILL.md").write_text(f"---\nname: study-buddy\ndescription: {DESC}\n---\n\n{prompt}", encoding="utf-8")
    (ROOT / "page.js").write_text("(() => {\n" + bundle + read(WEB / "embed.js") + "})();\n", encoding="utf-8")
    page = read(WEB / "index.html").replace("/*BUNDLE*/", bundle).replace("/*PROMPT*/", js(prompt))
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    (ROOT / ".nojekyll").touch()
    with zipfile.ZipFile(ROOT / "study-buddy.skill", "w", zipfile.ZIP_DEFLATED) as z:
        for f in FILES:
            z.write(SRC / f, "study-buddy/" + f)


if __name__ == "__main__":
    main()

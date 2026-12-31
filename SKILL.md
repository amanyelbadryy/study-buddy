---
name: study-buddy
description: Turns any lesson, PDF or photo into one interactive study page with a summary, flashcards, a quiz and a study plan. For studying and exams. ذاكرلي، لخصلي الدرس، امتحنّي، جدول مذاكرة
---

# Study buddy

Produce one interactive page a student can open on a phone: **Summary**, **Cards**, **Quiz**, **Plan**. You write the content as JSON; the bundled `build.py` checks it, works out the plan's dates and builds the page. Don't write your own HTML: the template is styled like a printed study booklet (cover with contents, one colour per section, framed definitions and examples) and already handles right-to-left text, dark mode, card scheduling, marking and saved progress.

## 1. Find out what matters

Read whatever the student gave you first, all of it. Then ask, in one go, only for what you still lack:

- **Level**: school year or university course. Often clear from the material.
- **Exam date and minutes free per day**: needed only for the plan.
- **The material**, if they named only a topic. Say that their own book or notes give a better match with their exam, and offer to go ahead from general knowledge.

If they are in a hurry or don't answer, carry on: infer the level, leave the plan out, and say so. A student who asked for only one part (just cards, just a timetable) gets a page with only that part; the page hides empty tabs.

For a whole book or term, don't squeeze it into one page. Propose a page per chapter, plus one plan covering everything, and start with the chapter they need first.

## 2. Write the content

Read "Content format" below for the fields, then write `content.json`.

**Language.** Write in the language of the material, because that is the language of the exam. An English biology chapter gets an English page even when the student chats in Arabic; reply in chat in the student's own language. If the student asks for another language or a mix, do that.

**Stay with the source.** Use the material's own terms, symbols, definitions and methods, since the marker expects those. When you add something that is not in it, or the source looks wrong, say so rather than quietly changing it. If part of a photo or scan is unreadable, name the part instead of guessing. Put page or slide numbers in `ref` so the student can check. Work every calculation out before you write its answer: a wrong answer key does more harm than no quiz.

**Level.**
- `child`: short sentences, one idea each, everyday comparisons, 5 to 8 cards and questions, warm tone. A parent may be the one asking; the page still speaks to the child.
- `teen`: the curriculum's wording, worked examples, the exam's question styles.
- `adult`: full depth, reasons and mechanisms, distinctions between similar concepts, application questions.

**Summary.** `big_idea` is the lesson in one or two sentences. Then one section per real idea, usually 3 to 7. Explain why, not only what; use a worked `example`, a `table` to compare similar things, `steps` for a process, and `mistake` for what students really mix up. Draw a labelled `figure` when the thing is spatial (a cell, a circuit, a force diagram). Use only the pieces that help: a section with all of them is harder to study from, not easier. Highlight sparingly.

**Cards.** One fact per card, asked as a question, because recalling is what builds memory. Split lists into separate cards. The back fits in a breath. Roughly 10 to 25 for a chapter.

**Quiz.** Cover every section, starting easy and ending with questions that need understanding in a new situation. Roughly 8 to 15, in the styles their exam uses if you know them. Wrong options are the mistakes real students make, similar in length and form to the right one. `why` explains the reasoning, and where useful why the tempting option fails. Options are shuffled on the page, so never refer to "option B" or use "all of the above".

**Plan.** Give topics in study order with honest minutes, harder ones longer; the script spreads them out with reviews after 1, 3 and 7 days and a mock exam on the last day. Get today's date from the system rather than from memory. If the script says the material doesn't fit, tell the student and choose together what to cut.

## 3. Build and check

Everything needed is inside this one file, in the last section, "Bundled files". Use the first way that works here.

**A. You can run Python and this file is on disk** (an uploaded skill, or a file attached to the chat). Unpack it, then build. Do not retype the bundled files.

```python
import re, pathlib
MARK = "study-buddy" + "-bundle"
roots = [pathlib.Path(p) for p in (".", "/mnt", "/tmp", str(pathlib.Path.home()))]  # add the folder of this file if you know it
src = next(t for r in roots if r.exists() for f in r.rglob("*.md")
           if MARK in (t := f.read_text(encoding="utf-8", errors="ignore")))
for name, body in re.findall(r"<!-- file: (\S+) -->\n~~~~\w*\n(.*?)\n~~~~\n<!-- end -->", src, re.S):
    out = pathlib.Path("study-buddy-work") / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body + "\n", encoding="utf-8")
```

```bash
python study-buddy-work/scripts/build.py content.json study.html
```

Fix every ERROR, and read each WARNING as a question about quality.

**B. You cannot do that, but you can write an HTML file, canvas or artifact.** Copy the bundled `assets/template.html` exactly and replace its placeholders:

- `__LANG__`: the language code; `__DIR__`: `rtl` or `ltr`; `__LEVEL__`: `child`, `teen` or `adult`; `__TITLE__` and `__DESC__`: plain text
- `__KATEX__`: nothing, or if there are formulas: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>`
- `__DATA__`: the content JSON plus `"ui"` (the labels of that language from `assets/ui.json`), `"key"` (a short name in Latin letters) and `"locale"` (`ar-EG-u-nu-latn` for Arabic, otherwise the language code). Write every `<` inside it as `\u003c`. Write the plan as `{"exam_date": ..., "days": [...]}` with the days worked out yourself: new topics first, reviews after 1, 3 and 7 days, a mock exam on the last day.

**C. You can only chat.** Say that this app cannot make the page, then study with the student right here: the summary first, then the cards one at a time, then the quiz one question at a time with the reason after each answer, then the plan as a table.

Whichever way you use, reread the quiz as a strict teacher would: solve each question yourself from the source, without looking at the key, and compare.

## 4. Deliver

If a tool can publish a page (artifacts, canvas), publish `study.html` with it, since a link opens on a phone. Otherwise send the file. A teacher making the page for a class needs a link that students can open: say how to share it (in Claude: Share, anyone with the link, copy the link), or tell them to send the file itself. Then, in chat, in a few lines: what the page covers, anything you were unsure about or left out, and where to start today. Mention that progress is saved in that browser on that device only.

## 5. Keep going

The quiz's "Copy my result" button gives the student text to paste back. When it arrives, look for the misunderstanding behind the missed questions, explain that differently from the first time (another example, a picture, smaller steps), check with one or two questions in chat, then offer a new page on the weak topics.

To change an existing page, edit its `content.json` and rebuild. Keep `key` and the ids of unchanged cards and questions, because saved progress is attached to them; when republishing, update the same page rather than making a new one.

## Content format

One JSON file, UTF-8. `title`, `lang`, `big_idea` and at least one of `sections`, `cards`, `quiz`, `plan` are required.

```json
{
  "key": "photosynthesis-g10",
  "title": "Photosynthesis",
  "lang": "en",
  "level": "teen",
  "subject": "Biology, grade 10",
  "source": "Chapter 4, pages 51 to 60",
  "big_idea": "Plants use light to turn water and carbon dioxide into sugar and oxygen.",
  "sections": [
    {
      "id": "light",
      "title": "The light reactions make ATP and NADPH",
      "text": ["A paragraph.", "Another."],
      "points": ["A fact"],
      "steps": ["First, ...", "Then, ..."],
      "terms": [{"term": "Stroma", "def": "The fluid around the thylakoids"}],
      "table": {"head": ["", "Light reactions", "Calvin cycle"], "rows": [["Where", "Thylakoid", "Stroma"]]},
      "figure": {"svg": "<svg viewBox=\"0 0 600 300\">...</svg>", "caption": "Inside a chloroplast"},
      "example": "A worked example.",
      "mistake": "Oxygen comes from water, not from carbon dioxide.",
      "ref": "Page 53"
    }
  ],
  "cards": [{"id": "c1", "topic": "light", "front": "Where does the oxygen come from?", "back": "From splitting **water**"}],
  "quiz": [
    {"id": "q1", "topic": "light", "type": "mcq", "q": "...?", "options": ["A", "B", "C", "D"], "answer": 2, "why": "..."},
    {"id": "q2", "topic": "light", "type": "tf", "q": "...", "answer": false, "why": "..."},
    {"id": "q3", "topic": "light", "type": "num", "q": "...?", "answer": 9.8, "tolerance": 0.1, "unit": "m/s²", "why": "..."},
    {"id": "q4", "topic": "light", "type": "short", "q": "Explain ...", "answer": "Model answer", "accept": ["other exact wording"], "why": "..."}
  ],
  "plan": {
    "start_date": "2026-01-10",
    "exam_date": "2026-01-24",
    "minutes_per_day": 60,
    "days_off": ["fri"],
    "topics": [{"title": "The light reactions", "minutes": 60}]
  }
}
```

### Notes

- **Everything inside a section except `id` and `title` is optional.** They appear in the order shown above.
- **`topic`** is a section `id`. With no sections, it is the topic's name as the student should read it.
- **`lang`**: `ar`, `en` and `fr` have built-in labels. For any other language, translate the labels in `assets/ui.json` into a `ui` object in the content file; the script lists the missing ones. `letters` is the row of option letters. Placeholders such as `{n}` stay as they are.
- **`answer` in `mcq`** is the 0-based position of the right option. Options are shuffled on the page.
- **`num`** accepts Arabic or Western digits. Say in the question which unit and rounding you want.
- **`short`** is marked automatically only on an exact match with `answer` or `accept`; otherwise the student compares and marks it. Use it for "explain" and "define" questions.
- **`exam_date`** may be left out: the plan then runs until the topics and their reviews are done. For an exam tomorrow or today, leave `plan` out and give a short order of work in chat.
- To write the days yourself, replace everything in `plan` but `exam_date` with `"days": [{"date": "2026-01-10", "tasks": [{"kind": "learn", "text": "...", "minutes": 30}]}]`. `kind` is `learn`, `review` or `mock`, and may be left out.

### Text markup

`**bold**`, `==highlight==`, `` `code` ``, `\n` for a line break, and `$$...$$` for a formula in LaTeX, inline. In JSON each LaTeX backslash is doubled: `"$$\\frac{1}{2}mv^2$$"`. Put no Arabic words inside a formula; they go in the sentence around it. A unit that follows a formula goes inside it: `$$a = 3\\ \\text{m/s}^2$$`. HTML is shown as text, except in `figure.svg`.

### Figures

Set a `viewBox` about 600 wide, and labels of at least 16 units so that they can be read on a phone. Use `currentColor` for lines and text, since the page has a dark mode, and give filled shapes a colour that works with it. No scripts, links or outside images.

## Bundled files

<!-- study-buddy-bundle -->
Only for building the page; there is nothing to learn here.

<!-- file: scripts/build.py -->
~~~~py
#!/usr/bin/env python3
"""Check a study-content JSON file and build the interactive study page.

Usage: python build.py content.json output.html
Format: references/content-format.md. Standard library only.
"""
import html, json, re, sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RTL = {"ar", "he", "fa", "ur"}
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
KATEX = "https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min"


def make_plan(p, errors, warnings):
    """Turn topics + time budget into dated tasks: learn, then review after 1, 3 and 7 days."""
    start = date.fromisoformat(p["start_date"])
    exam = date.fromisoformat(p["exam_date"]) if p.get("exam_date") else None
    cap = int(p["minutes_per_day"])
    off = {d.lower()[:3] for d in p.get("days_off", [])}
    if off - set(DAYS):
        errors.append(f"plan.days_off: use {DAYS}")
        return []
    if len(off) == 7 or cap < 15:
        errors.append("plan: needs at least one study day a week and 15 minutes a day")
        return []
    if exam and exam <= start:
        errors.append("plan: exam_date must be after start_date (same-day exam: leave plan out)")
        return []
    is_study = lambda d: DAYS[d.weekday()] not in off
    horizon = (exam - start).days if exam else 366
    days = [start + timedelta(n) for n in range(horizon) if is_study(start + timedelta(n))]
    if not days:
        errors.append("plan: no study days before the exam")
        return []
    tasks = {d: [] for d in days}
    used = Counter()
    mock = days[-1] if exam and len(days) >= 3 else None
    usable = [d for d in days if d != mock]

    def add(d, kind, text, minutes):
        tasks[d].append({"kind": kind, "text": text, "minutes": minutes})
        used[d] += minutes

    due = []  # (date due, topic title, minutes)
    queue = [[t["title"], int(t["minutes"])] for t in p["topics"]]
    review_len = {t["title"]: max(10, round(int(t["minutes"]) * 0.2 / 5) * 5) for t in p["topics"]}
    if any(m > cap for m in review_len.values()):
        review_len = {k: min(v, cap) for k, v in review_len.items()}
    for d in usable:
        # Reviews first, but never more than half the day while there is new material left.
        limit = cap / 2 if queue else cap
        later = []
        done = set()
        for item in sorted(due):
            if item[0] > d:
                later.append(item)
            elif item[1] in done:
                continue  # days off can stack two reviews of one topic; one is enough
            elif used[d] + item[2] <= limit or (not queue and not used[d]):
                add(d, "review", item[1], item[2])
                done.add(item[1])
            else:
                later.append(item)
        due = later
        while queue and cap - used[d] >= 10:
            title, left = queue[0]
            chunk = min(left, cap - used[d])
            if 0 < left - chunk < 10 and chunk > 20:
                chunk -= 10  # avoid leaving a useless sliver for tomorrow
            add(d, "learn", title, chunk)
            queue[0][1] -= chunk
            if queue[0][1] <= 0:
                queue.pop(0)
                due += [(d + timedelta(g), title, review_len[title]) for g in (1, 3, 7)]
            elif chunk < left:
                break
        if not exam and not queue and not due:
            break
    if queue:
        short = sum(q[1] for q in queue)
        errors.append(
            f"plan: {short} minutes of new material do not fit before the exam "
            f"({len(usable)} study days x {cap} min). Raise minutes_per_day, drop a day off, or trim the "
            "low-priority topics, and tell the student what you changed.")
        return []
    reviewed = {t["text"] for ts in tasks.values() for t in ts if t["kind"] == "review"}
    skipped = [t["title"] for t in p["topics"] if t["title"] not in reviewed]
    if skipped and exam:
        warnings.append("plan: no separate review fits before the final day for: " + ", ".join(skipped))
    if mock:
        add(mock, "mock", p.get("mock_text") or p["_all"], min(cap, 90))
    return [{"date": d.isoformat(), "tasks": ts} for d, ts in tasks.items() if ts]


def check(c, errors, warnings):
    for k in ("title", "lang", "big_idea"):
        if not c.get(k):
            errors.append(f"missing '{k}'")
    if not any(c.get(k) for k in ("sections", "cards", "quiz", "plan")):
        errors.append("nothing to show: give at least one of sections, cards, quiz, plan")
    if c.get("level", "teen") not in ("child", "teen", "adult"):
        errors.append("level must be child, teen or adult")
    sec_ids = [s.get("id") for s in c.get("sections", [])]
    for kind in ("sections", "cards", "quiz"):
        ids = [x.get("id") for x in c.get(kind, [])]
        if None in ids:
            errors.append(f"{kind}: every item needs an id")
        dup = [i for i, n in Counter(ids).items() if n > 1]
        if dup:
            errors.append(f"{kind}: repeated ids {dup}")
    for s in c.get("sections", []):
        w = f"section {s.get('id')}"
        if not s.get("title"):
            errors.append(f"{w}: missing title")
        for k in ("text", "points", "steps", "terms"):
            if k in s and not isinstance(s[k], list):
                errors.append(f"{w}: '{k}' must be a list")
        if s.get("terms") and not all(t.get("term") and t.get("def") for t in s["terms"]):
            errors.append(f"{w}: each term needs 'term' and 'def'")
        if "table" in s:
            n = len(s["table"]["head"])
            if any(len(r) != n for r in s["table"]["rows"]):
                errors.append(f"{w}: table rows must have {n} cells")
        if "figure" in s:
            svg = s["figure"].get("svg", "")
            if not svg.lstrip().startswith("<svg") or "viewBox" not in svg:
                errors.append(f"{w}: figure.svg must be an <svg> with a viewBox")
            if re.search(r"<script|<foreignObject|\son\w+\s*=|javascript:|https?://(?!www\.w3\.org)", svg, re.I):
                errors.append(f"{w}: figure.svg may not hold scripts, event handlers or outside links")
            if not s["figure"].get("caption"):
                errors.append(f"{w}: figure needs a caption")
    for x in c.get("cards", []):
        if not x.get("front") or not x.get("back"):
            errors.append(f"card {x.get('id')}: needs front and back")
        elif len(x["back"]) > 260:
            warnings.append(f"card {x['id']}: long back ({len(x['back'])} characters); split it")
    longest = 0
    mcqs = [q for q in c.get("quiz", []) if q.get("type") == "mcq"]
    for q in c.get("quiz", []):
        w = f"quiz {q.get('id')}"
        if not q.get("q") or not q.get("why"):
            errors.append(f"{w}: needs 'q' and 'why'")
        t, a = q.get("type"), q.get("answer")
        if t == "mcq":
            o = q.get("options", [])
            if len(o) < 2 or len(set(o)) != len(o):
                errors.append(f"{w}: needs 2+ different options")
            elif type(a) is not int or not 0 <= a < len(o):
                errors.append(f"{w}: answer must be the 0-based index of the right option")
            else:
                if all(len(o[a]) > 1.3 * len(x) for i, x in enumerate(o) if i != a):
                    longest += 1
            if any(re.search(r"(all|none|both) of (the|these)|كل ما سبق|جميع ما سبق|لا شيء مما|toutes ces|aucune de ces", x, re.I) for x in o):
                errors.append(f"{w}: options are shuffled on the page, so 'all/none of the above' does not work")
        elif t == "tf":
            if type(a) is not bool:
                errors.append(f"{w}: answer must be true or false")
        elif t == "num":
            if type(a) not in (int, float):
                errors.append(f"{w}: answer must be a number (put the unit in 'unit')")
        elif t == "short":
            if not isinstance(a, str) or not a:
                errors.append(f"{w}: answer must be text")
        else:
            errors.append(f"{w}: type must be mcq, tf, num or short")
    if len(mcqs) >= 4 and longest > len(mcqs) / 2:
        warnings.append(f"quiz: the right option is clearly the longest in {longest} of {len(mcqs)} questions, which gives it away")
    for kind in ("cards", "quiz"):
        for x in c.get(kind, []):
            if sec_ids and x.get("topic") not in sec_ids:
                errors.append(f"{kind} {x.get('id')}: topic must be one of the section ids {sec_ids}")
            elif not x.get("topic"):
                errors.append(f"{kind} {x.get('id')}: needs a topic")
    for kind in ("cards", "quiz"):
        if c.get(kind) and sec_ids:
            bare = set(sec_ids) - {x.get("topic") for x in c[kind]}
            if bare:
                warnings.append(f"{kind}: no item covers section(s) {sorted(map(str, bare))}")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        c = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"ERROR: the JSON does not parse: {e}")
    errors, warnings = [], []
    check(c, errors, warnings)
    ui_all = json.loads((ROOT / "assets/ui.json").read_text(encoding="utf-8"))
    lang = (c.get("lang") or "en").split("-")[0].lower()
    ui = {**ui_all.get(lang, {}), **c.get("ui", {})}
    missing = [k for k in ui_all["en"] if k not in ui]
    if missing:
        errors.append(f"no built-in labels for '{lang}': translate these into 'ui' (English in assets/ui.json): {missing}")
    plan = c.get("plan")
    if plan and "days" not in plan:
        need = [k for k in ("start_date", "minutes_per_day", "topics") if not plan.get(k)]
        if need:
            errors.append(f"plan: missing {need}")
        else:
            try:
                plan["_all"] = ui.get("mock_all", "")
                days = make_plan(plan, errors, warnings)
                plan = {"exam_date": plan.get("exam_date"), "days": days}
            except (ValueError, KeyError, TypeError) as e:
                errors.append(f"plan: {e!r} (dates are YYYY-MM-DD, topics are {{title, minutes}})")
    for w in warnings:
        print("WARNING:", w)
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        sys.exit(1)
    slug = c.get("key") or re.sub(r"\W+", "-", c["title"].lower()).strip("-")
    data = {**c, "plan": plan, "ui": ui, "key": slug,
            "locale": c.get("locale") or {"ar": "ar-EG-u-nu-latn"}.get(lang, c["lang"])}
    blob = json.dumps(data, ensure_ascii=False)
    # "<" is escaped so that no content can close the script tag that holds the data.
    blob = blob.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    katex = ""
    if "$$" in blob:
        katex = f'<link rel="stylesheet" href="{KATEX}.css">\n<script src="{KATEX}.js"></script>'
    plain = re.sub(r"\*\*|==|`|\$\$", "", c["title"])
    desc = (f"Interactive study page on {plain}. The student reads a summary, reviews flashcards that come back "
            "on a spaced schedule, takes a quiz with instant feedback, and ticks off a study plan. "
            "Styled like a printed study booklet, with a teal cover and colour-coded chapters. Also known as a study guide, revision sheet or flashcard deck.")
    fill = {"LANG": html.escape(c["lang"]), "DIR": "rtl" if lang in RTL else "ltr", "LEVEL": c.get("level", "teen"),
            "TITLE": html.escape(plain), "DESC": html.escape(desc), "KATEX": katex, "DATA": blob}
    page = (ROOT / "assets/template.html").read_text(encoding="utf-8")
    page = re.sub(r"__(LANG|DIR|LEVEL|TITLE|DESC|KATEX|DATA)__", lambda m: fill[m.group(1)], page)
    Path(sys.argv[2]).write_text(page, encoding="utf-8")
    print(f"OK: {sys.argv[2]}: {len(c.get('sections', []))} sections, {len(c.get('cards', []))} cards, "
          f"{len(c.get('quiz', []))} questions, {len(plan['days']) if plan else 0} plan days")
    if plan:
        for d in plan["days"]:
            print(" ", d["date"], "|", "; ".join(f"{t.get('kind', '')} {t['text']} {t['minutes']}m" for t in d["tasks"]))


if __name__ == "__main__":
    main()
~~~~
<!-- end -->

<!-- file: assets/ui.json -->
~~~~json
{
"en":{"summary": "Summary", "cards": "Cards", "quiz": "Quiz", "plan": "Plan", "start_cards": "Review the cards ({n})", "example": "Example", "mistake": "Common mistake", "cards_done": "No cards left for today", "next_review": "Next review: {d}", "review_all": "Review all cards anyway", "left": "Left: {n}", "tap": "Answer in your head, then tap", "reveal": "Show the answer", "missed": "Didn't know it", "knew": "Knew it", "q_of": "Question {i} of {n}", "your_answer": "Your answer", "true": "True", "false": "False", "check": "Check", "right": "Correct", "wrong": "Not quite", "compare": "Compare your answer with this one", "self_ok": "Mine was right", "self_no": "Mine was wrong", "next": "Next question", "see_result": "See the result", "result": "Your result", "perfect": "Full marks", "retry_wrong": "Retry the ones I missed ({n})", "retry_all": "Retake the whole quiz", "copy": "Copy my result", "copied": "Copied", "copy_hint": "Paste it into your chat to get an explanation and new questions on your weak spots.", "wrong_list": "Questions I missed:", "days_left": "Days until the exam: {n}", "exam_today": "The exam is today", "exam_over": "The exam date has passed", "exam": "Exam", "today": "Today", "tasks_done": "Done: {k} of {n}", "minutes": "{n} min", "k_learn": "Study", "k_review": "Review", "k_mock": "Mock exam", "mock_all": "the whole syllabus, timed", "contents": "Contents", "letters": "ABCDEFGH"},
"ar":{"summary": "الملخص", "cards": "البطاقات", "quiz": "الاختبار", "plan": "الجدول", "start_cards": "راجع البطاقات ({n})", "example": "مثال", "mistake": "خطأ شائع", "cards_done": "لا توجد بطاقات متبقية اليوم", "next_review": "المراجعة القادمة: {d}", "review_all": "مراجعة كل البطاقات الآن", "left": "المتبقي: {n}", "tap": "أجب في ذهنك ثم اضغط", "reveal": "إظهار الإجابة", "missed": "لم أعرفها", "knew": "عرفتها", "q_of": "السؤال {i} من {n}", "your_answer": "إجابتك", "true": "صح", "false": "خطأ", "check": "تحقق", "right": "إجابة صحيحة", "wrong": "إجابة غير صحيحة", "compare": "قارن إجابتك بهذه الإجابة", "self_ok": "إجابتي صحيحة", "self_no": "إجابتي خاطئة", "next": "السؤال التالي", "see_result": "عرض النتيجة", "result": "نتيجتك", "perfect": "الدرجة النهائية", "retry_wrong": "إعادة ما أخطأت فيه ({n})", "retry_all": "إعادة الاختبار كاملًا", "copy": "نسخ نتيجتي", "copied": "تم النسخ", "copy_hint": "الصق النتيجة في المحادثة لتحصل على شرح لنقاط الضعف وأسئلة جديدة عليها.", "wrong_list": "الأسئلة التي أخطأت فيها:", "days_left": "الأيام المتبقية على الامتحان: {n}", "exam_today": "الامتحان اليوم", "exam_over": "انتهى موعد الامتحان", "exam": "الامتحان", "today": "اليوم", "tasks_done": "تم: {k} من {n}", "minutes": "{n} دقيقة", "k_learn": "مذاكرة", "k_review": "مراجعة", "k_mock": "امتحان تجريبي", "mock_all": "المنهج كاملًا مع حساب الوقت", "contents": "محتويات الدرس", "letters": "أبجدهوزح"},
"fr":{"summary": "Résumé", "cards": "Cartes", "quiz": "Quiz", "plan": "Planning", "start_cards": "Réviser les cartes ({n})", "example": "Exemple", "mistake": "Erreur fréquente", "cards_done": "Plus de cartes pour aujourd'hui", "next_review": "Prochaine révision : {d}", "review_all": "Revoir toutes les cartes", "left": "Restantes : {n}", "tap": "Répondez de tête, puis touchez", "reveal": "Voir la réponse", "missed": "Je ne savais pas", "knew": "Je savais", "q_of": "Question {i} sur {n}", "your_answer": "Votre réponse", "true": "Vrai", "false": "Faux", "check": "Vérifier", "right": "Bonne réponse", "wrong": "Pas tout à fait", "compare": "Comparez votre réponse à celle-ci", "self_ok": "J'avais juste", "self_no": "J'avais faux", "next": "Question suivante", "see_result": "Voir le résultat", "result": "Votre résultat", "perfect": "Sans faute", "retry_wrong": "Refaire mes erreurs ({n})", "retry_all": "Refaire tout le quiz", "copy": "Copier mon résultat", "copied": "Copié", "copy_hint": "Collez-le dans la conversation pour obtenir une explication et de nouvelles questions sur vos points faibles.", "wrong_list": "Questions ratées :", "days_left": "Jours avant l'examen : {n}", "exam_today": "L'examen est aujourd'hui", "exam_over": "La date de l'examen est passée", "exam": "Examen", "today": "Aujourd'hui", "tasks_done": "Fait : {k} sur {n}", "minutes": "{n} min", "k_learn": "Étudier", "k_review": "Réviser", "k_mock": "Examen blanc", "mock_all": "tout le programme, chronométré", "contents": "Sommaire", "letters": "ABCDEFGH"}
}
~~~~
<!-- end -->

<!-- file: assets/template.html -->
~~~~html
<!DOCTYPE html>
<html lang="__LANG__" dir="__DIR__" data-level="__LEVEL__">
<head>
<meta charset="utf-8">
<title>__TITLE__</title>
<meta name="claude:search" content="__DESC__">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@700;800&family=Readex+Pro:wght@400;500;700&display=swap">
__KATEX__
<style>
/* Study booklet: each chapter owns a colour (--c); everything inside it is tinted from that */
:root{color-scheme:light dark;
--bg:light-dark(#dff0f0,#0f1a1d);--sheet:light-dark(#fff,#1a262a);--ink:light-dark(#1a2226,#eef3f2);--soft:light-dark(#4f5d63,#aebbbd);
--line:light-dark(#c9d5d7,#3b4b50);--panel:light-dark(#f1f6f6,#223237);--mark:light-dark(#ffe873,#66580a);
--cover:#0b6a77;--pen:light-dark(#0b6a77,#6fd0dc);--onpen:light-dark(#fff,#0c1a1d);
--bad:light-dark(#c42a20,#ff9a90);--ok:light-dark(#176b3a,#7fd6a0);
--c:#0b6a77;--head:"Baloo Bhaijaan 2","Readex Pro",system-ui,Tahoma,sans-serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
.c0{--c:#cf3a2b}.c1{--c:#1766b3}.c2{--c:#237a40}.c3{--c:#b25000}.c4{--c:#7b3d9e}
.topic,.toc li,nav a,.box,#v-plan{--ct:light-dark(var(--c),color-mix(in srgb,var(--c) 45%,#fff));--tint:color-mix(in srgb,var(--c) 11%,var(--sheet));--edge:color-mix(in srgb,var(--c) 45%,var(--sheet))}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16.5px/1.8 "Readex Pro",system-ui,"Segoe UI",Tahoma,sans-serif;overflow-x:clip}
[data-level=child] body{font-size:19px}[data-level=child] .tex{padding-block:.25em}
.band{padding-inline:max(4vw,14px)}.in{max-width:980px;margin:auto}
h1,h2,h3{font-family:var(--head);line-height:1.25;margin:0;text-wrap:balance;font-weight:800}
h1{font-size:clamp(38px,8vw,64px);line-height:1.1}h2{font-size:clamp(23px,3.6vw,30px)}h3{font-size:19px}
p{margin:0}button{font:inherit;color:inherit;cursor:pointer}
/* cover */
header{background:var(--cover);color:#fff;padding-top:clamp(26px,5vw,52px);overflow:hidden}
header .in{display:grid;gap:26px;align-items:center}
header p.idea{font-size:1.05em;margin-top:14px;max-width:36em}
header mark{background:none;color:#ffd83d;font-weight:700}
header small{display:inline-block;font-size:15px;font-weight:500;margin-top:18px;background:#ffd83d;color:#1a2226;padding:3px 14px;border-radius:4px}
.toc{background:#fff;color:#1a2226;border-radius:6px;padding:16px 18px;color-scheme:light}
.toc h2{font-size:21px;margin-bottom:6px}.toc ol{list-style:none;margin:0;padding:0}
.toc li.c0,.toc li{padding:0}.toc ol li+li{margin:0;border-top:1px dashed #b9c7ca}
.toc button{display:flex;gap:12px;align-items:center;width:100%;min-height:48px;padding:6px 0;background:none;border:0;text-align:start;font-weight:500;line-height:1.4;font-size:16px}
.num{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--c);color:#fff;font:800 19px/1 var(--head)}
.ruler{height:46px;margin:30px calc(-1*max(4vw,14px)) 0;background:repeating-linear-gradient(90deg,#1a2226 0 2px,#0000 2px 60px) 0 0/100% 24px no-repeat,repeating-linear-gradient(90deg,#1a2226 0 1px,#0000 1px 12px) 0 0/100% 13px no-repeat,#ffd83d}
.deck{display:block;width:100%;min-height:150px;border:0;border-top:12px solid #cf3a2b;padding:20px;background:#fff;color:#1a2226;border-radius:6px;text-align:start}
.deck b{display:block;font-size:1.1em;line-height:1.5}.deck span.go{display:block;margin-top:16px;color:#0b6a77;font-weight:700}
@media(min-width:680px){header .in{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:44px}}
/* divider tabs */
nav{position:sticky;top:0;z-index:5;background:var(--bg);padding-top:8px;border-bottom:4px solid var(--c)}
nav .in{display:flex;gap:5px}
nav a{flex:1;display:grid;place-items:center;padding:8px 2px;min-height:48px;text-decoration:none;font:700 17px/1.2 var(--head);color:var(--ct);background:var(--tint);border-radius:9px 9px 0 0}
nav a[aria-current]{background:var(--c);color:#fff}
main{padding-block:clamp(22px,4vw,40px) 64px;min-height:100vh}
:focus-visible{outline:3px solid #ffb300;outline-offset:2px}
mark{background:var(--mark);color:inherit;padding:0 .15em;border-radius:3px}
code{background:var(--tint,var(--panel));padding:.1em .35em;border-radius:4px;direction:ltr;unicode-bidi:isolate;overflow-wrap:anywhere}
.katex,.tex{direction:ltr;unicode-bidi:isolate}.tex{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:middle}
/* sheets */
.topic,.sheet{background:var(--sheet);border:2px solid var(--c);border-radius:12px;padding:0 clamp(14px,3vw,30px) 14px;box-shadow:0 3px 0 color-mix(in srgb,var(--c) 30%,var(--bg))}
.topic{display:grid;gap:20px;margin-bottom:34px}
.ribbon{display:flex;align-items:center;gap:14px;background:var(--c);color:#fff;margin-inline:calc(-1*clamp(14px,3vw,30px));padding:12px clamp(14px,3vw,30px);border-radius:8px 8px 0 0}
.ribbon .num{width:46px;height:46px;font-size:27px;background:#fff;color:var(--c)}
.topic>p,.topic>ul,.topic>ol{max-width:44em;margin:0}
ul,ol{padding:0;list-style:none}ul>li,.topic ol>li{position:relative;padding-inline-start:44px;min-height:32px}li+li{margin-top:12px}
.topic ul>li::before{content:"";position:absolute;inset-inline-start:12px;top:.6em;width:11px;height:11px;background:var(--c);transform:rotate(45deg)}
.topic ol{counter-reset:n}.topic ol>li::before{counter-increment:n;content:counter(n);position:absolute;inset-inline-start:0;top:0;width:32px;height:32px;display:grid;place-items:center;border-radius:7px;background:var(--c);color:#fff;font:800 18px/1 var(--head)}
dl{margin:0;border:2px solid var(--edge);border-radius:9px;overflow:hidden}dl div{display:grid;grid-template-columns:minmax(7em,.35fr) minmax(0,1fr)}dl div+div{border-top:2px solid var(--edge)}
dt{font-weight:700;color:var(--ct);background:var(--tint);padding:11px 14px;overflow-wrap:anywhere}dd{margin:0;padding:11px 14px}
@media(max-width:560px){dl div{grid-template-columns:minmax(0,1fr)}dt{padding-block:7px}}
.note{position:relative;margin-top:14px;border:2px solid var(--c);background:var(--tint);border-radius:9px;padding:26px 16px 14px}
.note b.k{position:absolute;top:-17px;inset-inline-start:14px;background:var(--c);color:#fff;font:700 17px/1.2 var(--head);padding:6px 16px 5px;border-radius:6px}
.note.bad{--c:#c42a20;--tint:color-mix(in srgb,#c42a20 8%,var(--sheet));border-style:dashed}
.note b.good{background:#176b3a}.note b.wrong{background:#c42a20}
.scroll{overflow-x:auto;border:2px solid var(--edge);border-radius:9px}table{border-collapse:collapse;width:100%;font-size:.95em}th,td{text-align:start;padding:10px 14px;vertical-align:top}th{background:var(--c);color:#fff}tbody tr:nth-child(even){background:var(--tint)}td+td,th+th{border-inline-start:1px solid var(--edge)}
figure{margin:0;border:2px solid var(--edge);border-radius:9px;overflow:hidden}figure svg{display:block;width:100%;height:auto;max-height:440px;direction:ltr;padding:16px;background:linear-gradient(var(--tint) 1px,#0000 1px) 0 0/20px 20px,linear-gradient(90deg,var(--tint) 1px,#0000 1px) 0 0/20px 20px}figcaption{background:var(--tint);font-size:15px;padding:9px 14px}
.src{color:var(--soft);font-size:14px}
.foot{display:flex;align-items:center;gap:12px;color:var(--soft);font-size:14px;border-top:1px solid var(--line);padding-top:10px}.foot span:first-child{flex:1}.foot b{color:var(--ct);font:800 18px/1 var(--head)}
.box{max-width:680px;margin:auto}.sheet{padding-block:20px}
#v-cards{--c:#1766b3}#v-quiz{--c:#cf3a2b}#v-plan{--c:#237a40}
.meta{display:flex;justify-content:space-between;gap:12px;font-size:15px;margin-bottom:12px}.meta span:last-child{flex:none;font-weight:700;color:var(--ct)}
.bar{height:12px;background:color-mix(in srgb,var(--c) 16%,var(--sheet));border-radius:6px;overflow:hidden;margin-bottom:20px}.bar i{display:block;height:100%;background:var(--c)}
.card{width:100%;min-height:270px;display:grid;align-content:center;gap:16px;text-align:center;border:2px solid var(--c);border-top-width:14px;border-radius:10px;padding:24px 20px;font-size:1.2em;background:var(--sheet)}
.card small{color:var(--soft);font-size:14px}.card.back{background:var(--tint)}
.row{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.row>*{flex:1 1 150px}
.btn{min-height:50px;padding:10px 18px;border-radius:9px;border:2px solid var(--c);background:var(--sheet);color:var(--ct);font-weight:700}
.btn.main{background:var(--c);color:#fff}
.btn:disabled{opacity:.45;cursor:default}
.q{font-size:1.2em;font-weight:500;margin-bottom:18px;line-height:1.65}
.opts{display:grid;gap:10px}
.opt{text-align:start;min-height:56px;padding:9px 12px;border:2px solid var(--line);border-radius:9px;background:var(--sheet);display:flex;align-items:center;gap:14px;color:var(--ink)}
.opt i{flex:none;width:36px;height:36px;display:grid;place-items:center;border:2px solid var(--c);border-radius:50%;color:var(--ct);font:700 18px/1 var(--head)}.opt span{flex:1}
.opt.ok{border-color:var(--ok);background:color-mix(in srgb,#176b3a 14%,var(--sheet))}.opt.no{border-color:var(--bad);background:color-mix(in srgb,#c42a20 10%,var(--sheet))}.opt em{font-style:normal;font-weight:700;flex:none;font-size:22px}.ok em{color:var(--ok)}.no em{color:var(--bad)}
input[type=text]{width:100%;min-height:54px;font:inherit;padding:10px 14px;border:2px solid var(--c);border-radius:9px;background:var(--sheet);color:var(--ink)}
.note.why{margin-top:34px}.score{font:800 72px/1.2 var(--head);color:var(--ct)}
.tb{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;margin-top:16px}.tb .bar{grid-column:1/-1;margin:4px 0 0}
.day{display:grid;gap:4px 24px;padding:14px;border:2px solid var(--edge);border-radius:9px;margin-top:12px}.day.today{border-color:var(--c);background:var(--tint)}
@media(min-width:680px){.day{grid-template-columns:210px minmax(0,1fr)}}
.day h3{color:var(--ct)}.day h3 small{display:block;font:400 14px/1.6 "Readex Pro",Tahoma,sans-serif;color:var(--soft)}
.task{display:flex;gap:12px;align-items:flex-start;min-height:44px;padding-block:8px;cursor:pointer}.task input{width:24px;height:24px;flex:none;margin:2px 0 0;accent-color:var(--c)}
.task span{flex:1}.task time{flex:none;color:var(--soft);font-size:14px}.task input:checked+span{text-decoration:line-through;opacity:.65}
[hidden]{display:none!important}
</style>
</head>
<body>
<header class="band"><div class="in"><div><h1 id="title"></h1><p class="idea" id="idea"></p><small id="info"></small></div><div class="deckbox" id="deck"></div></div><div class="ruler" aria-hidden="true"></div></header>
<nav class="band"><div class="in" id="tabs"></div></nav>
<main class="band"><div class="in">
<div id="v-summary" hidden></div><div id="v-cards" class="box sheet" hidden></div><div id="v-quiz" class="box sheet" hidden></div><div id="v-plan" class="sheet" hidden></div>
</div></main>
<script type="application/json" id="data">__DATA__</script>
<script>
{
const D=JSON.parse(document.getElementById('data').textContent),U=D.ui,$=i=>document.getElementById(i);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const f=(k,o={})=>U[k].replace(/\{(\w+)\}/g,(_,x)=>o[x]);
/* In right-to-left pages, keep runs such as "4 kg" or "20 - 8 = 12" in their own order. */
const ltr=s=>document.documentElement.dir!=='rtl'?s:s.replace(/[-−+]?[A-Za-z0-9](?:(?:[^\u0590-\u08ff*=:\n]|=(?!=)|:(?! ))*[A-Za-z0-9²³%°])?/g,'\u2066$&\u2069');
/* **bold**  ==highlight==  `code`  $$formula$$ */
const md=s=>String(s??'').split(/(\$\$[\s\S]+?\$\$|`[^`]+`)/).map(p=>{
  if(/^\$\$[\s\S]+\$\$$/.test(p)){const t=p.slice(2,-2);try{return '<span class="tex">'+katex.renderToString((D.level==='child'?'\\displaystyle ':'')+t,{throwOnError:false})+'</span>'}catch{return '<code>'+esc(t)+'</code>'}}
  if(/^`[^`]+`$/.test(p))return '<code>'+esc(p.slice(1,-1))+'</code>';
  return esc(ltr(p)).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/==(.+?)==/g,'<mark>$1</mark>').replace(/\n/g,'<br>')}).join('');
/* text with no right-to-left letters inside an RTL page reads left to right, and vice versa */
const rtl=document.documentElement.dir==='rtl',R=/[\u0590-\u08ff\ufb1d-\ufefc]/;
const dir=s=>{s=String(s??'').replace(/\$\$[\s\S]+?\$\$/g,'');return rtl?(!R.test(s)&&/[A-Za-z]/.test(s)?' dir="ltr"':''):(R.test(s)?' dir="rtl"':'')};
const KEY='study:'+D.key;let S={cards:{},quiz:null,plan:{}};
try{S={...S,...JSON.parse(localStorage.getItem(KEY)||'{}')}}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}};
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const parse=s=>{const[a,b,c]=s.split('-');return new Date(a,b-1,c)},plus=n=>{const d=new Date();d.setDate(d.getDate()+n);return iso(d)};
const show=s=>parse(s).toLocaleDateString(D.locale,{weekday:'long',day:'numeric',month:'long'});
const secs=D.sections||[],cards=D.cards||[],quiz=D.quiz||[],plan=D.plan;
const tname=id=>secs.find(s=>s.id===id)?.title||id;
const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};

$('title').innerHTML=md(D.title);$('idea').innerHTML=md(D.big_idea);$('info').textContent=[D.subject,D.source].filter(Boolean).join(' · ');
const views=[['summary',secs.length],['cards',cards.length],['quiz',quiz.length],['plan',plan]].filter(v=>v[1]).map(v=>v[0]);
$('tabs').innerHTML=views.map(v=>`<a class="${{summary:"c4",cards:"c1",quiz:"c0",plan:"c2"}[v]}" href="#${v}" id="t-${v}">${esc(U[v])}</a>`).join('');
if(secs.length){$('deck').innerHTML=`<div class="toc"><h2>${esc(U.contents)}</h2><ol>${secs.map((s,i)=>`<li class="c${i%5}"><button data-i="${i}"><span class="num">${i+1}</span><span>${md(s.title)}</span></button></li>`).join('')}</ol></div>`;
  $('deck').onclick=e=>{const b=e.target.closest('button');if(!b)return;history.replaceState(null,'','#summary');route();$('sec-'+b.dataset.i).scrollIntoView()}}
else if(cards.length)$('deck').innerHTML=`<button class="deck" id="deckgo"><b${dir(cards[0].front)}>${md(cards[0].front)}</b><span class="go">${esc(f('start_cards',{n:cards.length}))}</span></button>`;
if($('deckgo'))$('deckgo').onclick=()=>{location.hash='cards';route()};
function route(){const h=location.hash.slice(1),v=views.includes(h)?h:views[0];
  for(const x of views){$('v-'+x).hidden=x!==v;x===v?($('t-'+x).setAttribute('aria-current','page'),document.querySelector('nav').className='band '+$('t-'+x).className):$('t-'+x).removeAttribute('aria-current')}
  if(views.includes(h))scrollTo(0,document.querySelector('header').offsetHeight)}
addEventListener('hashchange',route);

/* summary */
$('v-summary').innerHTML=secs.map((s,i)=>`<section class="topic c${i%5}" id="sec-${i}"><div class="ribbon"><span class="num">${i+1}</span><h2${dir(s.title)}>${md(s.title)}</h2></div>
${(s.text||[]).map(p=>`<p${dir(p)}>${md(p)}</p>`).join('')}
${s.points?.length?`<ul>${s.points.map(p=>`<li${dir(p)}>${md(p)}</li>`).join('')}</ul>`:''}
${s.steps?.length?`<ol>${s.steps.map(p=>`<li${dir(p)}>${md(p)}</li>`).join('')}</ol>`:''}
${s.figure?`<figure>${s.figure.svg}<figcaption>${md(s.figure.caption)}</figcaption></figure>`:''}
${s.table?`<div class="scroll"><table><thead><tr>${s.table.head.map(c=>`<th>${md(c)}</th>`).join('')}</tr></thead><tbody>${s.table.rows.map(r=>`<tr>${r.map(c=>`<td><bdi>${md(c)}</bdi></td>`).join('')}</tr>`).join('')}</tbody></table></div>`:''}
${s.terms?.length?`<dl>${s.terms.map(t=>`<div><dt><bdi>${md(t.term)}</bdi></dt><dd${dir(t.def)}>${md(t.def)}</dd></div>`).join('')}</dl>`:''}
${s.example?`<div class="note ex"><b class="k">${esc(U.example)}</b><div${dir(s.example)}>${md(s.example)}</div></div>`:''}
${s.mistake?`<div class="note bad"><b class="k">${esc(U.mistake)}</b><div${dir(s.mistake)}>${md(s.mistake)}</div></div>`:''}
<div class="foot"><span>${md(s.ref||D.title)}</span><b>${i+1}</b></div></section>`).join('');

/* cards: a missed card returns in this session; a known one waits 1, 3, 7, 16, then 35 days */
const GAP=[0,1,3,7,16,35];let queue=[],total=0,back=false;
const deal=all=>{queue=cards.filter(c=>all||(S.cards[c.id]?.due||'')<=iso(new Date()));total=queue.length;back=false;drawCards()};
function drawCards(){const e=$('v-cards');
  if(!queue.length){const next=cards.map(c=>S.cards[c.id]?.due).filter(Boolean).sort()[0];
    e.innerHTML=`<h2>${esc(U.cards_done)}</h2><p>${next?esc(f('next_review',{d:show(next)})):''}</p><div class="row"><button class="btn main" id="again">${esc(U.review_all)}</button></div>`;$('again').onclick=()=>deal(true);return}
  const c=queue[0],t=back?c.back:c.front;
  e.innerHTML=`<div class="meta"><span>${esc(tname(c.topic)||'')}</span><span>${esc(f('left',{n:queue.length}))}</span></div><div class="bar"><i style="width:${100*(total-queue.length)/total}%"></i></div>
  <button class="card${back?' back':''}" id="flip" aria-live="polite"><span${dir(t)}>${md(t)}</span><small>${back?'':esc(U.tap)}</small></button>
  <div class="row">${back?`<button class="btn" id="miss">${esc(U.missed)}</button><button class="btn main" id="knew">${esc(U.knew)}</button>`:`<button class="btn main" id="turn">${esc(U.reveal)}</button>`}</div>`;
  const flip=()=>{back=!back;drawCards();$('flip').focus({preventScroll:true})};$('flip').onclick=flip;
  if(!back){$('turn').onclick=flip;return}
  $('miss').onclick=()=>{S.cards[c.id]={box:0,due:iso(new Date())};queue.push(queue.shift());back=false;save();drawCards()};
  $('knew').onclick=()=>{const o=S.cards[c.id];const missedToday=o&&o.box===0;const b=missedToday?1:Math.min((o?.box||0)+1,5);S.cards[c.id]={box:b,due:plus(GAP[b])};queue.shift();back=false;save();drawCards()}}

/* quiz */
const AR='٠١٢٣٤٥٦٧٨٩',norm=s=>String(s).trim().toLowerCase().replace(/[٠-٩]/g,d=>AR.indexOf(d)).replace(/[\u064b-\u065f\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/٫/g,'.').replace(/[^\p{L}\p{N}.+\-\/ ]/gu,' ').replace(/\s+/g,' ').trim();
const num=s=>{const m=norm(String(s).replace(/−/g,'-').replace(/(\d),(?=\d{3}\b)/g,'$1').replace(/(\d),(\d)/g,'$1.$2')).match(/^-?\d*\.?\d+/);return m?+m[0]:NaN};
const by=Object.fromEntries(quiz.map(q=>[q.id,q]));
const begin=ids=>{S.quiz={ids,i:0,a:{},o:Object.fromEntries(ids.map(id=>[id,by[id].type==='mcq'?shuffle(by[id].options.map((_,i)=>i)):[]])),draft:''};save();drawQuiz()};
const optsOf=q=>q.type==='tf'?[[true,U.true],[false,U.false]]:S.quiz.o[q.id].map(i=>[i,q.options[i]]);
const right=q=>q.type==='mcq'?q.options[q.answer]:q.type==='tf'?(q.answer?U.true:U.false):q.answer+(q.unit?' '+q.unit:'');
function drawQuiz(){const e=$('v-quiz'),Z=S.quiz;if(Z.i>=Z.ids.length)return result(e);
  const q=by[Z.ids[Z.i]],a=Z.a[q.id],done=a&&a.ok!==null,typed=q.type==='short'||q.type==='num';
  e.innerHTML=`<div class="meta"><span>${esc(tname(q.topic)||'')}</span><span>${esc(f('q_of',{i:Z.i+1,n:Z.ids.length}))}</span></div><div class="bar"><i style="width:${100*Z.i/Z.ids.length}%"></i></div>
  <p class="q"${dir(q.q)}>${md(q.q)}</p>
  ${typed?`<input type="text" id="ans" autocomplete="off" aria-label="${esc(U.your_answer)}" placeholder="${esc(U.your_answer)}" ${a?'disabled':''}>`:
  `<div class="opts">${optsOf(q).map(([v,t],i)=>{const ok=a&&v===q.answer,no=a&&!ok&&v===a.v;return `<button class="opt${ok?' ok':no?' no':''}" data-i="${i}" ${a?'disabled':''}>${q.type==='mcq'?`<i>${esc([...U.letters][i]||i+1)}</i>`:''}<span${dir(t)}>${md(t)}</span>${ok||no?`<em>${ok?'✓':'✗'}</em>`:''}</button>`}).join('')}</div>`}
  <div aria-live="polite">${a?`<div class="note why"><b class="k ${a.ok===null?'':a.ok?'good':'wrong'}">${esc(a.ok===null?U.compare:a.ok?U.right:U.wrong)}</b>${typed?`<p${dir(right(q))}><b>${md(right(q))}</b></p>`:''}<p${dir(q.why)}>${md(q.why)}</p></div>`:''}</div>
  <div class="row">${!a&&typed?`<button class="btn main" id="check">${esc(U.check)}</button>`:''}${a&&!done?`<button class="btn" id="selfno">${esc(U.self_no)}</button><button class="btn" id="selfok">${esc(U.self_ok)}</button>`:''}${done?`<button class="btn main" id="next">${esc(Z.i+1<Z.ids.length?U.next:U.see_result)}</button>`:''}</div>`;
  const put=(v,ok)=>{Z.a[q.id]={v,ok};Z.draft='';save();drawQuiz();$('next')?.focus({preventScroll:true})};
  if(typed){const n=$('ans');n.value=a?a.v:Z.draft||'';n.oninput=()=>{Z.draft=n.value;save()};
    const check=()=>{const v=n.value;if(!v.trim())return n.focus();
      if(q.type==='num')put(v,Math.abs(num(v)-q.answer)<=(q.tolerance??0)+1e-9);
      else put(v,[q.answer,...(q.accept||[])].some(x=>norm(x)===norm(v))?true:null)};
    if(!a){$('check').onclick=check;n.onkeydown=k=>{if(k.key==='Enter')check()}}
    else if(!done){$('selfok').onclick=()=>put(a.v,true);$('selfno').onclick=()=>put(a.v,false)}}
  else if(!a)e.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{const v=optsOf(q)[b.dataset.i][0];put(v,v===q.answer)});
  if(done)$('next').onclick=()=>{Z.i++;save();drawQuiz();scrollTo(0,document.querySelector('header').offsetHeight)}}
function result(e){const Z=S.quiz,bad=Z.ids.filter(i=>!Z.a[i]?.ok),good=Z.ids.length-bad.length,T={};
  for(const i of Z.ids){const t=tname(by[i].topic)||'';T[t]??=[0,0];T[t][1]++;if(Z.a[i]?.ok)T[t][0]++}
  const rows=Object.entries(T).sort((x,y)=>x[1][0]/x[1][1]-y[1][0]/y[1][1]);
  e.innerHTML=`<h2>${esc(bad.length?U.result:U.perfect)}</h2><p class="score"><bdi dir="ltr">${good} / ${Z.ids.length}</bdi></p>
  ${rows.map(([t,[g,n]])=>`<div class="tb"><span>${md(t)}</span><bdi dir="ltr">${g} / ${n}</bdi><div class="bar"><i style="width:${100*g/n}%"></i></div></div>`).join('')}
  <div class="row">${bad.length?`<button class="btn main" id="fix">${esc(f('retry_wrong',{n:bad.length}))}</button>`:''}<button class="btn" id="redo">${esc(U.retry_all)}</button><button class="btn" id="copy">${esc(U.copy)}</button></div><p class="src" style="margin-top:12px">${esc(U.copy_hint)}</p>
  <textarea id="out" readonly hidden style="width:100%;height:160px;font:inherit"></textarea>`;
  if(bad.length)$('fix').onclick=()=>begin(shuffle(bad));$('redo').onclick=()=>begin(shuffle(quiz.map(q=>q.id)));
  $('copy').onclick=async()=>{const say=(q,v)=>q.type==='mcq'?q.options[v]:q.type==='tf'?(v?U.true:U.false):v;
    const t=`${D.title}: ${good}/${Z.ids.length}\n`+rows.map(([t,[g,n]])=>`- ${t}: ${g}/${n}`).join('\n')+(bad.length?`\n\n${U.wrong_list}\n`+bad.map(i=>`- ${by[i].q}\n  ${U.your_answer}: ${say(by[i],Z.a[i]?.v)}`).join('\n'):'');
    try{await navigator.clipboard.writeText(t);$('copy').textContent=U.copied}catch{$('out').hidden=false;$('out').value=t;$('out').select()}}}

/* plan */
function drawPlan(){const now=iso(new Date()),n=plan.exam_date?Math.round((parse(plan.exam_date)-parse(now))/864e5):null,all=plan.days.flatMap((d,i)=>d.tasks.map((_,j)=>d.date+'/'+j)),k=all.filter(x=>S.plan[x]).length;
  $('v-plan').innerHTML=`<h2>${n===null?esc(U.plan):n>0?esc(f('days_left',{n})):n===0?esc(U.exam_today):esc(U.exam_over)}</h2><p class="src" id="pcount">${esc(f('tasks_done',{k,n:all.length}))}</p><div class="bar" style="margin-top:12px"><i id="pbar" style="width:${100*k/all.length}%"></i></div>`+
  plan.days.map(d=>`<div class="day${d.date===now?' today':''}"><h3>${esc(show(d.date))}<small>${d.date===now?esc(U.today)+' · ':''}${esc(f('minutes',{n:d.tasks.reduce((s,t)=>s+(t.minutes||0),0)}))}</small></h3><div>${d.tasks.map((t,j)=>`<label class="task"><input type="checkbox" id="p-${d.date}-${j}" data-k="${d.date}/${j}" ${S.plan[d.date+'/'+j]?'checked':''}><span>${t.kind?esc(U['k_'+t.kind])+': ':''}<bdi>${md(t.text)}</bdi></span><time>${esc(f('minutes',{n:t.minutes}))}</time></label>`).join('')}</div></div>`).join('')+
  (plan.exam_date?`<div class="day"><h3>${esc(show(plan.exam_date))}</h3><div><b>${esc(U.exam)}</b></div></div>`:'');
  $('v-plan').querySelectorAll('input').forEach(c=>c.onchange=()=>{S.plan[c.dataset.k]=c.checked;save();const k=all.filter(x=>S.plan[x]).length;$('pcount').textContent=f('tasks_done',{k,n:all.length});$('pbar').style.width=100*k/all.length+'%'})}

if(cards.length)deal(false);
if(quiz.length){if(!S.quiz||S.quiz.ids.some(i=>!by[i]||by[i].type==='mcq'&&S.quiz.o[i]?.length!==by[i].options.length))begin(quiz.map(q=>q.id));else drawQuiz()}
if(plan)drawPlan();
route();
}
</script>
</body>
</html>
~~~~
<!-- end -->

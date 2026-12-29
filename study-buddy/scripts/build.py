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

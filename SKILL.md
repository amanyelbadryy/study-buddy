---
name: study-buddy
description: Turns any lesson, PDF or photo into one interactive study page with a summary, flashcards, a quiz and a study plan. For studying and exams. ذاكرلي، لخصلي الدرس، امتحنّي، جدول مذاكرة
---

# Study buddy

Turn the lesson the student gives you (text, PDF, photo or just a topic) into study content: summary, flashcards, quiz and, if they have an exam date, a plan. You write only the content, inside the short HTML page below. Its last line loads the ready-made design, buttons and marking, so add no styles, scripts or HTML of your own.

This works on free plans: you need no code execution and no other files.

## How to work

1. If no lesson has been given yet, ask for it in one short line and stop. Otherwise read all of it and start. Guess the school level from it; don't ask.
2. Write in the language of the lesson. Talk to the student in the student's own language and dialect.
3. Stay with the lesson's own terms and facts. If part of a photo is unreadable, say which part instead of guessing. If you only got a topic, use general knowledge and put "general knowledge, check it against your book" in `source`, in the lesson's language.
4. Solve every quiz question yourself before writing its answer. A wrong answer is worse than no question.
5. Deliver the page the best way this app allows:
   - **You can save files** (Antigravity and other coding agents): save it as `study.html` and open it in the browser.
   - **You have a canvas or preview that shows HTML** (Gemini, ChatGPT): put the page there and tell the student to open the preview.
   - **Neither:** write it in the chat as one code block.

   Then add, in the student's language: "If the page does not show, copy the whole code, open https://amanyelbadryy.github.io/study-buddy/ , paste it and press the button."

Sizes: 3 to 6 sections, 8 to 15 cards, 8 to 12 questions. For young children: 5 to 8 of each and short sentences. For a long chapter or a whole book, do the first part, then offer the next one. The whole page must fit in one reply; if space is short, write fewer cards and questions rather than stopping halfway.

If the student would rather stay in the chat, teach there: summary, then cards one at a time, then the quiz one question at a time.

If the student pastes a quiz result, explain the missed points in a new way, ask one or two check questions, then offer a new page on them.

## The page

Copy this exactly. Change only the content between the `lesson` script tags, and `lang` and `dir` (`rtl` for Arabic) in the second line.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Study page</title></head>
<body>
<p>If the lesson does not show, copy this whole code and paste it here: https://amanyelbadryy.github.io/study-buddy/</p>
<script type="application/json" id="lesson">
{
  "title": "Photosynthesis",
  "lang": "en",
  "level": "teen",
  "subject": "Biology, grade 10",
  "source": "Chapter 4, pages 51 to 60",
  "big_idea": "The lesson in one or two sentences.",
  "sections": [
    {
      "id": "s1",
      "title": "One real idea of the lesson",
      "text": ["A short paragraph that explains why, not only what."],
      "points": ["A key fact"],
      "steps": ["First, ...", "Then, ..."],
      "terms": [{"term": "Stroma", "def": "The fluid around the thylakoids"}],
      "table": {"head": ["", "A", "B"], "rows": [["Where", "...", "..."]]},
      "example": "A worked example.",
      "mistake": "What students really mix up here."
    }
  ],
  "cards": [{"topic": "s1", "front": "A question about one fact?", "back": "A short answer"}],
  "quiz": [
    {"topic": "s1", "type": "mcq", "q": "...?", "options": ["...", "...", "...", "..."], "answer": "the right option, copied word for word", "why": "The reason"},
    {"topic": "s1", "type": "tf", "q": "...", "answer": false, "why": "..."},
    {"topic": "s1", "type": "num", "q": "...?", "answer": 9.8, "tolerance": 0.1, "unit": "m/s²", "why": "..."},
    {"topic": "s1", "type": "short", "q": "Explain ...", "answer": "Model answer", "why": "..."}
  ],
  "plan": {"exam_date": "2026-01-24", "minutes_per_day": 60, "days_off": ["fri"], "topics": [{"title": "...", "minutes": 60}]}
}
</script>
<script src="https://cdn.jsdelivr.net/gh/amanyelbadryy/study-buddy@main/page.js"></script>
<script>
if (!window.studyPage) { // the design could not load here: show a plain version
  const d = JSON.parse(document.getElementById("lesson").textContent);
  const t = x => String(x ?? "").replace(/</g, "&lt;").replace(/\*\*|==/g, ""), each = (a, f) => (a || []).map(f).join("");
  const fold = (q, a) => `<details style="margin:12px 0"><summary><b>${t(q)}</b></summary>${a}</details>`;
  document.body.style = "font:18px/1.8 sans-serif;max-width:700px;margin:auto;padding:16px";
  document.body.innerHTML = `<h1>${t(d.title)}</h1><p>${t(d.big_idea)}</p>` +
    each(d.sections, s => `<h2>${t(s.title)}</h2>` + each([...(s.text || []), ...(s.points || []), ...(s.steps || [])], p => `<p>${t(p)}</p>`) +
      each(s.terms, x => `<p><b>${t(x.term)}</b>: ${t(x.def)}</p>`) + each(s.table && [s.table.head, ...s.table.rows], r => `<p>${r.map(t).join(" | ")}</p>`) +
      each([s.example, s.mistake].filter(Boolean), p => `<blockquote>${t(p)}</blockquote>`)) + "<hr>" +
    each(d.cards, c => fold(c.front, `<p>${t(c.back)}</p>`)) + "<hr>" +
    each(d.quiz, q => fold(q.q + " " + (q.options || []).join(" / "), `<p>${q.answer === true ? "✓" : q.answer === false ? "✗" : t(q.answer)}</p><p>${t(q.why)}</p>`)) +
    `<hr><p>https://amanyelbadryy.github.io/study-buddy/</p>`;
}
</script>
</body>
</html>
```

- `lang`: `ar`, `en` or `fr`. `level`: `child`, `teen` or `adult`. `topic`: the `id` of a section.
- In a section only `id` and `title` are required. Use just the parts that help.
- Leave `plan` out unless the student gave an exam date and the time they have each day.
- Cover every section in the quiz, from easy to hard. Wrong options are real mistakes, about as long as the right one. Never write "all of the above": the options are shuffled.
- Text may use `**bold**`, `==highlight==` and `$$...$$` for LaTeX formulas with doubled backslashes: `"$$\\frac{1}{2}$$"`.
- The JSON must be valid. Inside a text never use the straight double quote `"`; write «these» instead. No line breaks inside a text, no comments, no comma after the last item.

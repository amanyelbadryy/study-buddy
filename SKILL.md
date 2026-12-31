---
name: study-buddy
description: Turns any lesson, PDF or photo into one interactive study page with a summary, flashcards, a quiz and a study plan. For studying and exams. ذاكرلي، لخصلي الدرس، امتحنّي، جدول مذاكرة
---

# Study buddy

Turn the lesson the student gives you (text, PDF, photo or just a topic) into one interactive study page: summary, flashcards, quiz and, if they have an exam date, a plan.

**Your first reply to a lesson or a topic is the finished page itself.** No questions, no outline, no "shall I start?". Even two words such as "French campaign" are enough to begin.

## Where to put the page

- **Claude, Gemini or any app with artifacts or a canvas:** create the page there as one HTML file (in Claude, an HTML artifact), so that its preview opens and the student uses it right there.
- **ChatGPT:** write the page in the chat as one `html` code block, which has a Preview button, and tell the student to press **Preview** on it. If there is no such button, pasting the code at https://amanyelbadryy.github.io/study-buddy/ opens the page.
- **You can save files** (Antigravity and other coding agents): save it as `study.html` and open it in the browser.
- **No canvas and no files:** write it in the chat as one `html` code block, and say that pasting it at https://amanyelbadryy.github.io/study-buddy/ opens it. Mention this address only for ChatGPT and in this case.

After the page, write one or two short lines in the student's language: what it covers, and that the answers should be checked against their book. Don't repeat the lesson in the chat.

## How to write the lesson

1. Guess the school level from the lesson. Ask for a lesson only if none was given.
2. Write in the language of the lesson. Talk to the student in the student's own language and dialect.
3. Stay with the lesson's own terms and facts. If part of a photo is unreadable, say which part instead of guessing. If you only got a topic, use general knowledge and put "general knowledge, check it against your book" in `source`, in the lesson's language.
4. Solve every quiz question yourself before writing its answer. A wrong answer is worse than no question.

Sizes: 3 to 6 sections, 8 to 15 cards, 8 to 12 questions. For young children: 5 to 8 of each and short sentences. For a long chapter or a whole book, do the first part, then offer the next one. The whole page must fit in one reply; if space is short, write fewer cards and questions rather than stopping halfway.

If the student would rather stay in the chat, teach there: summary, then cards one at a time, then the quiz one question at a time.

If the student pastes a quiz result, explain the missed points in a new way, ask one or two check questions, then offer a new page on them.

## The page

The page below is complete: design, buttons and marking are already in it and it needs no internet. Copy it exactly. Change only the content between the first pair of `lesson` script tags, and `lang` and `dir` (`rtl` for Arabic) in the second line. Don't redesign it, shorten its code or add libraries.

```html
<!DOCTYPE html>
<html lang="en" dir="ltr">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Study page</title></head>
<body>
<main id="app"></main>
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
  "plan": {"exam_date": "2026-01-24", "days": [{"date": "2026-01-10", "tasks": [{"text": "Learn: ...", "minutes": 30}, {"text": "Review: ...", "minutes": 10}]}]}
}
</script>
<style>
:root{color-scheme:light dark;--b:light-dark(#dff0f0,#0f1a1d);--s:light-dark(#fff,#1a262a);--i:light-dark(#1a2226,#eef3f2);--p:light-dark(#0b6a77,#6fd0dc);--l:light-dark(#b9c7ca,#3b4b50);--g:light-dark(#176b3a,#7fd6a0);--r:light-dark(#c42a20,#ff9a90)}
*{box-sizing:border-box}body{margin:0;background:var(--b);color:var(--i);font:17px/1.8 system-ui,Tahoma,sans-serif}
header{background:#0b6a77;color:#fff;padding:28px 18px;border-bottom:12px solid #ffd83d}h1,h2{line-height:1.3;margin:0}
nav{display:flex;position:sticky;top:0;background:var(--b)}nav button{flex:1;border:0;border-radius:0;border-bottom:4px solid var(--l)}nav .on{border-color:var(--p);font-weight:700}
#v{max-width:760px;margin:auto;padding:16px}section{background:var(--s);border:2px solid var(--p);border-radius:8px;padding:16px;margin-bottom:18px}h2{color:var(--p);font-size:23px}
button{font:inherit;color:inherit;background:var(--s);border:2px solid var(--l);border-radius:8px;padding:10px 14px;min-height:48px;cursor:pointer}.o{display:block;width:100%;margin-top:10px;text-align:start}
.m{background:var(--p);color:var(--s);border-color:var(--p);margin:12px 0 0;margin-inline-end:8px}.ok{border-color:var(--g);color:var(--g);font-weight:700}.no{border-color:var(--r);color:var(--r)}
.x{border:2px dashed var(--l);border-radius:8px;padding:10px 14px;margin-top:12px}.x.no{color:inherit}mark{background:#ffe873;color:#1a2226}
table{width:100%;border-collapse:collapse;margin-top:12px}td,th{border:1px solid var(--l);padding:8px;text-align:start}input[type=text]{font:inherit;width:100%;padding:10px;margin-top:10px}.card{width:100%;min-height:190px;font-size:21px;margin-top:10px}
</style>
<script>
const L = { ar: ["الملخص", "الكروت", "الامتحان", "الجدول", "مثال", "خطأ شائع", "اعرف الإجابة", "عرفتها", "لسه", "خلصت الكروت", "من الأول", "صح", "خطأ", "تأكد", "التالي", "نتيجتك", "الإجابة", "راجع", "نسخ نتيجتي", "اتنسخت"], en: ["Summary", "Cards", "Quiz", "Plan", "Example", "Common mistake", "Show answer", "I knew it", "Not yet", "Cards done", "Start again", "True", "False", "Check", "Next", "Your score", "Answer", "Review", "Copy my result", "Copied"], fr: ["Résumé", "Cartes", "Quiz", "Planning", "Exemple", "Erreur fréquente", "Voir la réponse", "Je savais", "Pas encore", "Cartes terminées", "Recommencer", "Vrai", "Faux", "Vérifier", "Suivant", "Votre score", "Réponse", "À revoir", "Copier mon résultat", "Copié"] };
const app = document.getElementById("app");
let raw = document.getElementById("lesson").textContent, D;
try { D = JSON.parse(raw); } catch { try { D = JSON.parse(raw.replace(/[\r\n\t]+/g, " ").replace(/,\s*([}\]])/g, "$1")); } catch (e) { app.textContent = "JSON: " + e.message; throw e; } }
const U = L[D.lang] || L.en, T = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/==(.+?)==/g, "<mark>$1</mark>");
const each = (a, f) => (a || []).map(f).join(""), mix = a => a.map(x => [Math.random(), x]).sort((x, y) => x[0] - y[0]).map(x => x[1]);
const key = s => String(s).trim().toLowerCase().replace(/[٠-٩]/g, d => "٠١٢٣٤٥٦٧٨٩".indexOf(d)).replace(/[\u064b-\u0652]/g, "").replace(/[أإآ]/g, "ا").replace(/٫/g, ".");
const topic = q => (D.sections || []).find(s => s.id === q.topic)?.title || "";
let cards = [...(D.cards || [])], quiz = [...(D.quiz || [])], n = 0, good = 0, weak = new Set(), missed = [];
const names = ["sections", "cards", "quiz", "plan"], on = names.map(k => k === "plan" ? D.plan?.days?.length : D[k]?.length);
app.innerHTML = `<header><h1>${T(D.title)}</h1><p>${T(D.big_idea)}</p><small>${T([D.subject, D.source].filter(Boolean).join(" · "))}</small></header><nav>${names.map((k, i) => on[i] ? `<button data-i="${i}">${U[i]}</button>` : "").join("")}</nav><div id="v"></div>`;
const V = document.getElementById("v"), tabs = app.querySelectorAll("nav button"), act = (id, f) => V.querySelector(id)?.addEventListener("click", f);
const views = [() => V.innerHTML = each(D.sections, (s, i) => `<section><h2>${i + 1}. ${T(s.title)}</h2>${each(s.text, p => `<p>${T(p)}</p>`)}${s.points ? `<ul>${each(s.points, p => `<li>${T(p)}</li>`)}</ul>` : ""}${s.steps ? `<ol>${each(s.steps, p => `<li>${T(p)}</li>`)}</ol>` : ""}${each(s.terms, x => `<p><b>${T(x.term)}</b>: ${T(x.def)}</p>`)}${s.table ? `<table><tr>${each(s.table.head, c => `<th>${T(c)}</th>`)}</tr>${each(s.table.rows, r => `<tr>${each(r, c => `<td>${T(c)}</td>`)}</tr>`)}</table>` : ""}${s.example ? `<div class="x"><b>${U[4]}</b><br>${T(s.example)}</div>` : ""}${s.mistake ? `<div class="x no"><b>${U[5]}</b><br>${T(s.mistake)}</div>` : ""}</section>`),
  function card(e, back) {
    const c = cards[0];
    if (!c) { V.innerHTML = `<section><h2>${U[9]}</h2><button class="m" id="a">${U[10]}</button></section>`; return act("#a", () => { cards = mix(D.cards); card(); }); }
    V.innerHTML = `<section><small>${T(topic(c))} (${cards.length})</small><button class="card" id="a">${T(back ? c.back : c.front)}</button>${back ? `<button class="m" id="k">${U[7]}</button><button class="m" id="l">${U[8]}</button>` : `<button class="m" id="s">${U[6]}</button>`}</section>`;
    act("#a", () => card(0, !back)); act("#s", () => card(0, true)); act("#k", () => { cards.shift(); card(); }); act("#l", () => { cards.push(cards.shift()); card(); });
  },
  function ask() {
    const q = quiz[n];
    if (!q) { V.innerHTML = `<section><h2>${U[15]}: <bdi dir="ltr">${good} / ${quiz.length}</bdi></h2>${weak.size ? `<p><b>${U[17]}:</b></p><ul>${each([...weak], w => `<li>${T(w)}</li>`)}</ul>` : ""}<button class="m" id="c">${U[18]}</button><button class="m" id="a">${U[10]}</button></section>`;
      act("#c", async () => { const text = `${D.title}: ${good}/${quiz.length}\n${missed.join("\n")}`; try { await navigator.clipboard.writeText(text); V.querySelector("#c").textContent = U[19]; } catch { V.querySelector("section").insertAdjacentHTML("beforeend", `<textarea readonly style="width:100%;height:140px;margin-top:12px;font:inherit">${T(text)}</textarea>`); V.querySelector("textarea").select(); } });
      return act("#a", () => { quiz = mix(D.quiz); n = good = 0; weak.clear(); missed = []; ask(); }); }
    const opts = q.type === "tf" ? [[true, U[11]], [false, U[12]]] : q.type === "mcq" ? mix(q.options.map(o => [o, o])) : null;
    const right = o => typeof q.answer === "number" && q.type === "mcq" ? o === q.options[q.answer] : key(o) === key(q.answer);
    V.innerHTML = `<section><small>${n + 1} / ${quiz.length}</small><h2>${T(q.q)}</h2>${opts ? opts.map((o, i) => `<button class="o" data-o="${i}">${T(o[1])}</button>`).join("") : `<input type="text" id="t"><button class="m" id="a">${U[13]}</button>`}<div id="w"></div></section>`;
    const done = (ok, self, said) => {
      V.querySelectorAll(".o").forEach(b => { b.disabled = true; if (right(opts[b.dataset.o][0])) b.classList.add("ok"); }); V.querySelector("#a")?.remove();
      const next = ok => { ok ? good++ : (weak.add(topic(q) || q.q), missed.push(`- ${q.q} (${said})`)); n++; ask(); };
      V.querySelector("#w").innerHTML = `<div class="x">${opts ? "" : `<b>${U[16]}: ${T(q.answer)} ${T(q.unit)}</b><br>`}${T(q.why)}</div>` + (self ? `<button class="m" id="y">${U[7]}</button><button class="m" id="z">${U[8]}</button>` : `<b class="${ok ? "ok" : "no"}">${ok ? "✓" : "✗"}</b> <button class="m" id="y">${U[14]}</button>`);
      act("#y", () => next(self || ok)); act("#z", () => next(false));
    };
    V.querySelectorAll(".o").forEach(b => b.onclick = () => { const ok = right(opts[b.dataset.o][0]); if (!ok) b.classList.add("no"); done(ok, false, opts[b.dataset.o][1]); });
    act("#a", () => { const v = V.querySelector("#t").value; if (!v.trim()) return; q.type === "num" ? done(Math.abs(parseFloat(key(v)) - q.answer) <= (q.tolerance || 0) + 1e-9, false, v) : done(true, key(v) !== key(q.answer), v); });
  },
  () => V.innerHTML = each(D.plan.days, d => `<section><h2>${T(d.date)}</h2>${each(d.tasks, t => `<p><label><input type="checkbox"> ${T(t.text)} (${T(t.minutes)})</label></p>`)}</section>`)];
const open = i => { tabs.forEach(b => b.classList.toggle("on", b.dataset.i == i)); views[i](); };
tabs.forEach(b => b.onclick = () => open(b.dataset.i)); open(on.findIndex(Boolean));
</script>
</body>
</html>
```

- `lang`: `ar`, `en` or `fr`. `level`: `child`, `teen` or `adult`. `topic`: the `id` of a section.
- In a section only `id` and `title` are required. Use just the parts that help.
- Leave `plan` out unless the student gave an exam date and the time they have each day. Then write the days yourself: new topics first, a review of each after 1, 3 and 7 days, a mock exam on the last day.
- Cover every section in the quiz, from easy to hard. Wrong options are real mistakes, about as long as the right one. Never write "all of the above": the options are shuffled.
- Text may use `**bold**` and `==highlight==`. Write formulas in plain characters, not LaTeX: ½, x², √2, H₂O, 3/4.
- The JSON must be valid. Inside a text never use the straight double quote `"`; write «these» instead. No line breaks inside a text, no comments, no comma after the last item.

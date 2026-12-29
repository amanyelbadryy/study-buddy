# Content format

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

## Notes

- **Everything inside a section except `id` and `title` is optional.** They appear in the order shown above.
- **`topic`** is a section `id`. With no sections, it is the topic's name as the student should read it.
- **`lang`**: `ar`, `en` and `fr` have built-in labels. For any other language, translate the labels in `assets/ui.json` into a `ui` object in the content file; the script lists the missing ones. `letters` is the row of option letters. Placeholders such as `{n}` stay as they are.
- **`answer` in `mcq`** is the 0-based position of the right option. Options are shuffled on the page.
- **`num`** accepts Arabic or Western digits. Say in the question which unit and rounding you want.
- **`short`** is marked automatically only on an exact match with `answer` or `accept`; otherwise the student compares and marks it. Use it for "explain" and "define" questions.
- **`exam_date`** may be left out: the plan then runs until the topics and their reviews are done. For an exam tomorrow or today, leave `plan` out and give a short order of work in chat.
- To write the days yourself, replace everything in `plan` but `exam_date` with `"days": [{"date": "2026-01-10", "tasks": [{"kind": "learn", "text": "...", "minutes": 30}]}]`. `kind` is `learn`, `review` or `mock`, and may be left out.

## Text markup

`**bold**`, `==highlight==`, `` `code` ``, `\n` for a line break, and `$$...$$` for a formula in LaTeX, inline. In JSON each LaTeX backslash is doubled: `"$$\\frac{1}{2}mv^2$$"`. Put no Arabic words inside a formula; they go in the sentence around it. A unit that follows a formula goes inside it: `$$a = 3\\ \\text{m/s}^2$$`. HTML is shown as text, except in `figure.svg`.

## Figures

Set a `viewBox` about 600 wide, and labels of at least 16 units so that they can be read on a phone. Use `currentColor` for lines and text, since the page has a dark mode, and give filled shapes a colour that works with it. No scripts, links or outside images.

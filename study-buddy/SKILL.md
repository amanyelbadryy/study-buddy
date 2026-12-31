---
name: study-buddy
description: Turns any lesson, lecture, PDF, slides, photo of notes or topic into one interactive study page with a clear summary, spaced-repetition flashcards, a self-correcting quiz that shows weak spots, and a dated study plan up to the exam. Works for any level (primary to university) and in the language of the material, right-to-left included. Use it whenever someone wants to study, revise, memorise, be quizzed, prepare for an exam, or understand and summarise course material, even if they only upload a chapter and say "help me with this" or ask for just one part such as flashcards or a timetable. Also use it when a student pastes a quiz result back. Arabic requests too - ذاكرلي، عاوز أذاكر، لخصلي الدرس، اشرحلي الفصل ده، اعملي أسئلة، امتحنّي، بطاقات مراجعة، جدول مذاكرة، عندي امتحان، ساعد ابني يذاكر. Not for academic research reports, writing an essay for the student, or a teacher's printable exam in Word or PDF.
---

# Study buddy

Produce one interactive page a student can open on a phone: **Summary**, **Cards**, **Quiz**, **Plan**. You write the content as JSON; `scripts/build.py` checks it, works out the plan's dates and builds the page. Don't write your own HTML: the template is styled like a printed study booklet (cover with contents, one colour per section, framed definitions and examples) and already handles right-to-left text, dark mode, card scheduling, marking and saved progress.

## 1. Find out what matters

Read whatever the student gave you first, all of it. Then ask, in one go, only for what you still lack:

- **Level**: school year or university course. Often clear from the material.
- **Exam date and minutes free per day**: needed only for the plan.
- **The material**, if they named only a topic. Say that their own book or notes give a better match with their exam, and offer to go ahead from general knowledge.

If they are in a hurry or don't answer, carry on: infer the level, leave the plan out, and say so. A student who asked for only one part (just cards, just a timetable) gets a page with only that part; the page hides empty tabs.

For a whole book or term, don't squeeze it into one page. Propose a page per chapter, plus one plan covering everything, and start with the chapter they need first.

## 2. Write the content

Read `references/content-format.md` for the fields, then write `content.json`.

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

```bash
python <skill-folder>/scripts/build.py content.json study.html
```

Fix every ERROR, and read each WARNING as a question about quality. Then reread the quiz as a strict teacher would: solve each question yourself from the source, without looking at the key, and compare.

## 4. Deliver

If a tool can publish a page (artifacts, canvas), publish `study.html` with it, since a link opens on a phone. Otherwise send the file. A teacher making the page for a class needs a link that students can open: say how to share it (in Claude: Share, anyone with the link, copy the link), or tell them to send the file itself. Then, in chat, in a few lines: what the page covers, anything you were unsure about or left out, and where to start today. Mention that progress is saved in that browser on that device only.

## 5. Keep going

The quiz's "Copy my result" button gives the student text to paste back. When it arrives, look for the misunderstanding behind the missed questions, explain that differently from the first time (another example, a picture, smaller steps), check with one or two questions in chat, then offer a new page on the weak topics.

To change an existing page, edit its `content.json` and rebuild. Keep `key` and the ids of unchanged cards and questions, because saved progress is attached to them; when republishing, update the same page rather than making a new one.

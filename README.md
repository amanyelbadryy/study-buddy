# study-buddy

<div dir="rtl">

سكيل لـ Claude تساعد على المذاكرة. تبعت لها درسًا أو ملف PDF أو صورة من الكتاب أو اسم موضوع، فتطلع صفحة تفاعلية واحدة بشكل ملزمة ملونة، تتفتح على الموبايل، وفيها:

- **الملخص:** شرح مقسم بأمثلة ورسومات والأخطاء الشائعة.
- **البطاقات:** مراجعة متكررة على فترات متباعدة.
- **الاختبار:** تصحيح فوري مع شرح السبب ونقاط الضعف.
- **الجدول:** خطة مذاكرة بالتواريخ لحد يوم الامتحان.

تناسب كل المراحل من الابتدائي للجامعة، والصفحة بتطلع بلغة المادة.

## التركيب

**في تطبيق Claude:** نزّل ملف [`study-buddy.skill`](study-buddy.skill) وارفعه من قسم السكيلز (Skills) في الإعدادات.

**في Claude Code:** انسخ مجلد `study-buddy` إلى المسار ده:

</div>

```text
~/.claude/skills/
```

<div dir="rtl">

## الاستخدام

- «ذاكرلي الدرس ده»
- «اعملي أسئلة على الفصل التالت»
- «عندي امتحان علوم يوم 15 وفاضي ساعة كل يوم، اعملي جدول»

</div>

![Preview of a lesson page](examples/preview.png)

## In English

A Claude skill that turns any lesson, PDF, photo of notes or topic into one interactive study page: summary, spaced-repetition flashcards, self-correcting quiz, and a dated study plan. Labels are built in for Arabic, English and French, with right-to-left support.

Install: upload `study-buddy.skill` in Claude's Skills settings, or copy the `study-buddy` folder to `~/.claude/skills/` for Claude Code.

Build the sample page yourself (Python 3, no packages needed):

```bash
python3 study-buddy/scripts/build.py examples/common-denominators.json lesson.html
```

| Path | What it is |
|---|---|
| `study-buddy/SKILL.md` | The instructions Claude follows |
| `study-buddy/scripts/build.py` | Checks the content, works out the plan, builds the page |
| `study-buddy/assets/` | Page template and interface labels |
| `study-buddy/references/content-format.md` | The content file's format |
| `study-buddy.skill` | The same folder, packaged for upload |

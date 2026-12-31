# study-buddy

<div dir="rtl">

‏Skill بتساعد المدرسين والطلبة. ابعتلها درس أو ملف PDF أو صورة من الكتاب أو اسم موضوع، وهي تعمللك صفحة تفاعلية واحدة بتتفتح على الموبايل، وفيها:

- **الملخص:** شرح متقسم بأمثلة ورسومات والأخطاء الشائعة.
- **الكروت:** مراجعة متكررة على فترات متباعدة.
- **الامتحان:** تصحيح فوري مع شرح السبب ونقاط الضعف.
- **الجدول:** خطة مذاكرة بالتواريخ لحد يوم الامتحان.

تنفع من ابتدائي لحد الجامعة، والصفحة بتطلع بلغة المادة.

## نزّلها

1. افتح ملف **[SKILL.md](SKILL.md)**.
2. **على الموبايل:** دوس على **⋯** اللي قصاد كلمة Preview، واختار **Download**.
   **على الكمبيوتر:** دوس على سهم التنزيل اللي فوق الملف.

ملف واحد بيشتغل في كل البرامج، ومعمول عشان الحسابات المجانية.

## استخدمها

**في Claude**
1. افتح محادثة جديدة، ودوس على **+**، وارفع ملف SKILL.md.
2. ابعت الدرس، والصفحة هتظهر جنب المحادثة.

**في Gemini**
1. افتح محادثة جديدة، ودوس على **+** اللي جنب خانة الكتابة، واختار **Canvas**. لو مش باينة، هتلاقيها جوه **More tools**.
2. دوس على **+** تاني، وارفع ملف SKILL.md.
3. ابعت الدرس، والصفحة هتظهر جنب المحادثة.

**في ChatGPT**
1. افتح محادثة جديدة، ودوس على **+**، واختار **Add photos & files**، وارفع ملف SKILL.md.
2. ابعت الدرس.
3. لما الكود يظهر، دوس عليه **Preview**.

الدرس ممكن يكون صورة أو ملف أو كلام أو اسمه بس. واكتب معاه:

> اتبع الملف، وذاكرلي الدرس ده

## لو حاجة ما اشتغلتش

- **مفيش معاينة:** انسخ الكود كله، والصقه في [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/)، ودوس «اعمل الصفحة».
- **خلصت حد رفع الملفات المجاني:** دوس «انسخ التعليمات» في [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/)، والصقها في المحادثة بدل الملف.
- **Gemini:** ارفق الملف في المحادثة، وما ترفعوش في قسم Skills، لأنه [لسه مش بيشتغل مع Canvas](https://support.google.com/gemini/answer/18560919?hl=en).

أماكن الزراير وحدود الاستخدام المجاني بتختلف حسب البرنامج وحسابك.

## للطالب

1. صوّر الدرس وابعته، واكتب «ذاكرلي الدرس ده».
2. اقرا الملخص، وراجع بالكروت، وامتحن نفسك.
3. لو غلطت، دوس «نسخ نتيجتي» والصقها في المحادثة، وهتشرحلك اللي وقع منك.

ممكن كمان تكتب: «عندي امتحان علوم يوم 15 وفاضي ساعة كل يوم، اعمللي جدول».

## للمدرس

1. ابعت الدرس واكتب «اعمللي صفحة للدرس ده لطلابي».
2. راجع الأسئلة والإجابات بنفسك.
3. دوس Share، واختار أي حد معاه اللينك، وانسخ اللينك وابعته لطلابك. في Claude المجاني ممكن تلاقي الزرار اسمه Publish.
4. مفيش Share؟ الصق الكود في [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/)، وهي تعمللك لينك أو ملف تبعته.

## لو بتستخدم برامج متقدمة

- **Antigravity:** حط الملف جوه مشروعك في `.agents/skills/study-buddy/SKILL.md`.
- **Claude Skills:** نزّل [`study-buddy.skill`](study-buddy.skill) وارفعه من Customize ثم Skills، وشغّل Code execution من الإعدادات. دي النسخة الكاملة، وفيها رسومات وبتحفظ تقدّم الطالب.

</div>

![Preview of a lesson page](examples/preview.png)

## In English

A skill for teachers and students that turns any lesson, PDF, photo of notes or topic into one interactive study page: summary, spaced-repetition flashcards, self-correcting quiz, and a dated study plan. Labels are built in for Arabic, English and French, with right-to-left support.

Made to work on free plans. `SKILL.md` holds the whole page, so the result works in a canvas preview with no internet access.

- **Claude, ChatGPT, Gemini:** download [SKILL.md](SKILL.md), start a new chat (in Gemini, select Canvas first), attach the file with the lesson and write "Follow the file and help me study this". In ChatGPT, press Preview on the code block. Gemini's own Skills section does not work with Canvas yet, so attach the file instead.
- **Antigravity:** put it in `.agents/skills/study-buddy/`.
- **Full version for Claude Skills:** [`study-buddy.skill`](study-buddy.skill), uploaded in Customize > Skills with code execution on. For Claude Code, copy the `study-buddy` folder to `~/.claude/skills/`.
- **If you get code instead of a page**, paste it at [amanyelbadryy.github.io/study-buddy](https://amanyelbadryy.github.io/study-buddy/). It also makes a link or a file to share.

| Path | What it is |
|---|---|
| `SKILL.md` | The light version, for any app |
| `study-buddy.skill`, `study-buddy/` | The full version for Claude and its source |
| `index.html`, `page.js` | The page for pasting code, and the same builder as a script |
| `web/`, `tools/make_single_file.py` | Sources of the files above, and the script that rebuilds them |
| `examples/` | A sample lesson |

Build the sample page yourself (Python 3, no packages needed):

```bash
python3 study-buddy/scripts/build.py examples/common-denominators.json lesson.html
```

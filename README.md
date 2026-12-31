# study-buddy

<div dir="rtl">

‏Skill بتساعد المدرسين والطلبة. ابعتلها درس أو ملف PDF أو صورة من الكتاب أو اسم موضوع، وهي تعمللك صفحة تفاعلية واحدة بتتفتح على الموبايل، وفيها:

- **الملخص:** شرح متقسم بأمثلة ورسومات والأخطاء الشائعة.
- **الكروت:** مراجعة متكررة على فترات متباعدة.
- **الامتحان:** تصحيح فوري مع شرح السبب ونقاط الضعف.
- **الجدول:** خطة مذاكرة بالتواريخ لحد يوم الامتحان.

تنفع من ابتدائي لحد الجامعة، والصفحة بتطلع بلغة المادة.

## استخدمه فين؟

معمولة عشان تشتغل على الحسابات المجانية. **ملف واحد لكل البرامج: [SKILL.md](SKILL.md)** (افتحه ودوس على سهم التنزيل، وسيب اسمه زي ما هو).

| البرنامج | تعمل إيه |
|---|---|
| **Gemini** | محادثة جديدة، اختار Canvas من الأدوات، ارفق الملف، وابعت الدرس. ما ترفعوش في قسم Skills، لأنه [لسه مش بيشتغل مع Canvas](https://support.google.com/gemini/answer/18560919?hl=en) |
| **ChatGPT** | محادثة جديدة، اختار Canvas من الأدوات، ارفق الملف، وابعت الدرس |
| **Antigravity** | حط الملف جوه مشروعك في `.agents/skills/study-buddy/SKILL.md`، وهو هيحفظ الصفحة ويفتحها |
| **Claude** | نزّل [`study-buddy.skill`](study-buddy.skill) بداله، وارفعه من Customize ثم Skills. شغّل Code execution من الإعدادات الأول |
| **أي شات تاني** | ارفق الملف، أو انسخ التعليمات من [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/) والصقها |

لو أرفقت الملف في المحادثة، اكتب معاه:

> اتبع التعليمات اللي في ملف SKILL.md، وذاكرلي الدرس ده

**طلعلك كود بدل الصفحة؟** دوس Preview لو ظاهر. لو مش ظاهر، انسخ الكود كله، والصقه في [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/)، ودوس «اعمل الصفحة».

أماكن الزراير وحدود الاستخدام المجاني بتختلف حسب البرنامج وحسابك.

## للطالب

1. صوّر الدرس وابعته، واكتب «ذاكرلي الدرس ده».
2. اقرا الملخص، وراجع بالكروت، وامتحن نفسك.
3. لو غلطت، دوس «نسخ نتيجتي» والصقها في المحادثة، وهتشرحلك اللي وقع منك.

ممكن كمان تكتب: «عندي امتحان علوم يوم 15 وفاضي ساعة كل يوم، اعمللي جدول».

## للمدرس

1. ابعت الدرس واكتب «اعمللي صفحة للدرس ده لطلابي».
2. راجع الأسئلة والإجابات بنفسك.
3. الصق الكود في [صفحة التحويل](https://amanyelbadryy.github.io/study-buddy/)، ودوس «انسخ اللينك للطلبة» وابعته لطلابك. لو اللينك اتقطع، دوس «نزّل الصفحة ملف» وابعت الملف.
4. في Claude: ممكن تدوس Share، وتختار أي حد معاه اللينك، وتنسخ اللينك.

</div>

![Preview of a lesson page](examples/preview.png)

## In English

A skill for teachers and students that turns any lesson, PDF, photo of notes or topic into one interactive study page: summary, spaced-repetition flashcards, self-correcting quiz, and a dated study plan. Labels are built in for Arabic, English and French, with right-to-left support.

Made to work on free plans. `SKILL.md` holds the whole page, so the result works in a canvas preview with no internet access.

- **Gemini, ChatGPT, Antigravity and other apps: [SKILL.md](SKILL.md).** In Gemini and ChatGPT, start a chat with Canvas selected and attach it with the lesson (Gemini skills do not work with Canvas yet). In Antigravity, put it in `.agents/skills/study-buddy/`.
- **Claude: [`study-buddy.skill`](study-buddy.skill)**, uploaded in Customize > Skills with code execution on. For Claude Code, copy the `study-buddy` folder to `~/.claude/skills/`.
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

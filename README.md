# study-buddy

<div dir="rtl">

‏Skill بتساعد المدرسين والطلبة. ابعتلها درس أو ملف PDF أو صورة من الكتاب أو اسم موضوع، وهي تعمللك صفحة تفاعلية واحدة بتتفتح على الموبايل، وفيها:

- **الملخص:** شرح متقسم بأمثلة ورسومات والأخطاء الشائعة.
- **الكروت:** مراجعة متكررة على فترات متباعدة.
- **الامتحان:** تصحيح فوري مع شرح السبب ونقاط الضعف.
- **الجدول:** خطة مذاكرة بالتواريخ لحد يوم الامتحان.

تنفع من ابتدائي لحد الجامعة، والصفحة بتطلع بلغة المادة.

## نزّل الملف

**ملف واحد لكل البرامج: [SKILL.md](SKILL.md)**

افتح الملف ودوس على سهم التنزيل اللي فوقه على اليمين. سيب اسمه زي ما هو.

## استخدمه فين؟

| البرنامج | تعمل إيه |
|---|---|
| **Claude** | من الموقع: Customize ثم Skills ثم ‎+‎ ثم Create skill ثم Upload a skill، وارفع الملف |
| **Gemini** | من الموقع: صفحة Skills ثم Create ثم Upload، وارفع الملف |
| **ChatGPT** | لو قسم Skills ظاهر في حسابك، ارفع الملف منه. لو مش ظاهر، ارفق الملف في المحادثة |
| **أي شات تاني بيقبل ملفات** | ارفق الملف في المحادثة مع الدرس |

لو هترفق الملف في المحادثة، اكتب معاه:

> اتبع التعليمات اللي في ملف SKILL.md، وذاكرلي الدرس ده

أماكن الزراير ممكن تختلف حسب نسختك وحسابك. ولو البرنامج مش بيقدر يعمل صفحات، هيذاكر معاك جوه المحادثة نفسها.

## للطالب

1. صوّر الدرس وابعته، واكتب «ذاكرلي الدرس ده».
2. اقرا الملخص، وراجع بالكروت، وامتحن نفسك.
3. لو غلطت، دوس «نسخ نتيجتي» والصقها في المحادثة، وهتشرحلك اللي وقع منك.

ممكن كمان تكتب: «عندي امتحان علوم يوم 15 وفاضي ساعة كل يوم، اعمللي جدول».

## للمدرس

1. ابعت الدرس واكتب «اعمللي صفحة للدرس ده لطلابي».
2. راجع الأسئلة والإجابات بنفسك.
3. في Claude: دوس Share، واختار أي حد معاه اللينك، وانسخ اللينك وابعته لطلابك. في الحساب المجاني ممكن تلاقي الزرار اسمه Publish.
4. لو طلعلك ملف HTML بدل لينك، ابعت الملف نفسه.

</div>

![Preview of a lesson page](examples/preview.png)

## In English

A skill for teachers and students that turns any lesson, PDF, photo of notes or topic into one interactive study page: summary, spaced-repetition flashcards, self-correcting quiz, and a dated study plan. Labels are built in for Arabic, English and French, with right-to-left support.

**One file for every app: [SKILL.md](SKILL.md).** Upload it in the Skills section of Claude, Gemini or ChatGPT (where your account has one), or attach it to a chat and write "Follow the instructions in SKILL.md and help me study this lesson".

For coding agents that read skills from a folder, copy the `study-buddy` folder to your skills folder, for example `~/.claude/skills/` for Claude Code.

| Path | What it is |
|---|---|
| `SKILL.md` | The whole skill in one file, for any app |
| `study-buddy.skill` | The same skill packaged for Claude |
| `study-buddy/` | The source: instructions, page builder, template, labels |
| `tools/make_single_file.py` | Rebuilds `SKILL.md` and `study-buddy.skill` after a change in `study-buddy/` |
| `examples/` | A sample lesson |

Build the sample page yourself (Python 3, no packages needed):

```bash
python3 study-buddy/scripts/build.py examples/common-denominators.json lesson.html
```

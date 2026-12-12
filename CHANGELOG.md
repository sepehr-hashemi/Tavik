# Changelog

[فارسی در پایین](#فارسی) · [Back to Tavik](README.md)

## 1.1.0 · 2026-12-12

Planning additions. Most of them came from comparing Tavik with another Persian guide to planning AI films; each was rewritten to fit Tavik's rules.

**Starting a project**
- Intake now checks where the user is starting from: a finished idea, a raw idea, no idea yet, or not sure.
- New **idea development** mode: five distinct ideas with loglines and their risks for AI production, then the logline (or an ad's tagline) built by generate, filter, rewrite.
- New **concept card**, approved before the script: title, logline, genre and tone, synopsis, characters, locations, conflict, ending.
- Intake asks for genre and tone, longer formats (short film, 5–15 minutes, documentary, animation, vertical series) and the video models the user has.

**Longer films**
- Structure chosen by length: Reels and ads as before; about 3 minutes in five beats; 5–15 minutes or longer in three acts with a scene list.
- Planning from the whole to the part: act, scene, shot.
- For films over about 3 minutes: a plot outline of 5 or 8 key points and a standard screenplay with `INT./EXT.` scene headings before the two-column script.
- Action lines show only what a camera can record.

**Pictures and prompts**
- Reference ("ingredients") mode: clips built from approved reference sheets where the tool supports it, with an acceptance criterion and a fallback; hero shots still start from a keyframe.
- First-and-last-frame transitions allowed between two approved keyframes, never from a frame taken out of a generated clip.
- Character reference sheets with 5–7 views; location and prop references; a story profile (history, motivation, arc) kept apart from the identity block.
- Visual bible: camera and film look, and words against the plastic AI look (grain, skin texture, held highlights).
- Shot list: one stated reason per shot, a references column, a camera-move budget of 2–3 moves in a short film, edited shots of about 3–5 seconds, and a table of shot sizes, angles and moves by dramatic job.
- Video prompts short and about motion; prompts delivered in batches of 5–10; regenerate only the failed shot.
- Prompt variables: fixed blocks in spreadsheet cells joined by a formula (Google Sheets, Notion, Airtable).

**Plan, sound and post**
- Quick budget estimate (shots × takes) and cutting shots on paper when it exceeds the budget.
- Choosing a video model per shot by the capability it needs, with examples to check; one model per scene where possible.
- Voice emotion settings and layered whispers for inner-voice scenes.
- Ambience bridged across cuts with room tone, J-cuts and L-cuts.
- One base look for the whole film; stylizing effects only in dream or memory scenes.
- 16:9 safe areas, and the central column to keep when a 16:9 film is also cut to 9:16.
- A pre-generation gate at the top of the production checklist.
- Four new high-risk scenes and four new audit patterns (now 45).

**Files**
- Claude Project instructions, knowledge file and short instructions updated. Knowledge-file section IDs are unchanged (KB-00 to KB-33); the rules are still 22.
- New `tools/build_knowledge_file.py` rebuilds the knowledge file from the Claude Project instructions.

## 1.0.0 · 2026-12-11

First public release: Claude Project instructions, knowledge file and short instructions; the FILM01 sample package; the old-vs-new comparison in Persian and English; usage guides; licenses.

---

<div dir="rtl">

## فارسی

### ۱.۱.۰ · ۲۱ آذر ۱۴۰۵

افزوده‌های برنامه‌ریزی. بیشترشان از مقایسه‌ی تاویک با یک راهنمای فارسی دیگر برای برنامه‌ریزی فیلم با هوش مصنوعی آمده‌اند و هر کدام با قانون‌های تاویک بازنویسی شده‌اند.

**شروع پروژه**
- دستیار حالا اول می‌پرسد کاربر از کجا شروع می‌کند: ایده‌ی کامل، ایده‌ی خام، بی‌ایده، یا مطمئن نیست.
- حالت تازه‌ی **پرورش ایده**: پنج ایده‌ی متفاوت با لاگ‌لاین و ریسکشان برای ساخت با هوش مصنوعی، و بعد ساختن لاگ‌لاین (یا شعار تبلیغ) با روش تولید، پالایش، بازنویسی.
- **کارت کانسپت** پیش از فیلمنامه تأیید می‌شود: عنوان، لاگ‌لاین، ژانر و لحن، خلاصه، شخصیت‌ها، لوکیشن‌ها، کشمکش و پایان.
- سؤال‌های اولیه ژانر و لحن، قالب‌های بلندتر (فیلم کوتاه، ۵ تا ۱۵ دقیقه، مستند، انیمیشن، سریال عمودی) و مدل‌های ویدیویی کاربر را هم می‌پرسند.

**فیلم‌های بلندتر**
- ساختار بر اساس مدت: ریلز و تبلیغ مثل قبل؛ حدود ۳ دقیقه در پنج ضرب؛ ۵ تا ۱۵ دقیقه و بیشتر در سه پرده با فهرست صحنه‌ها.
- برنامه‌ریزی از کل به جزء: پرده، صحنه، نما.
- برای فیلم‌های بلندتر از حدود ۳ دقیقه: طرح کلی داستان در ۵ یا ۸ نقطه و فیلمنامه‌ی استاندارد با سرصحنه‌ی `INT./EXT.` پیش از فیلمنامه‌ی دوستونی.
- خطوط اکشن فقط چیزی را می‌گویند که دوربین می‌تواند ثبت کند.

**تصویر و پرامپت**
- حالت ارجاع (Ingredients): ساختن کلیپ از برگه‌های مرجع تأییدشده در ابزارهایی که این حالت را دارند، با معیار پذیرش و راه جایگزین؛ شات‌های قهرمان همچنان از فریم کلیدی.
- ترنزیشن با فریم اول و آخر فقط بین دو فریم کلیدی تأییدشده، هرگز از فریمی که از دل کلیپ ساخته‌شده برداشته شده.
- برگه‌ی مرجع کاراکتر با ۵ تا ۷ نما؛ مرجع لوکیشن و اکسسوری؛ پروفایل داستانی (پیشینه، انگیزه، قوس) جدا از بلوک هویت.
- بایبل بصری: ظاهر دوربین و فیلم، و واژه‌هایی علیه ظاهر پلاستیکی هوش مصنوعی (گرین، بافت پوست، هایلایت کنترل‌شده).
- شات‌لیست: یک دلیل مشخص برای هر شات، ستون مرجع‌ها، سقف ۲ تا ۳ حرکت دوربین در فیلم کوتاه، نماهای حدود ۳ تا ۵ ثانیه در تدوین، و جدول اندازه‌ی قاب، زاویه و حرکت بر اساس کارکرد دراماتیک.
- پرامپت ویدیو کوتاه و درباره‌ی حرکت؛ تحویل پرامپت‌ها در دسته‌های ۵ تا ۱۰ تایی؛ فقط شات خراب دوباره ساخته می‌شود.
- متغیرهای پرامپت: بلوک‌های ثابت در خانه‌های جدول و ترکیبشان با فرمول (Google Sheets، Notion، Airtable).

**برنامه، صدا و پس‌تولید**
- برآورد سریع بودجه (تعداد شات × برداشت) و حذف شات روی کاغذ وقتی از بودجه بیشتر شد.
- انتخاب مدل ویدیو برای هر شات بر اساس توانایی لازم، با نمونه‌هایی که باید چک شوند؛ تا جای ممکن یک مدل در هر صحنه.
- تنظیم احساس در ابزارهای صدا و لایه‌های نجوا برای صحنه‌های صدای ذهن.
- پل زدن صدای محیط بین کات‌ها با صدای اتاق، J-cut و L-cut.
- یک ظاهر پایه برای کل فیلم؛ افکت‌های سبک‌دهنده فقط در صحنه‌های رؤیا و خاطره.
- حاشیه‌ی امن ۱۶:۹ و ستون میانی‌ای که برای برش عمودی همان فیلم باید نگه داشت.
- دروازه‌ی پیش از ساخت در ابتدای چک‌لیست تولید.
- چهار صحنه‌ی پرریسک تازه و چهار الگوی ممیزی تازه (حالا ۴۵ الگو).

**فایل‌ها**
- دستورالعمل پروژه‌ی Claude، فایل دانش و دستورالعمل کوتاه به‌روز شدند. شناسه‌ی بخش‌های فایل دانش تغییر نکرده (KB-00 تا KB-33) و قانون‌ها همچنان ۲۲ تاست.
- اسکریپت تازه‌ی `tools/build_knowledge_file.py` فایل دانش را از روی دستورالعمل پروژه‌ی Claude دوباره می‌سازد.

### ۱.۰.۰ · ۲۰ آذر ۱۴۰۵

اولین انتشار عمومی: دستورالعمل پروژه‌ی Claude، فایل دانش و دستورالعمل کوتاه؛ بسته‌ی نمونه‌ی FILM01؛ سند قبل و بعد به فارسی و انگلیسی؛ راهنمای استفاده؛ مجوزها.

</div>

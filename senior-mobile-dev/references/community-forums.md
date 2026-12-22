<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-6-community-forums.md — load on demand only. -->

# مرحله ۶ — خرد جمعی انجمن‌ها و جامعهٔ عملی: تکنیک‌ها، تله‌ها و درس‌هایی که در مستندات رسمی نیست

> **هدف این مرحله:** استخراج دانشی که فقط از دل production (محیط واقعی انتشار) و جنگ‌های واقعی توسعه‌دهندگان بیرون می‌آید؛ چیزهایی که مستندات رسمی یا نمی‌گویند یا دیر می‌گویند.
> **روش:** هر ادعا با منبع و «درجهٔ اجماع» برچسب خورده است:
> - **[اجماع قوی]** = چند منبع مستقل + تأیید رسمی/نیمه‌رسمی
> - **[الگوی تکرارشونده]** = چند گزارش مستقل از تیم‌ها/افراد مختلف
> - **[تک‌حکایت]** = یک گزارش موردی؛ مفید ولی قابل تعمیم قطعی نیست
> - **[قدیمی/پرچم‌دار]** = یا تاریخ گذشته یا با احتیاط مصرف شود
>
> تاریخ بررسی: نوامبر ۲۰۲۶. اندروید سریع حرکت می‌کند؛ هرجا تاریخ منبع مهم بوده ذکر شده است.

---

## بخش ۱ — فاجعه‌های production و رفع آن‌ها

### ۱.۱ ـ Coroutineها: قاتل خاموش

`Coroutine` (کوروتین — اجرای ناهم‌زمان سبک‌وزن در کاتلین) پرتکرارترین منبع باگ‌های «بی‌صدا» در گزارش‌های عملی است؛ باگ‌هایی که کرش نمی‌کنند، بلکه داده را خراب می‌کنند.

**الف) `GlobalScope` — اجماع قوی‌ترین ضدالگوی کاتلین [اجماع قوی]**
- `GlobalScope` (اسکوپ سراسری بدون چرخهٔ حیات) به هیچ lifecycle (چرخهٔ حیات صفحه/کامپوننت) وصل نیست؛ کاربر از صفحه می‌رود، ولی کوروتین زنده می‌ماند، رفرنس نگه می‌دارد و نشت حافظه (memory leak) می‌سازد.
- گزارش موردی فین‌تک **[تک‌حکایت ولی آموزنده]**: یک sync پس‌زمینه با `GlobalScope` بعد از logout (خروج کاربر) ادامه پیدا کرد؛ کاربر با حساب دیگری وارد شد و کوروتینِ دیررس، دادهٔ کاربر قبلی را روی کش حساب جدید نوشت — موجودی اشتباه، انتشار اضطراری (emergency release). منبع: مقالهٔ «Coroutines Are Easy — Until They Break Your App» در Medium (دسامبر ۲۰۲۵).
- تیم یک شرکت بزرگ (مقالهٔ «Death by a Thousand Coroutines» در Substack مهندسان اندروید): outage (قطعی سرویس) به‌خاطر یک `runBlocking` در مسیر داغ (hot path) و نشت‌هایی که ماه‌ها پنهان ماندند چون `GlobalScope` داشتند. رفع استانداردشان: به‌جای `GlobalScope` یک `ApplicationScope` اختصاصی تزریق‌شده با DI (تزریق وابستگی).
- نکتهٔ کاربردی برای مهدی: دستیارهای کدنویسی AI دقیقاً همین الگو را تولید می‌کنند؛ در یک thread از r/androiddev که در مقالهٔ ExtensionBooster (۲۰۲۶) نقل شده، توسعه‌دهندگان فهرست کرده‌اند که «هر agent همان الگوهای خراب را می‌نویسد» — از جمله `GlobalScope.launch` داخل ViewModel. **قاعده: هر خروجی AI در کد ناهم‌زمان باید از نظر scope بازبینی شود.**

**ب) اشتباه گرفتن Dispatcherها [اجماع قوی]**
- کار blocking (مسدودکننده، مثل خواندن فایل به‌صورت سنکرون) روی `Dispatchers.Default` استخر نخ‌های محاسباتی (به‌اندازهٔ هسته‌های CPU) را اشباع می‌کند و انیمیشن و مرتب‌سازی را گرسنه نگه می‌دارد؛ جای آن `Dispatchers.IO` است. (منبع: Substack مهندسان اندروید.)
- برعکسِ آن هم هست: کار محاسباتی سنگین روی IO استخر را بیهوده بزرگ می‌کند.

**ج) Cancellation تعاونی است [اجماع قوی]**
- لغو (cancellation) در کوروتین «تعاونی» است: حلقهٔ طولانی‌ای که `ensureActive()` / `yield()` / `isActive` را چک نکند، به `job.cancel()` هیچ واکنشی نشان نمی‌دهد. گزارش عملی همان مقاله: تسک‌های پس‌زمینه‌ای که بعد از background شدن اپ حاضر به توقف نبودند و باتری خالی کردند.
- دام مکمل: بلعیدن `CancellationException` با `catch (e: Exception)` عمومی — هم لغو را می‌شکند، هم خطا را پنهان می‌کند. قاعدهٔ عملی مقالهٔ Mukesh Yadav (تجربهٔ ۷ سال، Medium، ۲۰۲۶): «`catch (Exception)` مدیریت خطا نیست؛ پنهان‌کردن اطلاعات است.»

**د) `async` بدون `await` [الگوی تکرارشونده]**
- استثنای داخل `async` در `Deferred` کپسوله می‌شود؛ اگر هرگز `await()` نشود، کرش فوری نمی‌بینی ولی scope والد لغو می‌شود و رفتار عجیبِ «نیمه‌کاره ماندن کار» ظاهر می‌شود. (منبع: Substack مهندسان اندروید.)

**هـ) `collectAsState` به‌جای `collectAsStateWithLifecycle` [اجماع قوی]**
- جمع‌آوری Flow در Compose بدون آگاهی از چرخهٔ حیات یعنی وقتی صفحه در پس‌زمینه است هم collection ادامه دارد: مصرف باتری و کار بیهوده. رفع فقط یک import است. این هم از همان پنج الگوی خرابِ تولیدشده توسط AI هاست (r/androiddev، نقل در ExtensionBooster، ۲۰۲۶).

### ۱.۲ ـ Room و Migration: جایی که یک خطا همهٔ کاربران را می‌کشد

`Room` (کتابخانهٔ دیتابیس محلی گوگل روی SQLite) و `Migration` (مهاجرت — تبدیل امن اسکیمای دیتابیس کاربر از نسخهٔ قدیم به جدید) خطرناک‌ترین نقطهٔ انتشار اندروید است، چون خطا روی دیتابیسِ از قبل نصب‌شدهٔ کاربر اتفاق می‌افتد و راه برگشت نداری.

**الف) «نسخه را بالا بردم، Migration ننوشتم» [تک‌حکایت کلاسیک + اجماع]**
- توسعه‌دهندهٔ یک اپ QR scanner (DEV، ۲۰۲۶): فیلد `label` را به Entity اضافه کرد، نسخه را ۲ کرد و منتشر کرد — اپ برای **تمام** کاربران موجود در همان اجرای اول کرش کرد، چون Room مسیر تبدیل ۱→۲ را نمی‌شناخت. درس‌هایی که خودش حالا اجرا می‌کند: حتماً `Migration` صریح بنویس؛ دیتابیس را `@Singleton` نگه دار (چند instance = قفل و باگ‌های عجیب)؛ از KSP به‌جای KAPT استفاده کن (سریع‌تر و توصیهٔ فعلی گوگل).

**ب) تلهٔ ظریف‌تر: `AutoMigration` داده را «بی‌صدا» صفر می‌کند [الگوی تکرارشونده]**
- مقالهٔ Rafael Meneghelo (Medium، اکتبر ۲۰۲۶): ستون تاریخ از String (رشتهٔ ISO-8601) به Long (epoch-millis) تغییر کرد. `AutoMigration` (مهاجرت خودکار Room) از نظر ساختاری همه‌چیز درست بود — کامپایل شد، اسکیما match شد، تست ساده پاس شد — ولی چون AutoMigration «معنای» داده را نمی‌فهمد، ستون جدید از مقدار پیش‌فرض پر شد و **همهٔ تاریخ‌های سررسید کاربران صفر شد**.
- قاعدهٔ طلایی: AutoMigration فقط برای تغییرات ساختاری خالص (افزودن ستون، حذف ستون، rename جدول، ایندکس) امن است. هرجا مقدار ستون جدید باید از ستون قدیم **مشتق** شود، Migration دستی لازم است: ساخت جدول جدید با شکل درست، کپی ردیف‌به‌ردیف با تبدیل، حذف جدول قدیم، rename. و DDL جدول جدید باید دقیقاً با چیزی که اعتبارسنج Room انتظار دارد یکی باشد، وگرنه موقع اجرا `IllegalStateException` می‌گیری.
- مکمل از Infinum Android Handbook: دادهٔ خرابِ نوشته‌شده توسط نسخه‌های قدیمی، وابستگی‌های ضمنیِ فراموش‌شده و فرض‌های غلط، سه منبع اصلی غافلگیری در migrationهای production هستند؛ برای همین migration بدون تست روی دیتابیس واقعیِ نسخهٔ قبلی، قمار است.

**ج) `fallbackToDestructiveMigration` در production = پاک‌شدن دیتابیس کاربر [اجماع قوی]**
- هندبوک Infinum صریح می‌گوید این گزینه را انتخاب نکن؛ دیتابیس را کامل حذف و از نو می‌سازد. فقط برای دیتای قابل بازسازی (کش) قابل دفاع است، نه دیتای کاربر.

**د) انضباط schema [اجماع قوی]**
- `exportSchema = true` و کامیت‌کردن فایل‌های JSON اسکیما در گیت؛ بدون آن‌ها نه AutoMigration درست کار می‌کند نه تست migration ممکن است. (منبع: DEV، راهنمای migrationهای Room.)

### ۱.۳ ـ فاجعه‌های Release: «روی debug کار می‌کرد»

**الف) نام‌ها قراردادند: R8 و JNI/reflection [تک‌حکایت بسیار آموزنده]**
- گزارش AgentsMesh (۲۰۲۶) با عنوان گویا: «The Test APK Was Not the App We Shipped». لایهٔ اندرویدشان با JNI (پل کاتلین↔کد نیتیو C) کار می‌کرد؛ نام متد نیتیو از نام کلاس+متد ساخته می‌شود. `R8` (بهینه‌ساز/مبهم‌ساز بیلد release) کلاس `SigmaNative` را به `hr` تغییر نام داد؛ در runtime هیچ سمبلی به آن نام وجود نداشت → `UnsatisfiedLinkError` در همان ورود به Activity اصلی.
- نکتهٔ عمیق‌تر گزارش: **هر سه لایهٔ تست سبز بودند** — تست JVM (اصلاً کتابخانهٔ نیتیو لود نمی‌شود)، تست نیتیو (محیط JNI جعلی)، و حتی تست instrumented روی امولاتور — چون APK تستی self-instrumented بود و R8 رویش اجرا نشده بود. باگ فقط در همان آرتیفکتی زندگی می‌کرد که ship شد. درس: حداقل یک تست دود (smoke test) باید روی خودِ بیلد release نهایی (با R8 فعال) اجرا شود؛ «تست سبز» روی بیلد دیگر، تضمین نیست.
- نسخهٔ سبک‌تر همین دام: مدل‌های JSON با Gson/kotlinx بدون `@SerializedName` یا keep rule؛ R8 نام فیلدها را عوض می‌کند و در release مقدارها `null` برمی‌گردند در حالی که debug سالم است. (گزارش‌های متعدد؛ از جمله پست CoroutineLab، نوامبر ۲۰۲۶.)

**ب) گم‌کردن `mapping.txt` = نابینایی در production [اجماع قوی]**
- بعد از obfuscation (مبهم‌سازی نام‌ها)، stack trace کرش‌ها `a.b.c` می‌شود. فایل `mapping.txt` تنها فرهنگ ترجمه است؛ باید برای **هر نسخه** به Play Console و Crashlytics برسد (پلاگین Crashlytics این را خودکار می‌کند، ولی باید verify شود که واقعاً آپلود شده). تیمی که mapping نسخه‌ای را ندارد، کرش همان نسخه برایش عملاً غیرقابل دیباگ است.

**ج) `minifyEnabled false` از اولین کامیت [تک‌حکایت]**
- مطالعهٔ موردی TechNovice (بازی Flutter، ۲۰۲۶): یک خط `minifyEnabled false` که از روز اول مانده بود، DEX بدون بهینه‌سازی را به ۶۶٫۵ مگابایت رسانده بود؛ فعال‌کردن R8 آن را ۴۸٪ کم کرد و Play Console از نظر حافظه هشدار می‌داد. درس: تنظیمات release را از روز اول مثل کد review کن، نه روز انتشار.

### ۱.۴ ـ ANR: روش‌شناسی، نه حدس

`ANR` (Application Not Responding — هنگ‌کردن اپ از دید سیستم) در عمل با «حدس» حل نمی‌شود؛ دو گزارش عملی روش یکسانی می‌دهند:

- **اول نوع ANR را مشخص کن، بعد نخ مقصر را پیدا کن.** مقالهٔ Sourik Ganguly (Medium، اکتبر ۲۰۲۶): برای Input dispatch نخ اصلی مقصر است، ولی برای ANR از نوع «no focused window» معمولاً هیچ نخ blockedای در کار نیست (پنجره‌ای برای تحویل رویداد وجود نداشته) و برای broadcast ناهم‌زمان باید سراغ همان استخری رفت که `goAsync` به آن سپرده شده. گشتن کورکورانه در stack نخ اصلی وقت تلف‌کردن است.
- **زنجیرهٔ قفل را تا ته برو.** گزارش DEV (WonderLab): در traces.txt نخ اصلی روی یک lock منتظر بود؛ lock دست نخ کاری بود که وسط یک فراخوانی Binder (مکانیزم IPC اندروید) گیر کرده بود؛ و ریشه: یک SDK ثالث که دیوانه‌وار `ContentObserver` ثبت می‌کرد و منابع Binder را تمام کرده بود. درس دوگانه: (۱) مقصر نهایی اغلب کدی نیست که در stack می‌بینی؛ (۲) SDKهای ثالث را مثل کد خودت زیر نظر بگیر.
- Perfetto (ابزار ردیابی سیستمی) برای اثبات علت، ابزار استاندارد فعلی است، نه logcat تنها.

---

## بخش ۲ — تکنیک‌ها و ترفندهای تخصصی

### ۲.۱ ـ Baseline Profile در دنیای واقعی: «بگذار و فراموش کن» اشتباه است

`Baseline Profile` (فهرست کلاس/متدهای مسیرهای داغ که ART موقع نصب از پیش کامپایل می‌کند تا شروع اپ سریع شود):

- **عدد رسمی:** تیم Android Calendar گوگل: حدود ۲۰٪ بهبود startup و حدود ۵۰٪ کاهش فریم‌های کند/فریز؛ و دلیل رفتنشان سمت Baseline Profile این بود که Cloud Profile یک‌دو روز طول می‌کشد تا به اوج برسد، ولی با چرخهٔ انتشار هفتگی، کاربر باید از همان نصب اول سریع باشد. (منبع: Android Developers case study.) **[اجماع/رسمی]**
- **عدد فروشنده/تیم مستقل — با احتیاط [تک‌منبع]:** MVP Factory (آوریل ۲۰۲۶) روی یک اپ Compose متوسط گزارش می‌دهد: بدون پروفایل ۸۴۷ms، پروفایل کهنه ۷۱۲ms (۱۶٪)، پروفایل تازه ۵۳۸ms (۳۶٪)، و با dex layout optimization (چیدمان بهینهٔ کلاس‌ها در فایل dex برای کم‌کردن page fault) به ۴۹۱ms (۴۲٪). نکتهٔ واقعاً مفیدشان مستقل از اعداد است: **بیشتر تیم‌ها پروفایل را یک بار می‌سازند و کهنه‌اش می‌کنند** و ۲۰۰–۴۰۰ms روی میز می‌گذارند؛ و بخش پنهان سود، dex layout است نه فقط AOT.
- **درس اندازه‌گیری از Parrot [تک‌حکایت بسیار آموزنده]:** توسعه‌دهندهٔ اپ Parrot (retar.app، ۲۰۲۶) نشان می‌دهد عدد `TotalTime` دستور `adb shell am start -W` روی همهٔ دستگاه‌ها تقریباً ثابت و گمراه‌کننده بود؛ معیار درست را داخل خود اپ گذاشت (زمان از شروع پروسه تا نمایش واقعی اولین محتوای معنادار). و هشدار دومش: پروفایل‌گرفتن روی بیلد debug بی‌معناست — در debug، ‏`Application.onCreate` ‏۸۴۵ms نشان داده شد ولی همان کار در release ‏۶۰–۱۹۰ms بود. نتیجهٔ نهایی او: از ۴۶۸ms به ۲۵۶ms، و عامل اصلی نه مظنون همیشگی (DI و initializerها) بلکه Baseline Profile بود. **قاعده: قبل از بهینه‌سازی، روی بیلد release و با معیار کاربرمحور اندازه بگیر.**
- چیدمان عملی تیم‌ها: ماژول جدا `:baselineprofile`، تولید پروفایل با Macrobenchmark در CI، و `BaselineProfileMode.Require` در بنچمارک تا اگر پروفایل گم شد CI قرمز شود.

### ۲.۲ ـ خواندن state را به فاز دیرتر هل بده (Deferred State Reads)

مهم‌ترین ترفند performance در Compose که در آموزش‌های مقدماتی نیست **[اجماع قوی]**:

- Compose سه فاز دارد: Composition (ساختن درخت UI)، Layout (اندازه و جای‌گذاری)، Drawing (نقاشی). خواندن یک state در بدنهٔ composable یعنی با هر تغییر، هر سه فاز از نو؛ خواندنش داخل lambdaی modifier یعنی فقط فازهای دیرتر اجرا می‌شوند.
- مثال کلاسیک: `Modifier.offset(y = scrollOffset.dp)` با هر پیکسل اسکرول کل صفحه را recompose می‌کند؛ نسخهٔ درست `Modifier.offset { IntOffset(0, scrollOffset()) }` است — خواندن به فاز Layout منتقل می‌شود و composition کلاً skip می‌شود. همین الگو برای `graphicsLayer { }` و `drawBehind { }` در فاز Drawing. (منابع: Akshay Chordiya، و چند مقالهٔ Medium ۲۰۲۶؛ تکنیک در مستندات رسمی performance هم آمده ولی جامعه آن را «بزرگ‌ترین برد عملی» می‌داند.)
- مکمل مدرن: از Kotlin 2.0.20، ‏Strong Skipping Mode (حالت ردکردن قوی) پیش‌فرض است؛ composable با پارامتر ناپایدار (unstable) هم می‌تواند skip شود (مقایسه با `===` برای ناپایدارها) و lambdaها خودکار remember می‌شوند. نتیجهٔ عملی که چند منبع می‌گویند: قبل از چسباندن `@Stable`/`@Immutable` همه‌جا، اول با Layout Inspector شمارش recomposition را ببین؛ خیلی وقت‌ها یک `remember` ساده مسئله را حل می‌کند — و ساختن لیست جدید داخل composable (مثل `items.filter{}`) هنوز skip را می‌شکند.

### ۲.۳ ـ Screenshot Testing: سه راه، سه فلسفه

`Screenshot test` (مقایسهٔ پیکسلی خروجی رندر فعلی با تصویر مرجع) برای تیم‌های Compose عملاً استاندارد شده، ولی انتخاب ابزار محل جنگ است **[الگوی تکرارشونده]**:

| ابزار | مکانیزم | نقطهٔ قوت | نقطهٔ ضعف گزارش‌شده |
|---|---|---|---|
| Paparazzi (Cash App) | رندر روی JVM با LayoutLib موتور پیش‌نمایش Android Studio | خیلی سریع (هر تست ۱–۲ ثانیه؛ ۴۰ کامپوننت ≈ یک دقیقه) | LayoutLib سیستم واقعی نیست: ripple رندر نمی‌شود، anti-aliasing گوشه‌های گرد فرق دارد، عقب‌ماندن از نسخه‌های Compose |
| Roborazzi (takahirom) | روی Robolectric با Native Graphics | وفاداری بالاتر، تعامل با فریم‌ورک واقعی‌تر؛ انتخاب Now in Android و DroidKaigi | کندتر از Paparazzi؛ نیازمند تنظیمات Robolectric |
| Compose Preview Screenshot Testing (گوگل) | رسمی، از روی `@Preview`ها | کمترین اصطکاک برای شروع | هنوز experimental؛ Thumbtack در ارزیابی‌اش آن را «باگ‌دار و بی‌مستند» یافت و کنار گذاشت |

- داستان Thumbtack (Medium، مارس ۲۰۲۶): Paparazzi برایشان ممکن نبود چون کد legacy به custom Application/Activity برای تزریق فیلدی Dagger نیاز داشت و Paparazzi آن را پشتیبانی نمی‌کرد؛ Roborazzi برنده شد چون از قبل Robolectric داشتند. **درس: انتخاب ابزار screenshot test را «محدودیت‌های کد موجود» تعیین می‌کند، نه جدول مقایسهٔ بلاگ‌ها.**
- الگوی رایج تیم‌ها: تولید خودکار تست از روی `@Preview`ها (با Showkase برای کشف کامپوننت‌ها) تا پوشش UI بدون نوشتن تست دستی رشد کند؛ و اجرای verify در PR، نه nightly — تجربهٔ تیم DEV نشان می‌دهد انتقال از nightly (۳۰ دقیقه روی امولاتور + گزارش صبحگاهی که کسی نمی‌خواند) به تست JVM در PR، حلقهٔ بازخورد را از «یک روز» به «چند دقیقه» رساند.

### ۲.۴ ـ Modularization: داستان‌های جنگی دو طرف

`Modularization` (شکستن اپ به ماژول‌های Gradle جدا) پردردسرترین تصمیم معماری تیم‌هاست و جامعه دو روایت متضادِ هر دو واقعی دارد:

- **روایت موفق — Stone (ProAndroidDev، ۲۰۲۲) [قدیمی‌تر ولی مرجع]:** اپ بانکی Stone از روز اول چندماژوله بود و به ۱۵۰+ ماژول رسید. درس‌های کلیدی‌شان: ماژول‌بندی «فراتر از Gradle» است — ساختار ماژول‌ها آینهٔ ساختار سازمان است (قانون Conway)؛ اگر فقط با چند تنظیم Gradle زمان بیلد خوب شد، شاید اصلاً وقت ماژوله‌کردن تهاجمی نیست؛ و هیچ «قاعدهٔ طلایی» برای مرز ماژول وجود ندارد.
- **روایت موفق — Yelp (وبلاگ مهندسی Yelp):** بعد از ماژوله‌سازی، بیلد افزایشی از ۴۷ ثانیه به ۱۲ ثانیه رسید و تست انتخابیِ یک ماژول جای اجرای کامل را گرفت؛ شرطشان: گراف وابستگی باید DAG (بدون چرخه) بماند.
- **روایت فاجعه — «تک‌سنگ (monolith) اپت را نمی‌کشد، غرورت می‌کشد» (Medium، ژوئن ۲۰۲۶) [تک‌حکایت پرطرفدار]:** اپ تجارت الکترونیک سالم با بیلد ۴–۵ دقیقه‌ای و کرش زیر ۰٫۳٪؛ یک tech lead جدید پروژهٔ ۱۸ماههٔ تجزیه به feature moduleهای مستقل + dynamic delivery + کتابخانهٔ کامپوننت جدا را تحمیل کرد. نتیجه: CI به ۴۷ دقیقه برای هر PR رسید، دو مهندس فرسوده و یکی استعفا داد، onboarding از نصف روز به سه روز رسید، و در کل دوره **صفر** قابلیت جدید ship شد — با چهار برابر فایل نسبت به قبل. نویسنده (با سابقهٔ اپ‌های ده‌ها میلیونی) می‌گوید نسخه‌های این داستان را در شرکت‌های همه‌اندازه شنیده است.
- **جمع‌بندی عمل‌گرایانهٔ Ali Mansour (۲۰۲۵/۲۰۲۶):** ماژوله‌سازی در مقیاس لازم است، اما «ماژول بر اساس لایه» (`:ui` ‏/ `:domain` ‏/ `:data`) خطای رایج است — تغییر کوچک در `:data` کل اپ را rebuild می‌کند؛ ماژول بر اساس feature برنده است. و Clean Architecture «دین نیست»: وقتی قانون کسب‌وکار واقعاً پیچیده نیست، لایهٔ اضافه فقط کلاس اضافه است. نشانه‌های بیماری مقیاس از نگاه او: God ViewModel، لایه‌های انتزاع بی‌پایان، و «ترس از refactor».

### ۲.۵ ـ Now in Android به‌مثابه «پیاده‌سازی مرجع»: درس‌های قابل کپی

`Now in Android` (اپ نمونهٔ رسمی و متن‌باز گوگل، مخزن android/nowinandroid) مهم‌ترین مرجع عملی جامعه است. درس‌هایی که از کد و اسنادش (Learning Journeyها) بیرون می‌آید و در آموزش‌ها کمتر دیده می‌شود **[رسمی/اجماع]**:

1. **Convention Pluginها به‌جای کپی‌پیست Gradle:** مشکل تکراری پروژه‌های چندماژوله — ده‌ها فایل build با تنظیمات تکراری — با انتقال تنظیمات مشترک به convention plugin در ماژول `build-logic` حل شده؛ یک تغییر، همه‌جا.
2. **Fake به‌جای Mock:** NiA عمداً هیچ کتابخانهٔ mocking استفاده نمی‌کند؛ برای هر وابستگی، test double واقعی و ساده در ماژول‌های `:core:testing` و `:core:data-test` با Hilt testing API جایگزین می‌شود. استدلال ضمنی: fakeها رفتار واقعی را تست می‌کنند و با refactor نمی‌شکنند.
3. **Screenshot test با Roborazzi** در تست‌های محلی (`testDemoDebug`) اجرا می‌شود، نه فقط روی دستگاه.
4. **Flavorهای demo/prod:** بیلد demo با دیتای محلی/جعلی کامل کار می‌کند؛ یعنی هر مشارکت‌کننده بدون دسترسی به بک‌اند واقعی می‌تواند اپ را اجرا و تست کند. این تصمیم کوچک، هزینهٔ ورود به پروژه را به‌شدت کم می‌کند.
5. **Variant جدا برای benchmark:** واریانت `benchmark` مخصوص سنجش startup و تولید Baseline Profile است — اندازه‌گیری performance بخشی از ساختار پروژه است، نه کار دستی گاه‌به‌گاه.
6. **کاتالوگ کامپوننت جدا (`app-nia-catalog`):** اپ کوچکی که همهٔ کامپوننت‌های design system را نمایش می‌دهد؛ هم مستند زنده است هم بستر screenshot test.
7. Spotless برای فرمت یکدست و version catalog (`libs.versions.toml`) برای مدیریت مرکزی نسخه‌ها.
8. معماری‌اش هم پیام دارد: featureها به هم وابسته نیستند، همه به core وابسته‌اند؛ داده از repositoryها و data sourceهای تک‌منظوره می‌آید (UDF — جریان دادهٔ یک‌طرفه).

> هشدار تازگی: NiA زنده و در حال تغییر است؛ مثلاً با AGP 9 الگوی قدیمی convention plugin برای KMP عوض شده. همیشه نسخهٔ فعلی مخزن را ببین، نه اسکرین‌شات بلاگ‌های قدیمی را. **[پرچم تازگی]**

### ۲.۶ ـ بقا در برابر OEMها: مهم‌ترین درس برای اپ همراه مهدی

`OEM` (سازندهٔ گوشی — سامسونگ، شیائومی و…) روی اندروید استوک، لایهٔ مدیریت باتری اختصاصی و تهاجمی خودش را دارد که در مستندات گوگل نیست. این بخش مستقیماً به اپ companion مهدی (سرویس پس‌زمینه + accessibility) مربوط است.

**واقعیت‌های میدانی [اجماع قوی — چند منبع مستقل + دیتابیس dontkillmyapp]:**
- **Samsung:** فهرست «Sleeping apps»؛ اپی که ۳ روز foreground نشود کشته می‌شود؛ و آپدیت OTA معافیت باتری (battery exemption) کاربر را بی‌صدا reset می‌کند.
- **Xiaomi (MIUI/HyperOS):** بدون روشن‌کردن دستی Autostart، اپ بعد از reboot یا چند ثانیه بعد از خاموش‌شدن صفحه کشته می‌شود؛ معافیت‌ها بعد از OTA برمی‌گردند.
- **Huawei/Honor:** سرویس PowerGenie اپ‌هایی را که بیش از حدود ۳ بار در روز `setAlarmClock()` صدا بزنند «بیدارکنندهٔ مکرر» علامت می‌زند؛ HwPFWService اپ‌های نگه‌دارندهٔ wakelock (قفل بیدار نگه‌داشتن CPU) بیش از ۶۰ دقیقه با تگ غیرمجاز را می‌کشد.
- **رتبه‌بندی dontkillmyapp.com** (دیتابیس جمع‌سپاری جامعه): Huawei و Xiaomi و OnePlus بدترین (۵ از ۵)، Samsung ‏۴ از ۵، و Pixel/Motorola خوش‌رفتارترین‌ها. برای تست: «روی Pixel کار می‌کند» هیچ معنایی ندارد؛ حداقل یک Samsung و یک Xiaomi واقعی لازم است.

**معماری بقای ۱۱ لایه‌ای [تک‌حکایت عمیق — توسعه‌دهندهٔ اپ پایش سالمندان، DEV، ۲۰۲۶]:**
توسعه‌دهنده‌ای که اپش باید ۲۴/۷ روی گوشی سالمندان زنده بماند (۱۲۶ هزار خط کاتلین، ۱۲۵+ نسخه، تک‌نفره) بعد از یک سال به این نتیجه رسیده: **هیچ مکانیزم منفردی روی همهٔ OEMها قابل اعتماد نیست؛ پاسخ، افزونگی (redundancy) لایه‌ای است** — foreground service با `START_STICKY` و کانال نوتیفیکیشن `IMPORTANCE_MIN` فقط لایهٔ ۱ از ۱۱ لایهٔ بازیابی است و هر لایه شکست لایهٔ قبلی را می‌گیرد. دو غافلگیری جانبی‌اش هم مهم است: GPS بعضی دستگاه‌ها بی‌صدا از کار می‌افتد، و timestamp دادهٔ شتاب‌سنج می‌تواند «دروغ» بگوید (دادهٔ کهنه با زمان تازه) — به سنسور هم مثل شبکه اعتماد نکن، تازگی داده را validate کن.

**الگوی «فقط جایی که لازم است» [تک‌حکایت تمیز]:**
توسعه‌دهندهٔ QuickDial (DEV، ۲۰۲۶) به‌جای نمایش درخواست معافیت باتری به همهٔ کاربران، یک `OemPolicy` کوچک و unit-testپذیر ساخته: بر اساس `Build.MANUFACTURER` **و** `Build.BRAND` با هم (زیربرندهایی مثل Poco/Redmi همیشه نام والد را در هر دو فیلد ندارند) و با سقف نسخه (مثلاً Samsung فقط تا Android 13 بدرفتار است) تصمیم می‌گیرد اصلاً این مرحلهٔ onboarding نمایش داده شود یا نه. روی گوشی خوش‌رفتار، کاربر یک صفحهٔ ترسناک کمتر می‌بیند. و هنگام بازکردن تنظیمات، اول دیالوگ استاندارد سیستم امتحان می‌شود و بعد fallback به اینتنت‌های اختصاصی OEM، چون بعضی ROMها بعضی صفحه‌ها را حذف کرده‌اند.

**قاعدهٔ پشتیبانی:** به‌جای توضیح عمومی، کاربر را به صفحهٔ مخصوص دستگاه خودش در dontkillmyapp.com بفرست؛ و در onboarding اپ‌های پس‌زمینه‌محور، وضعیت معافیت را مثل یک چک‌لیست سلامت (health check) نشان بده، نه یک درخواست یک‌باره. (چند پروژهٔ متن‌باز مثل Tracelet همین الگو را با «Settings Health API» پیاده کرده‌اند.)

### ۲.۷ ـ ترفندهای CI که تیم‌ها واقعاً استفاده می‌کنند

`CI` (یکپارچه‌سازی مداوم — بیلد و تست خودکار روی هر تغییر) **[الگوی تکرارشونده]**:

- **Remote build cache با دسترسی فقط‌خواندنی روی PRها:** فقط branch اصلی حق نوشتن در کش ریموت Gradle را دارد؛ PRها فقط می‌خوانند. هم سرعت می‌گیری هم مسموم‌شدن کش با بیلدهای خراب را نمی‌گیری. گزارش‌های تجمیعی: کش ریموت ۴۰–۷۰٪ زمان بیلد PR را کم می‌کند (اعداد تجمیعی آموزشی‌اند، نه تضمینی).
- **Configuration cache** در Gradle 8+: ‏۱۰–۳۰٪ صرفه‌جویی در فاز پیکربندی پروژه‌های بزرگ؛ ولی اول باید سازگاری همهٔ پلاگین‌ها را verify کرد.
- **مهاجرت از kapt به KSP:** ‏۲۰–۴۰٪ بهبود زمان پردازش annotation؛ امروز انتخاب پیش‌فرض جامعه برای Room و Moshi و Hilt همین است (هم‌راستا با روایت Anvil-KSP زک سوئیرز در بخش ۴).
- **`implementation` به‌جای `api`:** کمترکردن سطح وابستگی یعنی recompilation کمتر در ماژول‌های پایین‌دستی.
- **Sharding آگاه از زمان اجرا (Pinterest):** تقسیم تست‌ها بین shardها بر اساس زمان تاریخی اجرایشان (نه تعدادشان) زمان CI اندروید Pinterest را ۳۶٪ کم کرد — چون گلوگاه، طولانی‌ترین shard است.
- **Build Scan قبل از هر حدس:** تیم‌ها کندی بیلد را با حدس درمان نمی‌کنند؛ Gradle Build Scan نشان می‌دهد کدام task گلوگاه است و نرخ hit کش چقدر است. Zac Sweers هم دو footgun مشخص نام می‌برد: اضافه‌کردن providerهای بالقوه‌خالی به collection propertyها در Gradle (منبع پنهان cache miss و کندی) و استفاده از Type-safe Project Accessors با Kotlin DSL که در پروژه‌های بزرگ به ضرر زمان پیکربندی تمام می‌شود (zacsweers.dev، ۲۰۲۴–۲۰۲۵).

---

## بخش ۳ — ضدالگوهایی که جامعه رد کرده ولی آموزش‌ها هنوز درس می‌دهند

| ضدالگو | چرا جامعه ردش کرده | جایگزین امروزی | درجه |
|---|---|---|---|
| **EventBus (greenrobot و مشابه)** | جریان داده نامرئی می‌شود؛ دیباگ و تست کابوس؛ با R8 و reflection می‌شکند | Flow/SharedFlow + DI؛ فراخوانی مستقیم | اجماع قوی |
| **AsyncTask / Loader / نخ خام دستی** | از خود اندروید deprecated؛ نشت و lifecycle نامشخص | Coroutines + WorkManager | اجماع قوی (رسمی) |
| **GlobalScope** | بخش ۱.۱ | scopeهای lifecycle-aware یا ApplicationScope تزریقی | اجماع قوی |
| **نمایش MutableStateFlow به بیرون** | هر کسی می‌تواند state را دست‌کاری کند | `StateFlow` فقط‌خواندنی بیرون، mutable خصوصی | الگوی تکرارشونده |
| **State به‌جای Event** (و هک‌های SingleLiveEvent) | رویداد یک‌باره (مثل نمایش Snackbar یا navigation) در state نگه داشته شود، بعد از چرخش صفحه دوباره اجرا می‌شود | state برای وضعیت ماندگار؛ برای رویداد: الگوی مصرف‌شونده در state یا SharedFlow با طراحی دقیق | الگوی تکرارشونده |
| **God ViewModel** (ویومدل ۸۰۰ خطی) | تست‌ناپذیر، همه‌چیز به همه‌چیز وصل | ViewModel هماهنگ‌کنندهٔ نازک + use case/repository واقعی | الگوی تکرارشونده |
| **fallbackToDestructiveMigration** | بخش ۱.۲ | Migration صریح + تست | اجماع قوی |
| **معماری لایه‌ایِ ماژولی و ماژوله‌سازی زودهنگام** | بخش ۲.۴ | اول package تمیز در تک‌ماژول؛ ماژول وقتی درد واقعی آمد | الگوی تکرارشونده |
| **kapt** وقتی KSP هست | کندی و مشکلات incremental | KSP | اجماع قوی |
| **اندازه‌گیری performance روی debug / با `am start -W`** | اعداد ساختگی (بخش ۲.۱) | بیلد release/profileable + Macrobenchmark + معیار داخل اپ | اجماع قوی |
| **تست فقط روی امولاتور و Pixel** | باگ‌های OEM و سقف حافظهٔ گوشی ارزان دیده نمی‌شود (بخش ۲.۶) | حداقل یک دستگاه ارزان + یک Samsung + یک Xiaomi؛ نگاه به Android vitals در Play Console | اجماع قوی |
| **کتابخانه‌های مرده: Picasso، ButterKnife، Stetho، Flipper، ThreeTenABP** | deprecated/archived (بررسی اکتبر ۲۰۲۶ Brainvire روی مخازن رسمی: از ۲۰ کتابخانهٔ محبوب قدیمی، ۹ تا بازنشسته‌اند) | Coil، View Binding/Compose، Network Inspector + Chucker، ‏java.time با desugaring | اجماع قوی |

**نقل‌قول مرجع دربارهٔ EventBus:** Jake Wharton (از شناخته‌شده‌ترین مهندسان اندروید، Square/Google) در گفت‌وگوی Kotlin Slack که آرشیو شده: «من سال ۲۰۱۳ به همه می‌گفتم از event bus استفاده کنند… این بزرگ‌ترین اشتباه معماری عمرم بود و سال‌ها طول کشید درستش کنم. اجتناب کنید.» توسعه‌دهندهٔ دیگری در همان رشته: «تیم ما هنوز در حال حذف event bus از اپ است؛ وقتی وارد شود، کندنش سخت است.» خودِ مستندات Guava هم حالا رسماً می‌گوید «توصیه می‌کنیم از EventBus استفاده نکنید» و DI + reactive streams را پیشنهاد می‌دهد. ترکیب این سه (حکم یک مرجع + تجربهٔ تیم‌ها + مستند رسمی کتابخانه) یعنی این دیگر سلیقه نیست، اجماع است.

**دربارهٔ آموزش‌های قدیمی [پرچم‌دار]:** فهرست‌های «اشتباهات رایج» GeeksforGeeks و Toptal هنوز MVP و Data Binding و «حتماً Fragment استفاده کن» را نسخه می‌پیچند — این‌ها نقشهٔ راه ۲۰۱۵–۲۰۱۹ هستند. هر منبعی که قبل از Compose (۲۰۲۱) نوشته شده، در بخش UI عملاً منقضی است؛ در بخش‌های چرخهٔ حیات و نخ‌ها هنوز می‌تواند درست باشد. **قاعدهٔ غربال: تاریخ منبع + آیا نویسنده production واقعی را لمس کرده یا فهرست را از فهرست‌های دیگر کپی کرده است.**

---

## بخش ۴ — جواهرهای ابزاری: چیزهایی که سینیورها واقعاً استفاده می‌کنند

> وضعیت نگهداری تا اواخر ۲۰۲۶ بر اساس بررسی مخازن/منابع ذکرشده. «احتیاط» یعنی قبل از وابستگی جدی، آخرین commit و issueها را خودت چک کن.

| ابزار | کارش | وضعیت / نکته |
|---|---|---|
| **LeakCanary** (Square) | کشف خودکار نشت حافظه در debug | استاندارد de facto؛ فعال و مرجع |
| **Chucker** | بازرسی ترافیک OkHttp روی خود دستگاه (بدون دسکتاپ) — برای وقتی QA گوشی دستش است و Android Studio ندارد | فعال؛ فقط debugImplementation |
| **Turbine** (Cash App) | تست Flow با assertion خوانا | فعال؛ همراه استاندارد تست کوروتین |
| **MockK** | mocking بومی کاتلین | فعال؛ ولی درس NiA را یادت باشد: هرجا fake ساده می‌شود، fake بر mock برنده است |
| **Maestro** | تست E2E موبایل با YAML ساده، کم-flakeتر از Espresso در تجربهٔ تیم‌ها | فعال و در حال رشد |
| **Paparazzi / Roborazzi** | screenshot test (بخش ۲.۳) | هر دو فعال؛ Paparazzi از Cash App، Roborazzi از takahirom |
| **Showkase** (Airbnb) | کشف و کاتالوگ خودکار `@Preview`ها و کامپوننت‌ها | فعال؛ جفت طبیعی screenshot test |
| **detekt + Compose Rules** | تحلیل ایستا؛ رول‌های Compose (مثلاً ممنوعیت الگوهای recomposition بد) خطاهای AI-ساخته را هم می‌گیرد | فعال؛ در CI ارزان و پربازده |
| **Spotless / ktlint** | فرمت یکدست خودکار | استاندارد؛ NiA هم Spotless دارد |
| **Gradle Doctor** | سلامت بیلد: daemon، حافظه، تنظیمات کندکننده | فعال؛ برای شکار کندی‌های بی‌صدا |
| **dependency-analysis-gradle-plugin** | پیدا کردن وابستگی‌های اضافی/کم‌اعلام‌شده بین ماژول‌ها | فعال؛ نگهبان مرز ماژول‌ها |
| **Timber** (Jake Wharton) | wrapper کوچک و تمیز روی Log | فعال؛ جایگزین سادهٔ HyperLog مرده |
| **Coil** | لود تصویر بومی کاتلین/Compose | فعال؛ جانشین Picasso |
| **dontkillmyapp.com** | دیتابیس جمع‌سپاری رفتار باتری OEMها + راهنمای کاربر به‌ازای هر سازنده | منبع زندهٔ جامعه؛ در اپ و در پشتیبانی استفاده کن |
| **Measure** | پایش متن‌باز و self-host کرش/ANR/performance | تازه‌تر؛ برای پروژه‌های حساس به حریم خصوصی جالب است — با احتیاط ارزیابی شود |
| **Metro** (Zac Sweers) | فریم‌ورک DI زمان‌کامپایل برای کاتلین/KMP، از نویسندهٔ Anvil و Moshi codegen؛ ۲۰۲۶ به نسخهٔ پایدار ۱٫۰ رسید | **احتیاط:** جوان است؛ برای پروژهٔ جدید کوچک قابل آزمایش، برای جایگزینی عجولانهٔ Hilt در production نه |
| **Anvil** (Square/Zac Sweers) | کم‌کردن boilerplate ‏Dagger با compiler plugin | نسخهٔ KSP آن (۲۰۲۴) مشکل قفل‌شدن روی Kotlin 1.x و kapt اجباری را حل کرد؛ نشانهٔ یک قاعدهٔ کلی: اکوسیستم دارد از kapt فرار می‌کند |
| **WormaCeptor** | جعبه‌ابزار دیباگ all-in-one داخل اپ (شبکه، دیتابیس، نشت…) | **احتیاط جدی:** پروژهٔ بسیار تازه و تک‌نفره (۲۰۲۶)؛ ایده‌اش خوب است، ولی برای وابستگی بلندمدت زود است |

**بازنشسته‌ها — دیگر شروع نکن [اجماع قوی]:** ‏Flipper (متا رسماً deprecated/archived کرد)، Stetho (سال‌هاست archived)، Picasso (deprecated)، ButterKnife (deprecated)، ThreeTenABP (توسعه تمام‌شده؛ java.time + desugaring جایگزین است). Android Studio Network Inspector حالا بخش بزرگی از کار Flipper/Stetho را خودش می‌کند و Chucker خلأ روی‌دستگاه را پر می‌کند.

**یک عادت ابزاری، نه ابزار:** Zac Sweers (مهندس سابق Slack/Uber، نویسندهٔ Moshi codegen و Anvil) در وبلاگش دو عادت سینیوری را مستند کرده که ارزش کپی دارند: (۱) خاموش‌کردن auto-reload فایل‌های بیلد در Android Studio برای کنترل زمان sync؛ (۲) حساسیت به «cache missهای مرموز Gradle» — در Slack یک مجموعه پست کامل فقط دربارهٔ ریشه‌یابی remote build cache miss نوشته‌اند. پیام مشترک: **بیلد هم یک سیستم production است؛ با trace و عدد دیباگش کن، نه با آزمون‌وخطا.**

---

## بخش ۵ — جمع‌بندی عملی برای مهدی (اپ companion)

با توجه به اینکه اپ تو سرویس پس‌زمینه + accessibility + کاربر تک‌نفرهٔ واقعی (خودت) دارد، اولویت‌بندی این مرحله برای تو:

1. **OEM و باتری، ریسک شمارهٔ یک توست** (بخش ۲.۶): الگوی `OemPolicy` + لینک dontkillmyapp مخصوص دستگاه + چک‌لیست سلامت تنظیمات داخل اپ. گوشی‌های Samsung/Xiaomi اطرافیان، آزمایشگاه واقعی تو هستند.
2. **سه قاعدهٔ کوروتین را به قانون پروژه تبدیل کن:** بدون `GlobalScope`، بدون بلعیدن `CancellationException`، ‏`collectAsStateWithLifecycle` همه‌جا. این سه‌تا را detekt/lint و review خودکار می‌توانند نگهبانی کنند — مخصوصاً چون بخشی از کد را AI می‌نویسد و AI دقیقاً همین سه خطا را تولید می‌کند.
3. **قبل از هر قابلیت دیتابیس‌دار:** ‏`exportSchema=true` + تست migration از نسخهٔ قبلی واقعی؛ و هرگز `fallbackToDestructiveMigration`.
4. **یک smoke test روی بیلد release نهایی** (با R8) در مسیر انتشارت بگذار؛ درس «Test APK ≠ Shipped App» ارزان‌ترین بیمهٔ این فهرست است. mapping.txt هر نسخه را هم آرشیو کن.
5. **Baseline Profile را دیر یا زود اضافه کن** ولی اول معیار startup داخل اپ بگذار؛ عدد `am start -W` را باور نکن.
6. **Screenshot test با Roborazzi** برای صفحه‌های اصلی Compose — هم رگرسیون ظاهری را می‌گیرد، هم با fakeها (الگوی NiA) خوب جفت می‌شود.

---

## منابع

**فاجعه‌ها و رفع‌ها**
- Death by a Thousand Coroutines — Android Engineers Substack: https://androidengineers.substack.com/p/death-by-a-thousand-coroutines-10
- Coroutines Are Easy — Until They Break Your App (Medium, 2025): https://medium.com/@somgov0/coroutines-are-easy-until-they-break-your-app-real-world-lessons-from-production-2e13d640a633
- 10 Android Development Mistakes I Stopped Making After 7 Years (Medium): https://mukesh-yadav.medium.com/10-android-development-mistakes-i-stopped-making-after-7-years-c2bacb9814d0
- 5 Compose Mistakes Every AI Coding Assistant Makes (ExtensionBooster, 2026): https://extensionbooster.net/blog/ai-coding-assistant-jetpack-compose-mistakes-fix-guide-2026/
- The Room Migration Mistake That Crashed Every User's App (DEV): https://dev.to/suridevs_861b8a311a101be4/the-room-migration-mistake-that-crashed-every-users-app-3b40
- Room migrations that don't lose data — AutoMigration's limits (Medium, Oct 2026): https://medium.com/@rzmeneghelo/room-migrations-that-dont-lose-data-transformations-tests-and-automigration-s-limits-73db44e3f19a
- Infinum Android Handbook — Room migrations: https://infinum.com/handbook/android/common-android/room-migrations
- Room Database Migrations Without Losing User Data (DEV): https://dev.to/myougatheaxo/room-database-migrations-changing-your-schema-without-losing-user-data-54ha
- The Test APK Was Not the App We Shipped (AgentsMesh): https://www.agentsmesh.app/en/blog/the-test-apk-was-not-the-app-we-shipped
- Reduce App Size with R8: A Real Case Study (TechNovice): https://www.technovice.net/post/flutter-app-size-r8-optimization
- App Size and R8 — Staff Engineer Playbook: https://swarnsingh.github.io/android-staff-engineer-playbook-website/android/performance/app-size-and-r8/
- ANR Troubleshooting Practice (DEV): https://dev.to/wonderlab/anr-troubleshooting-practice-log-analysis-and-tool-practice-110b
- Diagnosing ANRs from First Principles (Medium, Oct 2026): https://medium.com/@gangulysourik/diagnosing-anrs-from-first-principles-input-dispatch-main-thread-budgets-and-traces-e9cc0493cb40

**تکنیک‌ها**
- Android Calendar team — Baseline Profiles case study (Android Developers): https://developer.android.com/topic/performance/baselineprofiles/case-study-android-calendar?hl=en
- Baseline Profiles and Macrobenchmark in 2026 (MVP Factory): https://mvpfactory.io/blog/android-baseline-profiles-and-macrobenchmark-in-2026-measuring-real-startup
- 468 ms to 256: what actually made Parrot's Android cold start faster: https://www.retar.app/blog/android-cold-start-baseline-profile
- Compose performance best practices (Android Developers): https://developer.android.com/develop/ui/compose/performance/bestpractices?authuser=4
- Magical Book of Compose Performance — Defer State Reads (Akshay Chordiya): https://www.akshaychordiya.dev/articles/magical-book-of-compose-performance-defer-state-reads
- Android Compose Screenshot Testing: Paparazzi and Roborazzi: https://xckevin.github.io/en/blog/android-compose-screenshot-testing-paparazzi/
- Headless Screenshot Testing in Thumbtack's Android Apps (Medium, 2026): https://medium.com/thumbtack-engineering/headless-screenshot-testing-in-thumbtacks-android-apps-c6254f229a97
- Improving Compose Snapshot Tests with Paparazzi (DEV / ProAndroidDev): https://dev.to/andersullnass/improving-snapshot-tests-with-paparazzi-1llp
- Screenshot Testing Report — Roborazzi + Showkase (SpeakerDeck): https://files.speakerdeck.com/presentations/ef7fd65d83574551908ec0a2d9d37817/Screenshot_Testing_Report.pdf
- Lessons Learned While Modularizing an Application — Stone (ProAndroidDev): https://proandroiddev.com/lessons-learned-while-modularizing-an-application-7045c9af5db5
- How Yelp Modularized the Android App (Yelp Engineering): https://engineeringblog.yelp.com/amp/2018/06/how-yelp-modularized-the-android-app.html
- The Monolith Isn't Killing Your Android App. Your Ego Might Be. (Medium, 2026): https://medium.com/@himanshugaur684/the-monolith-isnt-killing-your-android-app-your-ego-might-be-567612681b3d
- Scaling Android: Pragmatic Architecture Lessons (Ali Mansour): https://alimansour.dev/scaling-android-the-pragmatic-architecture-lessons-learned-in-production/
- Now in Android — DeepWiki overview of the official repo: https://deepwiki.com/android/nowinandroid
- Building a scalable, modularized, testable app from scratch — NiA talk transcript: https://youtubetotranscript.com/transcript?v=qX6zmKY4KP0
- CI Basics & Caching Gradle (Android Engineers): https://www.androidengineers.in/roadmap/system-design/lesson/ci-basics-caching-gradle
- GitHub Actions Patterns for Mobile App Testing: https://www.susatest.com/blog/github-actions-mobile-testing-patterns
- Zac Sweers — blog (Gradle Footguns; Type-safe Project Accessors; Anvil-KSP): https://www.zacsweers.dev/author/zac/ و https://www.zacsweers.dev/introducing-anvil-ksp/

**OEM و باتری**
- What Android OEMs Do to Background Apps — 11 Layers (DEV, 2026): https://dev.to/stoyan_minchev/what-android-oems-do-to-background-apps-and-the-11-layers-i-built-to-survive-it-28bb
- OEM BLE Hell: Samsung, Xiaomi & OnePlus (Medium, 2026): https://bleadvertiserapp.medium.com/oem-ble-hell-why-samsung-xiaomi-oneplus-break-your-app-dbb5e5da4167
- Ask for the Battery Exemption Only on the Phones That Need It (DEV): http://dev.to/ashwar_sadh_f7abe6f82c8e9/ask-for-the-battery-exemption-only-on-the-phones-that-need-it-1i1o
- Android Fragmentation: Why Apps Break on Devices You Never Tested: https://www.colorleaves.in/blog/android-device-fragmentation-testing/
- LiteP2P — OEM Behavior documentation: https://www.litep2p.com/docs/android/oem-behavior
- Tracelet OEM Compatibility Guide (dontkillmyapp ratings): https://github.com/ikolvi/tracelet/blob/HEAD/help/OEM-COMPATIBILITY.md
- Surviving Android Battery Killers in Capacitor Apps (DEV): https://dev.to/szymonwalczak/surviving-android-battery-killers-in-capacitor-apps-4im7

**ضدالگوها و ابزارها**
- EventBus discussion with Jake Wharton (Kotlin Slack archive): https://slack-chats.kotlinlang.org/t/471603/hi-all-a-while-ago-there-was-someone-asking-about-eventbus-l
- Guava EventBus docs — "Avoid EventBus": https://guava.dev/releases/32.1.3-android/api/docs/com/google/common/eventbus/EventBus.html
- Droidcon — Android Poor Programming Patterns (Alice Yuan, SpeakerDeck): https://speakerdeck.com/aliceyuan/droidcon-android-poor-programming-patterns
- Don't Write Android Apps Like It's 2009 (HackerNoon) — نمونهٔ منبع قدیمیِ بخشی‌منقضی: https://hackernoon.com/dont-write-android-apps-like-its-2009-8cr3w7p
- Best Android Libraries in 2026: What to Use, What to Retire (Brainvire, Oct 2026): https://www.brainvire.com/blog/best-libraries-android-developers/
- I Built an All-in-One Android Debugging Toolkit (WormaCeptor, Medium 2026): https://wormadev.medium.com/i-built-an-all-in-one-android-debugging-toolkit-heres-why-7882fded9743
- Production Readiness Tools & Checklist (Medium): https://medium.com/@chetan.ansel/the-ultimate-developers-guide-essential-tools-and-checklist-to-prepare-your-android-app-for-b07182ef1c10
- Modular Android Architecture: Feature Modules, Gradle & CI (DEV): https://dev.to/beefedai/modular-android-architecture-feature-modules-gradle-ci-18ii

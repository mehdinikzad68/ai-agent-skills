<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-7-youtube.md — load on demand only. -->

# مرحله ۷ — یوتیوب به‌مثابه منبع یادگیری سینیور اندروید/Kotlin

> هدف این مرحله: نقشه‌برداری از اکوسیستم یوتیوب (YouTube — سکوی ویدیویی) برای توسعه‌دهنده‌ای که از سطح متوسط (mid-level — سطح میانی) به سینیور (senior — ارشد) می‌رود و یک اپ native (بومی) با Kotlin و Jetpack Compose (چارچوب UI مدرن اندروید) می‌سازد.
> نکته روش‌شناسی: عنوان هر talk (سخنرانی کنفرانسی) و کانال با جست‌وجوی وب راستی‌آزمایی شده است. هرجا عنوان دقیق قابل تأیید نبود، موضوع سخنرانی با برچسب «تأییدنشده» آمده است. پلی‌لیست‌های شخصی خود مهدی در مطالعه قبلی بررسی شده‌اند و اینجا تکرار نمی‌شوند.

---

## ۱) نقشه کلی: یوتیوب سه لایه دارد، و فقط یک لایه‌اش سینیور است

1. **لایه tutorial (آموزش گام‌به‌گام ساخت یک فیچر):** کانال‌های فردی مثل Philipp Lackner و Stevdza-San. برای «چطور این را بسازم؟» عالی‌اند، اما سینیور نمی‌سازند؛ چون تصمیم‌گیری معماری و trade-off (بده‌بستان فنی) را نشان نمی‌دهند.
2. **لایه مرجع رسمی:** کانال Android Developers و سری MAD Skills. authoritative (مرجع معتبر) است چون از تیم سازنده پلتفرم می‌آید، ولی سوگیری معرفی محصول دارد و معمولاً «مسیر خوشحال» (happy path) را نشان می‌دهد، نه شکست‌های production (محیط واقعی محصول).
3. **لایه کنفرانسی:** KotlinConf، Google I/O، Android Dev Summit و droidcon. **این لایه تنها لایه واقعاً سینیور یوتیوب است**: سخنران‌ها مهندسان تیم‌های بزرگ‌اند، از internals (سازوکار داخلی)، کیس واقعی و اشتباه‌های گران‌قیمت حرف می‌زنند. قاعده طلایی این گزارش: برای تکنیک، کنفرانس؛ برای API جدید، کانال رسمی؛ برای تمرین ساخت، کانال‌های فردی.

---

## ۲) ارزیابی کانال‌ها و سری‌ها

### ۲.۱) Android Developers — کانال رسمی گوگل
- **سطح واقعی:** متوسط تا سینیور (بسته به سری).
- **بهترین دارایی‌ها:**
  - **MAD Skills** (مخفف Modern Android Development): سری‌های موضوعی کوتاه و متراکم. فهرست راستی‌آزمایی‌شده قسمت‌ها شامل: Architecture (زیرسری کامل: data layer، ‏UI layer، ‏Handling UI events، ‏Domain Layer، ‏Organizing modules، ‏Entities)، ‏DataStore (پنج قسمت + best practices و migration و testing)، ‏Hilt (از Introduction تا «Hilt and Dagger under the hood» و «Hilt testing best practices» و مهاجرت از Dagger)، ‏Performance (با تمرکز بر startup، ‏system tracing و sampling profiling)، ‏Gradle and AGP Build APIs و Paging.
  - **Now in Android:** برنامه خبری/تحلیلی دوره‌ای تیم DevRel؛ برای رصد تغییرات اکوسیستم، نه یادگیری عمیق.
  - ویدیوهای Google I/O و Android Dev Summit روی همین کانال منتشر می‌شوند (بخش ۳).
- **هشدار اعتبار:** محتوای رسمی یعنی «توصیه گوگل»، نه الزاماً اجماع صنعت؛ بعضی سری‌ها (مثل MAD Skills نسخه‌های قدیمی) با APIهای جدید کهنه می‌شوند. تاریخ انتشار را همیشه چک کن.

### ۲.۲) Philipp Lackner — قوی‌ترین کانال فردی برای مسیر Compose
- **سطح واقعی:** مبتدی تا متوسطِ رو به سینیور. نقطه قوتش توضیح «چرا» پشت الگوست، نه فقط تایپ‌کردن کد؛ منابع رتبه‌بندی مستقل هم او را بهترین گزینه Compose-first معرفی می‌کنند (حدود ۲۶۱ هزار مشترک، فعال و به‌روز تا ۲۰۲۶).
- **بهترین دارایی‌ها:**
  - پلی‌لیست **Android Testing** (تست‌نویسی اندروید؛ از معدود سری‌های رایگان منسجم تست در یوتیوب).
  - پروژه‌های Clean Architecture کامل: «How to Make a Clean Architecture Note App» و «How to Make a Clean Architecture Cryptocurrency App (MVVM, Use Cases, Compose)» — الگوی UseCase + Repository + MVVM را در عمل نشان می‌دهد.
  - سری‌های Coroutines & Flow و Kotlin Multiplatform.
  - ویدیوهای جدیدتر با رنگ سینیور: «Certificate Pinning – The MOST Important Security Measure for Network Traffic In Your App» و «Why You MUST Stick to Mutation Testing» (mutation testing — تست جهش: عمداً کد را خراب می‌کنند تا ببینند تست‌ها متوجه می‌شوند یا نه) و مباحث slicing معماری («Vertical vs. Horizontal Slicing»).
- **هشدار اعتبار:** مدل درآمدی او فروش دوره و mentorship (مربی‌گری پولی) در pl-coding است؛ ویدیوهای رایگان ویترین دوره‌های پولی‌اند. پروژه‌های نمونه‌اش تک‌ماژوله و کوچک‌اند — الگوی UseCase او را نباید بدون قضاوت به پروژه بزرگ تعمیم داد (خطر over-engineering — مهندسی بیش‌ازحد).

### ۲.۳) Coding in Flow — Florian Walther
- **سطح واقعی:** مبتدی تا متوسط. بهترین on-ramp (مسیر ورود) برای Kotlin و MVVM پایه؛ ریتم آرام و توضیح کامل.
- **بهترین دارایی‌ها:** سری «Kotlin for Beginners»، دوره‌های پروژه‌محور MVVM (از جمله MVVM Caching و To-Do App با Flow) و **پادکست Coding in Flow** که در قالب کلیپ هم منتشر می‌شود؛ مهمان‌های سینیور دارد: Gabor Varadi (بحث «RxJava vs Kotlin Flow» و «Do we still need ViewModels in Jetpack Compose?») و Ryan Kay (بحث انتخاب معماری و «Native vs Flutter vs Kotlin Multiplatform»). این گفت‌وگوها برای «طرز فکر سینیور» ارزشمندتر از tutorialهای خود کانال‌اند.
- **هشدار اعتبار:** بخش بزرگی از آرشیو قدیمی است (Dagger 2، ‏Retrofit دوره View system)؛ قبل از تماشا سال انتشار را ببین. برای هدف mid→senior فقط پادکست‌ها و سری MVVM/Flow آن به‌صرفه است.

### ۲.۴) Stevdza-San — Stefan Jovanovic
- **سطح واقعی:** مبتدی تا متوسط؛ متخصص UI و پروژه‌سازی Compose.
- **بهترین دارایی‌ها:** پلی‌لیست بزرگ Jetpack Compose (ساخت فیچرهای واقعی: لیست، Paging، Navigation) و سری «Custom UI Component with Jetpack Compose & Canvas» (ساخت کامپوننت سفارشی با Canvas — نقاشی مستقیم روی صفحه) که برای فهم فاز draw در Compose مفید است؛ محتوای جدیدتر Kotlin Multiplatform هم دارد.
- **هشدار اعتبار:** تمرکز کانال UI است، نه معماری/تست/performance؛ برای سینیورشدن منبع مکمل است، نه اصلی. دوره پولی هم می‌فروشد (stevdza-san.com).

### ۲.۵) CodingWithMitch — Mitch Tabian (آرشیو؛ با احتیاط)
- **سطح واقعی:** متوسط (در زمان خودش رو به سینیور).
- **بهترین دارایی‌ها:**
  - دوره رایگان/پولی **Jetpack Compose MVVM** و دوره **Kotlin Multiplatform Mobile** (۹۱ جلسه: Hilt، ‏Ktor، معماری مشترک Android/iOS).
  - ویدیوی «Coroutine Structured Concurrency, Error Handling and Exceptions».
  - **مصاحبه‌های تخصصی** که هنوز ارزش دارند: «Android Performance with P.Y. (Author of Leak Canary)» — گفت‌وگو با Pierre-Yves Ricau، سازنده LeakCanary (ابزار شکار نشت حافظه) — و «Modern Android Development with Zhuinden» با Gabor Varadi.
- **هشدار اعتبار (مهم):** طبق منابع رتبه‌بندی به‌روز، این کانال از ۲۰۲۳ آپلود تازه ندارد و عملاً archive (آرشیو متوقف) است؛ بخش بزرگی از محتوایش دوره alpha/beta کامپوز و الگوهای ۲۰۲۰–۲۰۲۱ است. فقط مصاحبه‌ها و مفاهیم ماندگارش (structured concurrency، نشت حافظه) را ببین، نه APIهایش را.

### ۲.۶) Kotlin by JetBrains و JetBrainsTV — خانه KotlinConf
- **سطح واقعی:** متوسط تا سینیورِ عمیق؛ سخنران‌ها سازندگان خود زبان‌اند.
- **بهترین دارایی‌ها:** ضبط کامل **KotlinConf** (کنفرانس سالانه رسمی Kotlin) — عمیق‌ترین منبع رایگان internals زبان — سری «Kotlin Tips» و پادکست Talking Kotlin. ضبط‌های قدیمی‌تر روی JetBrainsTV و جدیدترها روی کانال Kotlin by JetBrains منتشر می‌شوند.
- **هشدار اعتبار:** کیفیت talkها بالاست ولی پراکنده است؛ باید گزینش کرد (فهرست بخش ۴ همین کار را می‌کند). talkهای server-side (Spring/Ktor) برای هدف اندرویدی مهدی اولویت پایین‌تری دارند.

### ۲.۷) کانال‌های کنفرانسی: Android Dev Summit / Google I/O و droidcon
- **Android Dev Summit و Google I/O** (روی کانال Android Developers): talkهای ۱۰ تا ۴۰ دقیقه‌ای تیم‌های گوگل؛ متراکم‌ترین منبع تکنیک‌های performance و معماری رسمی. فهرست راستی‌آزمایی‌شده talkهای Android Dev Summit 2022 شامل: «More Performance Tips for Jetpack Compose»، ‏«State Holders and State Production in the UI Layer»، ‏«Type Safe, Multi-Module Best Practices with Navigation Compose»، ‏«Test at Scale with Gradle Managed Devices»، ‏«5 Ways Compose Improves UI Testing»، ‏«Where to Hoist That State in Compose?» و «Building a Scalable, Modularized, Testable App from Scratch».
- **droidcon** (برلین، نیویورک، لندن و…؛ کانال‌های منطقه‌ای droidcon در یوتیوب): talkهای مهندسان صنعت (نه فروشنده پلتفرم) — معمولاً صادقانه‌تر درباره شکست‌ها و legacy (کد قدیمی). نمونه‌های راستی‌آزمایی‌شده در بخش ۳.
- **هشدار اعتبار:** talk کنفرانسی ۳۰ دقیقه‌ای «نقشه» می‌دهد نه «مهارت»؛ بدون پیاده‌سازی هم‌زمان در پروژه خودت، اثرش از بین می‌رود.

### ۲.۸) متخصصان و کانال‌های کوچک‌ترِ ارزشمند
- **Ryan Kay (کانال WiseAss):** معلم معماری نرم‌افزار؛ دوره کامل رایگانش روی freeCodeCamp (۲۰۱۹) امروز کهنه است (عصر LiveData)، اما talk او در Android Worldwide ژانویه ۲۰۲۲ با عنوان «The Golden Principles of Software Architecture Applied to Kotlin Multiplatform» و ویدیوی کوتاهش درباره recomposition (بازترکیب — اجرای دوباره تابع composable) هنوز برای طرز فکر معماری مفیدند.
- **Gabor Varadi (Zhuinden):** متخصص ناوبری و معماری تک‌Activity؛ کانال مستقل پررنگی ندارد و بهترین محتوایش همان مصاحبه‌ها/پادکست‌های بخش ۲.۳ و ۲.۵ است.
- **The Android Factory و Smartherd:** پروژه‌محور و پرحجم‌اند؛ Smartherd عمدتاً عصر Java/XML است و برای مسیر Compose-first مهدی اولویت ندارد. *(توصیف کلی؛ گزینش مشخصی از آن‌ها راستی‌آزمایی نشد.)*

---

## ۳) تکنیک‌های مشخص استخراج‌شده از talkها و ویدیوهای نام‌دار

### الف) Performance کامپوز
1. **Defer reading state (به‌تعویق‌انداختن خواندن state)** — talk: «More Performance Tips for Jetpack Compose»، سخنران Ben Trengrove (تیم DevRel گوگل)، Android Dev Summit 2022، کانال Android Developers. تکنیک: Compose سه فاز دارد (composition → layout → draw). اگر state فقط در فاز layout/draw خوانده شود (با نسخه lambdaی modifierها مثل `Modifier.offset { }` و `graphicsLayer { }`)، تغییر آن state دیگر recomposition کامل راه نمی‌اندازد. شعار talk: «Use tools, not rules» — اول با Macrobenchmark (بنچمارک کلان روی دستگاه واقعی) اندازه بگیر، بعد بهینه کن؛ و همیشه روی build ریلیز با R8 فعال تست کن، نه debug.
2. **چهار اشتباه کلاسیک** — talk: «Common Performance Mistakes in Jetpack Compose»، ‏Google I/O 2022 (پیش‌درآمد talk بالا؛ عنوان و وجودش در متن talk دوم تأیید شده است): (۱) محاسبه سنگین (مثل sort) داخل بدنه composable بدون `remember`؛ (۲) ندادن key پایدار به آیتم‌های LazyColumn که باعث recomposition همه آیتم‌ها می‌شود؛ (۳) خواندن مستقیم state پرتغییر (مثل موقعیت اسکرول) به‌جای `derivedStateOf` برای فشرده‌کردن نرخ تغییر؛ (۴) backwards write — نوشتن روی stateای که در همان composition خوانده شده.
3. **ردیابی با Perfetto و composition tracing** — talk: «Outperform Yourself in Compose»، صفحه رسمی Android Dev Summit (کانال Android Developers). تکنیک: ترکیب system trace در Perfetto (ابزار تحلیل ردیابی سیستم) با composition tracing برای اینکه بفهمی «کدام composable» و «چرا» دوباره اجرا شده، به‌جای حدس‌زدن از روی کد.

### ب) Coroutines و Flow — internals
4. **مدل ذهنی CPS** — talk: «Deep Dive into Coroutines on JVM»، سخنران Roman Elizarov (لید تیم کتابخانه‌های Kotlin در JetBrains)، ‏KotlinConf 2017. تکنیک/بینش: تابع `suspend` در سطح bytecode (بایت‌کد JVM) به ماشين حالت (state machine) تبدیل می‌شود و یک پارامتر پنهان `Continuation` می‌گیرد؛ «جادویی در کار نیست». فهم این مدل، باگ‌های cancellation (لغو) و exception را از حدس به استدلال تبدیل می‌کند. talk مقدماتی هم‌نام او («Introduction to Coroutines»، همان کنفرانس) پیش‌نیازش است.
5. **Structured Concurrency به‌مثابه تصمیم طراحی** — talk: «Structured Concurrency» از Roman Elizarov (۲۰۱۹؛ اسلایدها در Speaker Deck آرشیو شده و نسخه‌های کنفرانسی آن در اکوسیستم KotlinConf پخش شده‌اند). تکنیک: هر coroutine باید مالک و scope (محدوده عمر) مشخص داشته باشد؛ concurrency بدون ساختار یعنی leak منطقی. این همان دلیلی است که `viewModelScope` و `lifecycleScope` وجود دارند و `GlobalScope` در اپ ممنوع است.
6. **Flow به‌مثابه جریان ناهمزمان سرد** — talk: «Asynchronous Data Streams with Kotlin Flow»، ‏Roman Elizarov، ‏KotlinConf 2019 (عنوان در فهرست رسمی talkهای KotlinConf 2019 ثبت شده است). تکنیک: Flow روی همان Continuation ساخته شده، پس backpressure (فشار برگشتی) ذاتی دارد و نیازی به کتابخانه reactive جدا نیست؛ مبنای نظری کار با `StateFlow`/`SharedFlow` در لایه داده.

### ج) معماری و modularization (ماژول‌بندی)
7. **معماری Now in Android** — talk: «Building a Scalable, Modularized, Testable App from Scratch»، سخنران Don Turner، ‏Android Dev Summit 2022، کانال Android Developers (لینک مستقیم در منابع). تکنیک‌های مشخص: سه نوع ماژول (app، ‏feature، ‏core)؛ ماژول‌های feature **به هم وابسته نیستند** و فقط از core استفاده می‌کنند؛ Repositoryها در core:data متمرکزند و داده را به‌صورت Flow منتشر می‌کنند؛ برای هر صفحه یک state holder جدا؛ UI به‌صورت componentهای reusable کامپوزی. این talk را باید همراه خواندن سورس اپ Now in Android دید — talk نقشه است، سورس قلمرو.
8. **تولید state در لایه UI** — talk: «State Holders and State Production in the UI Layer»، سخنران Manuel Vicente Vivo، ‏Android Dev Summit 2022 (عنوان و رویداد در پروفایل سخنران ثبت شده است). تکنیک: ساخت UiState با ترکیب چند Flow و تبدیل آن به StateFlow با `stateIn(scope, SharingStarted.WhileSubscribed(5_000), initialValue)` — یعنی اشتراک‌گذاری فقط وقتی مشترک فعال هست، با مهلت ۵ ثانیه برای چرخش صفحه (configuration change).
9. **جمع‌آوری lifecycle-aware فلوها** — talk: «Collecting Flows in a Lifecycle-Aware Manner»، ‏Manuel Vicente Vivo، ‏Android Dev Summit 2022 (ثبت‌شده در پروفایل سخنران). تکنیک: استفاده از `collectAsStateWithLifecycle` در Compose (و `repeatOnLifecycle` در Viewها) به‌جای collect خام، تا وقتی UI در پس‌زمینه است مصرف باتری و CPU و ریسک کرش از بین برود.
10. **سه اصل طلایی معماری** — talk: «The Golden Principles of Software Architecture Applied to Kotlin Multiplatform»، ‏Ryan Kay، ‏Android Worldwide (ژانویه ۲۰۲۲). تکنیک/چارچوب: (۱) Separation of Concerns (تفکیک دغدغه‌ها) بدون چسبیدن به نام یک الگوی خاص MV*؛ (۲) شناخت سازوکارهای abstraction (رابط، کلاس انتزاعی، وراثت) و انتخاب آگاهانه بین آن‌ها؛ (۳) در multiplatform، استفاده از `expect`/`actual` برای انتزاع وابسته به پلتفرم.
11. **پیاده‌سازی عملی معماری رسمی گوگل** — talk: «Implementing Modern Android Architecture»، ‏Manuel Vicente Vivo، ‏droidcon Berlin 2022 (ثبت‌شده در پروفایل سخنران). تکنیک: اجرای همان معماری لایه‌ای (UI/domain/data) روی سورس Now in Android با Room به‌عنوان single source of truth (تنها منبع حقیقت داده آفلاین).

### د) تست
12. **تست UI کامپوز با درخت semantics** — talk: «How to Test Your Compose UI»، سخنران István Juhos، ‏droidcon Berlin 2022. تکنیک: تست کامپوز از روی semantics tree (درخت معنایی — نمای ساخت‌یافته‌ای که Compose برای تست و accessibility می‌سازد) انجام می‌شود، نه viewها؛ با `printToLog` درخت را دیباگ کن، تفاوت merged/unmerged tree را بفهم، و composable را از روز اول طوری بنویس که testable باشد (state بیرونی، بدون وابستگی پنهان).
13. **«منطق را تست کن، نه کد را»** — talk: «The Importance of Being Tested»، سخنران Roberto Orgiu (مهندس سینیور اندروید در NYTimes)، ‏droidcon Berlin 2021. تکنیک‌ها: تست integration (یکپارچه) بدون وابستگی اندرویدی با Robolectric (شبیه‌ساز محیط اندروید روی JVM)، تست شبکه با MockWebServer کنار Retrofit/OkHttp، و پرهیز از تست‌هایی که فقط صدازدن mock را verify می‌کنند.
14. **جهش‌تست برای تست‌های نوشته‌شده با AI** — ویدیو: «Why You MUST Stick to Mutation Testing (Never Have Bad AI-Written Tests Anymore)»، کانال Philipp Lackner (عنوان در فید کانال راستی‌آزمایی شد). تکنیک: با عمداً خراب‌کردن کد (mutant) بسنج که تست واقعاً رفتار را قفل می‌کند یا فقط اجرا می‌شود؛ مستقیماً به درد workflow کدنویسی با AI مهدی می‌خورد.
15. **مقیاس تست با Gradle Managed Devices** — talk با همین عنوان در فهرست رسمی Android Dev Summit 2022 (کانال Android Developers). تکنیک: اجرای تست‌های instrumented روی دستگاه‌های مجازی مدیریت‌شده توسط Gradle با sharding (تکه‌تکه‌کردن اجراها) و caching، به‌جای فارم دستگاه دستی. *(تکنیک از توضیح رسمی رویداد؛ متن کامل talk خوانده نشد.)*

### هـ) حافظه و ابزار
16. **شکار نشت حافظه از زبان سازنده ابزار** — ویدیو/مصاحبه: «Android Performance with P.Y. (Author of Leak Canary)»، کانال CodingWithMitch. تکنیک: LeakCanary با watch کردن چرخه عمر Activity/Fragment و تحلیل heap dump، زنجیره reference نگه‌دارنده شیء مرده را پیدا می‌کند؛ مصاحبه روی workflow عملی دیباگ leak در اپ واقعی تمرکز دارد، نه تئوری.

---

## ۴) فهرست تماشای اولویت‌دار: مسیر mid → senior (۱۸ مورد)

ترتیب بر اساس leverage (اهرم اثرگذاری: چقدر یک ساعت تماشا، ماه‌ها کار روزمره را بهتر می‌کند) برای یک اپ Compose نیتیو است.

| # | عنوان | کانال / رویداد | چه یاد می‌گیری |
|---|-------|---------------|----------------|
| 1 | Building a Scalable, Modularized, Testable App from Scratch — Don Turner | Android Developers / Android Dev Summit 2022 | نقشه کامل معماری و ماژول‌بندی Now in Android؛ اسکلت ذهنی هر پروژه سینیور |
| 2 | Common Performance Mistakes in Jetpack Compose | Android Developers / Google I/O 2022 | چهار اشتباه performance که ۹۰٪ اپ‌های Compose دارند |
| 3 | More Performance Tips for Jetpack Compose — Ben Trengrove | Android Developers / Android Dev Summit 2022 | defer کردن خواندن state و چرخه «اندازه بگیر، بعد بهینه کن» با Macrobenchmark |
| 4 | State Holders and State Production in the UI Layer — Manuel Vivo | Android Developers / Android Dev Summit 2022 | ساخت درست UiState با `stateIn` و `WhileSubscribed(5_000)` |
| 5 | Collecting Flows in a Lifecycle-Aware Manner — Manuel Vivo | Android Developers / Android Dev Summit 2022 | collect امن نسبت به lifecycle؛ پایان کرش و مصرف بیهوده در پس‌زمینه |
| 6 | سری MAD Skills: Architecture (هفت قسمت + Live Q&A) | Android Developers | نسخه رسمی و فشرده همان معماری talk شماره ۱، لایه‌به‌لایه |
| 7 | سری MAD Skills: Performance | Android Developers | startup، ‏system tracing و sampling profiling با ابزار رسمی |
| 8 | Deep Dive into Coroutines on JVM — Roman Elizarov | Kotlin by JetBrains / KotlinConf 2017 | internals واقعی suspend و Continuation؛ پایه استدلال درباره هر باگ هم‌زمانی |
| 9 | Asynchronous Data Streams with Kotlin Flow — Roman Elizarov | Kotlin by JetBrains / KotlinConf 2019 | چرا Flow این‌طور طراحی شد؛ backpressure و مدل سرد/گرم |
| 10 | Outperform Yourself in Compose | Android Developers / Android Dev Summit | دیباگ performance با Perfetto و composition tracing به‌جای حدس |
| 11 | How to Test Your Compose UI — István Juhos | droidcon Berlin 2022 | تست UI از روی semantics tree و نوشتن composable تست‌پذیر |
| 12 | The Importance of Being Tested — Roberto Orgiu | droidcon Berlin 2021 | فلسفه تست سینیور: منطق نه کد، integration با Robolectric، ‏MockWebServer |
| 13 | Implementing Modern Android Architecture — Manuel Vivo | droidcon Berlin 2022 | اجرای قدم‌به‌قدم معماری لایه‌ای روی یک اپ واقعی |
| 14 | سری MAD Skills: Hilt (شامل Hilt and Dagger under the hood و Hilt testing best practices) | Android Developers | DI در عمقی فراتر از annotationها؛ تست‌پذیرکردن گراف وابستگی |
| 15 | پلی‌لیست Android Testing | Philipp Lackner | تمرین عملی و پروژه‌محور تست واحد و UI بعد از تئوری‌های ۱۱ و ۱۲ |
| 16 | Android Performance with P.Y. (Author of Leak Canary) | CodingWithMitch | workflow واقعی پیدا و رفع‌کردن memory leak |
| 17 | The Golden Principles of Software Architecture Applied to Kotlin Multiplatform — Ryan Kay | Android Worldwide 2022 | چارچوب تصمیم‌گیری معماری مستقل از فریم‌ورک روز |
| 18 | Why You MUST Stick to Mutation Testing | Philipp Lackner | سنجش کیفیت تست‌ها — مخصوصاً تست‌هایی که AI نوشته است |

**مسیر فشرده اگر وقت کم است:** ۱ → ۲ → ۳ → ۴ → ۸. این پنج‌تا به‌تنهایی سه شکاف اصلی mid و senior (معماری ماژولار، performance اندازه‌گیری‌محور، internals هم‌زمانی) را پوشش می‌دهند.

---

## ۵) جمع‌بندی و قواعد استفاده برای مهدی

- **نسبت طلایی تماشا:** ۶۰٪ کنفرانس (KotlinConf، ‏Android Dev Summit، ‏droidcon)، ۲۵٪ کانال رسمی، ۱۵٪ کانال فردی. tutorial فردی برای «ساختن» خوب است، برای «سینیورشدن» نه.
- **هر talk = یک آزمایش در پروژه خودت.** talkهای ۲ و ۳ را با Macrobenchmark روی اپ همراه (companion app) خودت بازتولید کن؛ talk ۱ را با مقایسه ماژول‌های پروژه‌ات با Now in Android.
- **سه دام یوتیوب:** (۱) محتوای pre-Compose (قبل از ۲۰۲۱) که هنوز در نتایج جست‌وجو بالاست — Ryan Kay و Smartherd نمونه‌اش؛ (۲) ویترین دوره پولی که عمداً ناقص است — Lackner و CodingWithMitch؛ (۳) talk کنفرانسی بدون سورس — همیشه سورس نمونه (Now in Android، ‏Jetsnack) را کنار ویدیو باز کن.
- **مواردی که این گزارش عمداً کنار گذاشت:** کانال‌های صرفاً خبری/سرگرمی و محتوای «ساخت اپ در ۱۰ دقیقه»؛ هیچ تکنیک قابل استخراج سینیوری نداشتند.

---

## منابع

- فهرست و رتبه‌بندی کانال‌های اندروید/Kotlin در ۲۰۲۶ (Lackner، ‏Coding in Flow، ‏Stevdza-San، وضعیت آرشیوی CodingWithMitch): https://learnwithpath.com/blog/best-youtube-channels-for-android-kotlin-development-2026
- پلی‌لیست رسمی MAD Skills در یوتیوب (فهرست قسمت‌های Architecture، ‏DataStore، ‏Hilt، ‏Gradle): https://www.youtube.com/playlist?list=PLWz5rJ2EKKc91i2QT8qfrfKgLNlJiG1z7
- جمع‌بندی رسمی سری DataStore در وبلاگ Android Developers: https://android-developers.googleblog.com/2022/03/jetpack-datastore-wrap-up.html?hl=en
- ویدیوی «Building a scalable, modularized, testable app from scratch» — Don Turner: https://www.youtube.com/watch?v=qX6zmKY4KP0
- متن کامل talk «More performance tips for Jetpack Compose» — Ben Trengrove: https://videodb.org/more-performance-tips-for-jetpack-compose/ahXLwg2JYpc
- صفحه رسمی talk «Outperform yourself in Compose» در Android Dev Summit: https://developer.android.com/events/dev-summit/talks/outperform-yourself-in-compose
- فهرست talkهای KotlinConf 2017 (دو talk کوروتین Elizarov): https://superkotlin.com/all-talks-kotlinconf-2017/
- اسلایدهای «Structured Concurrency» — Roman Elizarov: https://speakerdeck.com/elizarov/structured-concurrency
- پروفایل سخنرانی‌های Manuel Vicente Vivo (talkهای Android Dev Summit 2022 و droidcon Berlin 2022): https://confpad.io/speakers/manuel-vicente-vivo
- خبرنامه jetc.dev شماره ۱۳۹ (فهرست talkهای Compose در Android Dev Summit 2022): https://jetc.dev/issues/139.html
- اسلایدهای «The Importance of Being Tested» — Roberto Orgiu، ‏droidcon Berlin 2021: https://speakerdeck.com/tiwiz/the-importance-of-being-tested
- اسلایدهای «How to Test Your Compose UI» — István Juhos، ‏droidcon Berlin 2022: https://speakerdeck.com/stewemetal/how-to-test-your-compose-ui-9eeb9f1b-2372-47a3-84a2-4873ddf8cf60
- راهنمای منابع Kotlin (کانال‌های JetBrainsTV و Kotlin by JetBrains و talkهای پیشنهادی KotlinConf): https://kotlin.unisbadri.com/en/others/article/
- دوره Kotlin Multiplatform Mobile در CodingWithMitch: https://codingwithmitch.com/courses/kotlin-multiplatform-mobile/
- دوره Jetpack Compose MVVM در CodingWithMitch: https://codingwithmitch.com/courses/jetpack-compose-mvvm-for-beginners/
- دوره رایگان Ryan Kay روی freeCodeCamp (وضعیت و تاریخ آن): https://www.freecodecamp.org/news/learn-how-to-develop-native-android-apps-with-kotlin-full-tutorial/
- صفحه کانال Philipp Lackner در یوتیوب: https://www.youtube.com/channel/UCKNTZMRHPLXfqlbdOI7mCkg/about
- صفحه کانال CodingWithMitch در یوتیوب (از جمله مصاحبه P.Y. و Zhuinden): https://www.youtube.com/channel/UCoNZZLhPuuRteu02rh7bzsw
- گزارش بهترین دوره‌های اندروید ۲۰۲۶ در Class Central (از جمله The Android Factory و Android Basics 2024 لکنر): https://www.classcentral.com/report/best-android-development-courses/
- مروری بر کانال‌های آموزش اندروید (Stevdza-San و MAD Skills): https://www.placementpreparation.io/blog/best-youtube-channels-to-learn-android-development/

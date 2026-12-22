<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-4-quality-performance.md — load on demand only. -->

# مرحله ۴ — مهندسی کیفیت موبایل: تست، اشکال‌زدایی، Performance و قابلیت اعتماد در سطح سینیور

> **خلاصه اجرایی (BLUF):** در سطح سینیور، کیفیت یک «فاز پایانی» نیست؛ یک سیستم اندازه‌گیری است. سه قانون این مرحله: (۱) هر ادعای کیفیت باید به یک تست خودکار یا یک عدد قابل تکرار وصل باشد؛ (۲) تست‌ها باید بر اساس هرم رسمی گوگل چیده شوند — خیلی unit test (تست واحد)، کم E2E test (تست سرتاسری) — چون هزینه پیدا شدن باگ با بالا رفتن در هرم از «چند دقیقه» به «چند روز» می‌رسد؛ (۳) کیفیت واقعی در production (محیط واقعی کاربران) با Android vitals (سامانه سنجش سلامت اپ در Google Play) سنجیده می‌شود و از آستانه‌های مشخصی که رد شوی، Google Play دیده‌شدن اپ را کم می‌کند — پس کیفیت، مستقیم به کسب‌وکار وصل است.

این گزارش بر پایه مستندات رسمی developer.android.com و Android vitals نوشته شده و هرجا عددی آمده، منبعش در بخش منابع هست. اعدادی که «آستانه رسمی» نیستند و فقط رویه رایج تیم‌ها هستند، صریحاً با برچسب «رویه عملی» مشخص شده‌اند.

---

## بخش ۱ — هرم تست موبایل (Testing Pyramid)

### ۱.۱ مدل رسمی گوگل: پنج لایه، نه سه لایه

گوگل در مستند رسمی Testing strategies تست‌ها را بر اساس size (اندازه/دامنه) دسته‌بندی می‌کند. مدل سنتی سه‌لایه (unit / integration / end-to-end) را به مدل پنج‌لایه گسترش می‌دهد، چون تعریف‌های سه‌لایه دقیق نیستند:

| لایه | چه چیزی را می‌سنجد | کجا اجرا می‌شود | شبکه | Build | چه زمانی |
|---|---|---|---|---|---|
| Unit | یک متد یا کلاس، بدون وابستگی به Android framework | ماشین توسعه‌دهنده (host) | ندارد | Debuggable | هر commit |
| Component | یک ماژول یا کامپوننت، مستقل از بقیه سیستم — مثال رسمی: screenshot test برای یک دکمه سفارشی | Local / Robolectric / Emulator | ندارد | Debuggable | هر commit |
| Feature | تعامل دو یا چند کامپوننت — مثال رسمی: تست رفتار UI که state management یک صفحه را می‌سنجد | Local / Robolectric / Emulator / Device | Mocked (شبیه‌سازی‌شده) | Debuggable | قبل از merge |
| Application | کل اپ به‌صورت باینری قابل نصب، با test hook | Emulator / Device | Mocked / Staging | Debuggable | بعد از merge |
| Release Candidate | همان تست‌های application، اما روی build نهایی minified و optimized (کوچک‌سازی و بهینه‌سازی‌شده با R8) | چند دستگاه واقعی | Production server | **Release** | قبل از انتشار، nightly |

سه اصل رسمی که از همین جدول بیرون می‌آید:

1. **قانون «پایین‌ترین لایه ممکن»:** برای هر رفتار، پایین‌ترین لایه‌ای را انتخاب کن که بازخورد درست می‌دهد. اعتبارسنجی فرم ایمیل unit test است؛ ظاهر فرم screenshot test در لایه component؛ اتصال فرم به auth manager تست feature با fake؛ و فقط «سفر کامل کاربر برای ورود» تست release candidate روی دستگاه است.
2. **هزینه باگ با لایه بالا می‌رود:** گوگل صریح می‌گوید باگی که unit test بگیرد در چند دقیقه رفع می‌شود؛ همان باگ اگر به E2E برسد ممکن است چند روز طول بکشد و چند نفر را درگیر کند؛ و اگر به production برسد، چرخه بازخورد هفته‌ها طول می‌کشد چون fix باید به دست کاربر برسد.
3. **وارونگی هرم سم است:** استراتژی‌ای که E2E زیاد و component کم دارد («هرم وارونه») یعنی بیشتر تست‌ها فقط nightly اجرا می‌شوند، باگ دیر پیدا می‌شود و merge بدون بازخورد سریع انجام می‌شود.

نسبت کلاسیک 70/20/10 (از مرحله ۲) برای موبایل هم صادق است، با این تعدیل: در موبایل لایه component (مخصوصاً screenshot test و تست رفتار صفحه) سهم بزرگ‌تری از وب دارد، چون UI بخش اصلی محصول است.

### ۱.۲ Unit test در معماری مدرن اندروید: چه چیزی، چطور

**ViewModel:** روی JVM و بدون emulator تست می‌شود. الگوی استاندارد:

- state را به‌صورت `StateFlow`/`State` در معرض بگذار و در تست با Turbine (کتابخانه تست جریان‌های Flow) یا `stateFlow.value` مقدارها را assert کن.
- `MainDispatcherRule`: چون ViewModel از `viewModelScope` روی Main dispatcher استفاده می‌کند، در تست باید `Dispatchers.setMain(UnconfinedTestDispatcher())` شود؛ در غیر این صورت تست یا crash می‌کند یا رفتار ناهمزمانش غیرقابل پیش‌بینی می‌شود.
- زمان را کنترل کن: `runTest` و `advanceTimeBy`/`runCurrent` از kotlinx-coroutines-test؛ تست ViewModel نباید به ساعت واقعی وابسته باشد.

**Use case / Interactor:** خالص‌ترین لایه برای unit test است — ورودی مشخص، خروجی مشخص، بدون framework. هر قانون کسب‌وکار (مثلاً «فرمان صوتی سطح ۳ فقط با توکن یک‌بارمصرف معتبر اجرا شود») باید اینجا تست شود، نه در UI.

**Repository:** با fake تست می‌شود (بخش ۱.۳). سناریوهای واجب: موفقیت شبکه، خطای شبکه، کش خالی، کش کهنه، و ترتیب fallback (اول کش، بعد شبکه).

**Data layer واقعی:** برای Room از دیتابیس in-memory (`Room.inMemoryDatabaseBuilder`) در تست instrumented یا Robolectric استفاده می‌شود — migrationها (مهاجرت‌های دیتابیس) باید تست جدا داشته باشند (`MigrationTestHelper`)، چون migration خراب یعنی crash برای همه کاربران فعلی در آپدیت بعدی. برای DataStore و serialization هم تست round-trip (نوشتن و خواندن دوباره) لازم است.

**قانون سینیور:** unit test نباید به ترتیب اجرا، ساعت سیستم، شبکه، فایل‌سیستم واقعی یا locale دستگاه وابسته باشد. هر وابستگی بیرونی یا باید fake شود یا تست مال لایه بالاتری است.

### ۱.۳ Test doubles (بدل‌های تست): انضباط رسمی گوگل

گوگل در مستند رسمی Use test doubles پنج نوع بدل را تعریف و رتبه‌بندی می‌کند:

| نوع | تعریف | حکم گوگل |
|---|---|---|
| **Fake** | پیاده‌سازی واقعاً کار می‌کند ولی ساده‌شده و مناسب تست است؛ مثال: دیتابیس in-memory به‌جای Room واقعی | **ترجیح اول** — به framework موک نیاز ندارد، سبک است |
| **Stub** | رفتار از پیش برنامه‌ریزی‌شده برمی‌گرداند ولی هیچ انتظاری از تعامل ندارد | fake بر stub ترجیح دارد |
| **Mock** | رفتار برنامه‌ریزی‌شده + انتظار درباره تعامل؛ اگر فراخوانی دقیقاً طبق انتظار نباشد تست fail می‌شود | فقط وقتی «خودِ تعامل» موضوع تست است (مثلاً «دقیقاً یک بار ذخیره شود») |
| **Dummy** | فقط برای پر کردن پارامتر پاس داده می‌شود و استفاده نمی‌شود؛ مثال: lambda خالی برای کلیک | بی‌خطر، ولی نشانه بوی بد طراحی اگر زیاد شود |
| **Spy** | دور شیء واقعی می‌پیچد و تعامل را هم ثبت می‌کند | گوگل: معمولاً **اجتناب** شود؛ fake یا mock ترجیح دارد |
| **Shadow** | fake مخصوص Robolectric برای کلاس‌های framework | فقط در تست‌های Robolectric |

چرا fake بر mock پیروز است؟ چون mock تست را به جزئیات پیاده‌سازی (این متد، با این آرگومان، این تعداد بار) قفل می‌کند؛ با هر refactor بی‌ضرر، تست قرمز می‌شود و تیم یاد می‌گیرد تست را «درست کند تا سبز شود» — یعنی تست از نگهبان رفتار به نگهبان ساختار تبدیل می‌شود. fake رفتار را نگه می‌دارد: `FakeUserRepository` لیست کاربر برمی‌گرداند، ViewModel آن را مصرف می‌کند، و تست نتیجه نهایی state را assert می‌کند.

قواعد عملی:

- برای هر interface مهم در data layer، یک fake رسمی در `src/test` یا ماژول `testing` مشترک نگه دار — نه اینکه هر تست fake خودش را بسازد.
- mock را برای مرزهایی نگه دار که اثر جانبی‌شان موضوع تست است: analytics event، navigation call، ذخیره در دیسک.
- هیچ‌وقت typeهایی را که مال تو نیستند (کلاس‌های framework یا SDK ثالث) مستقیم mock نکن؛ دورشان یک wrapper/interface خودت بگذار و همان را fake کن.
- تست باید state نهایی را assert کند، نه مسیر رسیدن را — مگر اینکه مسیر، خودِ قرارداد باشد.

### ۱.۴ Compose UI test: درخت معنایی (Semantics Tree)

تست Compose روی پیکسل کار نمی‌کند؛ روی semantics tree (درخت معنایی — ساختار موازی‌ای که برای هر عنصر UI «معنا»یش را نگه می‌دارد: متن، نقش، contentDescription، وضعیت انتخاب/فعال بودن) کار می‌کند. این همان درختی است که TalkBack و سرویس‌های accessibility هم می‌خوانند — نتیجه فرعی مهم: **UI قابل تست = UI قابل دسترس.** اگر تست نمی‌تواند عنصری را پیدا کند، کاربر نابینا هم نمی‌تواند.

ابزارها و الگوها:

- `createComposeRule()` برای تست یک composable در انزوا؛ `createAndroidComposeRule<Activity>()` وقتی صفحه به Activity/Context واقعی نیاز دارد.
- finderها: `onNodeWithText`، `onNodeWithContentDescription`، `onNodeWithTag`، و matcherهای ترکیبی (`hasText(...) and hasClickAction()`)؛ assertionها: `assertIsDisplayed`، `assertIsSelected`، `assertTextEquals`؛ actionها: `performClick`، `performTextInput`، `performScrollToIndex`.
- **انضباط testTag:** tag فقط وقتی semantics کافی نیست (دو دکمه هم‌متن، عنصر بدون متن). tag زدن همه‌چیز، تست را از رفتار واقعی کاربر جدا می‌کند و بوی بد است.
- **همگام‌سازی (Synchronization):** Compose test به‌صورت خودکار منتظر idle شدن composition می‌ماند؛ برای کارهای ناهمزمان بیرون از Compose (شبکه، دیتابیس) از `waitUntil { ... }` با شرط مشخص استفاده کن، هرگز از `Thread.sleep`. برای انیمیشن‌ها `mainClock` را کنترل کن (`autoAdvance = false` و `advanceTimeBy`) تا تست قطعی (deterministic) بماند.
- چه چیزی را در این لایه تست کنیم: رفتار صفحه در برابر stateهای مختلف ViewModel (loading / خالی / خطا / موفق)، فعال و غیرفعال شدن دکمه‌ها، نمایش پیام خطا، و navigation بعد از action. ظاهر پیکسلی کار این لایه نیست — کار screenshot test است.

### ۱.۵ Screenshot test (تست اسکرین‌شات): نگهبان ظاهر و بومی‌سازی

Screenshot test از یک قطعه UI عکس می‌گیرد و با reference image (تصویر مرجع تأییدشده) مقایسه می‌کند؛ اختلاف از آستانه رد شود، تست fail می‌شود و تصویر diff (تصویری که پیکسل‌های متفاوت را هایلایت می‌کند) تولید می‌شود. سه ابزار اصلی:

| ابزار | موتور رندر | دستگاه/Emulator | سرعت | نکته کلیدی |
|---|---|---|---|---|
| **Paparazzi** (Cash App) | LayoutLib — همان موتور Preview در Android Studio | لازم ندارد؛ خالص JVM | خیلی سریع (هر تست حدود ۱–۲ ثانیه؛ ده‌ها تست در حدود یک دقیقه) | بدون تعامل؛ فقط snapshot. رندر LayoutLib ممکن است در جزئیات فونت و سایه با دستگاه واقعی فرق کند |
| **Compose Preview Screenshot Testing** (رسمی گوگل) | LayoutLib روی host | لازم ندارد | سریع | Previewهای موجود با `@PreviewTest` مستقیم تست می‌شوند؛ گزارش HTML از تغییرها می‌دهد؛ Gradle taskها: `updateScreenshotTest` و `validateScreenshotTest`. هنوز experimental/alpha است |
| **Roborazzi** | Robolectric با Native Graphics | لازم ندارد؛ JVM ولی با framework واقعی‌تر | کندتر از Paparazzi، سریع‌تر از دستگاه | با Hilt و تعامل (کلیک، اسکرول، بعد عکس) کار می‌کند؛ حالت‌های record / compare / verify و تصویر diff دارد |

**چه چیزهایی را می‌گیرد که هیچ تست دیگری نمی‌گیرد:**

- **رگرسیون بومی‌سازی (Localization regression):** متن فارسی طولانی‌تر از انگلیسی است؛ در RTL جای آیکون و متن عوض می‌شود؛ ترجمه جاافتاده یعنی نیمی از صفحه انگلیسی می‌ماند. اگر برای هر صفحه ماتریس Preview بسازی — {فارسی، انگلیسی} × {روشن، تاریک} × {fontScale پیش‌فرض، بزرگ} × {LTR، RTL} — screenshot test در هر PR دقیقاً نشان می‌دهد کدام ترکیب شکست. برای یک اپ دوزبانه، این ارزان‌ترین بیمه ممکن است.
- شکست layout در متن طولانی، فونت بزرگ (accessibility font scale)، صفحه کوچک، و تم تاریک.
- تغییر ناخواسته در فاصله‌ها، رنگ‌ها و تایپوگرافی بعد از refactor یا آپدیت کتابخانه.

**انضباط اجرایی:**

- reference imageها باید در git باشند و آپدیتشان فقط با review انسانی انجام شود؛ `record` کردن خودکار بعد از هر تغییر، تست را بی‌معنا می‌کند (تست همیشه با خودش موافق است!).
- رندر باید روی محیط ثابت (CI با فونت و نسخه ثابت) انجام شود؛ اختلاف فونت بین ماشین توسعه‌دهنده‌ها منبع کلاسیک flakiness در screenshot test است.
- screenshot test را برای کامپوننت‌ها و صفحه‌های پایدار نگه دار، نه flowهای متحرک؛ انیمیشن و محتوای پویا (ساعت، لیست شبکه‌ای) باید در تست ثابت/mock شوند.

### ۱.۶ Instrumented test و راهبرد E2E

Instrumented test (تست ابزاری) روی دستگاه یا emulator واقعی اجرا می‌شود و به framework واقعی دسترسی دارد: Room واقعی، سنسورها، permissionها، سرویس‌های سیستمی، و در مورد اپ‌های سیستمی‌تر مثل اپ همراه — Accessibility Service و تعامل بین‌برنامه‌ای.

راهبرد سینیور برای E2E:

- **کم، گران، حیاتی:** فقط Critical User Journeyها (سفرهای حیاتی کاربر — مثلاً: نصب → دادن permission → اولین فرمان موفق → لغو/بازگشت). اگر E2E برای هر فیچر بنویسی، هم کند می‌شود هم flaky.
- **Hermetic (مهروموم‌شده):** E2E نباید به backend واقعی production وصل شود؛ staging server یا fake server (مثل MockWebServer) با داده ثابت. تستی که به اینترنت و داده زنده وابسته است، تست نیست — قرعه‌کشی است.
- **دستگاه واقعی در CI:** emulator برای سرعت و تکرار؛ دستگاه واقعی (یا Firebase Test Lab) برای انتشار. گوگل برای benchmark صریحاً دستگاه واقعی را توصیه می‌کند و همین منطق برای E2E انتشار هم صادق است.
- تست‌های application و release candidate طبق جدول رسمی گوگل روی چند دستگاه اجرا می‌شوند (در مثال رسمی: ۸ گوشی، یک foldable، یک تبلت قبل از release) و روی build minified — چون R8 و shrinking می‌توانند باگی بسازند که در build دیباگ وجود ندارد (قانون ProGuard اشتباه = crash فقط در release).

### ۱.۷ Flakiness (ناپایداری تست): اعداد، علت‌ها، درمان

تعریف گوگل: تست flaky تستی است که روی **همان کد** هم pass می‌شود هم fail.

**مقیاس مسئله (داده رسمی Google Testing Blog):**

- حدود **۱.۵٪ از همه اجراهای تست** در گوگل نتیجه flaky می‌دهند.
- نزدیک **۱۶٪ از تست‌های** گوگل در طول عمرشان سطحی از flakiness نشان داده‌اند.
- حدود **۸۴٪ از گذارهای pass→fail** در CI گوگل پای یک تست flaky در میان است — یعنی بیشتر وقت‌هایی که build «شکست»، کد خراب نشده بود؛ تست دروغ می‌گفت.

**علت‌ها (طبقه‌بندی پژوهش Luo و همکاران، FSE 2014، روی پروژه‌های Apache):**

| علت | سهم تقریبی | مثال موبایلی |
|---|---|---|
| Async wait (انتظار ناهمزمان) | ~۴۵٪ | assert کردن قبل از تمام شدن لود داده؛ `sleep` ثابت به‌جای صبر برای شرط |
| Concurrency (همروندی) | ~۲۰٪ | race بین دو coroutine، ترتیب نامشخص callbackها |
| Test order dependency (وابستگی به ترتیب) | ~۱۲٪ | تست قبلی داده در دیتابیس/حافظه جا گذاشته |
| محیط و بقیه | باقی‌مانده | ساعت و timezone دستگاه، شبکه واقعی، فونت و رندر متفاوت، کمبود منابع CI |

**درمان‌ها، به ترتیب اثر:**

1. **صبر برای شرط، نه خواب ثابت:** `waitUntil`، IdlingResource، و همگام‌سازی خودکار Compose به‌جای هر `Thread.sleep`. در پژوهش Luo، هیچ‌کدام از fixهایی که sleep اضافه کردند flakiness را رفع نکرد؛ نیمی از fixهای مبتنی بر waitFor موفق بودند.
2. **ایزولاسیون کامل:** هر تست داده خودش را می‌سازد و پاک می‌کند؛ دیتابیس in-memory تازه برای هر تست؛ هیچ state مشترکی بین تست‌ها نیست.
3. **قطع وابستگی بیرونی:** شبکه → fake server؛ ساعت → Clock قابل تزریق؛ تصادفی → seed ثابت.
4. **شناسایی و قرنطینه (Quarantine):** گوگل تست‌های flaky را خودکار از مسیر بحرانی CI خارج و برایشان bug ثبت می‌کند. قرنطینه بدون مالک و مهلت، قبرستان تست است: هر تست قرنطینه‌شده باید owner و deadline داشته باشد، وگرنه حذف شود.
5. **Retry فقط برای تشخیص، نه درمان:** retry خودکار در CI برای اینکه بفهمی fail واقعی است یا flaky قابل قبول است؛ ولی retry دائمی روی تست خراب، همان کاری است که گوگل هشدار می‌دهد تیم را به نادیده گرفتن قرمزی build عادت می‌دهد.

**قانون سینیور:** تست flaky از تستِ نبوده بدتر است، چون اعتماد به کل سیستم تست را می‌خورد. اولین باری که کسی در تیم گفت «این قرمزی الکی است، دوباره ران کن»، ساعت flakiness شروع به کار کرده است.

---

## بخش ۲ — جعبه‌ابزار اشکال‌زدایی (Debugging Toolkit)

اصل حاکم: **اول trace، بعد حدس.** هر ابزار زیر برای یک سؤال مشخص است؛ سینیور کسی است که می‌داند برای هر علامت، کدام ابزار را بردارد.

### ۲.۱ Android Studio Profiler

| Profiler | سؤالش | چه می‌بینی |
|---|---|---|
| CPU | «زمان کجا می‌رود؟» | method trace و system trace (Perfetto)؛ thread main کجا block است؛ hot spotها در startup و اسکرول |
| Memory | «حافظه کجا می‌رود و چرا برنمی‌گردد؟» | نمودار heap، heap dump، allocation tracking؛ رشد پلکانی heap بعد از رفت‌وبرگشت بین صفحه‌ها = نشانه leak |
| Network | «چه درخواستی، کی، چقدر طول کشید؟» | timeline درخواست‌ها، حجم payload، خطاهای HTTP، درخواست‌های تکراری |
| Energy | «چه چیزی باتری می‌خورد؟» | wake lockها، alarmها، کار پس‌زمینه، مصرف CPU در حالت screen-off |

قاعده کار: قبل از هر بهینه‌سازی، یک capture پایه بگیر و نگه دار؛ بعد از fix، با همان سناریو و همان دستگاه دوباره بگیر. مقایسه بدون capture پایه، نظر است نه اندازه‌گیری.

### ۲.۲ Layout Inspector

برای Compose دو کار حیاتی می‌کند که هیچ ابزار دیگری نمی‌کند:

- دیدن درخت composition زنده روی دستگاه و مقادیر واقعی attributeها.
- **شمارش recomposition (بازترکیب):** برای هر composable نشان می‌دهد چند بار recompose شده و چند بار skip شده است. صفحه‌ای که هنگام اسکرول صدها بار recompose می‌شود، در Layout Inspector لو می‌رود: دنبال composableهایی بگرد که با هر تغییر state کوچک، کل زیردرختشان دوباره ساخته می‌شود. درمان‌های معمول: پایدار کردن پارامترها (`@Stable`/immutable collection)، `remember`، `derivedStateOf`، و خواندن state در پایین‌ترین نقطه ممکن (deferred read در فاز layout/draw به‌جای composition).

### ۲.۳ App Inspection

- **Database Inspector:** دیدن زنده جدول‌های Room، اجرای query و بررسی داده واقعی روی دستگاه — برای باگ‌های «داده هست ولی UI نشان نمی‌دهد» یا برعکس.
- **Network Inspector:** همان داده‌های Network Profiler در قالب قابل جستجو؛ برای OkHttp و HttpsURLConnection.
- **Background Task Inspector:** دیدن WorkManager و jobهای پس‌زمینه، وضعیت و زنجیره‌شان — برای باگ‌های «کار پس‌زمینه گاهی اجرا نمی‌شود».

### ۲.۴ LeakCanary: شکار نشت حافظه به‌صورت خودکار

LeakCanary (کتابخانه Square) فقط در build دیباگ نصب می‌شود و خودکار کار می‌کند. سازوکارش (مستند رسمی پروژه):

1. به lifecycle وصل می‌شود و Activity/Fragment/View نابودشده و ViewModel پاک‌شده را زیر نظر می‌گیرد.
2. برای هرکدام یک WeakReference نگه می‌دارد؛ اگر بعد از **۵ ثانیه** صبر و اجرای GC، رفرنس پاک نشده باشد، شیء «retained» (نگه‌داشته‌شده) محسوب می‌شود.
3. وقتی تعداد اشیای retained به آستانه برسد (پیش‌فرض: **۵ تا وقتی اپ visible است، ۱ تا وقتی در پس‌زمینه است**) heap را در فایل `.hprof` dump می‌کند.
4. موتور Shark فایل را تحلیل می‌کند و leak trace (کوتاه‌ترین مسیر رفرنس قوی از GC root تا شیء نشت‌کرده) را می‌سازد؛ نشت‌ها را به دو دسته Application Leak و Library Leak تقسیم و بر اساس signature گروه‌بندی می‌کند.

خواندن leak trace از بالا به پایین است: GC root → کسی که رفرنس را نگه داشته → شیء نشت‌کرده. حلقه‌ای که زیرش خط قرمز کشیده شده، متهم اصلی است. الگوهای کلاسیک موبایل: نگه داشتن Activity Context در singleton، فراموش کردن unregister کردن listener/callback، coroutine یا Handlerای که به lifecycle وصل نیست، و ViewBindingای که در `onDestroyView` null نمی‌شود.

نکته تازه: LeakCanary حالا در Android Studio Profiler هم ادغام شده و تحلیل heap روی دسکتاپ انجام می‌شود؛ پس بهانه «نصبش دردسر دارد» دیگر وجود ندارد.

### ۲.۵ StrictMode: پلیس ارزان thread اصلی

StrictMode سیاست‌هایی روی thread و VM می‌گذارد تا کارهای اشتباهِ اتفاقی را همان لحظه لو بدهد: disk read/write و network روی main thread (ThreadPolicy) و نشت‌هایی مثل بستن نشدن Cursor یا زیاد شدن instance یک کلاس (VmPolicy). مجازات را در دیباگ `penaltyLog()` بگذار (و در CI داخلی حتی `penaltyDeath()` برای network روی main thread قابل دفاع است).

مرز صداقت ابزار: خود مستند رسمی می‌گوید StrictMode مکانیزم امنیتی نیست و تضمین نمی‌کند همه دسترسی‌ها را بگیرد؛ ابزارش برای گرفتن اشتباه‌های تصادفی است، نه اثبات سلامت. پس: StrictMode تمیز لازم است، کافی نیست.

### ۲.۶ adb: حداقل‌های ضروری

```bash
adb devices                                   # دستگاه‌های متصل
adb install -r app.apk                        # نصب با نگه داشتن داده قبلی
adb shell am start -W -n pkg/.MainActivity    # اجرا + گزارش زمان startup (TotalTime)
adb shell dumpsys gfxinfo pkg framestats      # آمار فریم‌ها: درصد فریم‌های کند و janky
adb shell dumpsys meminfo pkg                 # جزئیات حافظه (PSS و تفکیک heapها)
adb shell dumpsys batterystats --enable full  # جمع‌آوری آمار باتری برای Battery Historian
adb bugreport                                 # گزارش کامل سیستم برای باگ‌های میدانی
adb logcat -v threadtime                      # لاگ با thread و زمان
adb shell am force-stop pkg                   # توقف کامل برای شبیه‌سازی cold start
adb shell cmd appops ...                      # بررسی permissionها و app ops
```

Battery Historian (ابزار متن‌باز گوگل) خروجی batterystats را به نمودار زمانی تبدیل می‌کند: wake lockها، بیدار شدن‌های رادیو، و مصرف هر اپ روی یک timeline — ابزار استاندارد برای اثبات اینکه «اپ ما باتری نمی‌خورد» یا پیدا کردن مقصر وقتی می‌خورد.

---

## بخش ۳ — مهندسی Performance با عدد

### ۳.۱ Startup (راه‌اندازی): سه حالت، دو متریک

| حالت | تعریف | آستانه «کند» در Android vitals |
|---|---|---|
| Cold start (شروع سرد) | پروسه وجود ندارد؛ سیستم پروسه می‌سازد، Application ساخته می‌شود، اولین فریم رسم می‌شود | **بیش از ۵ ثانیه** |
| Warm start (شروع گرم) | پروسه هست ولی Activity باید از نو ساخته شود | **بیش از ۲ ثانیه** |
| Hot start (شروع داغ) | پروسه و Activity هستند؛ فقط به foreground برمی‌گردد | **بیش از ۱.۵ ثانیه** |

دو متریک رسمی:

- **TTID — Time to Initial Display** (زمان تا نمایش اولین فریم): کاربر می‌فهمد اپ زنده است.
- **TTFD — Time to Full Display** (زمان تا نمایش کامل و تعامل‌پذیری): اپ واقعاً قابل استفاده است؛ با `reportFullyDrawn()` اعلام می‌شود.

بهینه‌سازی همیشه روی فرض cold start انجام می‌شود، چون سخت‌ترین حالت است. گلوگاه‌های کلاسیک: کار سنگین در `Application.onCreate`، init شدن هم‌زمان ده SDK، خواندن دیسک و ساخت گراف DI کامل قبل از اولین فریم. درمان الگویی: فقط آنچه صفحه اول لازم دارد را eager بساز، بقیه را lazy یا بعد از اولین فریم.

### ۳.۲ Baseline Profiles و Startup Profiles: بزرگ‌ترین برد ارزان

Baseline Profile (پروفایل پایه) فهرست کلاس‌ها و متدهای مسیرهای حیاتی کاربر (startup، اسکرول، navigation) است که همراه APK/AAB عرضه می‌شود تا ART (ماشین اجرایی اندروید) آن‌ها را از قبل AOT-compile کند و در اولین اجرا نیازی به تفسیر و JIT compilation (کامپایل در لحظه اجرا) نباشد.

اعداد رسمی گوگل:

- بهبود سرعت اجرای کد حدود **۳۰٪ از همان اولین اجرا**.
- در مطالعه موردی رسمی Android Calendar: startup تعاملی میانه از ۷۷۵ms به ۶۴۴ms (**۱۷٪ بهتر**)، cold start میانه از ۱٬۰۵۸ms به ۹۰۱ms (**۱۵٪**)، warm start از ۴۵۳ms به ۳۷۸ms (**۱۷٪**) و نرخ فریم‌های janky بین **۴۲ تا ۶۰٪ کمتر** شد.
- Startup Profile (زیرمجموعه‌ای که چیدمان کد در فایل‌های DEX را بهینه می‌کند) طبق مستند رسمی معمولاً **۱۵ تا ۳۰٪** دیگر روی startup اثر می‌گذارد و برای کار کردنش build باید با R8 و obfuscation کامل ساخته شود.

انضباط سینیور: پروفایل را با Macrobenchmark تولید کن (`BaselineProfileRule`)، در repo نگه دار، و در هر release دوباره تولیدش کن — پروفایل کهنه روی کد جدید می‌تواند بیشترِ سود را از بین ببرد، چون مسیرهای حیاتی عوض شده‌اند.

### ۳.۳ Jank و زمان‌بندی فریم

Jank (لرزش/گیر کردن تصویر) یعنی فریمی که از بودجه زمانی نمایشگر دیرتر آماده شود:

| نرخ نوسازی | بودجه هر فریم |
|---|---|
| 60Hz | **۱۶ms** |
| 90Hz | **۱۱ms** |
| 120Hz | **۸ms** |

طبقه‌بندی رسمی گوگل:

- **Slow frame:** بین ۱۶ms و ۷۰۰ms — اسکرول زبر و انیمیشن ناصاف.
- **Frozen frame:** بیش از **۷۰۰ms** — اپ نزدیک یک ثانیه یخ‌زده به نظر می‌رسد؛ گوگل می‌گوید هیچ فریمی نباید هرگز از ۷۰۰ms بگذرد.
- **ANR:** بلاک شدن بیش از **۵ ثانیه** (بخش ۴.۲).

نکته ظریف: از دست دادن بودجه به اندازه ۱ms یعنی فریم یک فریم کامل دیرتر نمایش داده می‌شود، چون Choreographer آن فریم را drop می‌کند.

**JankStats** کتابخانه رسمی Jetpack برای ردیابی jank در production است: روی FrameMetrics (API 24+) سوار است، برای هر فریم زمان شروع، مدت و jank بودن یا نبودن را گزارش می‌کند، و مهم‌تر از همه UI state (وضعیت فعلی کاربر — کدام صفحه، در حال اسکرول کدام لیست) را به گزارش می‌چسباند تا بفهمی jank «کجا» اتفاق می‌افتد نه فقط «اینکه» اتفاق می‌افتد. داده‌ها را aggregate و به backend تحلیلی خودت بفرست؛ این پل بین «کاربر می‌گوید اپ کند است» و «این صفحه، این لیست، این دستگاه» است.

علت‌های پرتکرار jank در Compose: recomposition اضافی (بخش ۲.۲)، کار I/O یا parse روی main thread، decode کردن bitmap در ابعاد کامل به‌جای ابعاد نمایشی، و لیست‌های بدون key پایدار. درمان بدون اندازه‌گیری با Macrobenchmark/Perfetto ممنوع — «حس می‌کنم اینجا کند است» دلیل نیست.

### ۳.۴ حافظه: Leak، Churn و سقف‌های vitals

دو بیماری جدا:

- **Memory leak:** شیء مرده زنده نگه داشته می‌شود (بخش ۲.۴). علامتش رشد پلکانی heap و در نهایت LMK (Low Memory Killer — کشته شدن پروسه توسط سیستم) یا OOM.
- **Memory churn:** تخصیص و آزادسازی انبوه اشیای کوتاه‌عمر؛ GC مدام اجرا می‌شود و همان GC خودش jank می‌سازد. علامتش: allocation زیاد در مسیرهای داغ (اسکرول، composition). درمان: بیرون کشیدن allocation از حلقه داغ، reuse، و پرهیز از ساخت lambda/collection تازه در هر recomposition.

سقف‌های حافظه در core vitals (برای اپ‌ها، Anonymous RSS + Swap):

| RAM دستگاه | Foreground | سرویس کاربرمحسوس | Background |
|---|---|---|---|
| 4GB | 2.00GB | 1.00GB | 1.00GB |
| 6GB | 2.25GB | 1.25GB | 1.25GB |
| 8GB | 2.25GB | 1.50GB | 1.50GB |
| 12GB | 3.25GB | 1.75GB | 1.75GB |
| 16GB | 4.25GB | 2.00GB | 2.00GB |

و bitmap memory: سقف **۲۰۰MB** در حالت‌های سرویس و background و **۴۰۰MB** در حالت cached. این سقف‌ها برای بیشتر اپ‌ها دور از دسترس‌اند، ولی اپ‌های تصویری و ویدیویی و اپ‌هایی که bitmap را در ابعاد اصلی نگه می‌دارند دقیقاً از همین‌جا ضربه می‌خورند.

### ۳.۵ باتری: جایی که اپ همراه‌ها می‌میرند

سه متریک vitals که باید مثل نبض چک شوند:

- **Excessive partial wake locks:** wake lock (قفل بیدار نگه داشتن CPU با صفحه خاموش) اگر در بیش از **۵٪** از battery sessionها بیش از حد نگه داشته شود، bad behavior است (آستانه رسمی core vitals).
- **Stuck partial wake locks:** wake lockای که بیش از **۱ ساعت** با صفحه خاموش گیر کند.
- **Excessive wakeups:** میانگین بیش از **۱۰ بیدار کردن در ساعت** با AlarmManager.

قواعد مهندسی باتری:

- هر wake lock باید timeout داشته باشد و در همه مسیرهای خروج (از جمله خطا) release شود.
- کار پس‌زمینه فقط با WorkManager و constraint (فقط روی شارژ، فقط روی Wi-Fi)؛ polling دستی و alarm دقیق مکرر تقریباً همیشه اشتباه است.
- Doze و App Standby را دشمن ندان: طراحی درست یعنی کار مهم فوری، کار غیرفوری در پنجره‌های سیستم.

### ۳.۶ حجم APK/AAB

حجم، نرخ تبدیل نصب است: هرچه دانلود سنگین‌تر، کاربر بیشتری در صفحه نصب منصرف می‌شود. جعبه‌ابزار:

- **AAB به‌جای APK یونیورسال:** Play برای هر دستگاه فقط resource و کد بومی لازم خودش را تحویل می‌دهد (split بر اساس ABI، تراکم صفحه و زبان).
- **R8 با full mode + shrinkResources:** کد و ریسورس مرده حذف می‌شود. vitals حتی برای این هم آستانه دارد: اپ‌هایی با DEX بالای ۱۰MB باید حداقل **۲۵٪** بهینه‌سازی/کوچک‌سازی DEX نشان دهند.
- **APK Analyzer** در Android Studio: تفکیک حجم بر اساس dex، ریسورس، asset و native lib؛ قبل از هر release یک نگاه به diff حجم با نسخه قبلی.
- متهمان همیشگی: فونت‌های کامل چندزبانه، تصویرهای PNG به‌جای WebP/vector، کتابخانه‌های تکراری، و assetهایی که باید دانلود شوند نه bundle.

### ۳.۷ بهره‌وری شبکه

- درخواست‌ها را batch و cache کن؛ برای هر صفحه یک درخواست جدا نساز.
- payload را فشرده و صفحه‌بندی‌شده بگیر؛ تصویر را در ابعاد نمایشی بخواه نه اصلی.
- retry باید backoff نمایی داشته باشد و روی خطای 4xx تکرار نشود؛ retry تهاجمی هم باتری می‌خورد هم سرور را می‌زند.
- در Network Profiler دنبال الگوی «آبشار» بگرد: درخواست‌های سریالی‌ای که می‌توانستند موازی باشند.

### ۳.۸ Android vitals: آستانه‌هایی که دیده‌شدن در Play را تعیین می‌کنند

Core vitals (حیاتی‌های اصلی) طبق مستند رسمی:

| متریک | آستانه کلی (همه دستگاه‌ها) | آستانه هر مدل گوشی |
|---|---|---|
| User-perceived crash rate (نرخ کرش محسوس کاربر) | **۱.۰۹٪** | **۸٪** |
| User-perceived ANR rate (نرخ ANR محسوس کاربر) | **۰.۴۷٪** | **۸٪** |
| Excessive partial wake locks | **۵٪** از battery sessionها | — |
| Excessive battery usage (فقط watch) | ۱٪ | ۱٪ |

واقعیت‌های اجرایی که باید بدانی:

- نرخ‌ها **به‌ازای کاربر فعال روزانه** حساب می‌شوند، نه به‌ازای session؛ برای همین با اعداد Crashlytics (که sessionمحور است) یکی درنمی‌آیند و هر دو را باید جداگانه خواند.
- Play کیفیت را با داده **۲۸ روز اخیر** می‌سنجد و روزانه بررسی می‌کند؛ هشدارها وقتی میانگین ۲۸روزه بهتر شود خودبه‌خود می‌روند — یعنی fix امروز، اثرش تدریجی دیده می‌شود.
- رد شدن از آستانه = Play می‌تواند visibility اپ را کم کند و روی صفحه فروشگاه به کاربر هشدار نشان دهد. مسئله فقط فنی نیست؛ کانال جذب کاربر است.
- آستانه per-device یعنی ممکن است میانگین کلی سالم باشد ولی روی یک مدل پرفروش گوشی ارزان، اپ بد رفتار کند و همان مدل جریمه شود. تست روی گوشی ارزان واقعی (۲GB RAM، اندروید قدیمی) به همین دلیل واجب است، نه لطف.

---

## بخش ۴ — قابلیت اعتماد در Production (Reliability)

### ۴.۱ Crash reporting با Crashlytics

Firebase Crashlytics کارش فقط «جمع کردن stack trace» نیست؛ سیستم مدیریت خطای production است:

- crashها را بر اساس signature گروه‌بندی (issue) می‌کند تا به‌جای هزار گزارش، ده مسئله ببینی.
- دو عدد طلایی داشبورد: **crash-free users** و **crash-free sessions** — درصد کاربر/نشست بدون کرش، قابل فیلتر بر اساس نسخه. افت این دو عدد بعد از هر release، اولین زنگ خطر است.
- alertها: issue جدید، issue برگشته (regressed)، و velocity alert (افزایش ناگهانی نرخ یک issue). این alertها باید قبل از release فعال و به کانالی وصل باشند که واقعاً خوانده می‌شود.
- custom key و log و breadcrumb (ردپای رویدادهای قبل از کرش — بدون داده حساس، بخش ۴.۴) تفاوت بین «کرش کرده» و «می‌دانیم چرا کرش کرده» است.
- deobfuscation: فایل mapping R8 باید برای هر release آپلود شود، وگرنه stack trace نسخه release ناخواناست و Crashlytics عملاً کور است.

مقایسه با vitals: Crashlytics سریع‌تر و sessionمحور است و ANR را هم (روی دستگاه‌های سازگار) می‌گیرد؛ vitals کندتر ولی مرجع Play برای جریمه است و حتی کرش‌های قبل از init شدن SDK را هم می‌بیند. سینیور هر دو را با هم می‌خواند.

### ۴.۲ تحلیل ANR

ANR (Application Not Responding) یعنی main thread آن‌قدر block شده که سیستم تسلیم شده است. ماشه‌های رسمی:

| ماشه | مهلت |
|---|---|
| Input dispatch (پاسخ به لمس/کلید) | **۵ ثانیه** |
| `startForegroundService` بدون صدا زدن `startForeground` | **۵ ثانیه** |
| BroadcastReceiver در foreground | **۱۰ ثانیه** |
| `Service.onCreate`/`onStartCommand`/`onBind` و JobService | چند ثانیه |

الگوهای ریشه‌ای که گوگل فهرست می‌کند: I/O کند روی main thread، محاسبه طولانی روی main thread، binder call همزمان به پروسه کند دیگر، انتظار روی lockای که thread دیگری نگه داشته، و deadlock. ابزار تشخیص: ANR trace (فایل traces و `ApplicationExitInfo` از API 30 به بعد که دلیل خروج پروسه را می‌دهد)، Perfetto برای دیدن اینکه main thread منتظر چه کسی بوده، و StrictMode برای پیشگیری در توسعه.

قانون پیشگیری یک جمله است: **روی main thread هیچ کار نامحدودی انجام نمی‌شود** — نه دیسک، نه شبکه، نه parse سنگین، نه lock بدون timeout.

### ۴.۳ Staged rollout: انتشار پلکانی به‌مثابه ابزار ایمنی

در موبایل rollback واقعی وجود ندارد: وقتی باینری روی گوشی کاربر نصب شد، پس گرفتنش ممکن نیست؛ halt کردن انتشار فقط جلوی کاربرهای بعدی را می‌گیرد و راه برگشت، انتشار نسخه اصلاحی با versionCode بالاتر است. پس انتشار خودش باید ابزار کنترل ریسک باشد:

الگوی رایج پلکان (رویه عملی تیم‌ها): **۱٪ → ۵٪ → ۲۰٪ → ۵۰٪ → ۱۰۰٪** با حداقل یک شبانه‌روز مکث در پله‌های اول؛ نمونه منتشرشده ProAndroidDev پلکان هفت‌روزه ۱/۲/۵/۱۰/۲۰/۵۰/۱۰۰ را پیشنهاد می‌کند. در هر پله این‌ها چک می‌شود:

- crash-free و ANR نسخه جدید در برابر نسخه قبلی (مقایسه هم‌نسخه‌ای، نه با حس کلی).
- vitals همان نسخه و شکایت‌های review.
- معیار halt را **قبل** از شروع انتشار مکتوب کن (مثلاً: هر issue جدید با رشد سریع، یا افت crash-free زیر آستانه تیم) — وسط حادثه وقت تعریف معیار نیست.

قواعد تکمیلی: انتشار را آخر روز یا آخر هفته شروع نکن؛ نسخه‌های پرتغییر (آپدیت SDK، تغییر معماری) پله‌های ریزتر می‌خواهند؛ و اول trackهای internal/closed testing، بعد production پلکانی.

### ۴.۴ Feature flag و Observability

**Feature flag (پرچم قابلیت):** قابلیت جدید پشت یک کلید سمت سرور (مثل Firebase Remote Config) عرضه می‌شود تا:

- بدون انتشار نسخه جدید خاموشش کنی (kill switch) — تنها «ترمز اضطراری» واقعی بعد از نصب باینری.
- عرضه را درصدی و تدریجی کنی، جدا از پلکان نسخه.
- A/B test واقعی بگیری.

بدهی فنی‌اش را هم بشناس: flag مرده باید بعد از تثبیت قابلیت حذف شود؛ انباشت flag یعنی فضای حالت انفجاری و تست‌پذیری مرده.

**Observability (مشاهده‌پذیری) و انضباط لاگ:**

- لاگ production باید ساخت‌یافته، کم‌حجم و هدفمند باشد: رویدادهای کلیدی کسب‌وکار و خطاها، با شناسه همبستگی (correlation ID) برای ردیابی یک درخواست در کل مسیر.
- **هرگز لاگ نکن:** توکن و کلید API، رمز و کد تأیید، متن کامل پیام/فرمان صوتی کاربر، ایمیل و شماره و شناسه‌های شخصی، محتوای نوتیفیکیشن دیگران، و payload کامل درخواست‌های حساس. در یک اپ همراهِ کنترل‌کننده گوشی، این قانون دوبرابر سخت است: فرمان‌های صوتی و محتوای صفحه کاربر داده حساس‌اند و جایشان در لاگ و crash report نیست؛ حداکثر نوع رویداد و نتیجه (موفق/ناموفق/ردشده با تأیید) ثبت می‌شود.
- breadcrumb در Crashlytics همان قانون را دارد: «کاربر دکمه X را زد» مجاز است؛ «کاربر گفت: …» ممنوع.
- سطح لاگ را با build جدا کن: verbose فقط در debug؛ در release فقط warn/error و رویدادهای منتخب. لاگ پرحرف در production هم performance می‌خورد هم سطح حمله را بزرگ می‌کند.

---

## بخش ۵ — Benchmarking: اول اندازه بگیر، بعد بهینه کن

### ۵.۱ دو ابزار، دو مقیاس

| | Microbenchmark | Macrobenchmark |
|---|---|---|
| چه می‌سنجد | یک تابع/قطعه کد کوچک (parse، الگوریتم، کوئری) | رفتار کل اپ از بیرون: startup، اسکرول، navigation — مثل کاربر واقعی |
| چطور | کد داخل پروسه اپ، با تکرار زیاد و حذف نویز | تست instrumented جدا که اپ target را اجرا و با Perfetto trace می‌گیرد |
| متریک‌ها | زمان اجرای دقیق کد | `StartupTimingMetric` (TTID)، `FrameTimingMetric` (توزیع زمان فریم و jank)، حافظه، و متریک‌های سفارشی |
| کی | وقتی گلوگاه را پیدا کرده‌ای و می‌خواهی نسخه‌های یک تابع را مقایسه کنی | برای بودجه‌های کاربرمحسوس و ساخت Baseline Profile |

Macrobenchmark حالت compilation را هم کنترل می‌کند: `None` (همه JIT)، `Partial` (با Baseline Profile)، `Full` (همه AOT) — برای اینکه بفهمی سود پروفایل چقدر است و رگرسیون از کد است یا از وضعیت کامپایل. هشدار رسمی: حالت Full برای سنجش startup مناسب نیست، چون تصویر واقعی کاربر نیست.

### ۵.۲ انضباط اندازه‌گیری

- **دستگاه واقعی، نه emulator:** مستند رسمی Benchmark in CI صریح است — عدد emulator تابع سخت‌افزار host است و تجربه کاربر را نشان نمی‌دهد؛ دستگاه واقعی قفل‌شده برای بنچمارک یا Firebase Test Lab.
- **تکرار و آمار:** هر سناریو چند iteration (رویه رایج ۵ تا ۱۰ بار) و گزارش median و P95، نه یک اجرای تکی و نه میانگین ساده؛ startup ذاتاً پراکنده است.
- **ثبات شرایط:** `lockClocks` در Microbenchmark برای قفل فرکانس CPU روی دستگاه rootشده؛ دستگاه خنک، شارژ کافی، بدون اپ پس‌زمینه — گرمای دستگاه (thermal throttling) به‌تنهایی می‌تواند عددها را ده‌ها درصد جابه‌جا کند.
- **Build درست:** بنچمارک روی build نزدیک به release (minify روشن، debuggable خاموش)؛ عدد build دیباگ برای تصمیم انتشار بی‌ارزش است.

### ۵.۳ بودجه رگرسیون در CI (Regression Budget)

بنچمارک بدون بودجه، اسباب‌بازی است. الگوی کامل:

1. برای هر سناریوی حیاتی (cold start صفحه اصلی، اسکرول لیست اصلی) یک baseline ذخیره کن: median و P95 روی دستگاه مرجع.
2. در CI (روی دستگاه واقعی یا Test Lab) همان بنچمارک‌ها را روی PRهای مهم یا nightly اجرا کن؛ خروجی JSON بنچمارک‌ها را آرشیو کن تا روند زمانی داشته باشی.
3. آستانه هشدار تعریف کن (رویه عملی رایج: بدتر شدن بیش از ۵ تا ۱۰٪ در median سناریوی حیاتی = بررسی اجباری؛ بیش از آن = بلاک انتشار تا تصمیم آگاهانه). این درصدها قانون گوگل نیستند؛ بودجه تیم‌اند و باید مکتوب و مورد توافق باشند.
4. Baseline Profile را در همان چرخه دوباره تولید و validate کن (`BaselineProfileMode.Require` کاری می‌کند نبود پروفایل، بنچمارک را fail کند).

اصل بستن بحث: **بهینه‌سازی بدون عدد «قبل» شروع نمی‌شود و بدون عدد «بعد» تمام نمی‌شود.** هر دوی عددها باید در گزارش کار بیایند — همان قانونی که برای هر ادعای تکمیل دیگری داریم.

---

## بخش ۶ — چک‌لیست اجرایی برای اپ همراه (Kotlin/Compose)

- [ ] هرم: برای هر فیچر اول unit (ViewModel/use case/repository با fake)، بعد component، و E2E فقط برای سفرهای حیاتی.
- [ ] برای هر Repository یک Fake رسمی در ماژول testing؛ mock فقط برای مرزهای اثر جانبی.
- [ ] ماتریس screenshot test هر صفحه: FA/EN × روشن/تاریک × فونت پیش‌فرض/بزرگ × RTL/LTR؛ آپدیت reference فقط با review انسانی.
- [ ] LeakCanary در debug همیشه روشن؛ StrictMode با `penaltyLog` در debug.
- [ ] Baseline Profile تولیدشده با Macrobenchmark و به‌روزشده در هر release؛ cold start روی یک گوشی میان‌رده واقعی اندازه‌گیری و ثبت شود (هدف: خیلی زیر سقف ۵ ثانیه vitals).
- [ ] JankStats در production با UI state؛ بازبینی ماهانه بدترین صفحه‌ها.
- [ ] Crashlytics با mapping آپلودشده، alertهای new/regressed/velocity فعال، و breadcrumb بدون هیچ داده حساس.
- [ ] انتشار فقط پلکانی با معیار halt مکتوب؛ kill switch برای قابلیت‌های پرریسک.
- [ ] بنچمارک CI با baseline و بودجه رگرسیون مکتوب؛ حجم AAB در هر release با نسخه قبل مقایسه شود.
- [ ] بازبینی هفتگی Android vitals: crash زیر ۱.۰۹٪ و ANR زیر ۰.۴۷٪ — با حاشیه امن، نه چسبیده به خط.

---

## منابع

**رسمی (developer.android.com و Google):**

- Testing strategies — هرم پنج‌لایه، هزینه باگ، زمان‌بندی اجرا: https://developer.android.com/training/testing/fundamentals/strategies
- Use test doubles — تعریف و رتبه‌بندی Fake/Stub/Mock/Dummy/Spy: https://developer.android.com/training/testing/fundamentals/test-doubles?u=http://developer.android.com/training/testing/espresso/intents
- Testing in Jetpack Compose (codelab) — semantics tree و ComposeTestRule: https://developer.android.com/codelabs/jetpack-compose-testing?authuser=2
- Compose Preview Screenshot Testing: https://developer.android.com/studio/preview/compose-screenshot-testing?hl=en&authuser=6
- Android vitals — core vitals و آستانه‌های bad behavior: https://developer.android.com/google/play/vitals?_hsenc=p2ANqtz-_RuDds-imvVye&currency=jpy
- App startup time — TTID/TTFD و حالت‌های cold/warm/hot: https://developer.android.com/topic/performance/issues/launch-time?hl=en
- Baseline Profiles overview — بهبود ~۳۰٪: https://developer.android.com/topic/performance/baselineprofiles/overview?authuser=3
- مطالعه موردی Android Calendar — اعداد ۱۵–۲۰٪ startup و ۴۲–۶۰٪ jank: https://developer.android.com/topic/performance/baselineprofiles/case-study-android-calendar?hl=en
- Slow rendering — بودجه ۱۶ms، فریم frozen بالای ۷۰۰ms: https://developer.android.com/topic/performance/issues/render?authuser=1
- JankStats library: https://developer.android.com/topic/performance/jankstats?authuser=9
- Diagnose and fix ANRs — ماشه‌ها و الگوهای ریشه‌ای: https://developer.android.com/topic/performance/anrs/diagnose-and-fix-anrs?authuser=4
- Benchmark in Continuous Integration — دستگاه واقعی و خروجی JSON: https://developer.android.com/topic/performance/benchmarking/benchmarking-in-ci?authuser=002
- Practical performance problem solving in Jetpack Compose (codelab) — Macrobenchmark و حالت‌های compilation: https://developer.android.com/codelabs/jetpack-compose-performance?authuser=0
- StrictMode API reference: https://developer.android.com/reference/android/os/StrictMode?authuser=76&hl=tr
- Flaky Tests at Google and How We Mitigate Them — Google Testing Blog (اعداد ۱.۵٪، ۱۶٪، ۸۴٪): https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

**منابع مهندسی معتبر (غیررسمی):**

- LeakCanary — How LeakCanary works (آستانه ۵ ثانیه و ۵/۱ شیء retained، موتور Shark): https://square.github.io/leakcanary/fundamentals-how-leakcanary-works/
- Roborazzi (GitHub) — مقایسه با Paparazzi و حالت‌های record/compare/verify: https://github.com/takahirom/roborazzi?utm_campaign=Software%2BTesting%2BWeekly&utm_medium=web&utm_source=Software_Testing_Weekly_189
- Android Compose Screenshot Testing: Paparazzi and Roborazzi — مقایسه عملی دو ابزار و سرعت اجرا: https://xckevin.github.io/en/blog/android-compose-screenshot-testing-paparazzi/
- Flaky E2E Tests and AI-Generated Code — طبقه‌بندی علل Luo et al. (FSE 2014): https://www.bunnyshell.com/blog/flaky-e2e-tests-ai-generated-code/
- Ready, Aim, Release: Android app rollout tips — ProAndroidDev (پلکان انتشار هفت‌روزه): https://proandroiddev.com/ready-aim-release-android-app-rollout-tips-1bc6f851e6fb
- Using Android Vitals — Infinum QA Handbook (تعریف slow cold/warm/hot start و wakeup بالای ۱۰ در ساعت): https://infinum.com/handbook/qa/tools/using-android-vitals

---

*مرحله ۴ از مطالعه «توسعه موبایل در سطح سینیور» — Vision، ۲۱ نوامبر ۲۰۲۶*

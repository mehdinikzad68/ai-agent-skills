<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-1-platform-kotlin.md — load on demand only. -->

# مرحله ۱ — عمق پلتفرم اندروید و تسلط Kotlin در سطح Senior

> **هدف:** آن لایه‌ای از دانش اندروید که در tutorialها نیست و همان‌جایی است که اپ‌های واقعی در production می‌میرند: هم‌روندی، چرخه حیات، محدودیت‌های پس‌زمینه، سیستم build و مدل نخ/حافظه. هر ادعا از مستندات رسمی یا منابع مهندسی معتبر آمده است.

---

## ۱) Coroutines و Flow

**مدل ذهنی:** coroutine نخ نیست؛ یک محاسبه قابل‌تعلیق است. هزاران coroutine روی یک نخ زندگی می‌کنند و تابع `suspend` در نقاط تعلیق به ماشین وضعیت کامپایل می‌شود، پس «مکث» هزینه بلاک شدن نخ را ندارد. گلوگاه واقعی معمولاً Dispatcher اشتباه است، نه خود coroutine؛ هر کار blocking روی Dispatcher اشتباه کل سیستم را کند می‌کند، مخصوصاً روی `Dispatchers.Main`.

**Structured concurrency:** هر coroutine داخل یک `CoroutineScope` متولد می‌شود؛ والد تا تمام شدن همه فرزندانش تمام نمی‌شود؛ لغو یا خطای والد به همه فرزندان سرایت می‌کند و خطای فرزند (در حالت عادی) والد را لغو می‌کند. پس **عمر هر کار باید به یک مالک مشخص گره بخورد** — صفحه، ViewModel، یا کل اپ. کاری که مالک ندارد، یا leak است یا کارِ گمشده.

| Scope | مالک | لغو | کاربرد درست |
|---|---|---|---|
| `viewModelScope` | ViewModel | در `onCleared()` | کارهای یک صفحه و داده‌اش |
| `lifecycleScope` | Activity/Fragment | در نابودی مالک چرخه حیات | جمع‌آوری Flow در UI |
| `rememberCoroutineScope` | یک Composable | وقتی Composable از ترکیب خارج شود | کارهای ناشی از رویداد کاربر در Compose |
| Scope سفارشی data/domain | خود کلاس | وقتی خودت لغوش کنی | کارهایی که باید از ViewModel زنده‌تر باشند |

**خط قرمز:** `GlobalScope` در production تقریباً همیشه غلط است — نه با خروج از صفحه لغو می‌شود، نه خطایش مدیریت می‌شود، نه در تست قابل کنترل است. کارِ هم‌عمرِ اپ Scope سفارشیِ تزریق‌شده با مالک مشخص می‌خواهد (مثلاً کلاس Application یا singleton تحت کنترل DI).

**انتشار خطا:** `launch` خطا را «مدیریت‌نشده» تلقی می‌کند؛ `async` خطا را نگه می‌دارد تا `await()` صدا زده شود و اگر await نشود، بی‌صدا بلعیده می‌شود. با `Job` معمولی خطای یک فرزند والد و بقیه فرزندان را لغو می‌کند؛ با `SupervisorJob` خطای فرزند مستقل می‌ماند. `coroutineScope` برای کارهای موازی «همه یا هیچ» است (خطا دوباره پرتاب می‌شود) و `supervisorScope` برای کارهای موازی مستقل. دام‌ها: `launch(SupervisorJob())` بی‌اثر است؛ `CoroutineExceptionHandler` فقط روی coroutine ریشه و فقط برای خطاهای مدیریت‌نشده launch کار می‌کند (لاگ آخرین‌فرصت، نه مدیریت خطای business)؛ try/catch دور launch خطا را نمی‌گیرد؛ async بدون await نتیجه و خطا را گم می‌کند. در لایه data، خطاهای موردانتظار (شبکه، پارس، اعتبارسنجی) همان‌جا به نتیجه تایپ‌دار (`Result<T>`) تبدیل شوند و فقط خطاهای غیرمنتظره منتشر شوند.

**لغو همکاری‌محور است:** coroutine فقط در نقطه تعلیق یا با چک صریح می‌میرد. حلقه سنگین CPU بدون نقطه تعلیق هرگز لغو نمی‌شود — `ensureActive()` یا `yield()` صدا بزن. `CancellationException` را هرگز نبلع؛ در `catch (e: Exception)` آن را جدا کن و دوباره پرتابش کن.

**Dispatcherها و Main-Safety:**

| Dispatcher | استخر نخ | کاربرد |
|---|---|---|
| `Dispatchers.Main` | نخ اصلی | فقط UI و کارهای بسیار سبک |
| `Dispatchers.IO` | بزرگ (پیش‌فرض تا ۶۴ نخ یا تعداد هسته، هرکدام بیشتر) | کار blocking: فایل، دیتابیس، شبکه هم‌زمان |
| `Dispatchers.Default` | به‌اندازه هسته‌های CPU | کار سنگین محاسباتی |
| `Dispatchers.Unconfined` | هرجا شروع شد | تقریباً فقط تست؛ در production ممنوعِ تقریبی |

**Dispatcher را inject کن، hardcode نکن** (وگرنه در تست با TestDispatcher قابل جایگزینی نیست) و **تابع suspend باید main-safe باشد** — خود تابع کار سنگین را با `withContext` به Dispatcher درست می‌برد. **ViewModel باید coroutine بسازد، نه UI**: لایه‌های data/domain تابع suspend و Flow expose می‌کنند، ViewModel آن‌ها را در viewModelScope اجرا و به state تبدیل می‌کند، UI فقط رویداد می‌فرستد و state را رندر می‌کند.

**Flow سرد و گرم:** Flow عادی **سرد** است — تا collector نیاید کدی اجرا نمی‌شود و هر collector اجرای تازه و مستقل خودش را دارد؛ دو صفحه که همان Flow سرد گران را collect کنند، کار را دوبار انجام می‌دهند. **گرم** یعنی تولیدکننده مستقل از collector زنده است.

| ویژگی | `StateFlow` | `SharedFlow` |
|---|---|---|
| ماهیت | نگهدارنده state | پخش‌کننده رویداد/مقدار |
| مقدار اولیه | اجباری، همیشه یک مقدار فعلی دارد (`.value`) | ندارد (مگر با replay) |
| Replay برای collector جدید | همیشه آخرین مقدار | قابل تنظیم با `replay` (۰ تا هر عدد) |
| حذف مقدار تکراری | مقادیر برابر پشت‌سرهم را حذف می‌کند | حذف نمی‌کند، مگر operator بگذاری |
| کاربرد درست | state صفحه: لیست، لودینگ، فرم، خطا | رویدادها: snackbar، ناوبری یک‌باره |

**state را در StateFlow نگه دار، رویداد یک‌باره را نه** — رویداد در StateFlow بعد از چرخش صفحه دوباره اجرا می‌شود. برای رویداد یک‌باره SharedFlow با `replay = 0`، یا بهتر: رویداد را به state تبدیل کن (مثلاً فیلد `userMessage` که بعد از نمایش پاک می‌شود). SharedFlow با `replay = 0` بدون buffer، اگر موقع emit هیچ collectorای نباشد رویداد را گم می‌کند؛ برای رویدادهای حیاتی `extraBufferCapacity` یا `Channel` با `receiveAsFlow()`. تبدیل سرد به گرم با `stateIn` / `shareIn` است؛ پیش‌فرض درست برای ViewModel `SharingStarted.WhileSubscribed(5000)` است (مهلت ۵ ثانیه‌ای تا چرخش صفحه منبع داده را بی‌جهت نکشد). `flowOn` فقط روی operatorهای بالادست خودش اثر می‌گذارد. در جست‌وجوی زنده `collectLatest`، در پردازش صف‌محور `collect` ساده. Flow را در UI با آگاهی از چرخه حیات collect کن: `repeatOnLifecycle` در View سیستم، `collectAsStateWithLifecycle` در Compose.

---

## ۲) چرخه حیات و مرگ پروسه

اندروید یک پروسه لینوکسی می‌سازد و هر لحظه که منابع لازم شود، بر اساس اولویت می‌کشدش: Foreground → Visible → Service → Cached (اولین قربانی). قاتل `lmkd` است و بر اساس `oom_adj_score` تصمیم می‌گیرد. این «باگ» نیست؛ قرارداد پلتفرم است: **هر داده‌ای که فقط در حافظه پروسه است، موقت است.**

| سناریو | چه می‌میرد | چه زنده می‌ماند | ابزار درست |
|---|---|---|---|
| Configuration change (چرخش، تم/زبان) | Activity و Viewها | پروسه، ViewModel، state در حافظه | ViewModel |
| مرگ پروسه به دست سیستم در پس‌زمینه | کل پروسه، از جمله ViewModel | saved state و ذخیره‌سازی پایدار | SavedStateHandle + دیسک |
| بستن کاربر (Recents، Force Stop، ریبوت) | همه‌چیز، از جمله saved state | فقط ذخیره‌سازی پایدار | Room/DataStore/فایل |

saved state به پشته تسک گره خورده است؛ اگر کاربر اپ را از Recents بردارد یا Force Stop کند، saved state هم با آن می‌رود — پس «دیتابیس کوچک» نیست.

| ابزار | محل ذخیره | Config change | مرگ پروسه | داده درست |
|---|---|---|---|---|
| ViewModel | حافظه | ✅ | ❌ | state کامل و سنگین صفحه |
| Saved state (`SavedStateHandle` / `rememberSaveable`) | حافظه + باندل سیستمی | ✅ | ✅ | کم‌حجم و کلیدی: کوئری جست‌وجو، تب، آی‌دی رکورد، موقعیت اسکرول |
| Persistent storage (Room/DataStore/فایل) | دیسک | ✅ | ✅ (حتی بعد Force Stop) | هر چیزی که باید واقعاً بماند: داده کاربر، پیش‌نویس، کش |

`ViewModel` فقط برای configuration change ساخته شده است؛ در مرگ پروسه می‌میرد و وقتی کاربر واقعاً از صفحه خارج شد، `onCleared()` صدا زده می‌شود. `SavedStateHandle` از طریق سازنده ViewModel می‌رسد و مقدارش را می‌توان به‌صورت `StateFlow` گرفت (`getStateFlow`). حجم saved state محدود است (بافر Binder حدود ۱ مگابایت برای کل پروسه)؛ **فقط کلید بازسازی را نگه دار، نه خود داده را** — داده را دوباره از Repository بگیر. در Compose، `remember` با configuration change هم می‌میرد؛ `rememberSaveable` از مرگ پروسه هم عبور می‌کند.

چرخه Activity (`onCreate → onStart → onResume → onPause → onStop → onDestroy`) چرخه نمایش است، نه چرخه داده. **`Service` به‌صورت پیش‌فرض روی نخ اصلی اجرا می‌شود** — کار blocking در `onStartCommand` ANR می‌سازد؛ کار واقعی روی coroutine/نخ جدا می‌رود. مقدار برگشتی `onStartCommand` قرارداد باززنده‌سازی است: `START_STICKY` (با intent خالی دوباره ساخته شود)، `START_NOT_STICKY` (ساخته نشود)، `START_REDELIVER_INTENT` (با همان intent آخر). `onReceive` در BroadcastReceiver باید سریع تمام شود (حدود ۱۰ ثانیه در پیش‌زمینه)؛ کار سنگین تحویل WorkManager یا Service می‌شود.

برای هر صفحه سه سؤال را جواب بده — بعد از چرخش چه می‌شود؟ بعد از مرگ پروسه چه می‌شود؟ بعد از Force Stop و باز کردن دوباره چه می‌شود؟ ابزار شبیه‌سازی: «Don't keep activities» در Developer options و کشتن پروسه از Android Studio.

---

## ۳) محدودیت‌های اجرای پس‌زمینه

اجرای پس‌زمینه یک امتیازِ مذاکره‌شده است، نه یک حق: Doze، سطل‌های App Standby و قرارداد Foreground Service با هر نسخه اندروید سفت‌تر می‌شوند.

**Doze** (از اندروید ۶ — گوشی بدون شارژ، بی‌حرکت، صفحه خاموش): شبکه بسته می‌شود، Wake lockها نادیده گرفته می‌شوند، Alarmها و Jobها به تعویق می‌افتند و سیستم فقط در پنجره‌های نگهداری کوتاه اجازه کار می‌دهد. هنوز کار می‌کند: FCM اولویت‌بالا، تماس و SMS سیستمی، تعامل مستقیم کاربر. **App Standby Buckets** (از اندروید ۹) سهمیه کار پس‌زمینه را تعیین می‌کند: Active (تقریباً بدون محدودیت) → Working set (زیاد) → Frequent (متوسط) → Rare (کم، در حد روزی یک نوبت job) → Restricted (حداقلِ حداقل). **به کار دوره‌ای هیچ‌وقت به‌عنوان «ساعت» تکیه نکن** — اگر قابلیت با دیر رسیدن خراب می‌شود، باید pushمحور (FCM) یا کاربرمحور (sync وقتی اپ باز شد) شود.

**خط زمانی:** اندروید ۸ — Service پس‌زمینه چند دقیقه بعد از رفتن اپ به پس‌زمینه کشته می‌شود؛ زنده ماندن یعنی Foreground Service با نوتیفیکیشن مرئی. اندروید ۱۲ — شروع FGS از پس‌زمینه تقریباً ممنوع شد؛ مجوز exact alarm جدا شد. اندروید ۱۳ — مجوز آلارم دقیق برای نصب‌های جدید به‌صورت پیش‌فرض داده نمی‌شود. اندروید ۱۴ — اعلام نوع برای هر FGS اجباری شد + مجوز اختصاصی هر نوع + بازبینی Play برای بعضی نوع‌ها. اندروید ۱۵ — سقف زمانی برای dataSync و mediaProcessing + محدودیت شروع FGS از BOOT_COMPLETED.

**Foreground Service (اندروید ۱۴، API 34):** قرارداد سه‌تکه؛ نبودن هر تکه = کرش یا رد شدن در Play: (۱) اعلام نوع در Manifest با `android:foregroundServiceType`؛ (۲) مجوز عمومی `FOREGROUND_SERVICE` + مجوز اختصاصی نوع (مثل `FOREGROUND_SERVICE_LOCATION`)؛ (۳) پیش‌نیاز runtime بعضی نوع‌ها (مثلاً location بدون ACCESS_FINE_LOCATION قابل شروع نیست) و پاس دادن نوع به `startForeground()` (توصیه‌شده: `ServiceCompat.startForeground`). اگر نوع در Manifest نباشد، `MissingForegroundServiceTypeException` پرتاب می‌شود. نوع‌ها (۱۳ نوع): camera، connectedDevice، dataSync، health، location، mediaPlayback، mediaProjection، microphone، phoneCall، remoteMessaging، shortService، specialUse، systemExempted. `specialUse` در Play بازبینی دستی و توجیه کتبی می‌خواهد؛ `shortService` فقط برای کارهای کوتاه (حدود ۳ دقیقه) است. اگر کیس تو در هیچ نوعی جا نمی‌شود، توصیه رسمی گوگل: منطق را ببر به WorkManager یا Job انتقال داده کاربرمحور.

**اندروید ۱۵ (API 35):** نوع‌های `dataSync` و `mediaProcessing` سقف مجموع **۶ ساعت در هر ۲۴ ساعت** دارند؛ با رسیدن به سقف، سیستم `Service.onTimeout(startId, fgsType)` را صدا می‌زند و سرویس چند ثانیه فرصت دارد `stopSelf()` کند؛ تا وقتی کاربر اپ را به پیش‌زمینه نیاورد، شروع دوباره همان نوع ممکن نیست. گیرنده `BOOT_COMPLETED` دیگر نمی‌تواند بعضی نوع‌های حساس FGS (camera، microphone، dataSync، mediaPlayback، mediaProcessing، phoneCall) را مستقیم شروع کند؛ جایگزین: WorkManager یا شروع با تعامل کاربر. شروع FGS در حالی که اپ مجوز SYSTEM_ALERT_WINDOW را نگه داشته هم محدود شده است.

**WorkManager — تضمینِ «بالاخره»، نه «سرِ وقت»:** کار را در دیتابیس خودش ذخیره می‌کند، پس از مرگ پروسه و ریبوت عبور می‌کند. Constraintها (شبکه، شارژ، باتری) را سیستم پایش می‌کند؛ Retry با `Result.retry()` و backoff داخلی، زنجیره‌سازی، و کار یکتا (KEEP/REPLACE/UPDATE) دارد — بدون unique work هر بار باز شدن اپ یک نسخه دیگر صف می‌شود. سقف‌ها: کار دوره‌ای حداقل **۱۵ دقیقه** فاصله دارد و زمانش دقیق نیست (Doze/Standby آن را ساعت‌ها عقب می‌اندازند یا یک نوبت را رد می‌کنند)؛ هر اجرای Worker حدود **۱۰ دقیقه** سقف دارد (کار طولانی‌تر → Foreground Service با `setForeground`)؛ کار فوری (expedited) سهمیه دارد و با تمام شدن سهمیه به کار عادی تنزل می‌کند.

**Exact Alarm — آخرین ابزار، نه اولین:** از اندروید ۱۲ مجوز جدا دارد (`SCHEDULE_EXACT_ALARM`) که از اندروید ۱۳ برای نصب‌های جدید به‌صورت پیش‌فرض رد شده و کاربر باید دستی فعالش کند؛ `USE_EXACT_ALARM` فقط برای اپ‌های ساعت زنگ‌دار/تقویم است و در Doze سهمیه سخت دارد (حدود یک بار در ۹ دقیقه برای هر اپ). فقط وقتی که **خودِ زمان، محصول است**؛ برای sync و polling باتری‌خور، سیاستی و شکننده است.

| نیاز | ابزار درست | چرا |
|---|---|---|
| کار فقط تا وقتی صفحه باز است | coroutine در viewModelScope/lifecycleScope | ساده‌ترین، بدون سهمیه و سیاست |
| کار قابل تعویق که باید حتماً انجام شود | WorkManager | پایدار، قیدپذیر، ریبوت‌-safe |
| کار فوریِ شروع‌شده توسط کاربر که باید از مرگ اپ عبور کند | WorkManager expedited یا user-initiated data transfer job | سهمیه‌دار ولی طراحی‌شده برای همین |
| کار پیوسته و مرئی (پخش صدا، ناوبری، ضبط، اتصال زنده) | Foreground Service با نوع درست | تنها راه قانونی زنده ماندن پیوسته |
| بیدار شدن در لحظه دقیق | exact alarm (با مجوز و توجیه) | فقط وقتی زمان، خودِ قابلیت است |
| بیدار شدن با رویداد سرور | FCM اولویت‌بالا + WorkManager | push تنها راه مقیاس‌پذیر بیدار کردن اپ خوابیده است |

**باتری و گرما:** هر دقیقه بیدار نگه داشتن CPU و رادیو هزینه مستقیم باتری است؛ الگوی درست «کار را دسته‌ای و کوتاه کن» (batch) است. polling دشمن شماره یک است — فاصله کمتر یعنی مصرف و گرمای بیشتر و احتمال تنزل Bucket بالاتر؛ push را جایگزین polling کن هرجا سرور داری. OEMها روی قوانین گوگل لایه محدودیت اضافه خودشان را دارند — تست پس‌زمینه روی گوشی واقعی با شبیه‌سازی Doze (`adb shell dumpsys deviceidle force-idle`).

---

## ۴) Gradle و سیستم Build

**Build Type، Flavor، Variant:** build type محور «چطور ساخته شود» است (معمولاً debug/release — امضا، minify، debuggable، BuildConfig)؛ flavor محور «چه چیزی ساخته شود» (رایگان/پولی، dev/staging/prod، برندها — در چند dimension مستقل ترکیب می‌شوند)؛ variant = ترکیب یکی از هر بُعد × build type. دام‌ها: آدرس سرور prod در flavor اشتباه و منفجر شدن تعداد variantها. هر flavor باید توجیه محصولی داشته باشد.

**Version Catalog** (`gradle/libs.versions.toml`) استاندارد امروزی Gradle است: همه نسخه‌ها، کتابخانه‌ها، پلاگین‌ها و bundleها در یک فایل، با صدا زدن تایپ‌سیف در ماژول‌ها. فایده اصلی جلوگیری از **version drift** است (ماژول A نسخه ۲.۶ و ماژول B نسخه ۲.۷ یک کتابخانه → تعارض نسخه، بی‌اثر شدن cache، رفتار متفاوت runtime). نسخه‌ها را static نگه دار؛ نسخه پویا (`2.+`) build را غیرقابل‌تکرار می‌کند و Gradle را مجبور به چک دوره‌ای شبکه می‌کند.

**Modularization — مسئله گراف است، نه تعداد ماژول:** وقتی جواب می‌دهد که گراف وابستگی پهن و کم‌عمق باشد — featureها به هم وابسته نیستند و فقط به coreها تکیه دارند (`:core-ui`، `:core-domain` (Kotlin خالص)، `:core-data`). زنجیره feature→feature→feature یعنی سریال شدن build. برای اپ تک‌نفره کوچک، تک‌ماژولِ منظم می‌تواند انتخاب درست باشد؛ ماژول‌بندی وقتی شروع می‌شود که زمان build یا مرزهای تیمی درد شده‌اند (YAGNI). **Convention plugins** را در `build-logic` به‌صورت composite build بنویس، نه در `buildSrc` — هر تغییری در buildSrc کل cache پروژه را باطل می‌کند.

**سرعت build (به ترتیب سود):** ابزار به‌روز؛ **KSP به‌جای kapt**؛ **Build Cache**؛ **Configuration Cache**؛ Parallel و حافظه daemon؛ مقادیر static در debug؛ کامپایل نکردن ریسورس‌های اضافی در توسعه؛ **Profile کردن قبل از حدس** (`./gradlew assembleDebug --profile` و Build Analyzer).

**R8** در release با `isMinifyEnabled = true` چهار کار می‌کند: shrinking، optimization، obfuscation، و با `isShrinkResources = true` حذف ریسورس‌های استفاده‌نشده. دام: R8 تحلیل ایستا دارد؛ هر چیزی که فقط از راه reflection، JNI یا deserialization صدا زده شود «استفاده‌نشده» دیده می‌شود و حذف یا rename می‌شود (مدل‌های سریالایز، `Class.forName`، متدهای native). درمان: keep rules در `proguard-rules.pro` — اول consumer rules آماده کتابخانه‌ها را فعال کن. دو قانون production: **`mapping.txt` را مثل کلید خصوصی نگه دار و آرشیو کن** (`build/outputs/mapping/release/`) و **بیلد release را قبل از انتشار واقعاً اجرا و تست کن** (کلاس باگ «در debug کار می‌کند، در release کرش می‌کند» تقریباً همیشه از R8 یا تفاوت کانفیگ است).

**AAB و امضا:** از ۲۰۲۱ انتشار اپ جدید در Play فقط با `Android App Bundle (AAB)` ممکن است. **Play App Signing**: کلید انتشار دست توست، کلید نهایی دست گوگل؛ keystore را مثل سند مالکیت نگه دار — بک‌آپ رمزنگاری‌شده، جدا از ریپو، هرگز داخل git نه. امضای debug و release باید در CI خودکار و قابل تفکیک باشد.

---

## ۵) مدل نخ و حافظه

هر پروسه یک **نخ اصلی** دارد که یک `Looper` روی `MessageQueue` می‌چرخاند؛ همه callbackهای چرخه حیات، رویدادهای لمس و رسم فریم‌ها از همین صف رد می‌شوند. بودجه رسم: ۶۰ هرتز ≈ **۱۶ میلی‌ثانیه** برای هر فریم (۱۲۰ هرتز ≈ ۸ میلی‌ثانیه)؛ کار بیشتر از بودجه یعنی فریم از دست رفته.

**ANR:** رویداد ورودی حدود **۵ ثانیه** بدون پاسخ؛ `onReceive` حدود **۱۰ ثانیه**؛ callbackهای Service حدود **۲۰ ثانیه**. علت‌ها به ترتیب شیوع: I/O روی نخ اصلی؛ محاسبات سنگین روی نخ اصلی؛ انتظار روی قفل؛ فراخوانی Binder هم‌زمانِ کند؛ `runBlocking` / `Thread.sleep` / `Future.get()` روی نخ اصلی؛ کار زیاد در `Application.onCreate`. تشخیص: **StrictMode** در debug، **Android Vitals** در Play Console (آستانه رفتار بد حدود ۰.۴۷٪ کاربران روزانه)، ردیابی ANR (`/data/anr/traces` و `ApplicationExitInfo` از اندروید ۱۱)، **Perfetto**. پیشگیری: نخ اصلی فقط رندر و هماهنگی؛ I/O روی IO، محاسبه روی Default، کار پایدار روی WorkManager.

**Binder:** تقریباً هر API سیستمی در عمق یک تراکنش Binder به `system_server` است. استخر نخ Binder هر پروسه پیش‌فرض **۱۵ نخ** دارد و فراخوانی معمولاً هم‌زمان است — API کند از نخ اصلی یعنی ANR بالقوه. بافر تراکنش برای کل پروسه حدود **۱ مگابایت** است؛ رد کردنش یعنی `TransactionTooLargeException` (علت کلاسیک: Intent با داده حجیم یا لیست عظیم از یک سرویس). `oneway` هم صف با سقف دارد. نتیجه: **داده بزرگ را از کانال Binder رد نکن؛ آی‌دی/مرجع رد کن و داده را از دیتابیس/فایل مشترک بخوان.**

**حافظه:** هر اپ سقف heap خودش را دارد؛ رد کردنش `OutOfMemoryError` است حتی اگر گوشی رم آزاد داشته باشد. یک تصویر ۴۰۰۰×۳۰۰۰ در ARGB_8888 یعنی حدود **۴۸ مگابایت** خام — دیکود بدون downsampling و بدون Coil/Glide در production خط قرمز است. `lmkd` در فشار حافظه از کم‌اهمیت‌ترین (cached) شروع به کشتن می‌کند. **Leak** بیشتر «ارجاعِ مانده» است: Activity/Context در static/singleton؛ coroutine/callback بدون مالک که به صفحه ارجاع دارد؛ listener/receiver بدون لغو ثبت؛ inner class و lambdaهایی که this بیرونی را capture می‌کنند. شکار نشت: **LeakCanary** در debug و Memory Profiler. قانون Context: کارهای هم‌عمرِ اپ `applicationContext`؛ `Activity` Context فقط برای UI.

---

## چک‌لیست خودارزیابی پایان مرحله ۱

- [ ] می‌توانم توضیح دهم چرا `launch(SupervisorJob())` بی‌اثر است و Supervision درست کجا نصب می‌شود.
- [ ] برای هر Flow اپم می‌دانم سرد است یا گرم، و چرا.
- [ ] برای هر صفحه می‌دانم stateاش بعد از چرخش، مرگ پروسه و Force Stop چه می‌شود.
- [ ] برای هر کار پس‌زمینه اپم ابزار را از ماتریس بخش ۳ انتخاب کرده‌ام و می‌توانم از انتخابم در برابر قوانین اندروید ۱۴/۱۵ دفاع کنم.
- [ ] بیلد release امضاشده پروژه‌ام را اجرا کرده‌ام و mapping.txt آن آرشیو شده است.
- [ ] می‌توانم از روی یک ANR trace بگویم نخ اصلی منتظر چه بوده است.
- [ ] می‌دانم چرا داده بزرگ نباید از Intent/Binder/saved state رد شود.

---

## مرحله بعد (۲)

معماری اپ در سطح Senior — MVVM/MVI، لایه‌بندی Clean Architecture، ماژول‌بندی واقعی، DI با Hilt، ناوبری و مدیریت state در مقیاس.

## Detail Files

- `platform-kotlin-detail-coroutines.md` — انتشار خطا، چهار دام، لغو با مثال کد، جزئیات Flow و چک‌لیست مرور کد. با `muse.read` باز شود وقتی انتشار خطا، لغو، یا تبدیل Flow سرد به گرم در حال طراحی یا مرور است.
- `platform-kotlin-detail-lifecycle.md` — اولویت پروسه، سه سناریوی مرگ، SavedStateHandle، حقایق Activity و Service، اشتباه‌های کلاسیک. با `muse.read` باز شود وقتی بقای state یک صفحه بعد از چرخش، مرگ پروسه، یا Force Stop در حال طراحی یا عیب‌یابی است.
- `platform-kotlin-detail-background.md` — Doze و Buckets، خط زمانی اندروید ۸ تا ۱۵، قرارداد FGS و سقف ۶ ساعته، WorkManager، exact alarm، باتری و گرما. با `muse.read` باز شود وقتی یک کار پس‌زمینه، FGS، یا آلارم دقیق در حال طراحی یا دفاع در برابر قوانین اندروید ۱۴/۱۵ است.
- `platform-kotlin-detail-build.md` — Variant، Version Catalog، گراف ماژول‌بندی و Convention plugins، اهرم‌های سرعت build، R8 و reflection، AAB و امضا. با `muse.read` باز شود وقتی build کند شده یا بیلد release با debug فرق می‌کند.
- `platform-kotlin-detail-threads-memory.md` — بودجه فریم، ANR و ابزارهای تشخیص، Binder، سقف heap و نشت حافظه، نقشه مدل نخ. با `muse.read` باز شود وقتی یک ANR، کرش TransactionTooLarge، یا نشت حافظه در حال تشخیص است.
- `platform-kotlin-detail-sources.md` — فهرست کامل منابع مطالعه ۲۰۲۶-۱۱-۲۱ (۱۰ رسمی، ۸ مهندسی). با `muse.read` باز شود وقتی منبع یک ادعای مرحله ۱ لازم است.

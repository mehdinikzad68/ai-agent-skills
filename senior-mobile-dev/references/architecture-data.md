<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-2-architecture-data.md — load on demand only. -->

# مرحله ۲ — معماری اپ و لایه داده در سطح سینیور (Android / Kotlin / Compose)

> مطالعه مرحله دوم مسیر «توسعه موبایل در سطح سینیور» — ۲۱ نوامبر ۲۰۲۶. مخاطب: مهدی — توسعه‌دهنده اپ همراه native با Kotlin و Jetpack Compose. مبنا: مستندات رسمی developer.android.com و نمونه رسمی Now in Android، بعد منابع مهندسی معتبر.

## ۰. سه اصل بنیادین

معماری در اندروید پاسخ به یک واقعیت سخت پلتفرم است: **سیستم هر لحظه می‌تواند UI را نابود کند** — چرخش صفحه، کمبود حافظه، مرگ پروسه، تغییر زبان یا تم. هر الگوی این سند به یک سؤال جواب می‌دهد: «state و منطق کجا زندگی می‌کنند که نابودی UI چیزی را از دست ندهد؟»

1. **Single Source of Truth — SSOT**: هر دسته داده دقیقاً یک مالک دارد و بقیه فقط از او می‌خوانند.
2. **Unidirectional Data Flow — UDF**: state از بالا به پایین می‌رود (repository ← ViewModel ← Composable)، event از پایین به بالا (لمس کاربر ← متد ViewModel ← فراخوانی repository). UI تابعی از state است: `UI = f(state)`.
3. **Separation of Concerns**: هر لایه و هر کلاس یک مسئولیت مشخص دارد و مرزها را compiler یا ساختار ماژول اجرا می‌کند.

شکستن UDF دیر یا زود باگ «state ناسازگار» تولید می‌کند: spinner خاموش است ولی خطا هنوز روی صفحه است.

## ۱. معماری رسمی گوگل: سه لایه، یک لایه اختیاری

```
UI Layer — Composable ها + ViewModel (state holder)
Domain Layer (اختیاری) — Use Case ها
Data Layer — Repository ها ← Data Source ها (Room / DataStore / Retrofit / سنسورها)
```

- **UI layer**: داده را نشان می‌دهد و نقطه تعامل کاربر است؛ از Composableها و **state holder** (معمولاً ViewModel) ساخته می‌شود.
- **Data layer**: تقریباً همه business logic اپ اینجاست؛ از **repository** (واسط یگانه دسترسی به یک نوع داده) و **data source** (کلاسی برای یک منبع مشخص) ساخته می‌شود.
- **Domain layer**: **اختیاری** است، بین UI و Data می‌نشیند و **use case**ها را نگه می‌دارد.

توصیه‌های رسمی گوگل درجه‌بندی‌شده‌اند. **Strongly recommended**: لایه داده با repository، لایه UI با Compose، ممنوعیت حرف زدن مستقیم UI با data source، ارتباط لایه‌ها با coroutines و Flow، UDF در UI، جمع‌آوری state با `collectAsStateWithLifecycle`، **نفرستادن event از ViewModel به UI**، اپ تک‌Activity، ViewModel در سطح صفحه، نگه نداشتن Activity/Context/Resources در ViewModel، و DI با اولویت constructor injection. **Recommended**: یک `uiState` واحد با `stateIn` و `WhileSubscribed(5000)`، domain layer فقط در اپ‌های بزرگ، مدل جدا برای هر لایه در اپ‌های پیچیده، و ترجیح fake بر mock در تست. جدول کامل در فایل جزئیات گوگل است.

راهنمای رسمی نقطه شروع است، نه قانون اساسی. برای اپ «معمولی داده‌محور» نوشته شده؛ اپ‌هایی با state تعاملی پیچیده (ویرایشگر، بازی، agent صوتی با مکالمه زنده)، real-time یا سخت‌افزارمحور جاهایی دارند که الگوی پیش‌فرض جواب نمی‌دهد. حرفی از مقیاس تیم و build نمی‌زند، و observability (لاگ، متریک، ردیابی) در آن تقریباً غایب است. خود گوگل هم آن را «guidance, not law» می‌داند: سینیور کسی است که می‌داند کدام Strongly recommended را نقض می‌کند و چرا — و آن را مستند می‌کند.

## ۲. MVVM در برابر MVI: پیش‌فرض MVVM است، MVI صفحه‌به‌صفحه

UDF رقیب MVVM یا MVI نیست؛ **زیربنای مشترک هر دو** است.

**MVVM** (الگوی پیش‌فرض گوگل): Composableها state را رندر می‌کنند و event را بالا می‌فرستند و هیچ منطقی ندارند؛ ViewModel state holder سطح صفحه است — از چرخش صفحه جان سالم به در می‌برد، ولی از مرگ پروسه نه (برای آن `SavedStateHandle` هست). برای ۸۰٪ صفحه‌های معمولی (لیست، جزئیات، فرم ساده، تنظیمات) دقیقاً به اندازه کافی خوب است. ضعفش: چند StateFlow جدا (`user`، `isLoading`، `error`) ترکیب‌های ناممکن می‌سازند (هم‌زمان loading=true و error≠null) و UI باید حدس بزند. راه‌حل داخل خود MVVM است: **یک UiState واحد** (data class یا sealed class با حالت‌های ناسازگار با هم).

**MVI** (از Redux و Elm): هر تعامل کاربر یک **Intent** صریح و نام‌دار است (`SearchClicked`) با یک ورودی واحد `onIntent(intent)`؛ **State** یک شیء immutable واحد است؛ **Reducer** تابعی خالص است — `(State, Intent) → State` — بدون side effect (کارهای ناهمزمان بیرون از reducer انجام می‌شوند و نتیجه‌شان به‌صورت intent داخلی برمی‌گردد)؛ و effectهای یک‌بارمصرف جدا از state مدیریت می‌شوند. نقطه قوت: **بازتولیدپذیری** — با log کردن توالی intentها هر باگی دقیقاً بازسازی می‌شود (time-travel debugging)، و تست reducer آسان است (ورودی معلوم، خروجی معلوم، بدون mock). نقطه ضعف: boilerplate؛ برای یک لیست ساده مالیات است بدون سود متناظر. با هر تغییر کوچک کل شیء state دوباره emit می‌شود؛ Compose با data class و پارامترهای پایدار این هزینه را بیشتر وقت‌ها خنثی می‌کند؛ در MVVM چندجریانی هر جریان فقط در Composable مصرف‌کننده‌اش collect می‌شود.

| وضعیت | انتخاب درست |
|---|---|
| صفحه نمایشی ساده (لیست/جزئیات از یک repository) | MVVM با UiState واحد |
| فرم چندمرحله‌ای با اعتبارسنجی متقاطع | MVI — حالت‌های ناممکن باید غیرقابل نمایش شوند |
| چند عملیات ناهمزمان هم‌زمان و ترتیب حساس | MVI — توالی intentها ترتیب را صریح می‌کند |
| state machine واقعی (مکالمه صوتی: listening → thinking → speaking → error) | MVI / reducer صریح |
| سرعت تحویل مهم‌تر از خلوص است | MVVM |
| نیاز به audit رفتار کاربر (مالی، پزشکی) | MVI — log intentها سند است |

قانون سرانگشتی: **پیش‌فرض MVVM+UDF با UiState واحد است؛ MVI را صفحه‌به‌صفحه و فقط جایی انتخاب کن که پیچیدگی state آن را توجیه می‌کند.** مخلوطشان در یک اپ با مرز مشخص سالم است؛ داخل یک صفحه سم است.

> برای اپ همراه مهدی: هسته مکالمه صوتی (وصل شدن، گوش دادن، فکر کردن، حرف زدن، خطا، قطع شدن) یک state machine کلاسیک است و reducer صریح برایش از MVVM پراکنده بهتر است؛ صفحه‌های تنظیمات و تاریخچه همان MVVM ساده می‌خواهند.

## ۳. Eventها: نتیجه را state کن، event نفرست

تفکیک رسمی گوگل: **«State هست؛ event اتفاق می‌افتد.»** event ورودیِ تولید state است و state خروجی است که همیشه وجود دارد. توصیه رسمی فعلی (Strongly recommended): **از ViewModel به UI event نفرست.** به‌جای Channel یا SharedFlow برای «این Snackbar را نشان بده»، event را همان لحظه در ViewModel پردازش کن و نتیجه را در state منعکس کن. الگوی درست برای پیام یک‌بارمصرف (الگوی رسمی `userMessage` — کد کامل در فایل جزئیات گوگل):

فیلد `userMessage: String?` در UiState؛ ViewModel بعد از عمل آن را می‌گذارد؛ UI با `LaunchedEffect` آن را نشان می‌دهد و با `userMessageShown()` پاکش می‌کند.

چرا بهتر از Channel است؟ Channel در برابر چرخش صفحه رفتار لبه‌ای دارد (پیام یا گم می‌شود یا دوبار مصرف می‌شود) و تست‌پذیری‌اش سخت است؛ state همیشه قابل مشاهده، قابل تست با assert روی `value` و در برابر بازسازی UI امن است. navigation هم همین منطق را دارد: تصمیم «کجا برویم» را به‌صورت state یا callback صریح مدل کن، نه فرمان پنهان داخل Channel. این ممنوعیت Channel/SharedFlow نیست؛ قبل از استفاده بپرس «آیا این را می‌شود state کرد؟» — در بیشتر موارد جواب بله است.

## ۴. Clean Architecture: قانون وابستگی، use case، و YAGNI

قلب Clean Architecture یک جمله است: **وابستگی کد منبع فقط به سمت داخل است.** لایه‌های داخلی هیچ چیز از لایه‌های بیرونی (UI، دیتابیس، شبکه، فریم‌ورک) نمی‌دانند. روی اندروید یعنی domain نه `Context` می‌بیند، نه کلاس‌های Room، نه annotationهای Retrofit، نه Composable — domain خالص Kotlin است؛ UI و data هر دو به domain وابسته‌اند و domain به هیچ‌کدام وابسته نیست؛ وابستگی در مرزها با interface برعکس می‌شود: domain interface repository را تعریف می‌کند، data آن را پیاده می‌کند. سود واقعی **قابلیت جایگزینی و تست** است — تعویض Room یا API، domain و تست‌هایش را دست نمی‌زند.

Use case وقتی می‌ارزد که: **منطق بین چند ViewModel مشترک است** (مثلاً «ثبت سفارش» از سبد خرید و جزئیات محصول)؛ **منطق یک ViewModel آن‌قدر پیچیده شده که استخراجش خوانایی می‌آورد**؛ یا use case مرز طبیعی **تراکنش و ترتیب** است («اول پرداخت، بعد ثبت، بعد پاک کردن سبد»).

علائم مهندسی افراطی (YAGNI): use case یک‌خطی (`return repository.getItems()`)؛ interface جدا + impl جدا برای هر repository در اپ تک‌توسعه‌دهنده بدون تست جایگزینی (برای تست ViewModel، fake کردن repository رایج‌ترین دلیل interface است)؛ مدل جدا برای هر لایه در اپ کوچک؛ لایه domain در اپی با سه صفحه و یک API. چک‌لیست قبل از هر انتزاع تازه: آیا **امروز** مصرف‌کننده دوم واقعی دارم، یا فقط «شاید بعداً»؟ شاید بعداً = نساز. آیا تست نوشتن را **واقعاً** ساده‌تر می‌کند؟ هزینه‌اش را می‌دانم؟ هر لایه اضافه یعنی پرش ذهنی بیشتر برای خواننده آینده کد.

قاعده طلایی: معماری را برای اندازه **امروز** پروژه بساز، با مرزهایی که رشد را ممکن می‌کنند (repository، UiState واحد، ماژول app تمیز). استخراج use case و جدا کردن ماژول بعداً refactor موضعی است.

## ۵. Modularization: مرز را compiler اجرا کند

سودها: **مرز اجباری با compiler**؛ **build سریع‌تر** (Gradle ماژول‌های دست‌نخورده را دوباره کامپایل نمی‌کند)؛ **مقیاس تیم** (مالکیت مشخص، تداخل merge کمتر)؛ و **استفاده مجدد** در اپ دیگر. هزینه‌ها هم واقعی‌اند: پیچیدگی build، سربار پیکربندی هر ماژول، و خطر «ماژول‌بندی زودرس» — وقتی هنوز مرزهای واقعی دامنه را نمی‌شناسی، مرز غلط می‌کشی.

الگوی رسمی گوگل و Now in Android: `:app` نقطه ورود است (MainActivity، navigation ریشه، ریشه DI، بدون منطق کسب‌وکاری)؛ هر `:feature:X` یک قابلیت کاربری با ViewModel خودش است و فقط به core و data وابسته است، **هرگز به feature دیگر**؛ `:core:data` repositoryها را نگه می‌دارد؛ `:core:database` و `:core:network` و `:core:model` زیر آن‌اند؛ `:core:ui` و `:core:designsystem` کامپوننت‌های مشترک‌اند. جدول کامل در فایل جزئیات ماژول‌بندی است. دو اصل: **Low coupling, High cohesion**، و data module repository را expose می‌کند.

وقتی featureها بزرگ می‌شوند، هر feature به دو زیرماژول شکسته می‌شود (الگوی **api / impl**): `:feature:X:api` فقط قرارداد بیرونی است و `:feature:X:impl` همه چیز دیگر است. `impl` یک feature می‌تواند به `api` feature دیگر وابسته شود، هرگز به `impl` دیگری نه؛ و `:app` است که `impl`ها را به هم وصل می‌کند (composition root). سود: تغییر داخلی یک feature بقیه را دوباره کامپایل نمی‌کند، و چرخه وابستگی ناممکن می‌شود.

وقتی ماژول‌ها زیاد شدند، تنظیمات مشترک Gradle را با **convention plugin** (Now in Android، `build-logic`) یک جا تعریف کن.

کی ماژول‌بندی نکنی: اپ تک‌صفحه یا نمونه اولیه (یک ماژول `:app` با پکیج‌بندی تمیز کافی است)؛ وقتی هنوز دامنه را نمی‌شناسی؛ آستانه عملی: build اذیت‌کننده شد، نفر دوم اضافه شد، یا یک بخش مستقل شکل گرفت.

## ۶. Dependency Injection با Hilt

Hilt لایه استاندارد گوگل روی Dagger است: گراف وابستگی را در **زمان کامپایل** اعتبارسنجی می‌کند — binding گمشده یا چرخه وابستگی خطای build است، نه کرش ساعت ۲ شب. DI حتماً (Strongly recommended) و برای پروژه‌های پیچیده Hilt مشخصاً توصیه می‌شود؛ برای اپ خیلی ساده manual DI هم گزینه محترمی است.

سه ابزار binding: `@Inject constructor` برای کلاس‌های خودت (پیش‌فرض)؛ `@Binds` در ماژول abstract برای وصل کردن interface به پیاده‌سازی‌اش (ارزان‌ترین؛ بر `@Provides` ترجیح دارد)؛ `@Provides` برای چیزهایی که سازنده‌شان دست تو نیست (`OkHttpClient`، `RoomDatabase`). جدول کامل Component و Scopeها در فایل جزئیات Hilt است.

چک‌لیست ضدالگو: **`@Singleton` برای همه چیز** — فقط چیز **گران** (دیتابیس، کلاینت HTTP) یا دارای **state مشترک** را scope کن؛ بقیه unscoped. **Context اشتباه** — همیشه `@ApplicationContext`. **Field injection در کلاس‌های خودت** — constructor قانون است، field injection فقط برای کلاس‌های فریم‌ورک‌ساخته با `@AndroidEntryPoint`. **دو binding از یک نوع بدون Qualifier** — با `@Qualifier` معنادار جدا کن (`@IoDispatcher`، `@AuthRetrofit`). **ماژول در component اشتباه** — ماژول `ActivityComponent` برای ViewModel دیده نمی‌شود. **ViewModel با `@HiltViewModel` ساخته می‌شود**، نه دستی new؛ پارامتر runtime با `SavedStateHandle` یا assisted injection.

در تست‌های JVM معمولی اصلاً Hilt را وارد نکن: کلاس‌ها را با fakeها مستقیم بساز. جایگزینی‌های تست instrumented در فایل جزئیات Hilt است. قاعده سینیور: اگر تست تو به Hilt نیاز دارد، اول بپرس آیا طراحی کلاس‌ها زیادی به container گره خورده است.

## ۷. لایه داده: Repository، مدل‌ها، Room، DataStore، شبکه

**Repository** قرارداد لایه داده با بقیه اپ است: API بیرونی‌اش فقط مدل‌های تمیز اپ است — نه Entity دیتابیس، نه DTO شبکه (mapping داخل repository انجام می‌شود)؛ خواندن reactive است (`fun getItemsStream(): Flow<List<Item>>`)؛ نوشتن suspend است؛ **SSOT هر نوع داده دقیقاً یک repository است**؛ خطا را به زبان دامنه ترجمه می‌کند؛ و interfaceاش را بر اساس **نیاز مصرف‌کننده** تعریف کن، نه شکل دیتابیس. نام‌گذاری: `DefaultXRepository` و `FakeXRepository`. ضدالگوها: repositoryای که فقط متدهای DAO را پاس می‌دهد؛ repositoryای که Context و Toast و navigation می‌شناسد؛ و «یک Repository غول‌پیکر برای همه داده‌های اپ».

**مدل‌ها** سه شکل‌اند: **DTO شبکه** (آینه قرارداد سرور)، **Entity دیتابیس** (آینه جدول)، **مدل domain/UI** (فقط آنچه اپ لازم دارد). در اپ کوچک تا متوسط، ادغام ۱ و ۲ یا ۲ و ۳ قابل قبول است. معیار جداسازی: **نرخ تغییر مستقل** — اگر سرور و اسکیمای دیتابیس مستقل از هم عوض می‌شوند، مدل‌هایشان هم باید جدا باشند. در Now in Android جداسازی کامل اجرا شده چون مقیاس آن را توجیه می‌کند.

**Room** لایه انتزاع رسمی روی SQLite است: `@Entity`، `@Dao` (SQL در زمان کامپایل اعتبارسنجی می‌شود)، `@Database`. کوئری‌ها Flow برگردانند تا دیتابیس منبع reactive شود (سنگ بنای offline-first)؛ تراکنش با `@Transaction`؛ رابطه‌ها با `@Relation`؛ ایندکس روی ستون‌هایی که فیلتر و join می‌خورند. **Migration مهم‌ترین بخش حرفه‌ای Room است**: `exportSchema = true` از روز اول و فایل‌های اسکیما در git؛ هر تغییر اسکیما = بالا بردن version + نوشتن migration؛ `fallbackToDestructiveMigration` در production ممنوع است مگر داده واقعاً کشِ دورریختنی باشد و آن هم تصمیم محصول باشد؛ و **تست migration بنویس** (با `MigrationTestHelper`). چک‌لیست کامل در فایل جزئیات داده است.

**DataStore در برابر SharedPreferences**: SharedPreferences سه مشکل ساختاری دارد — خواندن روی main thread می‌تواند ANR بسازد، خطا را signal نمی‌کند، و type safety ندارد. توصیه رسمی گوگل: **برای کد جدید DataStore**. دو طعم دارد: **Preferences DataStore** (key-value، برای چند تنظیم ساده) و **Proto DataStore** (شیء typed با اسکیمای Protobuf، type safety کامل، برای سند تنظیمات ساخت‌یافته). هر دو asynchronous و مبتنی بر coroutines/Flow‌اند (خواندن `Flow<T>`، نوشتن `suspend` و transactional). DataStore را با `runBlocking` در شروع اپ نخوان؛ DataStore دیتابیس نیست؛ و توکن‌های حساس را خام در DataStore نگذار — یا با کلید Android Keystore رمزنگاری کن یا ریسک پذیرفته‌شده را بدان. جدول مقایسه در فایل جزئیات داده است.

**Retrofit و OkHttp**: Retrofit قرارداد API را به interface تایپ‌دار تبدیل می‌کند، OkHttp موتور واقعی HTTP است (connection pool، کش، interceptorها، retry). قواعد سینیور: **یک `OkHttpClient` واحد برای کل اپ** (Singleton)؛ متدهای Retrofit را `suspend` تعریف کن و DTO برگردان (`Response<T>` فقط وقتی به status code یا header نیاز داری)؛ **تازه‌سازی توکن (401) جای درستش `Authenticator` است** (refresh با قفل، تکرار یک بار، بستن حلقه بی‌نهایت)؛ **Timeoutها را آگاهانه تنظیم کن** (پیش‌فرض OkHttp ‏۱۰ ثانیه است)؛ و **Certificate Pinning** فقط جایی که تهدید واقعی است. جزئیات interceptorها و کش HTTP در فایل جزئیات داده است.

**مدل‌سازی خطا** — exception فقط داخل data layer زندگی می‌کند: خطا را به sealed interface تایپ‌دار ترجمه کن (`DataError.Network`، `DataError.Http(code)`، `DataError.Serialization`، `DataError.Unknown`) و Result تایپ‌دار برگردان. **CancellationException را هرگز catch و ترجمه نکن** — باید رد شود تا structured concurrency درست کار کند. UI فقط DataError (یا پیام آماده نمایش حاصل از آن) را می‌بیند؛ هرگز متن خام exception سرور را به کاربر نشان نده. (کد کامل در فایل جزئیات داده است.)

## ۸. Offline-First: Room منبع حقیقت است، شبکه فقط آن را پر می‌کند

تعریف رسمی گوگل: اپ offline-first تمام یا بخش حیاتی کارکردش را بدون اینترنت انجام می‌دهد. برای اپ همراه مهدی — کاربر ممکن است در مترو، روستا، یا پشت فیلترینگ و قطعی باشد — این یک مزیت رقابتی واقعی است، نه تئوری.

**قانون طلایی**: منبع محلی (Room) **SSOT** است. UI و ViewModel **فقط** از دیتابیس محلی می‌خوانند — همیشه، حتی وقتی آنلاین‌اند. شبکه فقط دیتابیس محلی را به‌روز می‌کند و UI خودکار واکنش نشان می‌دهد:

```
خواندن: UI ◄── Flow ── ViewModel ◄── Repository ◄── Room (SSOT)
نوشتن: UI ──► ViewModel ──► Repository ──► Room ──► صف sync ──► شبکه
شبکه:  API ──► Repository ──► Room ──(همان Flow بالا)──► UI به‌روز می‌شود
```

UI در هر دو حالت **یک مسیر کد** دارد. اجزای لازم: مدل جدا برای شبکه و دیتابیس؛ **نوشتن خوش‌بینانه** (عمل کاربر اول در Room ثبت می‌شود)؛ **صف عملیات معوق** (`PENDING` / `SYNCED` / `FAILED`)؛ **موتور sync با WorkManager** (`CoroutineWorker` با `NetworkType.CONNECTED`)؛ **Idempotency** (شناسه یکتای کلاینت برای هر نوشتن)؛ **راهبرد حل تعارض** از قبل و مکتوب (پیش‌فرض نسخه سرور / ETag؛ داده کم‌اهمیت → Last Write Wins؛ سند مشارکتی → CRDT؛ داده جبران‌ناپذیر → ارجاع به کاربر)؛ و **حذف با tombstone**. جدول کامل تعارض و دو راه پیاده‌سازی در فایل جزئیات offline-first است.

## ۹. Navigation: تک‌Activity، feature به feature نه، Nav3 برای تازه‌ها

توصیه رسمی: اپ تک‌Activity و navigation متمرکز. در Navigation 2، routeها از نسخه 2.8 به بعد **type-safe** تعریف می‌شوند: کلاس `@Serializable` به‌جای رشته خام (خطای تایپی می‌شود خطای کامپایل)؛ مقصدها در گراف‌های تو در تو گروه‌بندی می‌شوند و ViewModel می‌تواند به یک گراف scope شود؛ آرگومان فقط **شناسه** پاس بده (مثل `itemId`)، نه خود آبجکت داده — مقصد آن را از repository می‌خواند.

مشکل navigation چندماژولی: صفحه A در feature اول باید به صفحه B در feature دوم برود، ولی featureها حق ندارند همدیگر را بشناسند. سه الگوی حل: **کلید در api، وصل‌کردن در app** (الگوی Now in Android)؛ **callback به‌جای ارجاع مستقیم** (Composable هیچ `NavController`ای نمی‌بیند، فقط lambda می‌گیرد)؛ و **route متمرکز در core:navigation** (ساده‌تر ولی با کوپلینگ بیشتر — برای پروژه متوسط قابل قبول، برای بزرگ الگوی ۱ تمیزتر است). جزئیات در فایل جزئیات ماژول‌بندی و navigation است. deep link را همان feature صاحب صفحه تعریف می‌کند؛ برای App Links تأییدشده `assetlinks.json` و `autoVerify` در مانیفست لازم است؛ تست deep link با `adb shell am start -a android.intent.action.VIEW -d "<url>"` انجام می‌شود.

**Navigation 3** را گوگل در نوامبر ۲۰۲۵ stable (نسخه ۱.۰) منتشر کرد و راهنمای رسمی فعلی آن را برای اپ‌های تازه توصیه می‌کند. در Nav2 کتابخانه مالک back stack بود و state ناوبری داخل `NavController` پنهان می‌شد. در Nav3 **تو مالک back stack هستی**: یک لیست ساده از کلیدها (`NavKey`) با Compose state؛ `NavDisplay` فقط آن لیست را رندر می‌کند — همان UDF و SSOT برای خود navigation. سودها: کنترل کامل روی back stack، ماندن state ناوبری در برابر بازسازی، و چیدمان تطبیقی ساده‌تر. موضع سینیور: اپ تازه Composeمحور → Nav3 پیش‌فرض است. اپ موجود سالم روی Nav2 type-safe → مهاجرت اجباری نیست؛ مهاجرت را وقتی انجام بده که سودش برای محصولت واقعی باشد. در مصاحبه و طراحی تازه، ندانستن Nav3 دیگر پذیرفتنی نیست.

## ۱۰. نقشه تصمیم یک‌صفحه‌ای

| سؤال | پاسخ پیش‌فرض | کی عوضش کنی |
|---|---|---|
| الگوی صفحه؟ | MVVM + UDF + ‏UiState واحد | state machine پیچیده → MVI برای همان صفحه |
| event از ViewModel به UI؟ | نه؛ نتیجه را state کن (`userMessage`) | تقریباً هیچ‌وقت |
| domain layer؟ | نه، تا وقتی منطق مشترک نداری | شرط‌های بخش ۴ برقرار شد |
| ماژول‌بندی؟ | پکیج تمیز در `:app` | build کند، تیم ۲+ نفر، بخش مستقل |
| DI؟ | Hilt با constructor injection | اپ خیلی ساده → manual DI |
| scope پیش‌فرض؟ | unscoped | فقط گران‌ها و state مشترک: `@Singleton` |
| ذخیره تنظیمات؟ | DataStore | داده رابطه‌ای/پرحجم → Room |
| منبع حقیقت داده؟ | Room محلی (offline-first) | داده صرفاً جریانی → شبکه + کش HTTP |
| حل تعارض sync؟ | نسخه سرور؛ حذف با tombstone | کم‌اهمیت → LWW؛ مشارکتی → CRDT |
| خطای شبکه؟ | ترجمه به خطای دامنه در مرز repository | هرگز exception خام به UI نرسد |
| navigation؟ | Nav3 برای تازه‌ها؛ Nav2 type-safe برای موجودها | feature به feature ممنوع؛ وصل‌کردن فقط در `:app` |

معماری خوب یعنی برای هر داده یک مالک، برای هر تغییر یک مسیر، و برای هر مرز یک دلیل. سینیور کسی است که می‌داند هر توصیه را کجا نگه دارد، کجا نقض کند، و چرا. هر تصمیمی که SSOT و UDF را می‌شکند، دیر یا زود به‌صورت باگی برمی‌گردد که بازتولیدش نمی‌کنی.

---

## Detail Files

با `muse.read` باز کن.

- `architecture-data-detail-google.md` — جدول کامل توصیه‌های درجه‌بندی‌شده گوگل، نام‌گذاری‌های رسمی، محدودیت‌های راهنما و الگوی رسمی `userMessage`.
- `architecture-data-detail-hilt.md` — جدول Component و Scopeهای Hilt و جایگزینی‌های تست (`@TestInstallIn`، `@UninstallModules`، `@BindValue`).
- `architecture-data-detail-data.md` — چک‌لیست migration در Room، جدول مقایسه Preferences و Proto DataStore، جزئیات Retrofit/OkHttp و مدل‌سازی خطا.
- `architecture-data-detail-offline.md` — اجزای offline-first، جدول راهبردهای حل تعارض، دو راه پیاده‌سازی sync و ضدالگوها.
- `architecture-data-detail-modular-navigation.md` — جدول ماژول‌های Now in Android، الگوی api / impl و سه الگوی navigation چندماژولی.
- `architecture-data-detail-sources.md` — فهرست منابع مطالعه ۲۰۲۶-۱۱-۲۱.

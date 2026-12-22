<!-- Reference of the senior-mobile-dev skill. Source study: mobile-senior-learning-2026-11-21/stage-3-compose-ui.md — load on demand only. -->

# مرحله ۳ — Jetpack Compose و مهندسی UI در سطح سینیور

> مطالعه عمیق توسعه موبایل سینیور — مرحله ۳ از ۵
> مخاطب: مهدی — اپ همراه native (بومی) با Kotlin و Jetpack Compose، دوزبانه FA/EN با RTL، پیرو تم سیستم، dynamic color (رنگ پویا از والپیپر) به‌صورت opt-in (فقط با انتخاب کاربر)
> مبنا: مستندات رسمی developer.android.com و راهنمای Material 3 در درجه اول؛ منابع مهندسی معتبر در درجه دوم. فهرست کامل منابع در انتهای گزارش است.
> تاریخ: ۲۱ نوامبر ۲۰۲۶

---

## ۰. نقشه راه این مرحله

در سطح جونیور، Compose یعنی «صفحه ساختن». در سطح سینیور، Compose یعنی مدیریت سه چیز:

1. **هزینه هر فریم** — هر فریم در نمایشگر 60Hz فقط 16.67ms و در 120Hz فقط 8.33ms بودجه دارد؛ اگر composition (ترکیب — ساخت درخت UI) + layout (چیدمان — اندازه‌گیری و جای‌گذاری) + draw (ترسیم) از بودجه بگذرد، فریم از دست می‌رود و jank (لرزش و کندی محسوس اسکرول و انیمیشن) رخ می‌دهد.
2. **قرارداد state (وضعیت)** — چه کسی state را نگه می‌دارد، چه کسی می‌خواند، و چه کسی تغییرش می‌دهد؛ بیشتر باگ‌های Compose باگ state هستند، نه باگ UI.
3. **رفتار در دنیای واقعی** — تم تیره، فونت بزرگ، زبان راست‌به‌چپ، تبلت، TalkBack. صفحه‌ای که فقط روی گوشی توسعه‌دهنده و به انگلیسی و با فونت پیش‌فرض درست است، «درست» نیست.

قاعده طلایی این مرحله: **هیچ ادعای عملکردی بدون اندازه‌گیری پذیرفته نیست** — نه «این صفحه سریع است»، نه «این recomposition (ترکیب مجدد — اجرای دوباره تابع composable بعد از تغییر state) زیاد نیست». ابزار اندازه‌گیری هر بخش معرفی شده است.

---

## ۱. عملکرد Compose — قلب فنی این مرحله

### ۱.۱ مکانیک recomposition: دقیقاً چه اتفاقی می‌افتد؟

Compose در زمان اجرا یک درخت از composableها نگه می‌دارد. وقتی یک `State` خوانده‌شده در یک composable تغییر کند، فقط همان restart scope (محدوده بازاجرا — کوچک‌ترین بلوکی که Compose می‌تواند مستقل دوباره اجرایش کند) دوباره اجرا می‌شود، نه کل صفحه. این «فقط همان بخش» بودن، خودکار و جادویی نیست؛ به دو شرط بستگی دارد:

- state در **پایین‌ترین نقطه ممکن** خوانده شود (بخش ۱.۶)؛
- composableهای میانی قابل skip (رد کردن — اجرا نکردن composable در recomposition وقتی ورودی‌هایش عوض نشده‌اند) باشند.

کامپایلر Compose هر تابع را با دو برچسب مشخص می‌کند:

- **restartable**: می‌تواند نقطه شروع recomposition باشد.
- **skippable**: اگر همه آرگومان‌هایش با دفعه قبل برابر باشند، می‌توان اجرایش را رد کرد.

گزارش‌های کامپایلر را بگیرید و در CI نگه دارید — این اولین ابزار سینیور این بخش است:

```bash
./gradlew assembleRelease -Pandroidx.compose.compiler.plugins.kotlin:reportsDestination=<dir>
# خروجی: *-composables.txt (restartable/skippable بودن هر تابع)، *-classes.txt (stability هر کلاس)، *-module.json
```

هر تابع restartable ولی non-skippable جدید در یک PR، یک پرچم قرمز برای بازبینی است.

### ۱.۲ Stability (پایداری) — مفهوم تعیین‌کننده

Compose هر type را stable یا unstable می‌داند:

- **stable**: یا immutable (تغییرناپذیر) است، یا Compose می‌تواند بفهمد مقدارش بین دو recomposition عوض شده یا نه. مقایسه پارامترهای stable با برابری ساختاری (`equals()`) انجام می‌شود.
- **unstable**: Compose نمی‌تواند تغییر را تشخیص دهد — مثلاً کلاسی با property از نوع `var`، یا propertyهایی از type ناپایدار.

قواعد استنتاج کامپایلر که باید از بر بود:

- همه typeهای primitive و `String` و typeهای تابعی stable هستند.
- کلاسی stable است که **همه** propertyهای public آن `val` و از type stable باشند و `equals/hashCode` معنادار داشته باشد (data class این را می‌دهد).
- interfaceهای کالکشن استاندارد — `List`، `Set`، `Map` — **همیشه unstable** فرض می‌شوند، چون کامپایلر نمی‌تواند ثابت کند پشت آن interface یک لیست واقعاً تغییرناپذیر نیست.
- کلاس‌های ماژول‌های دیگر که کامپایلر به سورسشان دسترسی ندارد، محافظه‌کارانه unstable گرفته می‌شوند.

### ۱.۳ Strong Skipping Mode — تغییر بزرگ Kotlin 2.0.20

از Kotlin 2.0.20 به بعد، strong skipping mode (حالت رد کردن قوی) **به‌صورت پیش‌فرض فعال** است و دو رفتار را عوض می‌کند:

1. **همه** composableهای restartable، skippable می‌شوند — حتی با پارامتر unstable. تفاوت در نوع مقایسه است:
   - پارامتر stable → مقایسه با `equals()` (برابری ساختاری)
   - پارامتر unstable → مقایسه با `===` (برابری ارجاعی — همان نمونه شیء یا نه)
2. lambdaهای داخل composable که capture ناپایدار دارند، خودکار `remember` می‌شوند (lambda memoization).

پیامدهای عملی که سینیور باید بداند:

- اگر به یک composable در هر recomposition یک **نمونه جدید** از یک کلاس unstable بدهید (مثلاً ساختن آبجکت در بدنه والد، یا `list.map { ... }` در composition)، مقایسه `===` شکست می‌خورد و recomposition بیهوده رخ می‌دهد — حتی با strong skipping. درمان: نمونه را در ViewModel بسازید و کش کنید، یا با `remember` نگه دارید تا هویت شیء ثابت بماند.
- برعکسِ عادت قدیمی: دیگر برای هر مدل دارای کالکشن، کورکورانه `@Immutable` نزنید و `List` را با `ImmutableList` از کتابخانه kotlinx-collections-immutable عوض نکنید. با strong skipping، `List` معمولی با مقایسه ارجاعی ارزان رد می‌شود؛ اما مدل annotateشده با `@Immutable` در هر پاس recomposition مجبور به مقایسه **عضو به عضو** با `equals()` می‌شود — برای لیست‌های بزرگ و lazy layoutها می‌تواند از خود recomposition گران‌تر شود. مستندات رسمی صراحتاً همین هشدار را می‌دهند.
- `@Stable` و `@Immutable` هنوز جا دارند: برای کلاس‌های کوچک با `equals` ارزان، یا وقتی قراردادتان واقعاً تغییرناپذیری است و می‌خواهید مقایسه ساختاری داشته باشید. annotate کردن یک **قول** به کامپایلر است؛ اگر کلاسی را `@Immutable` بزنید ولی در عمل mutate شود، نتیجه باگ‌های «UI آپدیت نمی‌شود» است که پیدا کردنشان جهنم است.
- اگر به Kotlin پایین‌تر از 2.0.20 بسته‌اید، strong skipping را دستی فعال کنید:

```kotlin
composeCompiler {
    enableStrongSkippingMode = true
}
```

### ۱.۴ `remember` و `derivedStateOf` — دو ابزار، دو کار متفاوت

**`remember`** نتیجه یک محاسبه را در slot table نگه می‌دارد تا در recomposition دوباره محاسبه نشود:

```kotlin
// غلط: مرتب‌سازی در هر recomposition و داخل بلوک items
LazyColumn {
    items(contacts.sortedWith(comparator)) { ... }
}

// درست: محاسبه بیرون از lazy layout، با keyهای درست
val sortedContacts = remember(contacts, comparator) {
    contacts.sortedWith(comparator)
}
```

سه انضباط سینیور در `remember`:

- هر ورودی‌ای که داخل بلوک محاسبه خوانده می‌شود باید key باشد؛ key جاافتاده یعنی مقدار کهنه (stale) بی‌صدا.
- `remember` خودش ارزان نیست (ذخیره keyها و مقایسه `equals` در هر پاس)؛ فقط برای محاسبه گران، تخصیص سنگین (مثل `DateFormat` و shader) یا حفظ هویت شیء استفاده شود، نه برای هر متغیر ساده.
- `remember` با تغییر configuration (چرخش صفحه) از بین می‌رود؛ برای بقا از `rememberSaveable` استفاده می‌شود (بخش ۲.۲).

**`derivedStateOf`** وقتی به کار می‌آید که یک state پُرتغییر باید به یک خروجی کم‌تغییر فروکاسته شود:

```kotlin
val showBackToTop by remember {
    derivedStateOf { listState.firstVisibleItemIndex > 0 }
}
```

`listState.firstVisibleItemIndex` با هر اسکرول عوض می‌شود، اما خروجی boolean فقط دو بار (false→true و برعکس) عوض می‌شود؛ پس مصرف‌کننده فقط همان دو بار recompose می‌شود، نه صدها بار. سوءاستفاده رایج: `derivedStateOf` برای ترکیب ساده دو state که به همان اندازه ورودی‌ها عوض می‌شوند — آنجا فقط سربار اضافه کرده‌اید؛ ترکیب ساده را مستقیم بنویسید.

### ۱.۵ لیست‌های lazy — جایی که jank متولد می‌شود

`LazyColumn`/`LazyRow`/`LazyVerticalGrid` فقط آیتم‌های روی صفحه را compose می‌کنند و slot آیتم‌های خارج‌شده را reuse می‌کنند. چهار قانون رسمی عملکرد:

1. **همیشه key پایدار بدهید.** بدون key، هویت آیتم «جایگاه» است؛ حذف آیتم اول لیست یعنی همه آیتم‌ها یک خانه جابه‌جا و از نو compose می‌شوند و state داخلی آیتم‌ها (مثلاً باز/بسته بودن) به آیتم اشتباه می‌چسبد:

```kotlin
items(items = notes, key = { it.id }) { note -> NoteRow(note) }
```

key باید یکتا، قطعی و Bundle-saveable باشد (ترجیحاً `Int`/`Long`/`String`) — هرگز index لیست یا `hashCode()` را key نکنید.

2. **برای لیست ناهمگن `contentType` بدهید** تا slot فقط بین آیتم‌های هم‌ساختار reuse شود:

```kotlin
items(items = feed, key = { it.id }, contentType = { it.type }) { ... }
```

3. **`indexOf` داخل بلوک items ممنوع** — اسکن O(N²) می‌سازد؛ از `itemsIndexed` استفاده کنید.
4. **محاسبه سنگین و خواندن `CompositionLocal` را بالای لیست انجام دهید** و نتیجه را به آیتم‌ها پاس بدهید، نه اینکه هر آیتم جدا `LocalContext.current` بخواند یا لیست را فیلتر کند.

و دو قانون تجربی سینیور: عکس‌ها را با اندازه مقصد decode کنید (کتابخانه Coil این را درست انجام می‌دهد) و در آیتم لیست، layout چندلایه تو در تو نسازید؛ هر سطح اضافه، هزینه measure را در هر فریم اسکرول ضرب می‌کند.

### ۱.۶ سه فاز و defer کردن خواندن state — بالاترین بازده عملکردی

هر فریم سه فاز دارد و Compose از **همان فازی** شروع می‌کند که state در آن خوانده شده است:

| فاز | کار | اگر state اینجا خوانده شود |
|---|---|---|
| Composition | چه چیزی نشان داده شود | کل scope از نو اجرا می‌شود — گران‌ترین حالت |
| Layout | کجا نشان داده شود | فقط زیردرخت layout دوباره اندازه‌گیری می‌شود |
| Drawing | چطور رسم شود | فقط همان node دوباره رسم می‌شود — ارزان‌ترین حالت |

پس قانون: **state را تا دیرترین فاز ممکن نخوانید.** ابزار اصلی، overloadهای lambdaدار modifierهاست:

```kotlin
// غلط: خواندن در composition — در هر فریم انیمیشن recomposition
Box(Modifier.offset(x = translationX, y = 0.dp))

// درست: خواندن در فاز layout — recomposition صفر
Box(Modifier.offset { IntOffset(translationX.roundToPx(), 0) })

// درست‌تر برای alpha/مقیاس/چرخش: خواندن در فاز drawing
Box(Modifier.graphicsLayer { alpha = alphaState })
```

این یک الگو دقیقاً برای اپ همراه مهم است: نشانگر «در حال گوش دادن»، موج صدا، تایمر ضبط — هر stateای که با فرکانس بالا عوض می‌شود (اسکرول، انیمیشن، سطح صدا) اگر در composition خوانده شود، کل صفحه را با همان فرکانس recompose می‌کند.

### ۱.۷ Baseline Profiles و R8 — عملکرد از اولین اجرا

بدون Baseline Profile (پروفایل پایه — فهرست مسیرهای کد داغ که ART از قبل کامپایل می‌کند)، اپ در اجراهای اول با تفسیر و JIT (کامپایل لحظه‌ای) کار می‌کند و کاربر تازه‌نصب‌کرده دقیقاً بدترین نسخه اپ را می‌بیند. طبق مستندات رسمی، Baseline Profile سرعت اجرای کد را **از اولین اجرا حدود ۳۰٪** بهتر می‌کند و jank تعامل‌ها را کم می‌کند؛ در نمونه Now in Android همین اثر روی startup حدود ۳۰٪ گزارش شده است.

انضباط سینیور:

- پروفایل را با Macrobenchmark (بنچمارک ماکرو — اندازه‌گیری روی دستگاه واقعی) برای مسیرهای حیاتی تولید کنید: cold startup (شروع سرد)، اسکرول لیست اصلی، ناوبری بین صفحه‌های پرکاربرد.
- تولید پروفایل جزئی از release است، نه کار یک‌باره؛ هر وقت مسیرهای داغ عوض شدند، پروفایل باید بازتولید شود.
- build نهایی را با R8 در حالت کامل بسازید و **همیشه روی build release با `profileable` اندازه بگیرید** — اعداد build دیباگ (بدون R8 و بهینه‌سازی) برای قضاوت عملکردی بی‌اعتبارند.
- برای پایش مداوم روی دستگاه کاربر: JankStats و گزارش‌های Play Vitals (نرخ فریم و ANR کاربران واقعی) ملاک‌اند، نه حس توسعه‌دهنده روی گوشی پرچمدار خودش.

### ۱.۸ اندازه‌گیری recomposition — Layout Inspector و دوستان

ترتیب عملیات استاندارد شکار recomposition اضافی:

1. **Layout Inspector** در Android Studio: ستون Recomposition Counts را باز کنید، با اپ کار کنید. عددی که با هر تعامل کوچک صدها بار بالا می‌رود، مظنون اصلی است؛ روی همان node دلیل را پیدا کنید (کدام state خوانده شده؟ کدام پارامتر unstable است؟).
2. **Composition tracing** در system trace (Perfetto): recompositionها به‌صورت sectionهای تکرارشونده هم‌نام دیده می‌شوند و زمان واقعی هر فاز مشخص می‌شود.
3. **گزارش کامپایلر** (بخش ۱.۱): کدام توابع non-skippable مانده‌اند و کدام کلاس‌ها unstable تشخیص داده شده‌اند.
4. بعد از رفع، با **Macrobenchmark** (مثلاً `FrameTimingMetric` برای اسکرول) قبل/بعد را با عدد ثابت کنید.

### ۱.۹ فهرست علل رایج jank در Compose

- خواندن state پُرتغییر (اسکرول/انیمیشن/تایمر) در بالای درخت و در فاز composition
- ساخت نمونه جدید آبجکت/لیست در بدنه composable و پاس دادن به فرزند (شکست مقایسه `===` در strong skipping)
- مرتب‌سازی/فیلتر/فرمت‌کردن داخل composition یا داخل بلوک `items`
- لیست lazy بدون key و بدون contentType
- نداشتن Baseline Profile و قضاوت با build دیباگ
- کار سنگین روی main thread در زمان اسکرول (decode عکس هم‌اندازه‌نشده، IO، JSON parsing در composition)
- modifier زنجیره‌ای با `graphicsLayer` بی‌دلیل روی آیتم‌های زیاد (هر layer یک بافر خارج‌صفحه می‌سازد)
- انیمیشن روی propertyهای layoutساز (width/height/padding با مقدار state در composition) به‌جای `graphicsLayer`

---

## ۲. مدیریت state — قرارداد، نه سلیقه

### ۲.۱ State Hoisting (بالا کشیدن state) — الگوی پایه

اصل: composable هرچه stateless‌تر، قابل‌استفاده‌مجددتر و قابل‌تست‌تر. الگوی استاندارد دو پارامتر است — مقدار پایین می‌آید، رویداد بالا می‌رود:

```kotlin
@Composable
fun NameField(name: String, onNameChange: (String) -> Unit) {
    TextField(value = name, onValueChange = onNameChange)
}
```

قواعد سینیور:

- state را در **پایین‌ترین مالک مشترکی** نگه دارید که واقعاً به هماهنگی نیاز دارد — نه بالاتر (recomposition بیهوده زیردرخت بزرگ) و نه پایین‌تر (دو نسخه ناهمگام).
- تمایز route/screen از content: composable بیرونی (route) به ViewModel وصل می‌شود و state را collect می‌کند؛ composable درونی (screen/content) فقط مقدار و callback می‌گیرد. screen خالص را می‌شود در preview و تست، بدون ViewModel رندر کرد.
- جریان داده یک‌طرفه (UDF — Unidirectional Data Flow): state پایین، event بالا. هر جا composable فرزند مستقیم state والد را mutate کرد، قرارداد شکسته است.

### ۲.۲ `remember` در برابر `rememberSaveable`

| | `remember` | `rememberSaveable` |
|---|---|---|
| بقا در recomposition | بله | بله |
| بقا در configuration change (چرخش) | خیر | بله |
| بقا در process death (مرگ پروسه توسط سیستم) | خیر | بله |
| محدودیت | هیچ | مقدار باید در Bundle جا شود |

`rememberSaveable` مقدار را در saved instance state نگه می‌دارد. برای typeهای سفارشی، `Saver` بنویسید یا کلاس را `@Parcelize` کنید؛ و دقت کنید هر چیزی را saveable نکنید — فقط state واقعی UI (متن نیمه‌تایپ‌شده فرم، تب انتخاب‌شده، وضعیت باز/بسته)؛ داده‌ای که از repository دوباره قابل بارگذاری است، جایش در ViewModel است نه در Bundle.

خطای کلاسیک: فیلد فرم با `remember` ساده — کاربر صفحه را می‌چرخاند یا اپ در پس‌زمینه کشته می‌شود و متن کاربر می‌پرد. در اپ دوزبانه‌ای مثل اپ همراه، تغییر زبان از تنظیمات سیستم هم recreation می‌آورد؛ فرم‌ها و ورودی صوتی نیمه‌کاره باید با `rememberSaveable`/ViewModel از آن عبور کنند.

### ۲.۳ Side Effectها — کار غیرخالص فقط از درِ مخصوص

composable باید خالص باشد: composition ممکن است چند بار اجرا، نیمه‌کاره رها یا موازی شود. هر کاری که «انجام دادن» است نه «توصیف کردن»، side effect (اثر جانبی) است و API مخصوص دارد:

| نیاز | API درست |
|---|---|
| اجرای تابع suspend در طول عمر composable | `LaunchedEffect(key)` |
| شروع coroutine در پاسخ به رویداد کاربر (کلیک) | `rememberCoroutineScope` |
| ثبت listener/منبع با نیاز به پاک‌سازی | `DisposableEffect(key)` + `onDispose` |
| انتشار state به کد غیرCompose بعد از هر recomposition موفق | `SideEffect` |
| ساخت state از منبع async (Flow/callback) | `produceState` |
| تبدیل state کامپوز به Flow | `snapshotFlow` |
| خواندن آخرین مقدار بدون ری‌استارت effect | `rememberUpdatedState` |

انضباط کلیدها — جایی که بیشتر باگ‌ها رخ می‌دهد:

- هر مقداری که داخل بلوک `LaunchedEffect` خوانده می‌شود یا باید key باشد (تغییرش effect را cancel و از نو شروع کند) یا با `rememberUpdatedState` پیچیده شده باشد (همیشه آخرین مقدار، بدون ری‌استارت). حالت سوم وجود ندارد؛ مقدار captureشده بدون این دو یعنی باگ کهنه‌خوانی.
- `LaunchedEffect(Unit)` یعنی «یک بار، هنگام ورود به composition» — فقط وقتی واقعاً همین را می‌خواهید؛ برای واکنش به کلیک کاربر نیست.
- نمونه canonical (استاندارد) برای رویدادهای یک‌باره UI مثل snackbar:

```kotlin
LaunchedEffect(snackbarHostState, event) {
    event?.let { snackbarHostState.showSnackbar(it.message) }
}
```

- `snapshotFlow` پل برعکس است: state کامپوز را به Flow تبدیل می‌کند تا اپراتورهای Flow روی آن کار کنند — الگوی رسمی برای گزارش‌کردن اسکرول یا صفحه‌بندی:

```kotlin
LaunchedEffect(listState) {
    snapshotFlow { listState.firstVisibleItemIndex }
        .distinctUntilChanged()
        .collect { analytics.logFirstVisible(it) }
}
```

### ۲.۴ جمع‌آوری Flow آگاه از lifecycle

`StateFlow` خودش با پس‌زمینه رفتن صفحه متوقف نمی‌شود. جمع‌آوری خام یعنی کار، مصرف باتری و شبکه برای صفحه‌ای که دیده نمی‌شود:

- در Compose: **`collectAsStateWithLifecycle()`** از artifact به نام `androidx.lifecycle:lifecycle-runtime-compose` — فقط وقتی lifecycle حداقل `STARTED` است collect می‌کند و پایین‌تر از آن upstream را متوقف می‌کند:

```kotlin
val uiState by viewModel.uiState.collectAsStateWithLifecycle()
```

- در Viewها/Fragment: همان منطق با `repeatOnLifecycle(Lifecycle.State.STARTED)` داخل `lifecycleScope` (با `viewLifecycleOwner` در Fragment).
- `collectAsState()` ساده و `launchWhenStarted` منسوخ، هر دو ضدالگو در کد سینیورند: اولی lifecycle را نمی‌فهمد، دومی coroutine را معلق می‌کند ولی منابع upstream را آزاد نمی‌کند.

قاعده بازبینی کد: در هر PR، هر `collectAsState()` بدون Lifecycle یک finding است، مگر اینکه دلیل مستند داشته باشد.

---

## ۳. Theming — Material 3 و انضباط تم

### ۳.۱ اسکلت Material 3

تم M3 سه زیرسیستم دارد: color scheme (طرح رنگ)، typography (تایپوگرافی) و shapes (شکل‌ها)، و در Compose با یک `MaterialTheme` واحد تزریق می‌شود. رنگ در M3 نقش‌محور است، نه مقدارمحور: پنج رنگ کلیدی، از هر کدام یک tonal palette (پالت تُنال — ۱۳ درجه روشنایی) ساخته می‌شود و componentها از **نقش‌ها** می‌خوانند: `primary`، `onPrimary`، `primaryContainer`، `surface`، `surfaceVariant`، `error`، `outline` و…

قانون آهنین: در کد صفحه هرگز `Color(0xFF…)` خام و هرگز حدس «این خاکستری برای پس‌زمینه خوب است» نداریم؛ فقط نقش از `MaterialTheme.colorScheme`. هر رنگ خام در صفحه یعنی یک نقطه که در تم تیره یا dynamic color خواهد شکست.

### ۳.۲ Dynamic color — و چرا در اپ همراه opt-in است

از Android 12 (API 31) سیستم می‌تواند از والپیپر کاربر یک طرح رنگ بسازد و Compose آن را با `dynamicLightColorScheme(context)` و `dynamicDarkColorScheme(context)` می‌دهد. الگوی رسمی تم:

```kotlin
val colorScheme = when {
    dynamicColorEnabled && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S ->
        if (darkTheme) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
    darkTheme -> DarkColorScheme
    else -> LightColorScheme
}
```

تصمیم محصولی مهدی برای اپ همراه — dynamic color فقط وقتی کاربر خودش فعالش کند، و پیش‌فرض خاموش با پالت برند — از نظر مهندسی قابل دفاع و حتی محتاطانه است، به سه دلیل:

1. **هویت برند**: dynamic color طرح رنگ را از کنترل شما خارج می‌کند؛ برای اپی که برند و اعتماد بصری مهم است، پالت ثابت قابل پیش‌بینی‌تر است.
2. **کنتراست تضمین‌نشده در لبه‌ها**: نقش‌های dynamic از نظر الگوریتم M3 کنتراست را رعایت می‌کنند، اما ترکیب با رنگ‌های سفارشی خودتان (وضعیت‌ها، هشدارها) می‌تواند در والپیپرهای خاص به ترکیب‌های زشت یا کم‌کنتراست برسد.
3. **سطح تست دو برابر می‌شود**: هر صفحه باید با dynamic روشن هم مثل تیره/روشن تست شود.

اگر opt-in فعال شد، انضباطش این است: انتخاب کاربر در DataStore ذخیره شود، fallback برای API < 31 طرح برند باشد، و screenshot test هر سه حالت را پوشش دهد (بخش ۴.۴).

### ۳.۳ درستی تم تیره — جایی که بیشتر اپ‌ها لو می‌روند

- تم تیره «وارونه تم روشن» نیست؛ هر دو طرح باید جدا تعریف و جدا دیده شوند. در M3 سطح‌ها در تم تیره با تُن روشن‌تر از هم جدا می‌شوند، نه سایه سنگین‌تر.
- هرگز رنگ متن/آیکون را دستی انتخاب نکنید؛ جفت هر نقش، نقش `on*` خودش است (`primary` با `onPrimary`). کنتراست جفت‌های M3 بر مبنای WCAG طراحی شده؛ به‌هم‌زدن یک طرف جفت، کنتراست را می‌شکند.
- عکس و illustration در تم تیره: یا نسخه تیره داشته باشید یا آگاهانه همان را نگه دارید — عکس روشنِ تمام‌عرض در صفحه تیره مثل فلاش است.
- status bar و navigation bar و edge-to-edge: آیکون‌های سیستمی روشن/تیره باید با طرح فعال هماهنگ شوند (`enableEdgeToEdge` و کنترلر ظاهر system bar)؛ نوار وضعیتِ ناسازگار اولین نشانه آماتور بودن تم است.
- تست اجباری: هر صفحه یک بار در تیره، با چشمی که دنبال «متن خاکستری روی خاکستری» و «border نامرئی» می‌گردد.

### ۳.۴ Design token — یک منبع حقیقت برای هر دو تم

سینیورها رنگ را در صفحه پخش نمی‌کنند؛ یک لایه token می‌سازند:

- **لایه ۱ — نقش‌های M3**: `Color.kt` شامل ثابت‌های روشن و تیره (خروجی Material Theme Builder نقطه شروع خوبی است) و `Theme.kt` شامل دو `ColorScheme` کامل.
- **لایه ۲ — tokenهای معنایی خودتان** برای چیزهایی که M3 ندارد (رنگ وضعیت موفقیت، رنگ «در حال ضبط»، رنگ هشدار باتری): یک آبجکت/CompositionLocal که برای روشن و تیره مقدار جدا دارد و صفحه فقط نام معنا را می‌خواند (`AppColors.recording`)، نه مقدار را.

```kotlin
@Immutable
data class AppColors(val recording: Color, val success: Color, val warning: Color)
val LocalAppColors = staticCompositionLocalOf<AppColors> { error("not provided") }
```

نتیجه: تعویض پالت یا افزودن تم سوم، تغییر در یک فایل است؛ و بازبین کد با یک grep برای `Color(0x` می‌تواند نقض قانون را در CI بگیرد.

---

## ۴. بین‌المللی‌سازی و RTL — بخش امضای اپ همراه

### ۴.۱ انضباط string resource — قانون صفر متن hardcode

- **هیچ متن کاربرپسندی در کد نیست.** هر متن در `strings.xml` زبان پیش‌فرض، و ترجمه در `values-fa/strings.xml`. lint به نام `HardcodedText` و بازبینی PR این را نگه می‌دارند. متنی که از resource نیامده باشد در زبان دوم انگلیسی می‌ماند — دقیقاً همان باگ «نیمی از صفحه‌ها در حالت فارسی انگلیسی‌اند» که در تست زنده اپ همراه دیده شد.
- **جمله را در کد سر هم نکنید.** ترتیب کلمات در زبان‌ها یکی نیست؛ جمله کامل با placeholder موقعیتی در resource باشد:

```xml
<string name="items_selected">%1$d items selected</string>
<!-- fa: ‎%1$d مورد انتخاب شد -->
```

- هر string یک **نام معنایی** و برای مترجم یک comment درباره بافت و سقف طول داشته باشد؛ مترجم بدون بافت، ترجمه غلطِ درست می‌دهد.
- کلیدهای همه زبان‌ها باید دقیقاً یکی باشند؛ اسکریپت مقایسه keyهای `values` و `values-fa` در CI، ارزان‌ترین تست رگرسیون ترجمه است (بخش ۴.۴).

### ۴.۲ Plurals و قالب‌بندی عدد/تاریخ/پول

- شمارش با `plurals`، هرگز با `if (count == 1)` دست‌ساز. انگلیسی دو فرم دارد (one/other)، فارسی عملاً فرم other غالب است، عربی شش فرم دارد؛ فریم‌ورک با `getQuantityString` فرم درست locale را انتخاب می‌کند:

```xml
<plurals name="message_count">
    <item quantity="one">%d message</item>
    <item quantity="other">%d messages</item>
</plurals>
```

- عدد، تاریخ و پول فقط از formatter آگاه از locale: `NumberFormat.getInstance(locale)`، `java.time` با `DateTimeFormatter.ofLocalizedDate(...)` و `ZoneId` درست. دست‌ساز نوشتن `"$day/$month"` یا چسباندن رقم لاتین/فارسی با replace، در locale دوم می‌شکند. تصمیم محصولی جدا و آگاهانه بگیرید: ارقام فارسی (۱۲۳) یا لاتین در متن فارسی؟ هر دو در دنیا هست؛ ولی **یکدست** در کل اپ و از مسیر formatter، نه سلیقه هر صفحه. برای شناسه‌ها، کدها، شماره تلفن و IBAN جهت LTR اجباری و رقم لاتین استاندارد است.
- متن دوزبانه (bidi — متن دودirecتی): وقتی داده کاربر با جهت مخالف داخل جمله می‌نشیند (نام لاتین در جمله فارسی، شماره در ابتدای جمله)، ترتیب نمایش به‌هم می‌ریزد. راه‌حل فریم‌ورک: `BidiFormatter` و unicode isolate برای مقدارهای تزریقی. این باگ در فارسی/عربی حتمی است، نه احتمالی — برای هر قالب پیامِ دارای مقدار پویا یک تست چشمی دودirecتی لازم است.

### ۴.۳ RTL — آینه‌کردن layout، نه آینه‌کردن همه‌چیز

فعال‌سازی: `android:supportsRtl="true"` در manifest. در Compose بیشتر کار خودکار است، به شرط یک انضباط: **فقط start/end، هرگز left/right** — در padding، alignment و arrangement. `Modifier.padding(start = …)` و `Arrangement.Start` با جهت layout (`LocalLayoutDirection`) خودکار آینه می‌شوند.

چه چیزهایی آینه **می‌شوند**:

- ترتیب خواندن و چیدمان کلی، drawer ناوبری، دکمه back (از `Icons.AutoMirrored` استفاده کنید؛ نسخه‌های قدیمی `Icons.Filled.ArrowBack` در RTL برنمی‌گردند)، فلش‌های جهت‌نمای حرکت در فضا (forward/next)، نوار پیشرفت و slider، ترتیب checkbox و متن.

چه چیزهایی آینه **نمی‌شوند** (استثناهای رسمی و تجربی):

- دکمه‌های پخش رسانه (play/pause به جلو/عقب زمانی اشاره دارند، نه جهت صفحه)، ساعت و جهت عقربه، لوگو و عکس، نمودارهای علمی با محور قراردادی، شماره تلفن/ایمیل/کد (همیشه LTR)، آیکون‌هایی که شیء واقعی را نشان می‌دهند (تلفن، ذره‌بینِ متنی؟ نه — ذره‌بینِ جستجو در برخی راهنماها آینه نمی‌شود چون ابزار است).

نکات ظریف سینیور:

- gesture جهت‌دار (swipe برای حذف) را بر مبنای start/end تعریف کنید، نه چپ/راست مطلق، وگرنه در فارسی کاربر برای حذف باید برعکس بکشد.
- برای یک کامپوننت خاص که نباید بچرخد، `CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr)` راه فرار موضعی است — با comment دلیل.
- انیمیشن‌های انتقالی صفحه (slide in/out) هم جهت‌حساس‌اند؛ ورودی از end و خروجی به start الگوی درست RTL است.

### ۴.۴ تست دوزبانه — چطور تیم‌های سینیور صفحه نیمه‌ترجمه را می‌گیرند

مشکل شناخته‌شده اپ همراه دقیقاً مشکل کلاسیک صنعت است: در زبان پیش‌فرض همه‌چیز درست، در زبان دوم چند صفحه/برچسب جا افتاده. دفاع چندلایه‌ای استاندارد:

1. **Pseudolocaleها (شبه‌زبان‌ها)**: اندروید دو pseudolocale آماده دارد — `en-XA` متن را با accent و حدود ۳۰٪ طول بیشتر نشان می‌دهد (متن hardcode فوراً لو می‌رود چون بدون accent می‌ماند؛ بریدگی متن هم آشکار می‌شود) و `ar-XB` جهت را RTL می‌کند بدون اینکه ترجمه عربی داشته باشید. در build دیباگ فعالشان کنید:

```kotlin
buildTypes {
    debug { pseudoLocalesEnabled = true }
}
```

2. **Screenshot test (تست اسکرین‌شات)**: از صفحه‌های کلیدی در ماتریس ثابت عکس بگیرید و در CI با مرجع مقایسه کنید — ماتریس حداقلی برای اپ همراه: {FA, EN} × {روشن، تیره} × {فونت ۱٫۰، فونت ۱٫۳}. ابزارها: Compose Preview Screenshot Testing رسمی، یا Paparazzi/Roborazzi. هر صفحه جدید بدون عکس در این ماتریس وارد release نمی‌شود.
3. **Lint و اسکریپت**: `MissingTranslation` و `HardcodedText` در CI + اسکریپت برابری keyهای زبان‌ها + grep دوره‌ای برای string لیتِرال در فایل‌های UI.
4. **چک‌لیست انسانی کوتاه قبل از release**: با زبان دوم، پنج صفحه اصلی را کامل پیمایش کنید؛ برچسب ناوبری بریده‌شده (مثل برچسب Guard که در تست زنده بریده دیده شد) فقط با چشم در زبان واقعی پیدا می‌شود.
5. **طول متن را طراحی کنید، نه اینکه تحمل کنید**: دکمه و برچسب با عرض ثابت نسازید؛ متن فارسی/آلمانی از انگلیسی بلندتر می‌شود. `en-XA` دقیقاً برای شکار همین است.

---

## ۵. Accessibility (دسترسی‌پذیری) — الزام حرفه‌ای، نه لطف

### ۵.۱ Semantics — چیزی که TalkBack می‌خواند

Compose برای هر component یک semantics tree (درخت معنا) می‌سازد و سرویس‌هایی مثل TalkBack (صفحه‌خوان گوگل) از همان می‌خوانند. componentهای Material بیشتر کار را خودکار می‌کنند؛ وظیفه شما سه جاست:

- **contentDescription** برای هر تصویر/آیکون معنادار؛ و `null` آگاهانه برای تصویر صرفاً تزئینی تا خوانده نشود.
- **ادغام معنا**: ردیف کلیک‌پذیر باید یک گره معنایی واحد باشد، نه پنج توقف جدا برای TalkBack. `Modifier.semantics(mergeDescendants = true) { }` و در کارت‌ها استفاده از `clickable` روی والد همین کار را می‌کند.
- **حذف و جایگزینی آگاهانه**: `clearAndSetSemantics` وقتی معنای پیش‌فرض گمراه‌کننده است (مثلاً ستاره‌های امتیاز که باید یک جمله «امتیاز ۴ از ۵» خوانده شوند)؛ و برای متن سفارشی: `stateDescription`، `role`، و heading مشخص‌کردن تیترها با `semantics { heading() }` تا پیمایش با سرفصل ممکن شود.

```kotlin
Icon(
    imageVector = Icons.AutoMirrored.Filled.ArrowBack,
    contentDescription = stringResource(R.string.back) // هرگز رشته خام
)
```

### ۵.۲ اندازه هدف لمسی و کنتراست

- هر عنصر تعاملی حداقل **48×48dp** هدف لمسی می‌خواهد (راهنمای رسمی)؛ آیکون می‌تواند 24dp باشد ولی ناحیه لمس نه. `IconButton` استاندارد این را خودش می‌دهد؛ آیکون خام با `clickable` دستی، مظنون همیشگی است. برای عناصر ذاتاً کوچک از `sizeIn(minWidth = 48.dp, minHeight = 48.dp)` استفاده کنید.
- کنتراست متن: حداقل 4.5:1 برای متن معمولی و 3:1 برای متن بزرگ (WCAG). جفت‌های نقش M3 این را رعایت می‌کنند — تا وقتی رنگ خام وارد نکنید (بخش ۳.۱).

### ۵.۳ مقیاس فونت — تستی که همه فراموش می‌کنند

کاربر می‌تواند فونت سیستم را تا ۱٫۳ و در دستگاه‌های جدید تا ۲٫۰ برابر کند. قانون‌ها:

- اندازه متن فقط `sp` (از تایپوگرافی M3)؛ هرگز قفل‌کردن ارتفاع کانتینر متنی با `height` ثابت — متن بزرگ در کانتینر ثابت یا بریده می‌شود یا سرریز.
- چیدمان باید با فونت ۱٫۳ بدون شکست کار کند: ردیف‌های دو ستونه ثابت به ستون واحد تبدیل شوند، دکمه‌ها wrap شوند.
- این تست در همان ماتریس screenshot test بخش ۴.۴ هست؛ دستی هم: تنظیمات سیستم → فونت بزرگ‌ترین → پنج صفحه اصلی.

### ۵.۴ پروتکل تست TalkBack

- روی دستگاه واقعی (شبیه‌ساز TalkBack پیش‌فرض ندارد؛ Android Accessibility Suite را نصب کنید)، هر فلوی اصلی را یک بار کامل فقط با swipe و double-tap انجام دهید: ترتیب توقف‌ها منطقی است؟ هر توقف برچسب دارد؟ عمل کلیک با برچسب شنیداری‌اش یکی است (`onClickLabel`)؟
- **Switch Access** را هم برای فلوی حیاتی یک بار امتحان کنید؛ کاربر حرکتی با TalkBack یکی نیست.
- برای اپ همراه یک نکته ویژه: اپ صوت‌محور است و با صدا فرمان می‌گیرد؛ تداخل خروجی TTS اپ با TalkBack (دو صدا هم‌زمان) باید آگاهانه مدیریت شود — تستش فقط روی دستگاه واقعی با TalkBack روشن ممکن است.
- ابزار خودکار مکمل: Accessibility Scanner گوگل روی صفحه‌های اصلی؛ و در تست‌های Compose، assertionهای semantics (`assertIsDisplayed` کافی نیست؛ `onNodeWithContentDescription` و بررسی `hasClickAction`).

---

## ۶. چیدمان تطبیقی — تبلت و تاشو، از اول نه از آخر

### ۶.۱ Window Size Class — تصمیم بر مبنای پنجره، نه دستگاه

بیش از ۳۰۰ میلیون دستگاه صفحه‌بزرگ اندرویدی (تبلت، تاشو، ChromeOS) در استفاده است و پنجره اپ می‌تواند با split-screen یا باز/بسته‌شدن تاشو در لحظه عوض شود. پس تصمیم layout بر مبنای کلاس اندازه **پنجره فعلی** گرفته می‌شود، نه مدل دستگاه:

| کلاس عرض | بازه | الگوی معمول |
|---|---|---|
| Compact | کمتر از 600dp | تک‌ستونه، ناوبری پایینی |
| Medium | 600 تا 840dp | ناوبری ریلی، گاهی دو پنل |
| Expanded | 840dp به بالا | چند پنل هم‌زمان (list–detail) |

در کتابخانه Compose Material 3 Adaptive:

```kotlin
val adaptiveInfo = currentWindowAdaptiveInfo()
val windowSizeClass = adaptiveInfo.windowSizeClass
```

مقدار reactive است؛ با تغییر پنجره، layout خودش عوض می‌شود — و state صفحه نباید در این گذار گم شود (دلیل دیگر برای state در ViewModel، نه در composable برگ).

### ۶.۲ ناوبری و چندپنلی تطبیقی

- **`NavigationSuiteScaffold`**: خودش بین NavigationBar (پایین، در compact)، NavigationRail (ریل کناری، در medium) و NavigationDrawer (در expanded) انتخاب می‌کند. دست‌ساز ساختن این انتخاب یعنی دوباره‌کاری و باگ.
- **`ListDetailPaneScaffold`** و **`SupportingPaneScaffold`** از همان کتابخانه: الگوی list–detail استاندارد M3 را با مدیریت back و وضعیت تاشو می‌دهند.
- **وضعیت‌های تاشو (posture)**: حالت tabletop (نیمه‌باز روی میز) و book posture از `windowAdaptiveInfo` خوانده می‌شوند؛ لولا (hinge) نباید زیر محتوای تعاملی بیفتد — محتوا را به دو طرف لولا تقسیم کنید.
- ورودی غیرلمسی را فراموش نکنید: صفحه‌بزرگ یعنی کیبورد، موس و قلم؛ focus و میانبر کیبورد در تبلت بخشی از «درست کار کردن» است.

### ۶.۳ راهبرد واقع‌بینانه برای اپ همراه

اپ همراه اول‌موبایل است و تبلت اولویت محصولی ندارد؛ ولی هزینه‌اش صفر نیست: حداقل‌ها را از اول رعایت کنید تا بدهی نسازید — سقف عرض محتوا در صفحه پهن (متن تمام‌عرض ۱۰ اینچی خوانا نیست)، `NavigationSuiteScaffold` به‌جای NavigationBar دست‌ساز، و screenshot test در یک اندازه medium. همین سه قلم، ۸۰٪ راه است؛ چندپنلی کامل وقتی بسازید که کاربر تبلتی واقعی داشته باشید (YAGNI).

---

## ۷. انیمیشن و layout سفارشی — کی از جاده اصلی خارج شویم؟

### ۷.۱ نردبان انیمیشن — از ساده به قدرتمند

| نیاز | ابزار درست |
|---|---|
| ظاهر/ناپدید شدن یک بخش | `AnimatedVisibility` |
| تعویض محتوا با گذار | `AnimatedContent` |
| انیمیشن یک مقدار به‌ازای تغییر state | `animate*AsState` (مثل `animateDpAsState`) |
| چند property هماهنگ با یک تغییر state | `updateTransition` |
| کنترل کامل: قطع، سرعت، پرش به مقدار | `Animatable` |
| حلقه بی‌نهایت (نشانگر ضبط/گوش‌دادن) | `rememberInfiniteTransition` |
| گذار مشترک بین دو صفحه | `SharedTransitionLayout` / `sharedElement` |

قواعد سینیور:

- اول پیش‌فرض‌های Material؛ انیمیشن دست‌ساز فقط جایی که معنا یا محصول می‌خواهد (دکمه اصلی، پیوستگی list→detail، بازخورد فرمان صوتی).
- animation spec آگاهانه: `spring` برای حرکت‌های فیزیکی و قابل قطع (پیش‌فرض خوب)، `tween`/`keyframes` برای زمان‌بندی دقیق. حرکت کاربرمحور باید با لمس قابل قطع باشد؛ انیمیشن غیرقابل‌قطع روی gesture، حس کندی می‌سازد.
- قانون فازها (بخش ۱.۶) اینجا حیاتی است: مقدار انیمیشن را در `graphicsLayer { }` یا `offset { }` lambda بخوانید تا در هر فریم فقط draw/layout اجرا شود، نه composition. انیمیشنی که در هر فریم recompose کند، خودش jank تولید می‌کند.
- مدت و easing از سیستم طراحی M3 بگیرید، نه سلیقه هر صفحه؛ و تنظیم «حذف انیمیشن» سیستم (animator duration scale = 0) را محترم بشمارید — کاربر دسترسی‌پذیری آن را خاموش کرده است.

### ۷.۲ کی Canvas و modifier سفارشی؟

ترتیب تصمیم:

1. component آماده Material یا ترکیب ساده modifierها کافی است؟ → همان. (۸۰٪ موارد)
2. شکل/نقاشی دوبعدی سفارشی لازم است (نمودار، موج صدا، گیج، مسیر)؟ → **Canvas / DrawScope** با `Modifier.drawBehind` یا `drawWithContent`. برای اپ همراه، ویژوالایزر موج صدای فرمان صوتی نمونه مشروع همین است.
3. رسم تکراری گران است و بخشی ثابت می‌ماند؟ → `drawWithCache` برای کش‌کردن brush/path/shader ساخته‌شده؛ بدون کش واقعی، lambda اضافه فقط سربار است.
4. چیدمانی لازم است که Row/Column/Box نمی‌دهند (اندازه فرزند به فرزند دیگر وابسته است، چیدمان دایره‌ای، overlap محاسباتی)؟ → **custom `Layout`** یا `SubcomposeLayout` (وقتی محتوا باید اول compose شود تا اندازه‌اش معلوم شود). این ابزار قدرتمند و گران است؛ ورود به آن نیازمند تست اندازه‌گیری جدا.
5. modifier رفتاری قابل‌استفاده‌مجدد با state داخلی؟ → `Modifier.Node` مدرن؛ `Modifier.composed` قدیمی دیگر انتخاب اول نیست (در هر recomposition دوباره ساخته می‌شود و هزینه دارد).

دو هشدار: `graphicsLayer` برای هر آیتم لیست بزرگ، حافظه بافر می‌خورد؛ و هر رسم سفارشی یعنی از دست دادن semantics رایگان — برای Canvas تعاملی باید خودتان semantics و contentDescription بسازید، وگرنه برای TalkBack نامرئی است.

---

## ۸. چک‌لیست سینیور این مرحله (قابل استفاده در بازبینی کد)

**عملکرد**
- [ ] گزارش کامپایلر بررسی شد؛ composable جدید non-skippable بدون دلیل نداریم
- [ ] state پُرتغییر در پایین‌ترین نقطه و دیرترین فاز خوانده می‌شود (lambda modifier)
- [ ] همه lazy listها key پایدار و (در صورت ناهمگنی) contentType دارند
- [ ] محاسبه سنگین داخل composition یا items نیست
- [ ] Baseline Profile برای مسیرهای حیاتی به‌روز و در release هست؛ قضاوت فقط با build release

**state**
- [ ] screenها stateless و hoistشده‌اند؛ route به ViewModel وصل است، content نه
- [ ] state فرم و UI ماندگار با `rememberSaveable`/ViewModel است، نه `remember` ساده
- [ ] هر effect کلید درست دارد؛ مقدار غیرکلیدی با `rememberUpdatedState` است
- [ ] همه collectها `collectAsStateWithLifecycle`/`repeatOnLifecycle` هستند

**تم و دوزبانه**
- [ ] هیچ `Color(0x…)` و هیچ متن hardcode در UI نیست (grep تمیز)
- [ ] هر صفحه در تیره + روشن + (در صورت فعال بودن) dynamic color دیده شده
- [ ] keyهای `values-fa` با `values` برابرند؛ plurals و formatter locale استفاده شده
- [ ] ماتریس screenshot test: ‏{FA, EN} × {روشن، تیره} × فونت {۱٫۰، ۱٫۳} سبز است
- [ ] یک دور کامل با `en-XA` و `ar-XB` و یک دور با زبان فارسی واقعی انجام شده

**دسترسی‌پذیری و تطبیق**
- [ ] همه آیکون‌های معنادار contentDescription دارند؛ هدف لمسی همه تعامل‌ها ≥ 48dp است
- [ ] فلوی اصلی یک بار کامل با TalkBack روی دستگاه واقعی طی شده
- [ ] صفحه‌ها در فونت ۱٫۳ و در اندازه medium (تبلت/پنجره پهن) بدون شکست دیده شده‌اند

---

## منابع

**رسمی — developer.android.com و Material Design:**

1. Stability in Compose — https://developer.android.com/develop/ui/compose/performance/stability
2. Fix stability issues — https://developer.android.com/develop/ui/compose/performance/stability/fix
3. Strong skipping mode — https://developer.android.com/develop/ui/compose/performance/stability/strongskipping
4. Compose performance best practices — https://developer.android.com/develop/ui/compose/performance/bestpractices
5. Practical performance problem solving in Jetpack Compose (codelab) — https://developer.android.com/codelabs/jetpack-compose-performance
6. Side-effects in Compose — https://developer.android.com/develop/ui/compose/side-effects
7. Material Design 3 in Compose — https://developer.android.com/develop/ui/compose/designsystems/material3
8. Baseline Profiles overview — https://developer.android.com/topic/performance/baselineprofiles/overview
9. Support different languages and cultures (شامل RTL و bidi) — https://developer.android.com/training/basics/supporting-devices/languages
10. Localize the UI with Translations Editor (شامل refactor و تست RTL) — https://developer.android.com/studio/views/translations-editor-views
11. Accessibility in Jetpack Compose (codelab) — https://developer.android.com/codelabs/jetpack-compose-accessibility
12. Get started with adaptive apps (window size classes, Material 3 Adaptive) — https://developer.android.com/develop/ui/compose/layouts/adaptive/get-started-with-adaptive-apps

**مهندسی معتبر — منابع درجه دوم:**

13. Kotlin Flow and StateFlow: lifecycle-aware state exposure (الگوهای `collectAsStateWithLifecycle` و `repeatOnLifecycle`) — https://staging.agenticdevelopercookbook.com/guidelines/implementing/concurrency/kotlin-flow-stateflow
14. Jetpack Compose side effects — decision guide (جدول انتخاب effect و انضباط کلیدها) — https://staging.agenticdevelopercookbook.com/guidelines/implementing/ui/compose-side-effects
15. Localization and RTL Support on Android, Done Right (Michael Samuel Naeem) — https://blog.michaelsam94.com/android-localization-rtl-support/
16. The Ultimate Guide to Android Localization (Phrase — pseudolocaleها در عمل) — https://phrase.com/blog/posts/best-practices-for-android-localization-revisited-and-expanded/
17. Design a pixel perfect Android app with screenshot testing (Sergio Sastre — تست پارامتری چندپیکربندی) — https://sergiosastre.hashnode.dev/design-a-pixel-perfect-android-app-with-screenshot-testing
18. Stop Animating Modifiers Like This in Jetpack Compose (سه فاز و خواندن معوق state) — https://dev.to/yadnyesh_rana/stop-animating-modifiers-like-this-in-jetpack-compose-2jk3
19. Compose animations performance skill (graphicsLayer lambda در برابر خواندن در composition) — https://github.com/santimattius/performance-compose-skills/blob/HEAD/skills/compose-animations/SKILL.md
20. Compose modifier system skill (نقشه هزینه فازها و ابزارهای پروفایل) — https://github.com/santimattius/performance-compose-skills/blob/HEAD/skills/compose-modifier-system/SKILL.md

---

*پایان مرحله ۳ — مرحله بعد: تست، دیباگ و انتشار در سطح سینیور.*

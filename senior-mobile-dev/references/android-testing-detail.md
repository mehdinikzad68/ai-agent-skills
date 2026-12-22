# جزئیات آزمون — مکانیک آزمون واحد، ممیزی Compose، ساخت Gradle، Navigation 3

> وضعیت: مرجع تازه در `senior-mobile-dev` نسخه 1.1 (2026-12-18). لایه دامنه روی `governed-vibe-coding` است و هیچ قاعده حکمرانی را تغییر نمی‌دهد.
> منبع: `lennonpetrick/android-engineering-skills` (`android-testing`، SHA سرشاخه `6888dbea`، 2026-12-17)؛ `new-silvermoon/awesome-android-agent-skills` (`compose-performance-audit`، `gradle-build-performance`، `compose-navigation`، SHA سرشاخه `82900eac`، 2026-07-27). حکم‌ها در `~/workspace/your_files/android-skills-deep-review-2026-12-18/comparison.md` §3.3 و §3.4 آمده است.

## مکانیک آزمون واحد

- نام‌گذاری آزمون: نام backtick به‌صورت «وقتی … آنگاه …»؛ موضوع آزمون همیشه `sut`؛ ساختار چهاربلوکی (ساخت، stub، اجرا، assert) با متغیرهای `expected` و `actual`؛ آزمون کامل نتیجه به‌جای assert جزئی.
- Flow با Turbine (`awaitItem`، `awaitComplete`، `awaitError`، `expectNoEvents`) در `runTest`؛ آزمون پارامتری با `@ParameterizedTest` و `@MethodSource`.
- **جایگزینی پیش‌فرض:** پیش‌فرض Mock با Fake نخست (§6 مهارت موجود) جایگزین می‌شود؛ `uiEvents` به‌عنوان هدف آزمون حذف می‌شود (پیامد تعارض رویداد یک‌باره در `comparison.md` §4.1).

## گردش‌کار ممیزی Compose

- گردش‌کار: بازبینی کد → پروفایل → تشخیص → اصلاح → راستی‌آزمایی.
- فهرست بوهای کد: capture ناپایدار lambda، مرتب‌سازی در composition، کلید مبتنی بر شاخص، خواندن وضعیت در فاز نادرست.
- **درمان پیش‌فرض `@Immutable` و `ImmutableList` حذف شده است** و قاعده اندازه‌گیری نخست (§5) جای آن است: هرگز کلاس‌ها را کورکورانه `@Immutable` نکنید یا `List` را به `ImmutableList` نبرید؛ نخست با گزارش‌های کامپایلر و Layout Inspector اندازه‌گیری کنید.

## گردش‌کار ساخت Gradle

- گردش‌کار: خط مبنا → build scan → شناسایی فاز → یک بهینه‌سازی → اندازه‌گیری دوباره → راستی‌آزمایی.
- پین‌های نسخه در منبع (Hilt ‏2.51.1 و Develocity ‏3.17) «تأییدنشده با BOM» هستند و پیش از استفاده تازه شوند؛ توصیه `includeBuild` برای ماژول‌های محلی حذف شود.
- قانون Strong Skipping برای کالکشن‌ها: هرگز `@Stable` یا `@Immutable` یا `ImmutableList` به مدل کالکشن اضافه نشود (برابری `O(N)` بر پرش با برابری نمونه `O(1)` غلبه می‌کند)؛ حذف فقط در چیدمان‌های lazy با مجموعه‌داده بزرگ و با قاعده محدود.

## Navigation 3 — فقط به‌عنوان آینده

- کلیدهای سریال‌پذیر، `NavDisplay`، دکوراتور entry، چیدمان تطبیقی، پیوند عمیق، بازیابی با `navBackStackSaver()`؛ شناسه عبور داده شود، نه شیء؛ API های Navigation Compose و Navigation 3 مخلوط نشوند.
- **وضعیت نسخه — تأییدنشده با BOM:** در BOM لومی Navigation Compose ‏2.8.9 است و Navigation 3 نیست. پین‌های دوران آلفا در منابع متفاوت‌اند: new-silvermoon ‏`navigation3 1.0.0-alpha08` و vennamprasad ‏`navigation3-runtime:1.3.0-alpha06`؛ هر دو پیش‌انتشارند و پیش از هر استفاده تازه شوند. Navigation 3 در این نسخه فقط به‌عنوان آینده ثبت شده است، نه قاعده کنونی.

## دلتای Compose 1.13 — فقط پس از ارتقای BOM

- در Compose ‏1.13+، برای شرایط ساده `computedStateOf` به‌جای `derivedStateOf` به کار رود (بی‌اعتبارسازی سریع)؛ `derivedStateOf` برای محاسبه سنگین یا چندخواندنی نگه داشته شود.
- **وضعیت نسخه — تأییدنشده با BOM کنونی:** BOM لومی ‏2024.09.00 است و Compose 1.13 در آن نیست؛ `computedStateOf` فقط «پس از ارتقای BOM به Compose 1.13» معتبر است، نه قاعده کنونی. وجود `computedStateOf` در مهارت منبع گوگل (`jetpack-compose-performance`، خط 60) در کلون تأیید شد، اما نسخه Compose در BOM کنونی آن را پوشش نمی‌دهد.

## تعارض‌های حل‌شده در این مرجع

- رویداد یک‌باره به‌صورت وضعیت مدل می‌شود، نه با `SharedFlow`؛ `uiEvents` به‌عنوان هدف آزمون حذف می‌شود.
- `@Immutable` و `ImmutableList` پیش‌فرض حذف شد؛ قاعده اندازه‌گیری نخست (§5) برنده است.
- لایه دامنه اختیاری می‌ماند؛ آزمون سه‌پرسشی در `references/architecture-data.md` بر نسخه همیشه‌روشن دامنه برتری دارد.
- Fake نخست بر Mock برتری دارد؛ Mock کم و Spy عملاً هرگز.

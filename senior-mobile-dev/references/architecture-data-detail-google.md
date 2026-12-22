# جزئیات: توصیه‌های درجه‌بندی‌شده گوگل و محدودیت‌های راهنما

> مکمل `architecture-data.md` — فقط وقتی باز شود که درجه دقیق یک توصیه یا نام‌گذاری رسمی لازم است. مبنا: راهنمای رسمی گوگل (Guide to app architecture)، مطالعه ۲۰۲۶-۱۱-۲۱.

## توصیه‌های رسمی با درجه الزام

| توصیه | درجه رسمی |
|---|---|
| لایه داده مشخص با repository — حتی اگر repository فقط یک data source دارد | Strongly recommended |
| لایه UI مشخص؛ Compose ابزار توصیه‌شده | Strongly recommended |
| UI هرگز مستقیم با data source حرف نزند؛ فقط از repository | Strongly recommended |
| ارتباط بین لایه‌ها با coroutines و Flow | Strongly recommended |
| UDF در لایه UI: ViewModel با الگوی observer state بیرون می‌دهد و action را با فراخوانی متد می‌گیرد | Strongly recommended |
| جمع‌آوری state با `collectAsStateWithLifecycle` (وقتی صفحه دیده نمی‌شود، جمع‌آوری متوقف می‌شود) | Strongly recommended |
| از ViewModel به UI event نفرست؛ event را همان‌جا پردازش کن و نتیجه‌اش را به‌صورت تغییر state نشان بده | Strongly recommended |
| اپ تک‌Activity (single-activity) | Strongly recommended |
| ViewModel در سطح صفحه (screen-level)؛ برای قطعه‌های UI قابل استفاده مجدد، state holder ساده (plain class) نه ViewModel | Strongly recommended |
| در ViewModel هیچ ارجاعی به Activity/Context/Resources نگه ندار؛ `AndroidViewModel` استفاده نکن | Strongly recommended / Recommended |
| یک property واحد به نام `uiState` از نوع StateFlow؛ ساخته‌شده با `stateIn` و سیاست `WhileSubscribed(5000)` | Recommended |
| Dependency Injection با اولویت constructor injection؛ Hilt وقتی پروژه پیچیده است (چند صفحه، WorkManager، ViewModel اسکوپ‌شده به navigation) | Strongly recommended / Recommended |
| domain layer با use case | Recommended فقط در اپ‌های بزرگ |
| برای هر لایه model جدا، در اپ‌های پیچیده | Recommended |
| تست: fake را به mock ترجیح بده؛ unit test برای ViewModel و repository؛ تست StateFlow با assert روی `value` | Strongly recommended |

درجه‌بندی خودش درس سینیوری است: نشان می‌دهد چه چیزی قانون است و چه چیزی قضاوت.

## نام‌گذاری‌های رسمی

جریان داده `getXStream()`، پیاده‌سازی پیش‌فرض interface با پیشوند `Default` (مثل `DefaultNewsRepository`)، پیاده‌سازی fake با پیشوند `Fake`، و برای حالت‌های خاص نام معنادار (مثل `OfflineFirstNewsRepository`).

## محدودیت‌های راهنمای رسمی — جایی که قضاوت سینیور شروع می‌شود

1. **راهنما برای اپ «معمولی داده‌محور» نوشته شده است.** اپ‌هایی با state تعاملی پیچیده (ویرایشگر، بازی، agent صوتی با مکالمه زنده)، real-time (بلادرنگ) یا سخت‌افزارمحور، جاهایی دارند که الگوی پیش‌فرض جواب نمی‌دهد و باید آگاهانه از آن فاصله گرفت — نه از روی ناآگاهی.
2. **حرفی از مقیاس تیم و build نمی‌زند** جز در راهنمای modularization جدا. تصمیم‌های ماژول‌بندی، convention plugin و مدیریت build در عمل نیمی از معماری اپ بزرگ‌اند.
3. **خطایابی و observability (مشاهده‌پذیری — لاگ، متریک، ردیابی) تقریباً غایب است.** در production، معماری بدون استراتژی لاگ و crash reporting ناقص است، هرچقدر هم لایه‌بندی‌اش تمیز باشد.
4. **خود گوگل هم آن را «guidance, not law» می‌داند** و درجه‌بندی توصیه‌ها دقیقاً برای همین است. سینیور کسی است که می‌داند کدام Strongly recommended را در پروژه خودش نقض می‌کند و چرا — و آن را مستند می‌کند.

## الگوی رسمی `userMessage`

برای پیام یک‌بارمصرف، به‌جای Channel یا SharedFlow، نتیجه را در state نگه دار و بعد از مصرف پاکش کن — کد کامل:

```kotlin
data class UiState(
    val items: List<Item> = emptyList(),
    val userMessage: String? = null,   // پیام آماده نمایش؛ null یعنی هیچ
)

// در ViewModel، بعد از عمل:
_uiState.update { it.copy(userMessage = "ذخیره شد") }

// در UI:
LaunchedEffect(uiState.userMessage) {
    uiState.userMessage?.let {
        snackbarHostState.showSnackbar(it)
        viewModel.userMessageShown()   // ← پاک کردن از state
    }
}
```

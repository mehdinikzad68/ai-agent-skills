# جزئیات: لایه داده — Room، DataStore، Retrofit/OkHttp

> مکمل `architecture-data.md` — فقط وقتی باز شود که migration، مقایسه DataStore یا جزئیات شبکه لازم است. مبنا: مستندات رسمی گوگل و Now in Android، مطالعه ۲۰۲۶-۱۱-۲۱.

## Room: migration و تست

- `exportSchema = true` را از روز اول روشن کن و فایل‌های اسکیما را در git نگه دار؛ بدون آن‌ها تست migration ممکن نیست.
- هر تغییر اسکیما = بالا بردن version + نوشتن migration. برای تغییرات ساده (ستون nullable تازه، جدول تازه) `@AutoMigration` کافی است؛ برای تغییر نام ستون یا جابه‌جایی داده، migration دستی با SQL صریح بنویس و در صورت نیاز `@RenameColumn` و دوستانش را به auto بده.
- **`fallbackToDestructiveMigration` در production ممنوع است** مگر داده واقعاً کشِ دورریختنی باشد — و آن را هم باید تصمیم محصول باشد، نه تنبلی توسعه. کاربر داده‌اش را از دست می‌دهد و تو هرگز نمی‌فهمی.
- **تست migration بنویس**: با `MigrationTestHelper` دیتابیس را در نسخه قدیم بساز، داده نمونه بگذار، migration را اجرا کن و هم اسکیما و هم بقای داده را assert کن. migration تست‌نشده یعنی قمار روی داده همه کاربران در آپدیت بعدی.
- تست DAO و repository با دیتابیس in-memory (`Room.inMemoryDatabaseBuilder`) روی instrumented test، یا fake کردن DAO در تست JVM.
- کوئری‌ها Flow برگردانند تا دیتابیس خودش منبع reactive شود؛ تراکنش برای عملیات چندمرحله‌ای با `@Transaction` یا `withTransaction`؛ رابطه‌ها با `@Relation` و کلاس‌های تو در تو مدل می‌شوند؛ از ذخیره لیست در یک ستون متنی (مگر آگاهانه و با TypeConverter مستند) پرهیز کن؛ ایندکس روی ستون‌هایی که فیلتر و join می‌خورند.

## مدل‌ها: برای هر لایه یکی؟

**DTO شبکه** آینه قرارداد سرور است — با فیلدهای اضافه و نام‌های سروری. **Entity دیتابیس** آینه جدول است — با کلید و ایندکس و رابطه. **مدل domain/UI** فقط آنچه اپ لازم دارد، با typeهای تمیز Kotlin.

## DataStore در برابر SharedPreferences

SharedPreferences سه مشکل ساختاری دارد: خواندنش روی main thread می‌تواند I/O همزمان انجام دهد و ANR بسازد، خطا را signal نمی‌کند (نمی‌فهمی نوشتن موفق بود یا نه)، و type safety ندارد. توصیه رسمی گوگل صریح است: **برای کد جدید DataStore**. SharedPreferences فقط برای کد legacy است.

| | Preferences DataStore | Proto DataStore |
|---|---|---|
| شکل داده | key-value (مثل SharedPreferences) | شیء typed با اسکیمای Protobuf |
| type safety | کلیدها typed اند ولی ساختار کلی نه | کامل — فیلد اشتباه = خطای کامپایل |
| هزینه راه‌اندازی | کم | تعریف `.proto` و Serializer |
| مصرف درست | چند تنظیم ساده (تم، زبان، پرچم‌ها) | سند تنظیمات ساخت‌یافته و در حال رشد |

ویژگی‌های مشترک هر دو: کاملاً asynchronous و مبتنی بر coroutines/Flow (خواندن `Flow<T>`، نوشتن `suspend` و transactional — یا همه تغییر اعمال می‌شود یا هیچ)؛ خطای I/O به‌صورت exception قابل گرفتن می‌رسد، نه سکوت. DataStore را با `runBlocking` در شروع اپ نخوان — ضدالگوی رایج که startup را کند و گاهی deadlock می‌کند؛ state را با مقدار پیش‌فرض و حالت loading مدل کن، یا اولین مقدار را در مسیر درست lifecycle جمع کن. DataStore دیتابیس نیست: داده رابطه‌ای، کوئری، یا حجم بالا جایش Room است؛ برای یک boolean ساده Room راه انداختن مالیات است. معیار انتخاب «شکل داده» است، نه عادت. توکن‌های حساس را هم خام در DataStore نگذار؛ یا از رمزنگاری با کلید Android Keystore استفاده کن یا دست‌کم بدان چه ریسکی پذیرفته‌ای.

## Retrofit و OkHttp

Retrofit روی OkHttp سوار است. Retrofit قرارداد API را به interface تایپ‌دار تبدیل می‌کند؛ OkHttp موتور واقعی HTTP است — connection pool، کش، interceptorها و retry مال اوست.

1. **یک `OkHttpClient` واحد برای کل اپ** (Singleton). pool اتصال و thread pool و کش به ازای هر نمونه ساخته می‌شوند؛ ساختن client در هر repository یعنی هدر دادن همه این‌ها.
2. متدهای Retrofit را `suspend` تعریف کن و DTO برگردان. `Response<T>` را فقط وقتی بگیر که واقعاً به status code یا header نیاز داری؛ در غیر این صورت بگذار خطای HTTP به‌صورت `HttpException` پرتاب شود و در مرز data source گرفته شود.
3. **Interceptorها و ترتیبشان**:
   - **Application interceptor**: روی درخواست منطقی کار می‌کند — افزودن هدر Authorization، هدرهای ثابت، امضای درخواست.
   - **Network interceptor**: روی هر تلاش واقعی شبکه (از جمله redirect و retry) اجرا می‌شود — اندازه‌گیری زمان واقعی، دست‌کاری Cache-Control.
   - `HttpLoggingInterceptor` فقط در build دیباگ و با level کنترل‌شده؛ در release هرگز BODY را log نکن — توکن و داده کاربر در لاگ یعنی نشت امنیتی.
4. **تازه‌سازی توکن (401) جای درستش `Authenticator` است**، نه interceptor و نه تکرار دستی در هر repository. Authenticator وقتی پاسخ 401 آمد صدا زده می‌شود؛ آنجا refresh را (با قفل، تا ده درخواست هم‌زمان ده refresh نزنند) انجام بده و درخواست را یک بار تکرار کن. حلقه بی‌نهایت refresh را با شمارنده یا مقایسه توکن قدیم/جدید ببند.
5. **Timeoutها را آگاهانه تنظیم کن** — پیش‌فرض OkHttp ‏۱۰ ثانیه برای connect/read/write است؛ برای آپلود فایل یا شبکه ضعیف موبایل ممکن است کم باشد، برای API تعاملی زیاد. عدد پیش‌فرض بدون فکر، تصمیم نیست.
6. **Certificate Pinning** برای APIهای حساس جلوی MITM را می‌گیرد، ولی هزینه نگهداری دارد (چرخش گواهی سرور = آپدیت اجباری اپ). فقط جایی فعالش کن که تهدید واقعی است.

**کش HTTP**: OkHttp کش دیسکی داخلی دارد که به هدرهای `Cache-Control` سرور احترام می‌گذارد. Cache را با سقف مشخص (مثلاً ۱۰MB) در `cacheDir` بساز. برای پشتیبانی آفلاین از داده کش‌شده: با network interceptor هدر پاسخ را بازنویسی کن (`max-age` کوتاه برای آنلاین) و با application interceptor هنگام آفلاین بودن، درخواست را به `only-if-cached` با `max-stale` مجاز تبدیل کن. این کش HTTP مکمل offline-first واقعی (Room) است، نه جایگزینش — برای داده‌ای که UI باید همیشه از یک SSOT بخواند، Room برنده است.

## مدل‌سازی خطا

قانون مرزی — exception فقط داخل data layer زندگی می‌کند. `HttpException` و `SQLException` نباید از مرز repository بیرون بزنند.

```kotlin
sealed interface DataError {
    data object Network : DataError            // IOException: قطع، timeout، DNS
    data class Http(val code: Int) : DataError // HttpException
    data object Serialization : DataError      // بدنه نامعتبر
    data class Unknown(val cause: Throwable) : DataError
}

// در مرز data source / repository:
suspend fun fetchItems(): Result<List<Item>, DataError> = try {
    Success(api.getItems().map { it.toDomain() })
} catch (e: IOException)        { Error(DataError.Network) }
  catch (e: HttpException)      { Error(DataError.Http(e.code())) }
  catch (e: SerializationException) { Error(DataError.Serialization) }
```

از `kotlin.Result` استاندارد هم می‌شود استفاده کرد، ولی Result تایپ‌دار خودت (مثل الگوی بالا با کتابخانه‌هایی مثل Arrow یا پیاده‌سازی دستی sealed) خطا را بخشی از قرارداد می‌کند و UI را مجبور می‌کند همه حالت‌ها را handle کند. **CancellationException را هرگز catch و ترجمه نکن** — باید رد شود تا structured concurrency درست کار کند.

# جزئیات: Hilt — سلسله‌مراتب Component، Scopeها و تست

> مکمل `architecture-data.md` — فقط وقتی باز شود که scope یا جایگزینی تست در Hilt لازم است. مبنا: مستندات رسمی Hilt / راهنمای معماری گوگل، مطالعه ۲۰۲۶-۱۱-۲۱.

Hilt لایه استاندارد گوگل روی Dagger است و componentهای از پیش تعریف‌شده مطابق چرخه حیات اندروید می‌دهد.

## Component و Scope

هر binding در یک component زندگی می‌کند و scope (قلمرو عمر) مشخص می‌کند در طول عمر آن component چند نمونه ساخته می‌شود. binding فرزند به bindingهای والد دسترسی دارد، برعکسش نه — و scope یک binding باید با component محل نصبش جور باشد.

| Component | Scope | عمر | مصرف معمول |
|---|---|---|---|
| `SingletonComponent` | `@Singleton` | از ساخت Application تا مرگ پروسه | دیتابیس Room، کلاینت شبکه، repositoryهای سراسری، DataStore |
| `ActivityRetainedComponent` | `@ActivityRetainedScoped` | از اولین ساخت Activity تا نابودی نهایی؛ از چرخش صفحه جان می‌برد | وابستگی مشترک بین ViewModelهای یک Activity |
| `ViewModelComponent` | `@ViewModelScoped` | از ساخت ViewModel تا `onCleared` | وابستگی مخصوص یک صفحه که بین چند نمونه نباید مشترک باشد |
| `ActivityComponent` | `@ActivityScoped` | یک نمونه Activity | به‌ندرت؛ وابسته به خود Activity |
| `FragmentComponent` | `@FragmentScoped` | از attach تا نابودی Fragment | در اپ‌های Fragmentمحور قدیمی‌تر |
| `ServiceComponent` | `@ServiceScoped` | عمر Service | منابع مخصوص سرویس پس‌زمینه |

## سه ابزار binding

- `@Inject constructor` — برای کلاس‌های خودت؛ پیش‌فرض و بهترین انتخاب.
- `@Binds` — در ماژول abstract، interface را به پیاده‌سازی‌اش وصل می‌کند؛ بدون بدنه و ارزان‌ترین. وقتی هر دو ممکن است، `@Binds` بر `@Provides` ترجیح دارد.
- `@Provides` — برای چیزهایی که سازنده‌شان دست تو نیست (ساختن `OkHttpClient`، `RoomDatabase`، کلاس کتابخانه‌ای).

## تست با Hilt

- در تست‌های JVM معمولی، **اصلاً Hilt را وارد نکن**: کلاس‌ها را با fakeها مستقیم بساز. DI خوب یعنی بیشتر تست‌ها به container نیاز ندارند.
- در تست‌های instrumented که واقعاً گراف لازم است:
  - `HiltAndroidRule` و `HiltAndroidTest` برای راه‌اندازی گراف تست.
  - `@TestInstallIn` — ماژول تست که جای ماژول production می‌نشیند (روش تمیز و توصیه‌شده برای جایگزینی کل یک ماژول، مثلاً ماژول شبکه با نسخه fake).
  - `@UninstallModules` + نصب ماژول جایگزین داخل خود تست — برای جایگزینی موردی.
  - `@BindValue` — جایگزین کردن یک فیلد تست با یک binding مشخص، سریع‌ترین راه برای یک fake تکی.
- قاعده سینیور: اگر تست تو برای اجرا شدن به Hilt نیاز دارد، اول بپرس آیا طراحی کلاس‌ها زیادی به container گره خورده است. container باید در لبه سیستم باشد، نه در قلب منطق.

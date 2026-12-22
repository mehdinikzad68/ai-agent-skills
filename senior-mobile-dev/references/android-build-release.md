# ساخت و انتشار اندروید — مهاجرت AGP، ممیزی R8، فهرست انتشار، Macrobenchmark

> وضعیت: مرجع تازه در `senior-mobile-dev` نسخه 1.1 (2026-12-18). لایه دامنه روی `governed-vibe-coding` است و هیچ قاعده حکمرانی را تغییر نمی‌دهد.
> منبع: گوگل `android/skills` (`agp-9-upgrade`، `r8-analyzer`، SHA سرشاخه `8e780adf`، 2026-12-17)؛ `vennamprasad/Awesome-Android-AI-Agent-Skills` (`android-release-readiness`، `android-macrobenchmark`، SHA سرشاخه `86c8fd3c`، 2026-12-10). حکم‌ها در `~/workspace/your_files/android-skills-deep-review-2026-12-18/comparison.md` §3 آمده است.

## راستی‌آزمایی نسخه‌ها با BOM (2026-12-18)

وضعیت کنونی، خوانده‌شده از `~/workspace/lumi-publish-vm/source-repo/gradle/libs.versions.toml` (کپی یکسان در `~/workspace/companion-build/libs.versions.toml` — با `diff` تأیید شد):

- لومی: AGP ‏9.1.1، Kotlin ‏2.2.10، Compose BOM ‏2024.09.00، KSP ‏2.3.5، Navigation Compose ‏2.8.9، Room ‏2.7.0، CameraX ‏1.5.0.
- در BOM لومی هیچ Health Connect، Navigation 3، Media3 یا Macrobenchmark نیست.
- SHA2 (از حافظه، 2026-12-18 — با BOM زنده در این بررسی سنجیده نشد): Gradle ‏9.0.0، AGP ‏8.7.3، Kotlin ‏2.0.21، ‏compileSdk/target 36.

نتیجه:

- **AGP ‏≥ 9.3.3 یک «هدف مهاجرت» است، نه وضعیت کنونی** (لومی 9.1.1، SHA ‏8.7.3). مسیر A در `r8-analyzer` فقط پس از رسیدن به AGP ‏≥ 9.3.3 قابل استفاده است.
- **هشدار راستی‌آزمایی:** در کلون گوگل، آستانه مسیر A در `r8-analyzer` برابر AGP ‏≥ 9.3.0 ثبت شده است، نه 9.3.3؛ عدد 9.3.3 (و ادعای اصلاح اشکال DSL ‏`optimization {}` در 9.3.0) از پیش‌نویس آمده و با کلون تأیید نشده است. پیش از هر استفاده، عدد 9.3.3 با مستند رسمی AGP سنجیده شود.

## مهاجرت AGP

- مهاجرت AGP با Upgrade Assistant در Android Studio آغاز می‌شود؛ اگر نسخه AGP کمتر از 9 است، پیش از هر دست‌کاری از کاربر خواسته شود Assistant را اجرا کند.
- هدف: AGP ‏≥ 9.3.3 (نه 9.0) — هدف مهاجرت، نه وضعیت کنونی.
- KSP ‏≥ 2.3.6 و Hilt ‏≥ 2.59.2 در منبع گوگل آمده‌اند؛ هر دو «تأییدنشده با BOM» هستند (BOM لومی KSP ‏2.3.5 دارد و Hilt در BOM نیست) و پیش از استفاده سنجیده شوند.
- `kapt` به KSP مهاجرت می‌کند؛ پرچم‌های منسوخ `gradle.properties` حذف می‌شوند.

## ممیزی R8 (فقط‌خواندنی)

- ممیزی keep-rule های R8 فقط‌خواندنی است؛ فقط پیشنهاد می‌دهد و فایل پروژه را تغییر نمی‌دهد.
- مسیر A روی AGP ‏≥ 9.3.3 با اسکریپت‌های پایتون مهارت؛ مسیر B فقط با پین موقت R8 و بازگشت پس از تولید گزارش.
- **حل تعارض پایتون:** اسکریپت پایتون فقط برای اسکریپت‌های `r8-analyzer` مجاز است؛ برای مهاجرت AGP اسکریپت پایتون تازه نوشته نمی‌شود. (منبع تعارض: `agp-9-upgrade` خط 87 «هرگز اسکریپت پایتون ننویسید یا اجرا نکنید» در برابر الزام پایتون و `protobuf >= 6.33.4` در `r8-analyzer` خطوط 44 تا 51 — هر دو با `grep` در کلون تأیید شدند.)

## فهرست انتشار

- `versionCode` در هر بارگذاری افزایش می‌یابد؛ `apksigner verify --print-certs`؛ آزمون دود R8 در نسخه انتشار؛ توقف انتشار بازگشت نیست و اصلاح با `versionCode` بالاتر انجام می‌شود.
- **اعداد سنجاق‌شده تیم (برتری با مهارت موجود):** هدف API 36 از 31 اوت 2026 اجباری است؛ crash ‏≤ 1.09٪ و ANR ‏≤ 0.47٪؛ شروع سرد در ۵ ثانیه پرچم می‌خورد.

## Macrobenchmark و Baseline Profile

- Macrobenchmark در ماژول جداگانه `com.android.test`، روی ساخت شبه‌انتشار غیراشکال‌زدایی، با مقایسه میانه با و بدون Baseline Profile.
- هرگز روی ساخت اشکال‌زدایی پروفایل گرفته نشود؛ R8 روشن بماند؛ Baseline Profile تولید شود.
- نمونه مولد Baseline Profile (اسکلت کد — اجرا و خروجی آن در این بررسی تأیید نشده است):

```kotlin
// baselineprofile/src/main/java/com/example/baselineprofile/BaselineProfileGenerator.kt
// اسکلت — پیش از استفاده، نام بسته و مسیر شروع با پروژه سنجیده شود.
@RunWith(AndroidJUnit4::class)
class BaselineProfileGenerator {
    @get:Rule
    val baselineProfileRule = BaselineProfileRule()

    @Test
    fun generate() {
        baselineProfileRule.collect(
            packageName = "com.example.app",
            includeInStartupProfile = true
        ) {
            pressHome()
            startActivityAndWait()
            // پیمایش مسیر شروع سرد و صفحه اصلی در اینجا می‌آید.
        }
    }
}
```

## تعارض‌های حل‌شده در این مرجع

- پایتون فقط برای اسکریپت‌های `r8-analyzer` مجاز است؛ برای مهاجرت AGP اسکریپت پایتون تازه نوشته نمی‌شود.

## موارد ردشده (وارد این مرجع نمی‌شوند)

- Cast با Media3، LLM کامل روی دستگاه (LiteRT-LM) و RAG محلی — دلیل رد در `comparison.md` §3 آمده است.

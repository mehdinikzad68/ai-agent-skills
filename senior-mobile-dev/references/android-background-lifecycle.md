# اجرای پس‌زمینه، بقای فرایند، حسگرها و Health Connect

> وضعیت: مرجع تازه در `senior-mobile-dev` نسخه 1.1 (2026-12-18). لایه دامنه روی `governed-vibe-coding` است و هیچ قاعده حکمرانی را تغییر نمی‌دهد.
> منبع: `vennamprasad/Awesome-Android-AI-Agent-Skills` (`android-background-execution`، `android-process-lifecycle`، `android-sensors`، `android-health-connect`، SHA سرشاخه `86c8fd3c`، 2026-12-10). حکم‌ها در `~/workspace/your_files/android-skills-deep-review-2026-12-18/comparison.md` §3 آمده است.

## انتخاب ابزار اجرای پس‌زمینه

- کار قابل‌تعویق با WorkManager؛ کار زنده و دیده‌شده کاربر (Live صوتی لومی) با سرویس پیش‌زمینه؛ کار فوری WorkManager سهمیه‌دار است و جایگزین سرویس پیش‌زمینه نیست.
- **حل تعارض:** جدول منبع، کار فوری WorkManager را «فوری، ادامه‌دار پس از بسته‌شدن برنامه» معرفی می‌کند؛ موضع مهارت موجود برنده می‌شود: سرویس پیش‌زمینه نخست است و کار فوری به‌عنوان جایگزین آن معرفی نمی‌شود.

## پیوست لومی — سرویس پیش‌زمینه نوع `microphone`

مهارت منبع هیچ نوعی جز `dataSync` را پوشش نمی‌دهد. این پیوست برای Live لومی نوشته شده است و در منبع نبود:

- نوع سرویس `microphone` با مجوز `FOREGROUND_SERVICE_MICROPHONE` در مانیفست اعلام می‌شود؛ سرویس با `startForeground()` و یک اعلان دیده‌شده و دلیل کاربرپسند («لومی در حال گوش دادن است») آغاز می‌شود.
- دلیل کاربرپسند پیش از درخواست مجوز نشان داده می‌شود؛ بدون مجوز میکروفون، Live آغاز نمی‌شود و این وضعیت به‌صراحت اعلام می‌شود، نه با سکوت.
- سقف ۶ ساعت در ۲۴ ساعت برای سرویس `dataSync` در هدف API ‏35+ در `Service.onTimeout` با `stopSelf()` در چند ثانیه مدیریت شود. این سقف برای نوع `microphone` در منبع ثبت نشده است و پیش از اتکا به آن، با مستند رسمی اندروید سنجیده شود.

```xml
<!-- AndroidManifest.xml — پیوست لومی، اسکلت -->
<uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
<uses-permission android:name="android.permission.FOREGROUND_SERVICE_MICROPHONE" />
<uses-permission android:name="android.permission.RECORD_AUDIO" />

<service
    android:name=".live.LumiLiveService"
    android:foregroundServiceType="microphone"
    android:exported="false" />
```

## آلارم دقیق

- `SCHEDULE_EXACT_ALARM` در API ‏31+ و `USE_EXACT_ALARM` فقط برای برنامه‌های ساعت و هشدار؛ در API ‏34+ نصب تازه به‌صورت پیش‌فرض رد شده است؛ `canScheduleExactAlarms()` بررسی شود.

## بقای فرایند

| وضعیت | پس از مرگ فرایند |
|---|---|
| `remember` | از دست می‌رود |
| `rememberSaveable` و `SavedStateHandle` | می‌مانند |
| فیلد ViewModel | در مرگ فرایند از دست می‌رود |
| Room و DataStore | می‌مانند |

- فقط کلید و شناسه ذخیره شود، نه داده.
- آزمون مرگ فرایند با `adb shell am kill` پس از پس‌زمینه‌کردن برنامه انجام شود، نه `force-stop` (که هشدارها و کارهای زمان‌بندی‌شده را نیز لغو می‌کند).
- مرگ فرایند با همین دستور پس از پس‌زمینه‌کردن برنامه آزمون می‌شود — همین قاعده در §1 مهارت آمده است.

## حسگرها (SmartHealthAssistant)

- `getDefaultSensor` با مدیریت null؛ `<uses-feature … required="false"/>`؛ ثبت در `onResume` و لغو در `onPause` (یا `DisposableEffect` در Compose).
- سقف ۲۰۰ هرتز در API ‏31+ برای برنامه‌های هدف 31+ مگر اعلام `HIGH_SAMPLING_RATE_SENSORS`؛ در API ‏28+ برنامه پس‌زمینه هیچ رویدادی از حسگر پیوسته نمی‌گیرد؛ `ACTIVITY_RECOGNITION` در API ‏29+ برای شمارنده گام لازم است؛ `TYPE_ORIENTATION` و `TYPE_TEMPERATURE` منسوخ‌اند.

## Health Connect (SHA و ساعت هوشمند)

- `getSdkStatus()` پیش از `getOrCreate()`؛ اعلام `<queries>` برای بسته Health Connect در اندروید 11+؛ مجوزها با `PermissionController` و صفحه دلیل + پیوند سیاست حریم خصوصی؛ هرگز همه نوع‌های رکورد یک‌جا درخواست نشوند؛ خواندن با صفحه‌بندی (`pageToken`)؛ خواندن پس‌زمینه با WorkManager و مجوز جداگانه خواندن پس‌زمینه + اعلام Play.
- **پین نسخه:** `androidx.health.connect:connect-client:1.1.0` در مهارت منبع آمده است (نخستین انتشار پایدار) — اما در BOM لومی نیست و با BOM «تأییدنشده» است؛ پیش از استفاده سنجیده شود.
- **نوع‌های رکورد موردنیاز SHA — نیازمند راستی‌آزمایی با مستند رسمی Health Connect:** این نوع‌ها در منبع نبودند و در اینجا فقط به‌عنوان فهرست نیاز ثبت شده‌اند، نه قاعده تأییدشده:
  - ضربان قلب: `HeartRateRecord` (نمونه‌های ضربان در بازه زمانی) و تجمیع میانگین/بیشینه/کمینه.
  - خواب: `SleepSessionRecord` (جلسه خواب با مرحله‌های خواب).
  - جلسه تمرین: `ExerciseSessionRecord` (جلسه تمرین با نوع تمرین، زمان آغاز و پایان) و تجمیع‌هایی مانند `StepsRecord` و `ActiveCaloriesBurnedRecord` و `DistanceRecord` در صورت نیاز.
  - پیش از هر پیاده‌سازی، نام دقیق کلاس رکورد و تجمیع و مجوز خواندن/نوشتن هر یک با مستند رسمی Health Connect سنجیده شود.

## تعارض‌های حل‌شده در این مرجع

- کار فوری WorkManager جایگزین سرویس پیش‌زمینه نیست؛ کار زنده و دیده‌شده کاربر با سرویس پیش‌زمینه نوع‌دار انجام می‌شود.

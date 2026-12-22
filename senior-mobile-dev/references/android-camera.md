# لایه دوربین — CameraX و ML Kit

> وضعیت: مرجع تازه در `senior-mobile-dev` نسخه 1.1 (2026-12-18). لایه دامنه روی `governed-vibe-coding` است و هیچ قاعده حکمرانی را تغییر نمی‌دهد.
> منبع: گوگل `android/skills` (`camera/camerax`، SHA سرشاخه `8e780adf`، 2026-12-17، به‌روز 2026-11-10). حکم در `~/workspace/your_files/android-skills-deep-review-2026-12-18/comparison.md` §3.1 آمده است.

## راستی‌آزمایی نسخه‌ها با BOM (2026-12-18)

- CameraX ‏1.5.0 در BOM لومی تأیید شده است (`cameraCamera2`، `cameraLifecycle`، `cameraView`، `cameraCore` همگی 1.5.0 در `~/workspace/lumi-publish-vm/source-repo/gradle/libs.versions.toml`).
- پین نسخه CameraX در مهارت منبع گوگل «تأییدنشده با BOM» است مگر همان 1.5.0؛ پیش از استفاده، پین منبع با BOM پروژه سنجیده شود.

## قاعده‌های باربری

- برای SHA: `MlKitAnalyzer` از `camera-mlkit-vision` به‌جای تحلیلگر دستی `ImageAnalysis.Analyzer`؛ فقط وقتی `MlKitAnalyzer` کافی نیست، `ImageProxy` به `InputImage` سیم‌کشی دستی شود و `imageProxy.close()` در `addOnCompleteListener` فراخوانده شود؛ هرگز مرجع `ImageProxy` بیرون از محدوده تحلیلگر نگه داشته نشود.
- دام `VideoCapture`: متدها نمونه تازه برمی‌گردانند؛ نتیجه باید زنجیره شود یا دوباره انتساب داده شود، وگرنه تنظیماتی مانند صدا نادیده گرفته می‌شود.
- پیش از توقف یا مکث، `isRecording` بررسی شود؛ مجوزهای `CAMERA` و `RECORD_AUDIO`؛ فراخوان‌ها در رشته اصلی dispatch شوند.

## تشخیص ژست ML Kit برای SHA — نیازمند بررسی جداگانه

- در مهارت منبع گوگل (`camerax`) و در مهارت vennamprasad (`android-camerax-mlkit`، 44 خط) هیچ اشاره‌ای به تشخیص ژست (Pose Detection) نیست — این موضوع با `grep` در کلون‌های `/tmp/android-skills-review-20261218/` تأیید شد.
- بنابراین هیچ پیاده‌سازی تشخیص ژست و هیچ پیاده‌سازی اسکن سه‌بعدی بدن در این مرجع نیست. تشخیص ژست ML Kit (`com.google.mlkit:pose-detection` و `pose-detection-accurate`) باید جدا بررسی شود: دقت در برابر سرعت، وابستگی به Google Play Services، رفتار آفلاین، و آزمون با Fake به‌جای Mock — و سپس نتیجه آن به این مرجع افزوده شود.
- مرز هوش مصنوعی SHA پابرجاست: فقط ژست/وضعیت بدن آفلاین است؛ هوش مصنوعی از API با بک‌اند واسط می‌آید.

## تعارض‌های حل‌شده در این مرجع

- تعارض تازه‌ای در این مرجع نیست. قاعده `MlKitAnalyzer` نخست، با قاعده Fake نخست در §6 مهارت هم‌راستاست: لایه دوربین با Fake آزمون می‌شود، نه Mock.

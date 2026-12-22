# هوش مصنوعی روی دستگاه — مرجع فقط‌خواندنی (GenAI، STT و TTS آفلاین، Vosk)

> وضعیت: مرجع تازه در `senior-mobile-dev` نسخه 1.1 (2026-12-18). لایه دامنه روی `governed-vibe-coding` است و هیچ قاعده حکمرانی را تغییر نمی‌دهد.
> منبع: `vennamprasad/Awesome-Android-AI-Agent-Skills` (`android-gemini-nano`، `android-local-stt-tts`، SHA سرشاخه `86c8fd3c`، 2026-12-10). حکم‌ها در `~/workspace/your_files/android-skills-deep-review-2026-12-18/comparison.md` §3.2 آمده است.
> **وضعیت کاربرد:** هیچ کاربرد کنونی در لومی یا SHA ندارد؛ فقط به‌عنوان مرجع نگه داشته شود.

## GenAI روی دستگاه (ML Kit Prompt API ‏1.0.0)

- بررسی وضعیت (`AVAILABLE`، `DOWNLOADABLE`، `DOWNLOADING`، `UNAVAILABLE`)، دانلود، `generateContentStream` به‌صورت Flow، `close()` در `onCleared()`؛ هرگز از SDK ابری گوگل (`com.google.ai.client.generativeai`) استفاده نشود.
- در دسترس‌بودن Gemini Nano روی دستگاه‌های آزمون راستی‌آزمایی نشده است — خود مهارت منبع نیز به این محدودیت اعتراف می‌کند. پیش از هر استفاده، در دسترس‌بودن دستگاه باید راستی‌آزمایی شود.
- لومی API-only است و هوش مصنوعی SHA از API با بک‌اند واسط می‌آید؛ LLM کامل روی دستگاه (LiteRT-LM) و RAG محلی در این نسخه رد شده‌اند و وارد این مرجع نمی‌شوند.

## سه نگهبان STT و TTS

- مجوز `RECORD_AUDIO` پیش از ساخت شناساگر؛ هرگز `.speak()` پیش از موفقیت مقداردهی اولیه؛ `EXTRA_PREFER_OFFLINE` یک درخواست است، نه تضمین آفلاین‌بودن.

## Vosk — پشته واقعی STT آفلاین لومی

این بخش در مهارت منبع نبود و از فایل `~/workspace/companion-bridge/vosk-build/app/build.gradle.kts` نقل شده است (خوانده‌شده 2026-12-18):

- وابستگی: `com.alphacephei:vosk-android:0.3.75` (AAR رسمی Alpha Cephei از Maven Central) و `net.java.dev.jna:jna:5.18.1@aar` (پل بومی موردنیاز آن).
- مدل‌ها در assets همراه برنامه‌اند (`vosk-model-fa` و `vosk-model-en`)، پس شناسایی بدون شبکه انجام می‌شود.
- واژه بیداری «لومی» است و ورودی جداگانه در لغت‌نامه مدل فارسی دارد؛ موتور فقط با شناسایی‌کننده فارسی گوش می‌دهد.
- انباشت نتیجه نهایی و اعزام، پس از 3.5 ثانیه سکوت پیوسته انجام می‌شود (CommandEndpointing در سمت برنامه).
- نسخه Vosk از همان فایل build خوانده شد (0.3.75) و از حافظه نقل نشده است. به‌روزرسانی نسخه Vosk یک تصمیم جداگانه است و در این مرجع انجام نمی‌شود.

## TTS آفلاین فارسی (sherpa-onnx و Piper)

از همان فایل build نقل شده است:

- `sherpa-onnx` ‏1.13.8 به‌صورت AAR محلی در `app/libs/` (در Maven Central نیست)؛ نسخه 2.x آن frontend ‏espeak-ng را حذف کرده است، پس 1.13.8 آخرین نسخه 1.x است که بسته Piper را همان‌گونه که منتشر شده مصرف می‌کند.
- صدای Piper ‏`vits-piper-fa_IR-ganji_adabi-medium` بر پایه تقاضا دانلود می‌شود و SHA-256 آن در `PiperModelCatalog` سنجاق شده است، نه در APK.
- مسیر system-TTS به‌عنوان fallback بدون تغییر می‌ماند.

## تعارض‌های حل‌شده در این مرجع

- تعارض تازه‌ای در این مرجع نیست. مرجع فقط‌خواندنی است و هیچ قابلیت تازه‌ای به لومی یا SHA اضافه نمی‌کند؛ هر تصمیم inference روی دستگاه در برابر ابر، به‌ازای هر قابلیت و به‌صورت ثبت‌شده در §10 مهارت گرفته می‌شود.

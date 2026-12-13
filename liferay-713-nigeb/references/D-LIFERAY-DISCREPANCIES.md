# Liferay 7.1.3-CE-GA4 — Discrepancies & Hallucination Traps

> **⚠️ هشدار**: این فایل شامل مواردی است که در نسخه 7.1.3-CE-GA4 **وجود ندارند** یا **قابل استفاده نیستند**.
> **مخاطب اصلی**: همه نقش‌ها (Architect, Builder, Gatekeeper)
> **نسخه**: 7.1.3-CE-GA4 | **تاریخ تولید**: 2026-04-10

## ❌ موارد ناموجود (Do NOT Use)

| # | Item | Source | Expected Status | 🔴 Actual Status in 7.1.3-CE | Reason |
|---|------|--------|----------------|------------------------------|--------|
| 1 | **Category Filter** | Portlets-list.md | وجود به عنوان ویجت Commerce | 🔴 در پورتال واقعی 7.1.3-CE-GA4 وجود ندارد | احتمالاً نیاز به نصب Liferay Commerce دارد که در CE پیش‌فرض نیست |
| 2 | **Currency Converter** | Liferay Knowledge Base | وجود به عنوان ویجت Tools | 🔴 در پورتال واقعی 7.1.3-CE-GA4 وجود ندارد | ماژول قدیمی که در 7.1.3-CE-GA4 حذف یا غیرفعال شده |

## ⚠️ موارد نیازمند تأیید (needs_verification)

| # | Feature Name | Navigation Path | Status | Confidence | Notes |
|---|-------------|-----------------|--------|------------|-------|
| 1 | **Gallery Display** | Page → Add Widget → [Custom Category] → Gallery Display | ⚠️ needs_verification | 0.60 | پرتلت سفارشی نمایش گالری تصاویر. توسعه اختصاصی پورتال. برای نمایش تصاویر در صفحات عمومی سایت استفاده می‌شود. جفت Disp... |
| 2 | **Gallery Manager** | Page → Add Widget → [Custom Category] → Gallery Manager | ⚠️ needs_verification | 0.60 | پرتلت سفارشی مدیریت گالری. توسعه اختصاصی پورتال. بخش مدیریتی (back-end/admin) برای افزودن، ویرایش و حذف تصاویر گالری.... |
| 3 | **SliderDisplay** | Page → Add Widget → [Custom Category] → SliderDisplay | ⚠️ needs_verification | 0.60 | پرتلت سفارشی نمایش اسلایدر (Carousel/Banner). توسعه اختصاصی پورتال. برای نمایش بنرهای متحرک در صفحه اصلی یا صفحات فرو... |
| 4 | **SliderManager** | Page → Add Widget → [Custom Category] → SliderManager | ⚠️ needs_verification | 0.60 | پرتلت سفارشی مدیریت اسلایدر. توسعه اختصاصی پورتال. بخش مدیریتی برای افزودن، ویرایش، حذف و ترتیب‌بندی اسلایدها (تصویر،... |
| 5 | **Video Manager** | Page → Add Widget → [Custom Category] → Video Manager | ⚠️ needs_verification | 0.60 | پرتلت سفارشی مدیریت ویدیو. توسعه اختصاصی پورتال. مدیریت آپلود، دسته‌بندی و نمایش ویدیوها. ممکن است VideoDisplay جداگا... |
| 6 | **NewsDisplay** | Page → Add Widget → [Custom Category] → NewsDisplay | ⚠️ needs_verification | 0.60 | پرتلت سفارشی نمایش اخبار. توسعه اختصاصی پورتال. نمایش لیست اخبار با قالب اختصاصی. ممکن است از Web Content به عنوان من... |

## 🟡 موارد کم‌اطمینان (Confidence < 0.85)

| # | Feature Name | Confidence | Validation Status | Portal Area | Notes |
|---|-------------|------------|-------------------|-------------|-------|
| 1 | **Gallery Display** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی نمایش گالری تصاویر. توسعه اختصاصی پورتال. برای نمایش تصاویر در صفحات عمومی سایت استف... |
| 2 | **Gallery Manager** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی مدیریت گالری. توسعه اختصاصی پورتال. بخش مدیریتی (back-end/admin) برای افزودن، ویرایش... |
| 3 | **SliderDisplay** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی نمایش اسلایدر (Carousel/Banner). توسعه اختصاصی پورتال. برای نمایش بنرهای متحرک در صف... |
| 4 | **SliderManager** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی مدیریت اسلایدر. توسعه اختصاصی پورتال. بخش مدیریتی برای افزودن، ویرایش، حذف و ترتیب‌ب... |
| 5 | **Video Manager** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی مدیریت ویدیو. توسعه اختصاصی پورتال. مدیریت آپلود، دسته‌بندی و نمایش ویدیوها. ممکن اس... |
| 6 | **NewsDisplay** | 0.6 | needs_verification | Widget / Deployable Portlet (Custom) | پرتلت سفارشی نمایش اخبار. توسعه اختصاصی پورتال. نمایش لیست اخبار با قالب اختصاصی. ممکن است از Web... |
| 7 | **Cart** | 0.75 | medium_confidence | Widget / Deployable Portlet | سبد خرید ماژول Shopping قدیمی لایف‌ری. در نسخه 7.1.3-CE-GA4 هنوز موجود اما deprecated در نسخه‌های... |
| 8 | **Contacts Center** | 0.8 | medium_confidence | Widget / Deployable Portlet | مرکز مدیریت مخاطبین و ارتباطات اجتماعی بین کاربران. نمایش لیست کاربران، امکان ارسال درخواست دوستی... |
| 9 | **Components** | 0.8 | medium_confidence | Control Panel | مدیریت کامپوننت‌های OSGi (SCR Components). نمایش لیست کامپوننت‌های ثبت‌شده، وضعیت فعال/غیرفعال و ... |
| 10 | **Audit** | 0.82 | medium_confidence | Control Panel | سیستم حسابرسی و ثبت رویدادها. ثبت لاگ فعالیت‌های کاربران (ورود، خروج، تغییر محتوا، تغییر مجوزها).... |
| 11 | **OAuth2 Authorizations** | 0.82 | medium_confidence | Widget / System Portlet | مدیریت مجوزهای OAuth2 کاربر. نمایش اپلیکیشن‌هایی که کاربر به آن‌ها دسترسی داده و امکان لغو دسترسی... |

## 🔶 موارد Deprecated (موجود اما قدیمی)

| Feature | Status | Alternative | Notes |
|---------|--------|------------|-------|
| **Cart** (Shopping) | Deprecated in later versions | Liferay Commerce | در 7.1.3-CE-GA4 هنوز موجود اما deprecated |
| **Bookmarks** | Deprecated in later versions | Documents and Media | در 7.1.3-CE-GA4 هنوز فعال |

## 📋 قوانین کلی برای جلوگیری از توهم

1. **Liferay Commerce** در نسخه CE پیش‌فرض نصب نیست — هرگز ویجت‌های Commerce را پیشنهاد ندهید.
2. **Currency Converter** در 7.1.3-CE-GA4 حذف شده — از آن استفاده نکنید.
3. **Category Filter** مربوط به Commerce است — در CE وجود ندارد.
4. پرتلت‌های **Custom** (Gallery Display, SliderDisplay, NewsDisplay و...) نیاز به تأیید Portlet ID از Gogo Shell دارند.
5. قبل از استفاده از هر API Service، بررسی کنید که ماژول مربوطه در نسخه CE فعال باشد.
---

## 7.4.3.132 GA132 — وضعیت به‌تفکیکِ نسخه (افزوده‌شده ۲۰۲۶-۱۲-۱۳، نسخهٔ ۲ مهارت)

> منبع: صفحهٔ رسمیِ «Maintenance Mode and Deprecations in 7.4» در learn.liferay.com + فایلِ دلتا
> `references/I-LIFERAY-743-DELTA.md`. سطرهای ۷٫۱٫۳ بالا دست نخورده‌اند.

### در ۷٫۴٫۳ هست، در ۷٫۱٫۳ نیست

| مورد | توضیح |
|---|---|
| **Liferay Objects** | جایگزینِ DDL و App Builder؛ ساختِ شیءِ سفارشی از راهِ UI |
| **Client Extensions** | مسیرِ تازهٔ توسعه، بیرونِ OSGi، ارتباط با REST |
| **Collections / Display Page Templates** | جایگزینِ انعطاف‌پذیرِ Asset Publisher؛ نمایشِ کالکشن با فیلتر/جست‌وجو/صفحه‌بندی |
| **Information Templates** | قالبِ FreeMarker برای Blog و Document و Category و Asset، نه فقط Web Content |
| **فیلدهای DDM از نوع Boolean و Search Location** | تازه در ۷٫۴ |
| **Headless Delivery / GraphQL** | گسترش‌یافته در ۷٫۴؛ جایگزینِ Mobile SDK |

### در ۷٫۴٫۳ حذف/بایگانی شده

| مورد | وضعیت در ۷٫۴٫۳ | جایگزین |
|---|---|---|
| **EXT Plugins** | حذف‌شده | تنظیماتِ پیکربندی + extension pointهای استاندارد |
| **Export/Import Resource Importer** | حذف‌شده (U74/GA74) | site initializer یا client extension |
| **App Builder** | حذف‌شده | Liferay Objects |
| **Polls** | حذف‌شده | Forms |
| **Liferay Screens** | حذف‌شده | headless API |
| **Mobile SDK** | حذف‌شده | Headless Delivery |
| **CAS / Google Login / NTLM / OAuth 1.0a** | بایگانی‌شده | SAML / OpenID Connect / Kerberos / OAuth 2.0 |
| **لایهٔ سازگاریِ Bootstrap 3 و ۴** | حذف‌شده | — |
| **Dynamic Data Lists** | موجود ولی منسوخ (از ۷٫۳) | Liferay Objects |
| **Search widget (classic)** | موجود ولی منسوخ (از ۷٫۱) | Search widgetهای تازه |
| **SOAP Web Services** | موجود ولی پیش‌فرض غیرفعال | JSON / REST / GraphQL |

### در هر دو نسخه هست (با تفاوتِ رفتار)

| مورد | تفاوت |
|---|---|
| **Asset Publisher** | هست؛ در ۷٫۴٫۳ پیش‌فرض روی کالکشن است (GA14+) و انتخابِ Dynamic/Manual منسوخ شد |
| **SPA / endNavigate** | هست؛ موتور در ۷٫۴٫۳ برابرِ frontend-js-spa-web است، نه senna.js مستقل |
| **DDM و ADT/FTL** | هست؛ دو فیلدِ تازه در ۷٫۴٫۳؛ قالب‌ها باید با Clay 3 بازبینی شوند |
| **Bootstrap** | در ۷٫۴ برابرِ ۴٫۴٫۱ است، همانِ ۷٫۳/۷٫۲/۷٫۱ (منبع: راهنمای رسمیِ ارتقا) |
| **Commerce** | در هیچ‌کدام از نسخه‌های CE پیش‌فرض نصب نیست |

**Preconditions:**
بر اساس فایل [A-LIFERAY-ADMIN-MAP]، ابزار `Gogo Shell` در پنل ادمین پورتال موجود است.[^1]
بر اساس فایل [D-LIFERAY-DISCREPANCIES]، پورتلت‌های سفارشی نام‌برده‌شده KB-confirmed نیستند و الزاماً باید اعتبارسنجی شوند.[^2]
این راهنما فقط برای **ممیزی و استخراج Portlet ID** است و تغییری در سرور یا کد ایجاد نمی‌کند.

**KB-Confirmed Admin UI Paths:**
بر اساس فایل [A-LIFERAY-ADMIN-MAP]، مسیر دقیق دسترسی به Gogo Shell برابر است با `Product Menu → Control Panel → Configuration → Gogo Shell`.[^1]
بر اساس فایل [A-LIFERAY-ADMIN-MAP]، بخش `Components` نیز در `Control Panel → Configuration → Components` وجود دارد و برای Cross-check کامپوننت‌ها قابل استفاده است.[^1]

**Execution Steps:**

1. وارد `Gogo Shell` شوید.
2. با `lb` یا `lb | grep -i <keyword>` باندل مرتبط با پورتلت سفارشی را پیدا کنید.
3. اگر باندل `Active` نبود، آن را به‌عنوان Issue ثبت کنید؛ چون استخراج Portlet ID از باندل غیرفعال قابل اتکا نیست.
4. شناسه باندل را بردارید و با `scr:info <bundle-id>` جزئیات SCR component را بررسی کنید.
5. در خروجی، property مرتبط با Portlet را پیدا کنید؛ معمولاً کلید `javax.portlet.name` یا نام Portlet component، Portlet ID نهایی را مشخص می‌کند.
6. Portlet ID استخراج‌شده را در ADT، Theme reference، یا هر فایل ارجاعی فقط بعد از این ممیزی استفاده کنید.
7. برای اطمینان بیشتر، نتیجه را با وضعیت Component در `Components` نیز Cross-check کنید.[^1]

**Paste Locations:**

- فایل مستند پروژه: `H-LIFERAY-GOGO-SHELL-GUIDE.md`
- محل اجرای دستورات: `Product Menu → Control Panel → Configuration → Gogo Shell`[^1]

```markdown
# Liferay Custom Portlets Validation via Gogo Shell
**مربوط به نسخه:** Liferay 7.1.3 CE GA4  
**هدف:** ممیزی، اعتبارسنجی و استخراج Portlet ID برای پورتلت‌های سفارشی توسعه‌داده‌شده  
**مخاطب:** Portal Administrator / Builder / QA

## توضیح
برخی پورتلت‌های سفارشی پورتال، مانند `Gallery Display`، `Gallery Manager`, `SliderDisplay`, `SliderManager`, `Video Manager` و `NewsDisplay` جزو Widgetهای استاندارد KB-confirmed نیستند و باید قبل از هرگونه ارجاع در Template، ADT یا Theme، شناسه واقعی آن‌ها از محیط OSGi بررسی شود.

> هشدار اعتبارسنجی:
> این موارد در Knowledge Base با وضعیت `[⚠️ needs_verification]` ثبت شده‌اند؛ بنابراین هرگونه Portlet ID فرضی یا حدسی غیرقابل اتکاست.

## مسیر دسترسی
`Product Menu → Control Panel → Configuration → Gogo Shell`

## چک‌لیست ممیزی Portlet ID

### 1) پیدا کردن باندل مرتبط
ابتدا باندل مربوط به پورتلت سفارشی را پیدا کنید:

```bash
lb
```

برای جست‌وجوی هدفمندتر:

```bash
lb | grep -i gallery
lb | grep -i slider
lb | grep -i news
lb | grep -i video
```


### 2) بررسی وضعیت باندل

در خروجی `lb`، ستون State را بررسی کنید.
وضعیت مطلوب: `Active`

اگر باندل در وضعیت `Installed` یا `Resolved` باشد:

- Portlet ممکن است Deploy شده ولی Fully Active نباشد
- هرگونه ارجاع به Portlet ID باید متوقف شود تا وضعیت ماژول روشن شود


### 3) استخراج اطلاعات SCR component

بعد از پیدا کردن `bundle-id`، جزئیات کامپوننت‌ها را بررسی کنید:

```bash
scr:info <bundle-id>
```

**مثال:**

```bash
scr:info 512
```


### 4) پیدا کردن Portlet ID واقعی

در خروجی `scr:info`، این بخش‌ها را بررسی کنید:

- `Component Name`
- `Properties`
- کلیدهایی مانند `javax.portlet.name`

در عمل، مقدار `javax.portlet.name` مهم‌ترین مرجع برای Portlet ID است.
اگر این property برای چند component دیده شد، باید componentی را انتخاب کنید که واقعاً Portlet UI را Publish می‌کند، نه service یا helper داخلی.

### 5) ثبت نتیجه برای استفاده در فایل‌های پروژه

بعد از استخراج Portlet ID، نتیجه را در مستندات پروژه با این ساختار ثبت کنید:

```text
Portlet Label: SliderDisplay
Bundle ID: 512
Bundle State: Active
Component Name: ...
Portlet ID (javax.portlet.name): ...
Validation Source: Gogo Shell
Validation Date: YYYY-MM-DD
Validated By: ...
```


## الگوی ثبت اعتبارسنجی

### Example Record

```text
Portlet Label: Gallery Display
Bundle ID: <bundle-id>
Bundle State: Active / Resolved / Installed
Component Name: <component-name>
Portlet ID (javax.portlet.name): <validated-portlet-id>
Validation Source: Gogo Shell
Notes: Confirm before using in ADT or Theme
```


## خطاهای رایج

- استفاده از نام نمایشی Widget به‌جای Portlet ID واقعی
- فرض گرفتن Portlet ID بدون بررسی Gogo Shell
- استناد به خروجی `scr:list` بدون باز کردن جزئیات component
- استفاده از باندلی که `Active` نیست
- اشتباه گرفتن service component با portlet component


## توصیه اجرایی

- فقط Portlet IDهایی را در کد یا Template استفاده کنید که با `scr:info` تأیید شده‌اند
- اگر چند باندل مشابه وجود داشت، نام ماژول و وضعیت `Active` را ملاک اول قرار دهید
- برای Audit trail، نتیجه نهایی را در یک جدول مستند کنید
- در صورت ابهام، وضعیت را `needs verification` نگه دارید و از Hardcode کردن Portlet ID خودداری کنید


## نمونه جدول مستندسازی نهایی

| Portlet Label | Bundle ID | State | Component Name | Portlet ID | Validation Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Gallery Display | ... | ... | ... | ... | Verified |
| SliderDisplay | ... | ... | ... | ... | Verified |
| NewsDisplay | ... | ... | ... | ... | Verified |

## نکته مهم

دستور `scr:list` می‌تواند برای دیدن فهرست کامپوننت‌ها مفید باشد، اما به‌تنهایی برای استخراج Portlet ID کافی نیست.
مرجع نهایی برای ثبت Portlet ID باید خروجی `scr:info <bundle-id>` و propertyهای component باشد.

<!--
Developed by: Mehdi Nikzad Semeskandi مهدی نیک‌زاد سمسکندی
Email: mehdi.nikzad2@gmail.com
-->
```

**Test & Rollback:**  
- تست این فایل به‌صورت غیرمخرب است و Rollback عملیاتی نیاز ندارد.  
- معیار موفقیت این است که برای هر پورتلت سفارشی، یک `Bundle ID` معتبر، وضعیت `Active`، و یک `Portlet ID` مستند از خروجی `scr:info` ثبت شود.  
- بر اساس فایل [D-LIFERAY-DISCREPANCIES]، تا قبل از این Validation نباید Portlet ID این Widgetها را قطعی فرض کرد.[^2]

**Risks:**  
- بر اساس فایل [D-LIFERAY-DISCREPANCIES]، این پورتلت‌ها در دسته `[⚠️ needs_verification]` قرار دارند؛ بنابراین هر پاسخ قطعی بدون ممیزی Gogo Shell پرریسک است.[^2]
- این مورد در Knowledge Base تأیید نشده و از صحت آن در نسخه 7.1.3 CE مطمئن نیستم: اینکه در همه ماژول‌های سفارشی شما، کلید Portlet ID دقیقاً همیشه با نام `javax.portlet.name` و فقط در یک component ظاهر شود.  
- اگر باندل نام‌گذاری غیراستاندارد داشته باشد، پیدا کردن آن فقط با `grep` ساده ممکن است کافی نباشد.

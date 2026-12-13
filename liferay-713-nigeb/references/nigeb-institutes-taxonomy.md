
# سند جامع طبقه‌بندی تخصصی پژوهشکده‌ها و دیتابیس نخبگان اساتید (NIGEB) — نسخه بازنویسی‌شده

این سند مرجع اجرایی معماری اطلاعات (IA) برای ساختاردهی دیتابیس نخبگان اساتید و تفکیک محتوای ساب‌سایت‌های وب‌سایت جدید پژوهشگاه ملی مهندسی ژنتیک و زیست‌فناوری است. این نسخه بازنویسی‌شده با هدف **کاهش ابهام، افزایش قابلیت پیاده‌سازی، و شفاف‌سازی قواعد اعتبارسنجی** تنظیم شده است. بر اساس فایل [categorized_sitemap.md]، وجود شاخه‌های اصلی `disease`، `planet` و `ieb` و نیز پروفایل‌های متعدد اعضای هیئت علمی در ساختار URL فعلی سایت قابل مشاهده است.[^1]

***

## ۰. Methodology \& Validation Rules

این سند بر پایه سه سطح داده تنظیم شده است:

1. **Confirmed**: داده‌ای که مستقیماً از `categorized_sitemap.md` قابل ردیابی است؛ مانند وجود URLهای سیستمی پژوهشکده‌ها یا وجود پروفایل عضو هیئت علمی با `Screen Name` مشخص.[^1]
2. **Inferred**: داده‌ای که از الگوی sitemap یا چیدمان موجود استنباط شده، اما در سند مرجع سازمانی رسمی به‌صورت صریح دیده نشده است.[^1]
3. **Proposed**: داده یا تصمیمی که برای پیاده‌سازی بهتر پیشنهاد شده و نیازمند تأیید نهایی کارفرما یا ادمین پورتال است.

### قواعد اعتبارسنجی

- هر عضو هیئت علمی باید حداقل یک **Screen Name** یا **Profile URL** قابل ردیابی داشته باشد؛ نام فارسی به‌تنهایی برای پیاده‌سازی کافی نیست.[^1]
- هر نگاشت عضو به پژوهشکده باید با یکی از این شواهد پشتیبانی شود: `Parent URL`، الگوی صفحه فرزند، یا مسیر پروفایل در ساختار sitemap.[^1]
- هرجا داده قطعی نباشد، وضعیت باید با برچسب `Needs Verification` ثبت شود، نه اینکه به‌صورت قطعی در سند نهایی منتشر شود.
- برای لایه نمایش، فقط از اجزای تأییدشده استفاده می‌شود؛ بر اساس فایل [B-LIFERAY-WIDGETS.md]، `Asset Publisher`، `Web Content Display`، `Categories Navigation` و `Tags Navigation` جزو Widgetهای تأییدشده هستند.[^2]
- بر اساس فایل [A-LIFERAY-ADMIN-MAP.md]، مدیریت `Application Display Templates` از مسیر `Site Menu > Build > Application Display Templates` انجام می‌شود، بنابراین هر اشاره به `ADT` در این سند ناظر به همین مسیر مدیریتی است.[^3]

***

## ۱. نگاشت کلان پژوهشکده‌ها

| نام پژوهشکده | Site Key | مسیر URL سیستمی | Reference ID | وضعیت |
| :-- | :-- | :-- | :-- | :-- |
| پژوهشکده زیست‌فناوری پزشکی | `disease` | `/web/disease/1/` | `medical-biotech` | Confirmed [^1] |
| پژوهشکده زیست‌فناوری کشاورزی | `planet` | `/web/planet/1/` | `agricultural-biotech` | Confirmed [^1] |
| پژوهشکده زیست‌فناوری صنعت و محیط زیست | `ieb` | `/web/ieb/1/` | `industrial-biotech` | Confirmed [^1] |

### توضیح اجرایی

- `Site Key` شناسه اصلی برای طبقه‌بندی محتوایی و هماهنگی بین ساختار داده، URL، و منطق نمایش است.[^1]
- `Reference ID` یک شناسه داخلی پیشنهادی برای استفاده در DDM Structure، مستندسازی داخلی، یا Naming Convention است و باید در کل پروژه ثابت بماند.
- این سند فرض می‌کند هر رکورد Faculty دقیقاً به **یک پژوهشکده اصلی** متصل است، مگر آنکه در بخش استثناها خلاف آن تعریف شود.

***

## ۲. جدول مرجع اعضای هیئت علمی

> توجه: این جدول صرفاً نمونه‌ی مرجعِ اولیه است و فقط مواردی باید در نسخه نهایی قطعی بمانند که `Screen Name` یا `Profile URL` آن‌ها در sitemap دیده شده باشد.[^1]


| پژوهشکده | نام نمایشی | Screen Name | وضعیت |
| :-- | :-- | :-- | :-- |
| پزشکی | دکتر قاسم آهنگری | `ahangari` | Confirmed [^1] |
| پزشکی | دکتر محمدرضا آقانوری | `aghanoori` | Confirmed [^1] |
| پزشکی | دکتر فروزنده محجوبی | `mahjoubi` | Confirmed [^1] |
| پزشکی | دکتر علیرضا نادری سهی | `naderi` | Confirmed [^1] |
| پزشکی | دکتر ربانی | `rabani` | Confirmed by profile presence; institute mapping may need verification [^1] |
| پزشکی | دکتر راهب | `raheb` | Confirmed by profile presence; institute mapping may need verification [^1] |
| پزشکی | دکتر گنجی | `ganji` | Confirmed by profile presence; institute mapping may need verification [^1] |
| کشاورزی | دکتر وحید شریعتی | `vshariati` | Confirmed [^1] |
| کشاورزی | دکتر سیدحمیدرضا صادقی | `sadeghi` | Confirmed [^1] |
| کشاورزی | دکتر الهیاری | `allahyari` | Confirmed [^1] |
| کشاورزی | دکتر فرهادپور | `farhadpour` | Confirmed [^1] |
| کشاورزی | دکتر سلمانیان | `salmanian` | Confirmed [^1] |
| کشاورزی | دکتر سنجریان | `sanjarian` | Confirmed [^1] |
| کشاورزی | دکتر علوی | `alavi` | Confirmed [^1] |
| کشاورزی | دکتر طهماسبی | `tahmasbi` | Confirmed [^1] |
| کشاورزی | دکتر سیدی | `seyedi` | Confirmed [^1] |
| کشاورزی | دکتر شمس‌آرا | `shamsara` | Confirmed [^1] |
| کشاورزی | دکتر میمندی‌پور | `meimandipour` | Confirmed [^1] |
| کشاورزی | دکتر حیدری | `heidari` | Confirmed [^1] |
| کشاورزی | دکتر ملبوبی | `malboobi` | Confirmed [^1] |
| صنعت و محیط زیست | فرهنگ علی‌اکبری | `aliakbari` | Confirmed [^1] |
| صنعت و محیط زیست | مریم ملاوردی | `molaverdi` | Confirmed [^1] |
| صنعت و محیط زیست | صبا رنجبر | `ranjbar` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر غلامرضا احمدیان | `ahmadian` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر بامبایی | `bambai` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر سیدصفا علی فاطمی | `fatemi` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر علی‌اکبر خدابنده | `khodabandeh` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر محمودی‌فر | `mahmoudifar` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر ذوالفقاری | `zolfaghari` | Confirmed [^1] |
| صنعت و محیط زیست | دکتر نوروزی | `norouzy` | Confirmed [^1] |

### قاعده داده‌ای

- از این نقطه به بعد، نگهداری نام‌ها باید بر مبنای **Display Name + Screen Name** انجام شود.
- هر نامی که هنوز Screen Name قطعی ندارد، نباید وارد فاز انتشار خودکار شود.
- نگارش دوگانه مانند «میمندپور / میمندی‌پور» باید به **یک فرم استاندارد** تقلیل یابد و فرم دیگر فقط به‌عنوان Alias داخلی ذخیره شود.[^1]

***

## ۳. دسته‌بندی علمی پژوهشکده‌ها

| نام پژوهشکده | گروه‌های پژوهشی | حوزه‌های تمرکز علمی | وضعیت |
| :-- | :-- | :-- | :-- |
| پژوهشکده زیست‌فناوری پزشکی | مهندسی آنتی‌ژن و آنتی‌بادی، ژنتیک پزشکی، سلول‌های بنیادی و پزشکی بازساختی، پزشکی مولکولی | تشخیص و درمان بیماری‌های صعب‌العلاج، کیت‌های تشخیصی مبتنی بر CRISPR، ژن‌درمانی بیماری‌های نادر، تمایز سلولی و ایمونوتراپی | Proposed |
| پژوهشکده زیست‌فناوری کشاورزی | زیست‌فرآورده‌های گیاهی، زیست‌فناوری مولکولی گیاهی، زیست‌فناوری دامی و آبزیان | اصلاح نژاد مولکولی گیاهان زراعی، تولید تراریخته و مهندسی ژنتیک دام، بانک ملی ذخایر ژنتیکی گیاهی، واکسن‌های نوترکیب دامی | Proposed |
| پژوهشکده زیست‌فناوری صنعت و محیط زیست | زیست‌فناوری سامانه‌ای، زیست‌فناوری انرژی و محیط زیست، مهندسی زیست‌فرآیند | بهینه‌سازی فرآیندهای تخمیر و بیوراکتورها، مهندسی آنزیم‌های صنعتی، حذف زیستی آلاینده‌های محیطی، تولید سوخت‌های زیستی و بیوپلیمرها | Proposed |

### توضیح

این بخش برای معماری اطلاعات مفید است، اما چون از `categorized_sitemap.md` به‌صورت مستقیم قابل اثبات نیست، باید فعلاً با برچسب **Proposed** نگهداری شود تا با منابع سازمانی رسمی تطبیق داده شود.[^1]

***

## ۴. DDM Schema Definition برای Faculty Database

فیلد `پژوهشکده متناظر` باید هسته اصلی طبقه‌بندی باشد، اما به‌تنهایی کافی نیست. ساختار پیشنهادی به‌صورت زیر است:


| Field Name | Type | Required | Allowed Values / Rule | Rendering Use |
| :-- | :-- | :-- | :-- | :-- |
| `displayName` | Text | Yes | نام کامل نمایشی عضو | عنوان کارت و صفحه پروفایل |
| `screenName` | Text | Yes | باید با الگوی URL موجود هماهنگ باشد | لینک‌دهی و اعتبارسنجی |
| `profileURL` | Text | Yes | ترجیحاً `/web/[screen-name]` | لینک مستقیم |
| `instituteRef` | Select | Yes | `medical-biotech`, `agricultural-biotech`, `industrial-biotech` | فیلتر اصلی |
| `siteKey` | Select | Yes | `disease`, `planet`, `ieb` | نگاشت سیستمی |
| `facultyStatus` | Select | Yes | `active`, `inactive`, `retired`, `needs-verification` | کنترل انتشار |
| `primaryResearchArea` | Text | No | متن کوتاه استاندارد | نمایش در کارت |
| `secondaryResearchArea` | Text | No | متن کوتاه | نمایش تکمیلی |
| `biography` | Rich Text | No | متن معرفی | صفحه داخلی |
| `publicationsURL` | Text | No | لینک بیرونی یا صفحه داخلی | CTA |
| `validationStatus` | Select | Yes | `confirmed`, `inferred`, `proposed` | کنترل QA |
| `sortOrder` | Integer | No | عدد مرتب‌سازی | ترتیب کارت‌ها |


## Appendix A — Faculty Profile Structure Specification

### Structure Name
Faculty Profile

### Structure Purpose
This structure stores standardized faculty records for institute-based listing, profile linking, and controlled publication.

### Required Fields
| Field Label | Field Name | Type | Required | Allowed Values / Rule | Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Display Name | `displayName` | Text | Yes | Full public name | Card title and detail page |
| Screen Name | `screenName` | Text | Yes | Must match existing user/profile URL slug | URL validation and identity match |
| Profile URL | `profileURL` | Text | Yes | Prefer `/web/[screen-name]` | Direct profile link |
| Institute Ref | `instituteRef` | Select | Yes | `medical-biotech`, `agricultural-biotech`, `industrial-biotech` | Primary institute binding |
| Site Key | `siteKey` | Select | Yes | `disease`, `planet`, `ieb` | System routing map |
| Faculty Status | `facultyStatus` | Select | Yes | `active`, `inactive`, `retired`, `needs-verification` | Publication control |
| Validation Status | `validationStatus` | Select | Yes | `confirmed`, `inferred`, `proposed` | QA and audit control |

### Optional Fields
| Field Label | Field Name | Type | Required | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| Primary Research Area | `primaryResearchArea` | Text | No | Short descriptor for listing |
| Secondary Research Area | `secondaryResearchArea` | Text | No | Supporting descriptor |
| Biography | `biography` | Rich Text | No | Detail page body |
| Publications URL | `publicationsURL` | Text | No | External or internal publication link |
| Email | `email` | Text | No | Contact display if approved |
| Sort Order | `sortOrder` | Integer | No | Manual ordering in listings |

### Data Rules
- `instituteRef` and `siteKey` must always match.
- Records with `facultyStatus = needs-verification` must not appear in public listings.
- Records with `validationStatus != confirmed` must be reviewed before final publication.
- `displayName` alone is not enough; `screenName` or `profileURL` is mandatory.


### قواعد DDM

- `instituteRef` و `siteKey` باید همیشه با هم سازگار باشند.
- رکوردی که `validationStatus = proposed` یا `facultyStatus = needs-verification` دارد، نباید در لیست عمومی پژوهشکده منتشر شود.
- اگر عضو هیئت علمی در sitemap وجود دارد اما انتساب پژوهشکده او قطعی نیست، رکورد باید موقتاً در وضعیت `needs-verification` بماند.[^1]

***

## ۵. سیاست طبقه‌بندی و انتشار

### Primary Classification

- **فیلتر اصلی** بر پایه `Category` تعریف می‌شود.
- `Tag` فقط به‌عنوان لایه کمکی برای جست‌وجو، برچسب موضوعی، یا Faceted Navigation استفاده می‌شود.
- استفاده از فرمول مبهم `Category or Tag` در این پروژه مجاز نیست؛ چون باعث ناپایداری منطقی و دشواری QA می‌شود.


### دلیل این تصمیم

بر اساس فایل [B-LIFERAY-WIDGETS.md]، `Asset Publisher` با Categories و Tags هر دو مرتبط است، اما این KB فقط وجود قابلیت را تأیید می‌کند، نه اینکه برای این سناریو استفاده ترکیبی بدون قاعده بهترین روش باشد.[^2]

***

## Appendix B — Category Naming Convention

### Primary Vocabulary
Institute

### Categories
| Display Label | Category Key | Maps To Site Key | Maps To Reference ID | Usage |
| :--- | :--- | :--- | :--- | :--- |
| Medical Biotechnology Institute | `inst-medical` | `disease` | `medical-biotech` | Primary listing category |
| Agricultural Biotechnology Institute | `inst-agricultural` | `planet` | `agricultural-biotech` | Primary listing category |
| Industrial & Environmental Biotechnology Institute | `inst-industrial` | `ieb` | `industrial-biotech` | Primary listing category |

### Optional Supporting Vocabulary
Faculty Status

### Supporting Categories
| Display Label | Category Key | Usage |
| :--- | :--- | :--- |
| Active | `status-active` | Public listing allowed |
| Inactive | `status-inactive` | Hidden from primary listing |
| Retired | `status-retired` | Optional archive use |
| Needs Verification | `status-needs-verification` | Never show in public listing |

### Naming Rules
- Use lowercase kebab-case for all keys.
- Never mix institute identity with research-topic tags.
- Assign exactly one primary institute category to each faculty record.
- Use tags only for secondary discovery, not for primary routing.


## ۶. دستورالعمل نمایش پویا در Asset Publisher

برای نمایش خودکار کارت‌های اعضای هیئت علمی در Landing Page هر پژوهشکده، از Widget رسمی `Asset Publisher` استفاده می‌شود. بر اساس فایل [B-LIFERAY-WIDGETS.md]، این Widget در مسیر `Page > Add Widget > Content Management > Asset Publisher` در دسترس است.[^2]

### تنظیمات مبنا

- **Widget:** `Asset Publisher`[^2]
- **Asset Type:** `Web Content`
- **Content Structure:** `Faculty Profile`
- **Primary Filter:** Category مبتنی بر پژوهشکده
- **Render Template:** ADT اختصاصی Faculty Card
- **Display Intent:** نمایش کارت‌های استادان مرتبط با همان پژوهشکده


### ADT

بر اساس فایل [A-LIFERAY-ADMIN-MAP.md]، `Application Display Templates` از مسیر `Site Menu > Build > Application Display Templates` قابل مدیریت است.[^3]

### نکات اجرایی

- چون پورتال انگلیسی است، الگوی نمایشی باید **LTR-only** باشد و اشاره به RTL از این سند حذف می‌شود.
- در `ADT` فقط داده‌هایی نمایش داده شوند که از فیلدهای معتبر Structure می‌آیند.
- اگر رکورد `facultyStatus != active` باشد، نباید در Listing اصلی نمایش داده شود.

***

## Appendix C — ADT Configuration Specification

### Template Name
Faculty Card - Institute Listing

### Target Renderer
Asset Publisher

### Content Source
Web Content based on `Faculty Profile` structure

### Primary Filter Strategy
Category-based filtering only

### Filtering Rule
Each institute landing page must display only records assigned to its matching `Institute` category.

### Display Logic
- Show `displayName` as the main title.
- Show `primaryResearchArea` as the subtitle if available.
- Show a profile button only when `profileURL` is not empty.
- Hide records where `facultyStatus` is not `active`.
- Hide records where `validationStatus` is `proposed` or `inferred`, unless explicitly approved for staging.

### Visual Rules
- LTR only
- English UI labels
- Compact faculty card layout
- Consistent CTA label for profile access
- No RTL logic in this template

### Institute-Level Binding
- `/web/disease/1/` → `inst-medical`
- `/web/planet/1/` → `inst-agricultural`
- `/web/ieb/1/` → `inst-industrial`

### Recommended Output Blocks
1. Faculty name
2. Research area
3. Short biography excerpt
4. Profile link
5. Optional publications link

### Governance Rules
- Do not render records with missing `screenName`.
- Do not render duplicate faculty entries.
- Do not use custom widgets with unverified status for this listing.


## ۷. ابزارهای مکمل ناوبری

در صورت نیاز به ناوبری تکمیلی:

- بر اساس فایل [B-LIFERAY-WIDGETS.md]، می‌توان از `Categories Navigation` در مسیر `Page > Add Widget > Content Management > Categories Navigation` استفاده کرد.[^2]
- بر اساس فایل [B-LIFERAY-WIDGETS.md]، `Tags Navigation` نیز موجود است، اما در این پروژه نقش آن **ثانویه** است و جایگزین فیلتر اصلی Category نیست.[^2]

***

## ۸. Exception Handling

### ۸.۱ عضو با وابستگی دوگانه

اگر یک عضو به دو پژوهشکده مرتبط باشد:

- یک `instituteRef` به‌عنوان **Primary Institute** انتخاب شود.
- وابستگی دوم فقط در یک فیلد کمکی یا Tag موضوعی ذخیره شود.
- نمایش خودکار در Listing اصلی فقط بر اساس Primary Institute انجام شود.


### ۸.۲ عضو بدون Screen Name معتبر

- رکورد ایجاد می‌شود، اما `facultyStatus = needs-verification` می‌گیرد.
- انتشار عمومی ممنوع است تا شناسه معتبر تعیین شود.


### ۸.۳ اختلاف املایی نام

- یک فرم استاندارد به‌عنوان `displayName` نگهداری شود.
- فرم‌های دیگر فقط در مستندات داخلی یا Aliasهای کنترلی ثبت شوند.


### ۸.۴ عضو بازنشسته یا غیرفعال

- در Structure مقدار `retired` یا `inactive` ثبت شود.
- نمایش در صفحات عمومی پژوهشکده به‌صورت پیش‌فرض غیرفعال بماند.

***

## ۹. تم بصری و لایه ارائه

| پژوهشکده | تم پیشنهادی | وضعیت |
| :-- | :-- | :-- |
| پزشکی | صورتی/آبی کلینیکی | Proposed |
| کشاورزی | سبز تأکیدی با مرجع `#239F40` | Proposed |
| صنعت و محیط زیست | فیروزه‌ای بیوتکنولوژی | Proposed |

### توضیح

این بخش از جنس **UI Proposal** است، نه داده ممیزی‌شده sitemap؛ بنابراین باید تا زمان تأیید نهایی، با برچسب Proposed باقی بماند.[^1]

***

## ۱۰. Test \& QA Checklist

1. برای هر پژوهشکده یک رکورد آزمایشی با `instituteRef` درست ایجاد شود.
2. بررسی شود `Asset Publisher` فقط رکوردهای Category متناظر را نمایش دهد.[^2]
3. بررسی شود رکورد `needs-verification` در خروجی عمومی دیده نشود.
4. بررسی شود `ADT` در مسیر `Site Menu > Build > Application Display Templates` بدون وابستگی به RTL درست رندر شود.[^3]
5. بررسی شود همه نام‌های نمایشی با `screenName` و `profileURL` معتبر هماهنگ باشند.[^1]

***

## ۱۱. نتیجه اجرایی

این نسخه از سند، مدل قبلی را از یک توصیف مفهومی به یک **مستند اجرایی قابل کنترل** تبدیل می‌کند. مهم‌ترین تفاوت‌ها عبارت‌اند از:

- جایگزینی نام‌های مبهم با `Screen Name` و `Profile URL` قابل ردیابی.[^1]
- قطعی‌سازی سیاست فیلتر با **Category as Primary Filter**.[^2]
- تعریف شفاف `DDM Schema` و وضعیت‌های `confirmed / inferred / proposed`.
- حذف ابهام RTL/LTR و هم‌راستاسازی سند با English Portal.


## Appendix D — Record Naming Convention

### Internal Record Title Pattern
[InstituteKey] - [ScreenName] - [DisplayName]

### Examples
- disease - ahangari - Ghasem Ahangari
- planet - salmanian - Salmanian
- ieb - zolfaghari - Zolfaghari

### Validation Rules
- The internal title must be unique.
- `screenName` must not be duplicated across two active records.
- A faculty record without a matching institute key must remain unpublished.


## Appendix E — QA and Publication Policy

### Publication Gate
A faculty record is publishable only if:
- `screenName` is present,
- `profileURL` is valid,
- `facultyStatus = active`,
- `validationStatus = confirmed`,
- exactly one primary institute category is assigned.

### Hold Rules
A faculty record must be held from publication if:
- institute assignment is ambiguous,
- name spelling is inconsistent,
- profile mapping is missing,
- category assignment is absent,
- duplicate records exist.

### Review Labels
- Confirmed
- Needs Verification
- Archived
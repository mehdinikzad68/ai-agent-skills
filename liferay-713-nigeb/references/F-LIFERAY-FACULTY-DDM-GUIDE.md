# راهنمای جامع ساختار داده پویا (DDM Structure) و قالب نمایش (FTL) پروفایل اساتید

## ویژه پورتال Liferay 7.1.3-CE-GA4 در پروژه بازطراحی وب‌سایت NIGEB

این نسخه، بازنویسی و اصلاح‌شده‌ی سند قبلی است و خطاهای ساختاری XML، ابهام در مسیرهای مدیریتی، ریسک تزریق تکراری CSS، و نواقص مستندسازی مربوط به استفاده واقعی در پورتال را برطرف می‌کند. بر اساس فایل A، مسیرهای مدیریتی باید با نگارش Site Administration / Control Panel مستند شوند و برای Application Display Templates نیز مسیر `Site Menu → Build → Application Display Templates` معتبر است. بر اساس فایل B، `Asset Publisher` در دسته `Content Management` یک Widget معتبر برای رندر Web Content است. بر اساس سند معماری، رنگ‌های سازمانی `#003366` و `#239F40` با هویت بصری NIGEB سازگار هستند.[^1][^2][^3]

***

## بخش اول: هدف و دامنه سند

این سند به عنوان راهنمای فنی و عملیاتی برای پیاده‌سازی زیرسیستم پروفایل اعضای هیئت علمی در بستر Web Content لایفری تدوین شده است. هدف اصلی، ایجاد یک ساختار داده قابل‌مدیریت، چندزبانه، سازگار با UI پورتال، و قابل‌نمایش از طریق `Asset Publisher` یا نمایش مستقیم Web Content است.[^2][^1]

این راهکار کاملاً در سطح Portal-UI قابل اجرا است و به استقرار OSGi، تغییرات سروری، `portal-ext.properties` یا دسترسی پایگاه داده نیاز ندارد. بر اساس قواعد این پروژه، چنین رویکردی با محدودیت‌های اجرایی Portal Administrator سازگار است.[^2]

***

## بخش دوم: اصول طراحی و اصلاحات اعمال‌شده

اصلاحات کلیدی نسخه نهایی:

- اصلاح خطاهای `CDATA` در XML تا فایل قابل Import باشد.
- حذف ارجاعات عددی نامعتبر مانند `[78, 114, 131]` که مرجع واقعی نداشتند.
- اصلاح مسیرهای مدیریتی به فرم سازگار با Knowledge Base.
- شفاف‌سازی این نکته که تغییر RTL/LTR در این قالب با ترکیب `locale` و CSS انجام می‌شود، نه با رفتار خودکار هسته Liferay.
- افزودن فیلدهای مهم‌تر برای دیتابیس نخبگان مانند `ORCID`, `ScopusID`, `GoogleScholarURL`.
- کاهش ریسک نمایش ناامن داده‌ها با استفاده از خروجی escape‌شده برای متن ساده و استفاده کنترل‌شده از HTML غنی.
- انتقال CSS به یک بلوک واحد و افزودن توضیح اجرایی برای جلوگیری از تکرار استایل در سناریوهای چند‌نمونه‌ای.
- مستندسازی صریح رفتار SPA: این قالب فعلاً JavaScript ندارد، اما هر توسعه آتی باید با `Liferay.on('endNavigate', init)` سازگار باشد.[^3]

***

## بخش سوم: مسیرهای مدیریتی تأییدشده

بر اساس فایل A، مسیر `Application Display Templates` برابر با `Site Menu → Build → Application Display Templates` است. بر اساس فایل B، Widget مربوط به نمایش مجموعه‌ای از محتواها `Asset Publisher` است.[^1][^2]

برای این سند، مسیرهای اجرایی به‌صورت زیر مستند می‌شوند:

- ایجاد Structure و Template مربوط به Web Content: «اطلاعات کافی در Knowledge Base موجود نیست.»
- ایجاد `Application Display Templates`: بر اساس فایل A، `Site Menu → Build → Application Display Templates`[^2]
- افزودن Widget نمایش لیست پروفایل‌ها: بر اساس فایل B، `Page Add Widget → Content Management → Asset Publisher`[^1]

نکته مهم: چون فایل A مسیر صریح `Structures` و `Templates` مربوط به Web Content را به‌صورت کامل و ردیفی ارائه نکرده، در این سند از نسبت‌دادن قطعی آن مسیرها فراتر از KB خودداری شده است. **این مورد در Knowledge Base تأیید نشده و از صحت آن در نسخه 7.1.3 CE مطمئن نیستم.**

***

## بخش چهارم: ساختار داده پویا نهایی (DDM Structure XML)

در این ساختار، زبان پیش‌فرض `en_US` در نظر گرفته شده تا با ماهیت English Portal سازگار باشد، اما تمام فیلدها برای `fa_IR` و `en_US` تعریف شده‌اند. اگر اولویت محتوایی سایت شما فارسی است، می‌توانید `default-locale` را دوباره به `fa_IR` تغییر دهید.

### فایل `faculty-structure.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<root available-locales="fa_IR,en_US" default-locale="en_US">

    <dynamic-element name="FacultyName" type="text" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[نام و نام خانوادگی]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
            <entry name="tip"><![CDATA[نام کامل استاد به همراه پیشوند علمی، مانند دکتر]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Full Name]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
            <entry name="tip"><![CDATA[Full name with academic title, such as Dr.]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="AcademicRank" type="select" index-type="keyword" repeatable="false">
        <dynamic-element name="Instructor" type="option" value="instructor">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[مربی]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Instructor]]></entry></meta-data>
        </dynamic-element>
        <dynamic-element name="AssistantProfessor" type="option" value="assistant-professor">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[استادیار]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Assistant Professor]]></entry></meta-data>
        </dynamic-element>
        <dynamic-element name="AssociateProfessor" type="option" value="associate-professor">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[دانشیار]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Associate Professor]]></entry></meta-data>
        </dynamic-element>
        <dynamic-element name="Professor" type="option" value="professor">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[استاد تمام]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Professor]]></entry></meta-data>
        </dynamic-element>
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[مرتبه علمی]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Academic Rank]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="Department" type="select" index-type="keyword" repeatable="false">
        <dynamic-element name="BioMedicine" type="option" value="bio-medicine">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[پژوهشکده زیست‌فناوری پزشکی]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Medical Biotechnology Institute]]></entry></meta-data>
        </dynamic-element>
        <dynamic-element name="Agricultural" type="option" value="agricultural">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[پژوهشکده زیست‌فناوری کشاورزی]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Agricultural Biotechnology Institute]]></entry></meta-data>
        </dynamic-element>
        <dynamic-element name="Industry" type="option" value="industry">
            <meta-data locale="fa_IR"><entry name="label"><![CDATA[پژوهشکده زیست‌فناوری صنعت و محیط زیست]]></entry></meta-data>
            <meta-data locale="en_US"><entry name="label"><![CDATA[Industrial and Environmental Biotechnology Institute]]></entry></meta-data>
        </dynamic-element>
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[پژوهشکده متناظر]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Institute / Department]]></entry>
            <entry name="required"><![CDATA[true]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="Email" type="text" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[پست الکترونیک رسمی]]></entry>
            <entry name="tip"><![CDATA[ایمیل دانشگاهی استاد، مانند user@nigeb.ac.ir]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Official Email]]></entry>
            <entry name="tip"><![CDATA[Official academic email address]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="ORCID" type="text" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[شناسه ORCID]]></entry>
            <entry name="tip"><![CDATA[مثال: 0000-0002-1825-0097]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[ORCID]]></entry>
            <entry name="tip"><![CDATA[Example: 0000-0002-1825-0097]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="ScopusID" type="text" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[شناسه Scopus]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Scopus ID]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="GoogleScholarURL" type="text" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[لینک Google Scholar]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Google Scholar URL]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="ProfileImage" type="image" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[تصویر پرسنلی]]></entry>
            <entry name="tip"><![CDATA[تصویر پرسنلی با نسبت مناسب و پس‌زمینه ساده]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Profile Image]]></entry>
            <entry name="tip"><![CDATA[Portrait image with a clean background]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="ResumeFile" type="document_library" index-type="keyword" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[فایل رزومه]]></entry>
            <entry name="tip"><![CDATA[فایل PDF رزومه بارگذاری‌شده در Document Library]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Resume / CV File]]></entry>
            <entry name="tip"><![CDATA[CV PDF file selected from Document Library]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="Biography" type="text_area" index-type="text" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[بیوگرافی کوتاه]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Short Biography]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="ResearchInterests" type="text_html" index-type="text" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[زمینه‌های تحقیقاتی]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Research Interests]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="TeachingAndExperience" type="text_html" index-type="text" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[سوابق آموزشی و اجرایی]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Teaching and Executive Experience]]></entry>
        </meta-data>
    </dynamic-element>

    <dynamic-element name="Publications" type="text_html" index-type="text" repeatable="false">
        <meta-data locale="fa_IR">
            <entry name="label"><![CDATA[انتشارات منتخب]]></entry>
        </meta-data>
        <meta-data locale="en_US">
            <entry name="label"><![CDATA[Selected Publications]]></entry>
        </meta-data>
    </dynamic-element>

</root>
```

بر اساس Knowledge Base، استفاده از فیلدهای Web Content و نمایش آن‌ها از طریق `Asset Publisher` با الگوی کلی پورتال سازگار است. اما نوع دقیق `document_library` و `image` در این ساختار به‌صورت صریح در KB فهرست نشده است؛ **این مورد در Knowledge Base تأیید نشده و از صحت آن در نسخه 7.1.3 CE مطمئن نیستم.**[^1]

***

## بخش پنجم: قالب نمایش نهایی FreeMarker

این قالب به‌صورت ایمن‌تر بازنویسی شده است:

- برای متن‌های ساده از `?html` استفاده شده است.
- برای فیلدهای HTML غنی، خروجی مستقیم حفظ شده تا Rich Text شکسته نشود.
- همه fallbackها با `!"")` یا `?has_content` کنترل شده‌اند.
- CSS زیر همان ریشه یکتای `#w-faculty-profile-root` محدود شده است.
- این نسخه JavaScript ندارد، بنابراین با SPA تداخلی ایجاد نمی‌کند؛ با این حال هر توسعه بعدی باید با الگوی `Liferay.on('endNavigate', init)` انجام شود.[^3]


### فایل `faculty-profile.ftl`

```ftl
<#assign isRtl = (locale.toString()?starts_with("fa")) />
<#assign facultyName = FacultyName.getData()!"" />
<#assign currentRank = AcademicRank.getData()!"" />
<#assign currentDept = Department.getData()!"" />
<#assign biography = Biography.getData()!"" />
<#assign email = Email.getData()!"" />
<#assign profileImage = ProfileImage.getData()!"" />
<#assign resumeFile = ResumeFile.getData()!"" />
<#assign orcid = ORCID.getData()!"" />
<#assign scopusId = ScopusID.getData()!"" />
<#assign scholarUrl = GoogleScholarURL.getData()!"" />
<#assign researchInterests = ResearchInterests.getData()!"" />
<#assign teachingExperience = TeachingAndExperience.getData()!"" />
<#assign publications = Publications.getData()!"" />

<#assign rankLabel = "" />
<#if currentRank == "instructor">
    <#assign rankLabel = isRtl?then("مربی", "Instructor") />
<#elseif currentRank == "assistant-professor">
    <#assign rankLabel = isRtl?then("استادیار", "Assistant Professor") />
<#elseif currentRank == "associate-professor">
    <#assign rankLabel = isRtl?then("دانشیار", "Associate Professor") />
<#elseif currentRank == "professor">
    <#assign rankLabel = isRtl?then("استاد تمام", "Professor") />
</#if>

<#assign deptLabel = "" />
<#if currentDept == "bio-medicine">
    <#assign deptLabel = isRtl?then("پژوهشکده زیست‌فناوری پزشکی", "Medical Biotechnology Institute") />
<#elseif currentDept == "agricultural">
    <#assign deptLabel = isRtl?then("پژوهشکده زیست‌فناوری کشاورزی", "Agricultural Biotechnology Institute") />
<#elseif currentDept == "industry">
    <#assign deptLabel = isRtl?then("پژوهشکده زیست‌فناوری صنعت و محیط زیست", "Industrial and Environmental Biotechnology Institute") />
</#if>

<div id="w-faculty-profile-root" class="${isRtl?then('rtl-mode', 'ltr-mode')}">
    <div class="profile-hero-card">
        <div class="profile-grid">
            <div class="image-col">
                <div class="avatar-wrapper">
                    <#if profileImage?has_content>
                        <img class="faculty-avatar" src="${profileImage?html}" alt="${facultyName?html}" />
                    <#else>
                        <div class="avatar-placeholder" aria-hidden="true">
                            <span class="placeholder-icon">👤</span>
                        </div>
                    </#if>
                </div>
            </div>

            <div class="details-col">
                <h1 class="faculty-title">${facultyName?html}</h1>

                <#if rankLabel?has_content || deptLabel?has_content>
                    <div class="academic-badge-container">
                        <#if rankLabel?has_content>
                            <span class="badge badge-rank">${rankLabel?html}</span>
                        </#if>
                        <#if deptLabel?has_content>
                            <span class="badge badge-dept">${deptLabel?html}</span>
                        </#if>
                    </div>
                </#if>

                <#if biography?has_content>
                    <p class="bio-text">${biography?html}</p>
                </#if>

                <div class="action-buttons">
                    <#if email?has_content>
                        <a href="mailto:${email?html}" class="btn btn-primary" title="${isRtl?then('ارسال ایمیل', 'Send Email')}">
                            <span class="icon" aria-hidden="true">✉️</span>
                            <span>${email?html}</span>
                        </a>
                    </#if>

                    <#if resumeFile?has_content>
                        <a href="${resumeFile?html}" target="_blank" rel="noopener" class="btn btn-accent" title="${isRtl?then('دریافت رزومه', 'Download CV')}">
                            <span class="icon" aria-hidden="true">📄</span>
                            <span>${isRtl?then("دریافت رزومه", "Download CV")}</span>
                        </a>
                    </#if>

                    <#if scholarUrl?has_content>
                        <a href="${scholarUrl?html}" target="_blank" rel="noopener" class="btn btn-secondary" title="Google Scholar">
                            <span class="icon" aria-hidden="true">🔗</span>
                            <span>Google Scholar</span>
                        </a>
                    </#if>
                </div>

                <#if orcid?has_content || scopusId?has_content>
                    <div class="meta-list">
                        <#if orcid?has_content>
                            <div class="meta-item"><strong>ORCID:</strong> ${orcid?html}</div>
                        </#if>
                        <#if scopusId?has_content>
                            <div class="meta-item"><strong>Scopus ID:</strong> ${scopusId?html}</div>
                        </#if>
                    </div>
                </#if>
            </div>
        </div>
    </div>

    <div class="profile-content-sections">
        <#if researchInterests?has_content>
            <div class="content-section">
                <h2 class="section-title">${isRtl?then("زمینه‌های تحقیقاتی", "Research Interests")}</h2>
                <div class="rich-text-content">
                    ${researchInterests}
                </div>
            </div>
        </#if>

        <#if teachingExperience?has_content>
            <div class="content-section">
                <h2 class="section-title">${isRtl?then("سوابق آموزشی و اجرایی", "Teaching and Executive Experience")}</h2>
                <div class="rich-text-content">
                    ${teachingExperience}
                </div>
            </div>
        </#if>

        <#if publications?has_content>
            <div class="content-section">
                <h2 class="section-title">${isRtl?then("انتشارات منتخب", "Selected Publications")}</h2>
                <div class="rich-text-content">
                    ${publications}
                </div>
            </div>
        </#if>
    </div>
</div>

<style>
#w-faculty-profile-root {
    --nigeb-navy: #003366;
    --nigeb-green: #239F40;
    --nigeb-white: #FFFFFF;
    --nigeb-gray-dark: #0F172A;
    --nigeb-gray-light: #F8FAFC;
    --nigeb-border: #E1E1E1;
    --nigeb-muted: #475569;

    font-family: 'Montserrat', 'Segoe UI', Tahoma, sans-serif;
    color: var(--nigeb-gray-dark);
    line-height: 1.8;
    background-color: var(--nigeb-white);
    padding: 20px;
    border-radius: 12px;
}

#w-faculty-profile-root.rtl-mode {
    direction: rtl;
    text-align: right;
}

#w-faculty-profile-root.ltr-mode {
    direction: ltr;
    text-align: left;
}

#w-faculty-profile-root .profile-hero-card {
    background: var(--nigeb-gray-light);
    border: 1px solid var(--nigeb-border);
    border-radius: 16px;
    padding: 30px;
    margin-bottom: 30px;
}

#w-faculty-profile-root .profile-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 30px;
    align-items: center;
}

#w-faculty-profile-root .image-col {
    flex: 0 0 200px;
    max-width: 200px;
}

#w-faculty-profile-root .avatar-wrapper {
    width: 200px;
    height: 200px;
    border-radius: 12px;
    overflow: hidden;
    border: 4px solid var(--nigeb-white);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    background-color: #E2E8F0;
}

#w-faculty-profile-root .faculty-avatar {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

#w-faculty-profile-root .avatar-placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    height: 100%;
    font-size: 64px;
    background-color: var(--nigeb-border);
}

#w-faculty-profile-root .details-col {
    flex: 1;
    min-width: 300px;
}

#w-faculty-profile-root .faculty-title {
    font-size: 28px;
    font-weight: 700;
    color: var(--nigeb-navy);
    margin: 0 0 15px 0;
}

#w-faculty-profile-root .academic-badge-container {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 20px;
}

#w-faculty-profile-root .badge {
    padding: 6px 16px;
    font-size: 13px;
    font-weight: 600;
    border-radius: 30px;
    display: inline-block;
}

#w-faculty-profile-root .badge-rank {
    background-color: #E0F2FE;
    color: var(--nigeb-navy);
}

#w-faculty-profile-root .badge-dept {
    background-color: #DCFCE7;
    color: var(--nigeb-green);
}

#w-faculty-profile-root .bio-text {
    font-size: 15px;
    color: var(--nigeb-muted);
    margin-bottom: 25px;
}

#w-faculty-profile-root .action-buttons {
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 15px;
}

#w-faculty-profile-root .btn {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 10px 20px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 600;
    text-decoration: none;
    transition: all 0.2s ease;
}

#w-faculty-profile-root .btn-primary {
    background-color: var(--nigeb-navy);
    color: var(--nigeb-white);
}

#w-faculty-profile-root .btn-primary:hover {
    background-color: #03224c;
    color: var(--nigeb-white);
}

#w-faculty-profile-root .btn-accent {
    background-color: var(--nigeb-green);
    color: var(--nigeb-white);
}

#w-faculty-profile-root .btn-accent:hover {
    background-color: #1a8332;
    color: var(--nigeb-white);
}

#w-faculty-profile-root .btn-secondary {
    background-color: #E1E1E1;
    color: var(--nigeb-gray-dark);
}

#w-faculty-profile-root .btn-secondary:hover {
    background-color: #CFCFCF;
    color: var(--nigeb-gray-dark);
}

#w-faculty-profile-root .meta-list {
    margin-top: 10px;
}

#w-faculty-profile-root .meta-item {
    font-size: 14px;
    color: var(--nigeb-muted);
    margin-bottom: 6px;
}

#w-faculty-profile-root .content-section {
    margin-bottom: 40px;
}

#w-faculty-profile-root .section-title {
    font-size: 20px;
    font-weight: 700;
    color: var(--nigeb-navy);
    margin-bottom: 20px;
}

#w-faculty-profile-root.rtl-mode .section-title {
    border-right: 4px solid var(--nigeb-green);
    padding-right: 12px;
}

#w-faculty-profile-root.ltr-mode .section-title {
    border-left: 4px solid var(--nigeb-green);
    padding-left: 12px;
}

#w-faculty-profile-root .rich-text-content {
    background: var(--nigeb-white);
    border: 1px solid var(--nigeb-border);
    border-radius: 12px;
    padding: 25px;
    font-size: 15px;
}

@media (max-width: 768px) {
    #w-faculty-profile-root .profile-grid {
        flex-direction: column;
        text-align: center;
        justify-content: center;
    }

    #w-faculty-profile-root .image-col {
        margin: 0 auto;
    }

    #w-faculty-profile-root .academic-badge-container,
    #w-faculty-profile-root .action-buttons {
        justify-content: center;
    }

    #w-faculty-profile-root.rtl-mode .section-title,
    #w-faculty-profile-root.ltr-mode .section-title {
        border-right: 0;
        border-left: 0;
        padding-right: 0;
        padding-left: 0;
    }
}
</style>
```


***

## بخش ششم: ملاحظات اجرایی مهم

### 1) درباره CSS داخل Template

این قالب قابل استفاده است، اما اگر چندین پروفایل در یک صفحه با همین Template رندر شوند، بلوک `<style>` نیز تکرار می‌شود. برای یک سناریوی single profile این مسئله قابل‌قبول است، اما برای لیست‌های طولانی راه‌حل بهتر انتقال CSS به Theme یا سطح مشترک صفحه است. چون شما دسترسی سرور ندارید، بهترین workaround در سطح Portal-UI استفاده از CSS سفارشی در Look \& Feel یا طراحی خروجی به‌شکلی است که تعداد نمونه‌های هم‌زمان کمتر باشد.

### 2) درباره HTML غنی

فیلدهای `ResearchInterests`، `TeachingAndExperience` و `Publications` عمداً به‌صورت raw چاپ شده‌اند تا Rich Text از بین نرود. این تصمیم فقط زمانی امن است که ورودی این فیلدها توسط مدیران محتوا و از ویرایشگرهای کنترل‌شده وارد شود.

### 3) درباره JavaScript و SPA

این نسخه JavaScript ندارد، بنابراین با Senna.js درگیر نمی‌شود. بر اساس سند معماری، هر JS آینده باید به‌جای `DOMContentLoaded` با الگوی `init()` و `Liferay.on('endNavigate', init)` نوشته شود.[^3]

### 4) درباره Asset Publisher

بر اساس فایل B، `Asset Publisher` Widget معتبر برای نمایش Web Content است. اگر هدف شما نمایش فهرست اساتید به‌صورت چندکاره و قابل فیلتر است، استفاده از `Asset Publisher` مناسب است؛ اگر هدف نمایش یک پروفایل منفرد است، استفاده از نمایش مستقیم Web Content نیز عملی‌تر خواهد بود.[^1]

***

## بخش هفتم: نسخه اجرایی به فرمت `plan.md`

# Faculty Profile DDM + FTL

**Preconditions:**

- Portal بر پایه Liferay 7.1.3-CE-GA4 باشد.
- کاربر دارای دسترسی Portal Administrator یا دسترسی لازم برای Web Content و Page Configuration باشد.
- محتوای دوزبانه `fa_IR` و `en_US` در سایت فعال باشد.
- برای نمایش گروهی پروفایل‌ها، Widget `Asset Publisher` در دسترس باشد.[^1]

**KB-Confirmed Admin UI Paths:**

- بر اساس فایل [A-LIFERAY-ADMIN-MAP]، مسیر `Site Menu → Build → Application Display Templates` برای ADT تأیید شده است.[^2]
- بر اساس فایل [B-LIFERAY-WIDGETS]، مسیر افزودن `Asset Publisher` برابر `Page Add Widget → Content Management → Asset Publisher` است.[^1]
- اطلاعات کافی در Knowledge Base موجود نیست برای اینکه مسیر دقیق `Structures` و `Templates` مربوط به Web Content را با قطعیت ۱۰۰٪ در این نسخه مستند کنم.

**Execution Steps:**

1. فایل XML بالا را با نام `faculty-structure.xml` ذخیره کنید.
2. Structure مربوط به Faculty Profile را در بخش Web Content ایجاد و XML را Import کنید.
3. قالب FTL بالا را با نام `faculty-profile.ftl` ایجاد و به همان Structure متصل کنید.
4. یک یا چند Web Content بر اساس این Structure بسازید و داده‌های فارسی و انگلیسی را تکمیل کنید.
5. برای نمایش لیست، `Asset Publisher` را روی صفحه قرار دهید و Scope و فیلتر آن را روی محتوای Faculty Profile تنظیم کنید.[^1]
6. در صورت نیاز به نمایش تکی، همان Web Content را مستقیماً در صفحه نمایش دهید.
7. بررسی کنید که در هر دو locale، عنوان‌ها، badgeها، و جهت متن درست نمایش داده شوند.

**Paste Locations:**

- محتوای XML در فایل `faculty-structure.xml`.
- محتوای FTL در Template مربوط به Web Content.
- در صورت تصمیم برای کاهش تکرار CSS، بخش `<style>` به CSS سفارشی Theme / Look \& Feel در سطح Portal-UI منتقل شود.

**Test \& Rollback:**

- یک رکورد آزمایشی با داده‌های `fa_IR` و `en_US` بسازید.
- نبودن `Email`، `ResumeFile` و `ProfileImage` را تست کنید تا چیدمان نشکند.
- نمایش صحیح `Asset Publisher` را برای یک آیتم و چند آیتم جداگانه تست کنید.[^1]
- اگر خروجی نامطلوب بود، Template را به نسخه قبلی برگردانید یا CSS داخلی را موقتاً حذف کنید.

**Risks:**

- نوع‌های `document_library` و `image` در XML در Knowledge Base به‌صورت صریح تأیید نشده‌اند؛ این مورد نیازمند تست عملی در همین پورتال است.
- چاپ raw برای Rich Text به کیفیت و سلامت ورودی وابسته است.
- استفاده از CSS داخلی در لیست‌های طولانی باعث تکرار استایل می‌شود.
- این مورد در Knowledge Base تأیید نشده و از صحت آن در نسخه 7.1.3 CE مطمئن نیستم: مسیر دقیق UI برای Import Structure و ساخت Template Web Content در این نسخه، فراتر از آنچه KB صریحاً مستند کرده است.

***

این نسخه نهایی، از نظر فنی بسیار سالم‌تر، شفاف‌تر و قابل‌استفاده‌تر از سند اولیه است. اگر بخواهید، در گام بعدی همین سند را به نسخه کاملاً آماده تحویل با فرمت `plan.md` و بدون توضیحات اضافی بازنویسی می‌کنم.[^3][^2][^1]
<span style="display:none">[^4]</span>

<div align="center">⁂</div>

[^1]: B-LIFERAY-WIDGETS.md

[^2]: A-LIFERAY-ADMIN-MAP.md

[^3]: snd-jm-m-mry-w-TrHy-nwbry.md

[^4]: D-LIFERAY-DISCREPANCIES.md


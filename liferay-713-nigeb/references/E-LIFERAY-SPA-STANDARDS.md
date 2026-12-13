# راهنمای جامع استاندارد توسعه جاوااسکریپت در محیط SPA (Senna.js)
## ویژه پورتال Liferay 7.1.3 CE GA4 (پروژه بازطراحی وب‌سایت NIGEB)

این سند به عنوان راهنمای رسمی توسعه‌دهندگان (Front-end Developer & Gatekeeper) پورتال پژوهشگاه ملی مهندسی ژنتیک و زیست‌فناوری تدوین شده است تا از تداخل اسکریپت‌ها، نشت حافظه (Memory Leaks) و از کار افتادن المان‌های تعاملی در هنگام جابه‌جایی صفحات تحت سیستم تک‌صفحه‌ای (SPA) پورتال جلوگیری کند.

---

### ۱. ریشه مشکل: چرا اسکریپت‌های کلاسیک در لایفری کار نمی‌کنند؟
لایفری نسخه 7.1.3-CE-GA4 به صورت پیش‌فرض از موتور **Senna.js** برای ناوبری سریع و بدون بارگذاری مجدد کل صفحه (SPA) استفاده می‌کند.
در این مکانیزم تعاملی:
* رویدادهای سنتی مرورگر مانند `window.onload` یا `document.addEventListener('DOMContentLoaded', ...)` **فقط یک‌بار** (در اولین ورود کاربر به کل پورتال) اجرا می‌شوند.
* در ناوبری‌های بعدی و کلیک روی منوها، Senna.js فقط محتوای بدنه اصلی صفحات و پورتلت‌های جدید را به صورت ایجکس (AJAX) فراخوانی کرده و جایگزین بخش قبلی می‌کند.
* در نتیجه، تمام گوش‌به‌زنگ‌های رویداد (Event Listeners) که روی المان‌های حذف‌شده در صفحه قبلی بایند شده بودند، از بین می‌روند و اسکریپت‌های راه‌اندازی صفحه مقصد نیز اجرا نمی‌شوند. این امر باعث می‌شود المان‌های تعاملی مانند اسلایدرها، شمارشگرهای بنتو، مگامنوها و ابزارهای جستجو در صفحه جدید کاملاً از کار بیفتند.

---

### ۲. راهکار استاندارد: هوک بومی لایفری (`endNavigate`)
برای حل ریشه‌ای این مشکل و بازگرداندن پویایی به قالب فری‌مارکر (FreeMarker Layout) و تم لایفری، باید تمام توابع راه‌اندازی کدهای جاوااسکریپت فرانت‌اند خود را به رویداد `endNavigate` پورتال لایفری متصل کنیم:

```javascript
Liferay.on('endNavigate', function(event) {
    // این کدی است که پس از هر بار جابه‌جایی موفقیت‌آمیز صفحه در معماری SPA اجرا می‌شود
    initNigebTheme();
});
```

> **نکته مهم:** برای جلوگیری از تجمع (stacking) هندلرها در طول عمر یک session طولانی، همواره باید یک هوک `Liferay.detach()` متقارن با `Liferay.on()` تعریف شود (به بخش ۴، الگو ۱ مراجعه کنید).

---

### ۳. الگوی طلایی ایدم‌پوتنسی (Idempotency) و گارد تکرار رویداد
یکی از چالش‌های بزرگ رویداد `endNavigate` این است که در جابه‌جایی‌های متوالی کاربر، ممکن است یک اسکریپت **چندین بار متوالی** به یک المان بایند (Bind) شود. این پدیده تحت عنوان "تله اتصال چندباره" (Double Binding Trap) شناخته می‌شود که علاوه بر کند کردن مرورگر، باعث باگ‌های رفتاری عجیب در کلیک‌ها می‌شود.

برای تضمین پایداری (Idempotency)، پیاده‌سازی گاردها و چک‌لیست‌های زیر الزامی است:

#### الف) استفاده از گارد گلوبال (Global Guard)
یک پرچم سراسری روی آبجکت `window` تعریف می‌کنیم تا مطمئن شویم گوش‌به‌زنگ‌های عمومی سطح پنجره (مانند رویداد اسکرول یا ریسایز) فقط یک‌بار ثبت می‌شوند:

```javascript
if (!window.__nigebGlobalBound) {
    window.__nigebGlobalBound = true;

    // ثبت رویدادهایی که نیاز به تکرار ندارند (مانند رویدادهای سراسری پنجره)
    window.addEventListener('resize', debouncedResize);
}
```

#### ب) استفاده از گارد ویژگی المان (`data-nigeb-bound`)
برای المان‌های پویا (مانند دکمه‌ها، فرم‌ها یا منوی ناوبری)، قبل از افزودن `EventListener` بررسی می‌کنیم که آیا قبلاً این رویداد روی آن المان ثبت شده است یا خیر. این الگو مستقیماً در کدهای صفحه لندینگ نایب استفاده شده است:

```javascript
function initStickyHeader() {
    const header = document.querySelector('#w-iscc-root .sticky-header');
    if (!header || header.getAttribute('data-nigeb-bound') === '1') return;

    // ثبت صفت گارد برای جلوگیری از بایند مجدد در جابه‌جایی‌های بعدی SPA
    header.setAttribute('data-nigeb-bound', '1');
    header.addEventListener('click', function() {
        // منطق باز و بسته شدن سایدبار یا منو
    });
}
```

#### ج) جلوگیری از راه‌اندازی مجدد کتابخانه‌ها (مانند Swiper.js)
اگر یک اسلایدر Swiper از قبل راه‌اندازی شده باشد، راه‌اندازی مجدد آن بدون نابود کردن نمونه قبلی باعث بروز باگ بصری شدید و عدم حرکت خودکار می‌شود. باید از گارد کلاس یا صفت استفاده کنیم:

```javascript
function initNigebSliders() {
    const swiperEl = document.querySelector('.swiper-container');
    if (!swiperEl) return;

    // گارد بررسی وضعیت راه‌اندازی Swiper
    if (swiperEl.classList.contains('swiper-initialized')) {
        return;
    }

    new Swiper(swiperEl, {
        loop: true,
        autoplay: { delay: 4000 },
    });
}
```

> ⚠️ **needs_verification:** نام کلاس `swiper-initialized` بر اساس نسخه‌های رایج Swiper.js تأیید شده، اما در صورت استفاده از نسخه خاصی از این کتابخانه در پروژه NIGEB، باید نام دقیق کلاس یا پرچم init از مستندات همان نسخه راستی‌آزمایی شود.

---

### ۴. الگوهای کدنویسی و کدهای عملیاتی فرانت‌اند

#### الگو ۱: ساختار استاندارد فایل جاوااسکریپت لایفری (IIFE + SPA Safe)
برای ایزوله‌سازی متغیرها، جلوگیری از نشت آن‌ها به فضای نام گلوبال و سازگاری کامل با Senna.js، کدهای تعاملی پورتال NIGEB را به فرمت استاندارد زیر پیاده‌سازی می‌کنیم:

```javascript
(function() {
    'use strict';

    // تابع اصلی راه‌اندازی المان‌ها
    function initNigebLanding() {
        initStickyHeader();
        initNigebSliders();
        initBentoCounters();
    }

    function initStickyHeader() {
        const header = document.getElementById('nigeb-header');
        if (!header || header.hasAttribute('data-nigeb-bound')) return;
        header.setAttribute('data-nigeb-bound', '1');

        let lastScroll = 0;
        window.addEventListener('scroll', function() {
            let currentScroll = window.pageYOffset;
            if (currentScroll > lastScroll && currentScroll > 100) {
                header.classList.add('header-hidden'); // پنهان شدن منو در اسکرول به پایین
            } else {
                header.classList.remove('header-hidden'); // آشکار شدن در اسکرول به بالا
            }
            lastScroll = currentScroll;
        });
    }

    // اتصال هوشمند به چرخه حیات SPA لایفری
    if (typeof Liferay !== 'undefined') {
        Liferay.on('endNavigate', initNigebLanding);

        // ✅ اصلاح: پاکسازی هندلر هنگام تخریب پورتلت
        // جلوگیری از انباشت (stacking) چندباره Liferay.on در طول عمر session
        Liferay.on('destroyPortlet', function() {
            Liferay.detach('endNavigate', initNigebLanding);
        });
    }

    // ⚠️ اصلاح: این خط فقط برای اولین ورود مستقیم کاربر به URL اجرا می‌شود
    // (زمانی که کل صفحه از سرور بارگذاری شود، نه در ناوبری‌های بعدی SPA)
    // در ناوبری‌های داخلی، Senna.js این رویداد را دوباره فایر نمی‌کند و initNigebLanding
    // تنها از طریق هوک endNavigate بالا صدا زده خواهد شد.
    document.addEventListener('DOMContentLoaded', initNigebLanding);
})();
```

#### الگو ۲: مدیریت اسلایدر بی‌نهایت (Infinite Marquee) و پاکسازی درخواست فریم (Animation Frame Cleanup)
صفحه فرود بین‌الملل (ISCC) دارای یک اسلایدر همکاران بی‌نهایت است که با متد متحرک بومی جاوااسکریپت کار می‌کند. اگر کاربر صفحه را ترک کند، بدون سیستم پاکسازی، تابع متحرک کماکان در پس‌زمینه و روی حافظه مرورگر در حال اجرا خواهد بود و منجر به نشت شدید حافظه (Memory Leak) در پورتال می‌شود.

با استفاده از هوک‌های `startNavigate` و `endNavigate` همگام با متد `cancelAnimationFrame` این تداخل را برطرف می‌کنیم.

> ⚠️ **اصلاح مهم:** استفاده از `<@portlet.namespace />` (سینتکس FreeMarker) درون فایل جاوااسکریپت خالص (.js) نادرست است و در Runtime خطا می‌دهد. این تگ فقط داخل فایل‌های `.ftl` قابل پردازش است. راه‌حل صحیح، انتقال namespace به DOM از طریق یک `data-attribute` در تمپلیت FreeMarker و خوانش آن در فایل JS خارجی است:

```html
<!-- در فایل FreeMarker (.ftl) — namespace را به DOM منتقل می‌کنیم -->
<div id="nigeb-marquee-root" data-namespace="<@portlet.namespace />">
    <div id="partnersContainer" class="marquee-track">
        <!-- محتوای اسلایدر -->
    </div>
</div>
```

```javascript
// فایل JS خارجی (.js) — کاملاً مستقل از FreeMarker
(function() {
    let animationFrameId = null;
    let isPaused = false;

    function initInfiniteMarquee() {
        const root = document.getElementById('nigeb-marquee-root');
        if (!root) return;

        // ✅ خواندن namespace از data-attribute به‌جای تگ FreeMarker مستقیم
        const ns = root.getAttribute('data-namespace') || '';
        const container = document.getElementById(ns + 'partnersContainer');

        if (!container || container.hasAttribute('data-marquee-active')) return;
        container.setAttribute('data-marquee-active', '1');

        let scrollPos = 0;
        const scrollWidth = container.scrollWidth;

        function animate() {
            if (!isPaused) {
                scrollPos += 1;
                // ریست اسکرول پس از رسیدن به یک‌سوم طول (سازگار با تکرار سه‌گانه فری‌مارکر)
                if (scrollPos >= scrollWidth / 3) {
                    scrollPos = 0;
                }
                container.scrollLeft = scrollPos;
            }
            animationFrameId = requestAnimationFrame(animate);
        }

        animate();

        // رویدادهای هاور برای توقف متحرک اسلایدر
        container.addEventListener('mouseenter', () => isPaused = true);
        container.addEventListener('mouseleave', () => isPaused = false);
    }

    // ✅ هوک پاکسازی (Cleanup Hook) — اصلاح‌شده: ریست کامل state
    function cleanupMarquee() {
        // ۱. متوقف کردن موتور انیمیشن
        if (animationFrameId) {
            cancelAnimationFrame(animationFrameId);
            animationFrameId = null;
        }

        // ۲. ریست پرچم توقف برای اجرای صحیح در بار بعد
        isPaused = false;

        // ۳. حذف گارد از DOM تا در بازگشت مجدد کاربر، init از نو انجام شود
        const root = document.getElementById('nigeb-marquee-root');
        if (root) {
            const ns = root.getAttribute('data-namespace') || '';
            const container = document.getElementById(ns + 'partnersContainer');
            if (container) {
                container.removeAttribute('data-marquee-active');
            }
        }
    }

    if (typeof Liferay !== 'undefined') {
        Liferay.on('endNavigate', initInfiniteMarquee);
        // خروج از صفحه و آغاز ناوبری Senna.js: پاکسازی کامل قبل از تخریب DOM
        Liferay.on('startNavigate', cleanupMarquee);

        // پاکسازی نهایی هنگام تخریب کامل پورتلت (خروج از سایت یا reload)
        Liferay.on('destroyPortlet', function() {
            cleanupMarquee();
            Liferay.detach('endNavigate', initInfiniteMarquee);
            Liferay.detach('startNavigate', cleanupMarquee);
        });
    }

    document.addEventListener('DOMContentLoaded', initInfiniteMarquee);
})();
```

#### الگو ۳: الگوی واگذاری رویداد (Event Delegation) برای محتواهای فیلتر شونده
در پورتلت‌هایی مثل دیتابیس اساتید و لیست اخبار (که محتوای آن‌ها با فیلتر فاست یا ایجکس مدام بازنشانی می‌شود و المان‌ها از نو رندر می‌شوند)، بایند کردن مستقیم کلیک کارایی ندارد. الگوی استاندارد، استفاده از واگذاری رویداد به ریشه پایدار پورتلت است:

```javascript
// بایند کردن کلیک روی کانتینر ریشه پایدار که هیچگاه با ایجکس حذف نمی‌شود
document.querySelector('#w-iscc-root').addEventListener('click', function(event) {
    const targetButton = event.target.closest('.js-btn-details');
    if (targetButton) {
        // این دکمه پس از فیلتر داینامیک پورتلت ساخته شده، اما کلیک آن به درستی کار می‌کند
        const facultyId = targetButton.getAttribute('data-id');
        openFacultyModal(facultyId);
    }
});
```

---

### ۵. چک‌لیست نهایی تست سازگاری با SPA لایفری (QA Verification)
در پایان فاز ۲ (توسعه پورتال فارسی) و فاز ۳ (پورتال انگلیسی)، ناظر کیفیت (Gatekeeper) باید آزمون‌های زیر را اجرا کند:

1. **تست بازگشت (Back/Forward Test):** با دکمه‌های بازگشت و جلوی مرورگر بین صفحات ملی و بین‌الملل حرکت کنید. بررسی کنید که آیا اسلایدرها و المان‌ها بدون نیاز به رفرش دستی صفحه (`Ctrl+F5`) کار می‌کنند؟
2. **تست تکرار کلیک (Double Bind Test):** ۵ بار متوالی روی یک منو کلیک کنید. با استفاده از ابزار Developer Tools مرورگر بررسی کنید که رویدادها چند بار بایند شده‌اند (نباید شاهد اجرای چندباره‌ی یک اکشن باشیم).
3. **ممیزی خطای کنسول (Console Leak Check):** در کل مسیر حرکت کاربر در صفحات پورتال، نباید هیچ خطای قرمزرنگ تعاملی (مانند `TypeError: Cannot read property of null` یا `Already initialized`) در تب Console مرورگر ثبت شود.
4. **✅ تست جدید — بررسی Handler Stacking:** با استفاده از Chrome DevTools (تب Elements > Event Listeners)، پس از ۱۰ بار ناوبری متوالی بین صفحات، تعداد Listenerهای ثبت‌شده روی `window` و `document` را بررسی کنید. این عدد نباید با تعداد ناوبری‌ها به‌صورت خطی افزایش یابد.
5. **✅ تست جدید — بررسی Reset صحیح Marquee:** به صفحه ISCC بروید، اسلایدر را در وسط مسیر متوقف کنید (با هاور)، به صفحه دیگر بروید و برگردید. اسلایدر باید مجدداً از حالت اولیه (`scrollPos = 0`) شروع به حرکت کند، نه از حالت قبلی.

---

### ۶. منابع و پایه‌های فنی

| # | موضوع | منبع |
|---|---|---|
| 1 | رفتار Senna.js در معماری SPA لایفری | مستندات رسمی Liferay 7.1 Developer Network |
| 2 | رویدادهای `endNavigate` و `startNavigate` | Liferay Frontend Developer Guide |
| 3 | الگوی IIFE و Scope Isolation | MDN Web Docs — IIFE |
| 4 | متد `cancelAnimationFrame` و مدیریت حافظه | MDN Web Docs — Window.cancelAnimationFrame |
| 5 | الگوی Event Delegation | MDN Web Docs — Event Bubbling & Delegation |
| 6 | سینتکس `<@portlet.namespace />` در FreeMarker | Liferay FreeMarker Template Variables Reference |

> توضیح: ارجاعات عددی پراکنده نسخه قبلی سند (مانند [1, 30, 39]) که بدون فهرست منبع بودند، حذف و با جدول منابع فوق جایگزین شدند تا قابلیت ردیابی و اعتبارسنجی فنی سند افزایش یابد.

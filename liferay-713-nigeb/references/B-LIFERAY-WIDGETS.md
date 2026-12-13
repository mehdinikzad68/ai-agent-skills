# Liferay 7.1.3-CE-GA4 — Widgets & Portlets Map

> **مرجع**: لیست ویجت‌ها، Portlet IDها و مسیرهای اضافه کردن به صفحه
> **مخاطب اصلی**: Architect, Builder
> **نسخه**: 7.1.3-CE-GA4 | **تاریخ تولید**: 2026-04-10

## Widget Category: Content Management

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Asset Publisher** | Page → Add Widget → Content Management → Asset Publisher | `com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet` | `com.liferay.asset.publisher.web` | Web Content, Documents and Media, Blogs, Categories, Tags | 0.90 | پرکاربردترین ویجت لایف‌ری برای نمایش محتوای پویا. امکان فیلتر بر اساس نوع محتوا، دسته‌بندی، تگ، و ساختار. پشتیبانی از... |
| 2 | **Web Content Display** | Page → Add Widget → Content Management → Web Content Display | `com_liferay_journal_content_web_portlet_JournalContentPortlet` | `com.liferay.journal.content.web` | Web Content, Application Display Templates | 0.90 | ویجت نمایش یک محتوای وب مشخص در صفحه. تفاوت با Asset Publisher: این ویجت فقط یک مقاله خاص را نمایش می‌دهد. پشتیبانی ا... |
| 3 | **Blogs Aggregator** | Page → Add Widget → Content Management → Blogs Aggregator | `com_liferay_blogs_web_portlet_BlogsAgreggatorPortlet` | `com.liferay.blogs.web` | Blogs, Asset Publisher | 0.90 | تجمیع و نمایش مطالب بلاگ از چندین سایت یا کاربر مختلف. قابلیت فیلتر بر اساس سازمان، سایت و کاربر. پشتیبانی از Display... |
| 4 | **Categories Navigation** | Page → Add Widget → Content Management → Categories Navigation | `com_liferay_asset_categories_navigation_web_portlet_AssetCategoriesNavigationPortlet` | `com.liferay.asset.categories.navigation.web` | Categories, Asset Publisher, Web Content | 0.90 | نمایش درختی دسته‌بندی‌ها (Categories) برای ناوبری محتوا. امکان انتخاب Vocabulary خاص برای نمایش. با کلیک روی هر دسته‌... |
| 5 | **Tags Navigation** | Page → Add Widget → Content Management → Tags Navigation | `com_liferay_asset_tags_navigation_web_portlet_AssetTagsNavigationPortlet` | `com.liferay.asset.tags.navigation.web` | Tags, Asset Publisher, Tag Cloud | 0.90 | نمایش لیست تگ‌ها برای ناوبری و فیلتر محتوا. با کلیک روی هر تگ، محتوای دارای آن تگ نمایش داده می‌شود. تنظیمات شامل حدا... |
| 6 | **Tag Cloud** | Page → Add Widget → Content Management → Tag Cloud | `com_liferay_asset_tags_navigation_web_portlet_AssetTagsCloudPortlet` | `com.liferay.asset.tags.navigation.web` | Tags, Tags Navigation, Asset Publisher | 0.90 | نمایش تگ‌ها به صورت ابر تگ (Tag Cloud) با اندازه متناسب با تعداد استفاده. تگ‌های پرکاربردتر بزرگ‌تر نمایش داده می‌شون... |
| 7 | **Related Assets** | Page → Add Widget → Content Management → Related Assets | `com_liferay_asset_publisher_web_portlet_RelatedAssetsPortlet` | `com.liferay.asset.publisher.web` | Asset Publisher, Web Content, Blogs, Documents and Media | 0.90 | نمایش خودکار محتوای مرتبط با آیتم فعلی صفحه بر اساس Related Assets تعریف شده. هم‌ماژول با Asset Publisher. ارتباط بین... |
| 8 | **Recent Content** | Page → Add Widget → Content Management → Recent Content | `com_liferay_asset_publisher_web_portlet_RecentContentPortlet` | `com.liferay.asset.publisher.web` | Asset Publisher, Web Content, Blogs, Documents and Media | 0.90 | نمایش آخرین محتواهای ایجاد یا ویرایش شده در سایت. هم‌ماژول با Asset Publisher. مرتب‌سازی بر اساس تاریخ ایجاد یا آخرین... |
| 9 | **Media Gallery** | Page → Add Widget → Content Management → Media Gallery | `com_liferay_document_library_web_portlet_IGDisplayPortlet` | `com.liferay.document.library.web` | Documents and Media, Gallery Display | 0.92 | ویجت استاندارد Liferay برای نمایش تصاویر و رسانه‌ها به صورت گالری. زیرمجموعه Documents and Media. نمایش فایل‌های تصوی... |
| 10 | **Polls Display** | Page → Add Widget → Content Management → Polls Display | `com_liferay_polls_web_portlet_PollsDisplayPortlet` | `com.liferay.polls.web` | Polls, Forms | 0.90 | نمایش نظرسنجی در صفحات سایت. انتخاب یک نظرسنجی از Polls و نمایش آن. نمایش نتایج به صورت نمودار بعد از رأی‌دادن. جفت A... |

## Widget Category: Collaboration

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Calendar** | Page → Add Widget → Collaboration → Calendar | `com_liferay_calendar_web_portlet_CalendarPortlet` | `com.liferay.calendar.web` | Workflow, Notifications | 0.90 | تقویم و مدیریت رویدادها. قابلیت ایجاد رویداد، دعوت کاربران، تکرار رویداد، و یکپارچه‌سازی با Workflow. نمای روزانه، هف... |
| 2 | **Blogs (Widget)** | Page → Add Widget → Collaboration → Blogs | `com_liferay_blogs_web_portlet_BlogsPortlet` | `com.liferay.blogs.web` | Blogs, Blogs Aggregator, Recent Bloggers, Asset Publisher | 0.92 | ویجت نمایش پست‌های وبلاگ در صفحات سایت. هم‌ماژول با Blogs Admin. نمایش لیست پست‌ها با تصویر کاور، خلاصه و تاریخ انتشا... |
| 3 | **Blogs Aggregator** | Page → Add Widget → Collaboration → Blogs Aggregator | `com_liferay_blogs_web_portlet_BlogsAgreggatorPortlet` | `com.liferay.blogs.web` | Blogs, Blogs (Widget), Recent Bloggers | 0.90 | تجمیع و نمایش پست‌های وبلاگ از چندین سایت یا سازمان مختلف در یک ویجت. هم‌ماژول با Blogs. امکان فیلتر بر اساس سازمان ی... |
| 4 | **Bookmarks** | Page → Add Widget → Collaboration → Bookmarks | `com_liferay_bookmarks_web_portlet_BookmarksPortlet` | `com.liferay.bookmarks.web` | Documents and Media, Categories, Tags | 0.90 | مدیریت و اشتراک‌گذاری لینک‌های مفید (بوکمارک) بین کاربران سایت. ساختار پوشه‌بندی برای دسته‌بندی لینک‌ها. پشتیبانی از ... |
| 5 | **Recent Bloggers** | Page → Add Widget → Collaboration → Recent Bloggers | `com_liferay_blogs_web_portlet_RecentBloggersPortlet` | `com.liferay.blogs.web` | Blogs, Blogs (Widget), Blogs Aggregator | 0.90 | نمایش لیست کاربرانی که اخیراً پست وبلاگ منتشر کرده‌اند. هم‌ماژول با Blogs. نمایش تصویر پروفایل، نام کاربر و تعداد پست... |
| 6 | **Dynamic Data Lists Display** | Page → Add Widget → Collaboration → Dynamic Data Lists Display | `com_liferay_dynamic_data_lists_web_portlet_DDLDisplayPortlet` | `com.liferay.dynamic.data.lists.web` | Dynamic Data Lists, Forms, Application Display Templates | 0.88 | نمایش لیست‌های داده پویا در صفحات سایت. انتخاب یک DDL Record Set و نمایش رکوردها. پشتیبانی از Application Display Tem... |

## Widget Category: Search

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Search Bar** | Page → Add Widget → Search → Search Bar | `com_liferay_portal_search_web_search_bar_portlet_SearchBarPortlet` | `com.liferay.portal.search.web` | Search Results, Suggestions, Search Options | 0.95 | نوار جستجوی اصلی پورتال. امکان تنظیم destination page برای نمایش نتایج. پشتیبانی از جستجوی پیشنهادی (suggestions). قا... |
| 2 | **Search Results** | Page → Add Widget → Search → Search Results | `com_liferay_portal_search_web_portlet_SearchResultsPortlet` | `com.liferay.portal.search.web` | Search Bar, Sort, Custom Facet, Asset Publisher | 0.95 | نمایش نتایج جستجو. تنظیمات شامل تعداد نتایج در هر صفحه، نمایش خلاصه، هایلایت کلمات کلیدی. کار با تمام فاست‌ها برای فی... |
| 3 | **Search Options** | Page → Add Widget → Search → Search Options | `com_liferay_portal_search_web_portlet_SearchOptionsPortlet` | `com.liferay.portal.search.web` | Search Bar, Search Results | 0.93 | تنظیمات پیشرفته صفحه جستجو. شامل Allow Empty Searches (اجازه جستجوی خالی برای نمایش همه نتایج) و Basic Facet Selectio... |
| 4 | **Suggestions** | Page → Add Widget → Search → Suggestions | `com_liferay_portal_search_web_portlet_SuggestionsPortlet` | `com.liferay.portal.search.web` | Search Bar, Search Results | 0.93 | نمایش پیشنهادات جستجو (Did you mean...?) و جستجوهای مرتبط. بر اساس spell-check و query suggestions موتور جستجو (Elast... |
| 5 | **Sort** | Page → Add Widget → Search → Sort | `com_liferay_portal_search_web_portlet_SortPortlet` | `com.liferay.portal.search.web` | Search Results, Search Bar | 0.93 | ویجت مرتب‌سازی نتایج جستجو. امکان تعریف فیلدهای مرتب‌سازی (تاریخ، عنوان، امتیاز و...) و ترتیب صعودی/نزولی. کاربر نهای... |
| 6 | **Low Level Search Options** | Page → Add Widget → Search → Low Level Search Options | `com_liferay_portal_search_web_portlet_LowLevelSearchOptionsPortlet` | `com.liferay.portal.search.web` | Search Results, Search Bar, Search Options | 0.90 | تنظیمات سطح پایین جستجو. امکان تعیین indexes خاص برای جستجو، connection ID برای اتصال به Elasticsearch خاص، و federat... |
| 7 | **Custom Facet** | Page → Add Widget → Search → Custom Facet | `com_liferay_portal_search_web_portlet_CustomFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Search Bar | 0.93 | فاست سفارشی برای فیلتر نتایج جستجو بر اساس هر فیلد دلخواه در ایندکس Elasticsearch. امکان تعریف Aggregation Field، Cus... |
| 8 | **Modified Facet** | Page → Add Widget → Search → Modified Facet | `com_liferay_portal_search_web_portlet_ModifiedFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Custom Facet | 0.93 | فیلتر نتایج جستجو بر اساس تاریخ آخرین تغییر. بازه‌های پیش‌فرض: ساعت گذشته، امروز، هفته گذشته، ماه گذشته، سال گذشته. ا... |
| 9 | **Folder Facet** | Page → Add Widget → Search → Folder Facet | `com_liferay_portal_search_web_portlet_FolderFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Documents and Media | 0.93 | فیلتر نتایج جستجو بر اساس پوشه. نمایش پوشه‌های Documents and Media و Web Content که نتایج در آن‌ها قرار دارند. کاربر ... |
| 10 | **User Facet** | Page → Add Widget → Search → User Facet | `com_liferay_portal_search_web_portlet_UserFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Users | 0.93 | فیلتر نتایج جستجو بر اساس نویسنده/ایجادکننده محتوا. نمایش لیست کاربرانی که محتوای مرتبط با جستجو ایجاد کرده‌اند. |
| 11 | **Tag Facet** | Page → Add Widget → Search → Tag Facet | `com_liferay_portal_search_web_portlet_TagFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Tags Navigation, Tag Cloud | 0.93 | فیلتر نتایج جستجو بر اساس برچسب (Tag). نمایش برچسب‌های مرتبط با نتایج جستجو و امکان فیلتر با کلیک روی هر برچسب. |
| 12 | **Type Facet** | Page → Add Widget → Search → Type Facet | `com_liferay_portal_search_web_portlet_TypeFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Asset Publisher | 0.93 | فیلتر نتایج جستجو بر اساس نوع محتوا (Asset Type). مثلاً Web Content، Document، Blog Entry، Wiki Page و غیره. کاربر می... |
| 13 | **Site Facet** | Page → Add Widget → Search → Site Facet | `com_liferay_portal_search_web_portlet_SiteFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Sites | 0.93 | فیلتر نتایج جستجو بر اساس سایت. در جستجوی سراسری (Everything scope) نمایش سایت‌هایی که نتایج در آن‌ها یافت شده. کاربر... |
| 14 | **Category Facet** | Page → Add Widget → Search → Category Facet | `com_liferay_portal_search_web_portlet_CategoryFacetPortlet` | `com.liferay.portal.search.web` | Search Results, Categories Navigation, Categories | 0.93 | فیلتر نتایج جستجو بر اساس دسته‌بندی (Category/Vocabulary). نمایش دسته‌بندی‌های مرتبط با نتایج و امکان فیلتر. متفاوت ا... |

## Widget Category: Tools

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Language Selector** | Page → Add Widget → Tools → Language Selector | `com_liferay_site_navigation_language_web_portlet_SiteNavigationLanguagePortlet` | `com.liferay.site.navigation.language.web` | Instance Settings | 0.90 | ویجت انتخاب زبان پورتال. نمایش زبان‌های فعال شده در Instance Settings. قابلیت نمایش به صورت پرچم، نام زبان، یا هر دو.... |
| 2 | **Navigation Menu Widget** | Page → Add Widget → Tools → Navigation Menu | `com_liferay_site_navigation_menu_web_portlet_SiteNavigationMenuPortlet` | `com.liferay.site.navigation.menu.web` | Navigation Menus, Pages, Application Display Templates | 0.90 | ویجت نمایش منوی ناوبری در صفحه. متصل به Navigation Menus تعریف شده در Site Admin → Build. پشتیبانی از Application Dis... |
| 3 | **Breadcrumb** | Page → Add Widget → Tools → Breadcrumb | `com_liferay_site_navigation_breadcrumb_web_portlet_SiteNavigationBreadcrumbPortlet` | `com.liferay.site.navigation.breadcrumb.web` | Pages, Navigation Menus, Application Display Templates | 0.90 | نمایش مسیر ناوبری (Breadcrumb) صفحه جاری. نشان‌دهنده سلسله‌مراتب صفحات از ریشه تا صفحه فعلی. پشتیبانی از ADT برای سفا... |
| 4 | **Site Map** | Page → Add Widget → Tools → Site Map | `com_liferay_site_navigation_site_map_web_portlet_SiteNavigationSiteMapPortlet` | `com.liferay.site.navigation.site.map.web` | Pages, Navigation Menus, Application Display Templates | 0.90 | نمایش نقشه سایت (Site Map) به صورت درختی از تمام صفحات عمومی سایت. تنظیمات شامل عمق نمایش (Root Page، تعداد سطوح) و ا... |
| 5 | **Breadcrumb** | Page → Add Widget → Tools → Breadcrumb | `com_liferay_site_navigation_breadcrumb_web_portlet_SiteNavigationBreadcrumbPortlet` | `com.liferay.site.navigation.breadcrumb.web` | Pages, Navigation Menus, Site Map, Application Display Templates | 0.90 | نمایش مسیر ناوبری (Breadcrumb) صفحه فعلی به صورت سلسله‌مراتبی. تنظیمات شامل نمایش/عدم نمایش Guest Site، صفحه فعلی و P... |
| 6 | **Cart** | Page → Add Widget → Tools → Cart | `com_liferay_shopping_web_portlet_ShoppingCartPortlet` | `com.liferay.shopping.web` | Shopping | 0.75 | سبد خرید ماژول Shopping قدیمی لایف‌ری. در نسخه 7.1.3-CE-GA4 هنوز موجود اما deprecated در نسخه‌های بعدی. برای قابلیت‌ه... |
| 7 | **Sign In** | Page → Add Widget → Tools → Sign In | `com_liferay_login_web_portlet_LoginPortlet` | `com.liferay.login.web` | Users and Organizations, Password Policies, Instance Settings | 0.93 | پرتلت ورود به پورتال. شامل فرم ورود، فراموشی رمز عبور، ایجاد حساب کاربری. تنظیمات authentication از Instance Settings... |
| 8 | **Language Selector** | Page → Add Widget → Tools → Language Selector | `com_liferay_site_navigation_language_web_portlet_SiteNavigationLanguagePortlet` | `com.liferay.site.navigation.language.web` | Instance Settings, Web Content | 0.92 | ویجت انتخاب زبان پورتال. نمایش زبان‌های فعال و امکان تغییر زبان رابط کاربری. تنظیمات شامل نحوه نمایش (پرچم، نام زبان،... |

## Widget Category: News

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **RSS Publisher** | Page → Add Widget → News → RSS Publisher | `com_liferay_rss_web_portlet_RSSPortlet` | `com.liferay.rss.web` | Web Content, Blogs | 0.90 | نمایش فیدهای RSS/Atom از منابع خارجی یا داخلی پورتال. امکان تعریف چندین فید همزمان. تنظیمات شامل تعداد آیتم، نمایش تص... |
| 2 | **Alerts** | Page → Add Widget → News → Alerts | `com_liferay_announcements_web_portlet_AlertsPortlet` | `com.liferay.announcements.web` | Announcements, Announcements and Alerts, Notifications | 0.90 | نمایش اعلان‌های فوری و پیام‌های مهم سیستمی به کاربران. هم‌ماژول با Announcements. قابلیت ارسال اطلاعیه‌های زمان‌بندی ... |
| 3 | **Announcements** | Page → Add Widget → News → Announcements | `com_liferay_announcements_web_portlet_AnnouncementsPortlet` | `com.liferay.announcements.web` | Alerts, Announcements and Alerts, Notifications | 0.92 | نمایش اطلاعیه‌های عمومی برای کاربران. هم‌ماژول با Alerts. امکان تعیین محدوده نمایش (همه کاربران، نقش خاص، سازمان خاص)... |

## Widget Category: Community

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **My Sites** | Page → Add Widget → Community → My Sites | `com_liferay_site_my_sites_web_portlet_MySitesPortlet` | `com.liferay.site.my.sites.web` | Sites, Site Memberships | 0.90 | نمایش لیست سایت‌هایی که کاربر جاری عضو آن‌هاست. امکان درخواست عضویت در سایت‌های Open و Restricted. نمایش تعداد اعضا و... |
| 2 | **Members** | Page → Add Widget → Community → Members | `com_liferay_members_web_portlet_MembersPortlet` | `com.liferay.members.web` | Users and Organizations, User Groups, Roles, My Sites | 0.90 | نمایش لیست کاربران یک سایت یا سازمان. امکان جستجو و فیلتر کاربران. نمایش اطلاعات پایه کاربر مانند نام، تصویر پروفایل ... |
| 3 | **Activities** | Page → Add Widget → Community → Activities | `com_liferay_social_activities_web_portlet_SocialActivitiesPortlet` | `com.liferay.social.activities.web` | Notifications, Mentions, User Statistics | 0.90 | نمایش فعالیت‌های اجتماعی کاربران در پورتال (مثلاً پست‌های جدید، نظرات، لایک‌ها). مشابه فید خبری در شبکه‌های اجتماعی. ... |

## Widget Category: Social

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Contacts Center** | Page → Add Widget → Social → Contacts Center | `com_liferay_contacts_web_portlet_ContactsCenterPortlet` | `com.liferay.contacts.web` | Members, Activities, Users | 0.80 | مرکز مدیریت مخاطبین و ارتباطات اجتماعی بین کاربران. نمایش لیست کاربران، امکان ارسال درخواست دوستی، دنبال کردن و مسدود... |

## Widget Category: Highlighted

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Highest Rated Assets** | Page → Add Widget → Highlighted → Highest Rated Assets | `com_liferay_asset_publisher_web_portlet_HighestRatedAssetsPortlet` | `com.liferay.asset.publisher.web` | Asset Publisher, Ratings | 0.90 | نمایش محتواهایی که بالاترین امتیاز (Rating) را از کاربران دریافت کرده‌اند. هم‌ماژول با Asset Publisher. مرتب‌سازی بر ... |
| 2 | **Most Viewed Assets** | Page → Add Widget → Highlighted → Most Viewed Assets | `com_liferay_asset_publisher_web_portlet_MostViewedAssetsPortlet` | `com.liferay.asset.publisher.web` | Asset Publisher | 0.90 | نمایش محتواهایی که بیشترین بازدید را داشته‌اند. هم‌ماژول با Asset Publisher. مرتب‌سازی بر اساس viewCount در AssetEntr... |

## Widget Category: Sample

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **IFrame** | Page → Add Widget → Sample → IFrame | `com_liferay_iframe_web_portlet_IFramePortlet` | `com.liferay.iframe.web` |  | 0.90 | نمایش یک صفحه وب خارجی یا داخلی در قالب iframe درون صفحه پورتال. تنظیمات شامل URL مقصد، ارتفاع، عرض، و پارامترهای احر... |
| 2 | **Nested Applications** | Page → Add Widget → Sample → Nested Applications | `com_liferay_nested_portlets_web_portlet_NestedPortletsPortlet` | `com.liferay.nested.portlets.web` | Page Layout, Layout Template | 0.90 | ویجت تودرتو — امکان ایجاد layout داخلی درون یک ستون صفحه. می‌توان داخل آن ویجت‌های دیگر قرار داد. برای ساخت چیدمان‌ها... |

## Widget Category: Knowledge Base

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Knowledge Base Display** | Page → Add Widget → Knowledge Base → Knowledge Base Display | `com_liferay_knowledge_base_web_portlet_DisplayPortlet` | `com.liferay.knowledge.base.web` | Knowledge Base Admin, Breadcrumb | 0.88 | نمایش مقالات پایگاه دانش در صفحات سایت. نمایش درختی مقالات با ناوبری. پشتیبانی از جستجو درون مقالات. امکان نمایش بازخ... |

## Widget Category: Custom

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Gallery Display** | Page → Add Widget → [Custom Category] → Gallery Display | ⚠️ needs_verification | ⚠️ | Gallery Manager, Media Gallery, Documents and Media | 0.60 | پرتلت سفارشی نمایش گالری تصاویر. توسعه اختصاصی پورتال. برای نمایش تصاویر در صفحات عمومی سایت استفاده می‌شود. جفت Disp... |
| 2 | **Gallery Manager** | Page → Add Widget → [Custom Category] → Gallery Manager | ⚠️ needs_verification | ⚠️ | Gallery Display, Documents and Media | 0.60 | پرتلت سفارشی مدیریت گالری. توسعه اختصاصی پورتال. بخش مدیریتی (back-end/admin) برای افزودن، ویرایش و حذف تصاویر گالری.... |
| 3 | **SliderDisplay** | Page → Add Widget → [Custom Category] → SliderDisplay | ⚠️ needs_verification | ⚠️ | SliderManager, Web Content Display | 0.60 | پرتلت سفارشی نمایش اسلایدر (Carousel/Banner). توسعه اختصاصی پورتال. برای نمایش بنرهای متحرک در صفحه اصلی یا صفحات فرو... |
| 4 | **SliderManager** | Page → Add Widget → [Custom Category] → SliderManager | ⚠️ needs_verification | ⚠️ | SliderDisplay | 0.60 | پرتلت سفارشی مدیریت اسلایدر. توسعه اختصاصی پورتال. بخش مدیریتی برای افزودن، ویرایش، حذف و ترتیب‌بندی اسلایدها (تصویر،... |
| 5 | **Video Manager** | Page → Add Widget → [Custom Category] → Video Manager | ⚠️ needs_verification | ⚠️ | Documents and Media, Media Gallery | 0.60 | پرتلت سفارشی مدیریت ویدیو. توسعه اختصاصی پورتال. مدیریت آپلود، دسته‌بندی و نمایش ویدیوها. ممکن است VideoDisplay جداگا... |
| 6 | **NewsDisplay** | Page → Add Widget → [Custom Category] → NewsDisplay | ⚠️ needs_verification | ⚠️ | Web Content Display, Asset Publisher, Web Content | 0.60 | پرتلت سفارشی نمایش اخبار. توسعه اختصاصی پورتال. نمایش لیست اخبار با قالب اختصاصی. ممکن است از Web Content به عنوان من... |

## Widget Category: User Personal Menu

| # | Widget Name | Add Path | Portlet ID | Module | Related Widgets | Confidence | Notes |
|---|------------|----------|------------|--------|----------------|------------|-------|
| 1 | **Notifications** | User Menu → Notifications | `com_liferay_notifications_web_portlet_NotificationsPortlet` | `com.liferay.notifications.web` | Workflow, Mentions, Announcements and Alerts | 0.92 | سیستم اعلان‌های کاربر. نمایش اعلان‌های مربوط به workflow، mention، محتوای جدید و تعاملات. آیکون زنگوله در نوار بالای ... |
| 2 | **My Account** | User Menu → My Account | `com_liferay_my_account_web_portlet_MyAccountPortlet` | `com.liferay.my.account.web` | Users and Organizations, Notifications | 0.92 | مدیریت حساب کاربری شخصی. شامل ویرایش نام، ایمیل، رمز عبور، تصویر پروفایل، اطلاعات تماس. تنظیمات اعلان‌ها و ترجیحات نم... |
| 3 | **OAuth2 Authorizations** | User Menu → My Account → OAuth2 Authorizations | `com_liferay_oauth2_provider_web_portlet_OAuth2AuthorizationsPortlet` | `com.liferay.oauth2.provider.web` | OAuth 2 Administration, Service Access Policy | 0.82 | مدیریت مجوزهای OAuth2 کاربر. نمایش اپلیکیشن‌هایی که کاربر به آن‌ها دسترسی داده و امکان لغو دسترسی. متفاوت از OAuth 2 ... |
| 4 | **My Workflow Tasks** | user panel ----- My Account ---- My Workflow Tasks | N/A (Not a Widget) | N/A | My Account, Workflow | 1.00 | **تاکید مهم:** My Workflow Tasks به‌صورت ویجت نمی‌باشد و فقط دسترسی آن از مسیر user panel ----- My Account ---- My Workflow Tasks امکان‌پذیر می‌باشد. |
| 5 | **My Workflow Tasks** | Control Panel → Users → Workflow Tasks → Assigned to Me | `com_liferay_portal_workflow_task_web_portlet_MyWorkflowTaskPortlet` | `com.liferay.portal.workflow.task.web` | Workflow, Notifications | 0.90 | مدیریت و مشاهده وظایف گردش کار (Workflow Tasks) کاربر. این بخش در زیر منوی Control Panel قرار دارد.
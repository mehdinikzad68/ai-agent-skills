# Liferay 7.1.3-CE-GA4 — Admin & Site Administration Map

> **مرجع**: مسیرهای Control Panel و Site Administration
> **مخاطب اصلی**: Architect
> **نسخه**: 7.1.3-CE-GA4 | **تاریخ تولید**: 2026-04-10

## Control Panel → Users

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Users and Organizations** | Product Menu → Control Panel → Users → Users and Organizations | `com_liferay_users_admin_web_portlet_UsersAdminPortlet` | `com.liferay.users.admin.web` | User Groups, Roles, Password Policies | 0.97 | شامل دو تب اصلی: Users و Organizations. در تب Users ستون‌های Name, Screen Name, Email Address, Organizations و Status... |
| 2 | **User Groups** | Product Menu → Control Panel → Users → User Groups | `com_liferay_user_groups_admin_web_portlet_UserGroupsAdminPortlet` | `com.liferay.user.groups.admin.web` | Users and Organizations, Roles | 0.97 | مدیریت گروه‌های کاربری. امکان تخصیص صفحات عمومی و خصوصی به گروه. |
| 3 | **Roles** | Product Menu → Control Panel → Users → Roles | `com_liferay_roles_admin_web_portlet_RolesAdminPortlet` | `com.liferay.roles.admin.web` | Users and Organizations, User Groups, Password Policies | 0.97 | سه تب: Regular Roles, Site Roles, Organization Roles. هر نقش شامل تعریف مجوزها (Define Permissions) است. |
| 4 | **Password Policies** | Product Menu → Control Panel → Users → Password Policies | `com_liferay_password_policies_admin_web_portlet_PasswordPoliciesAdminPortlet` | `com.liferay.password.policies.admin.web` | Users and Organizations | 0.97 | سیاست‌های رمز عبور شامل: حداقل طول، پیچیدگی، تاریخ انقضا، قفل حساب و غیره. |
| 5 | **Monitoring** | Product Menu → Control Panel → Users → Monitoring | `com_liferay_monitoring_web_portlet_MonitoringPortlet` | `com.liferay.monitoring.web` | Users and Organizations | 0.95 | نمایش نشست‌های فعال کاربران (Active Sessions). امکان مشاهده تعداد کاربران آنلاین. |

## Control Panel → Sites

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Sites** | Product Menu → Control Panel → Sites → Sites | `com_liferay_site_admin_web_portlet_SiteAdminPortlet` | `com.liferay.site.admin.web` | Site Templates | 0.97 | مدیریت سایت‌ها. ستون‌ها: Name, Type, Active, Members, Pending Requests. امکان ساخت سایت جدید از قالب یا خالی. |
| 2 | **Site Templates** | Product Menu → Control Panel → Sites → Site Templates | `com_liferay_site_admin_web_portlet_SiteTemplateAdminPortlet` | `com.liferay.site.admin.web` | Sites | 0.97 | قالب‌های سایت. امکان ساخت قالب جدید و استفاده هنگام ایجاد سایت. |

## Control Panel → Apps

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Store** | Product Menu → Control Panel → Apps → Store | `com_liferay_marketplace_store_web_portlet_MarketplaceStorePortlet` | `com.liferay.marketplace.store.web` | Purchased, App Manager | 0.95 | فروشگاه Liferay Marketplace. امکان جستجو و نصب افزونه‌ها و تم‌ها. |
| 2 | **Purchased** | Product Menu → Control Panel → Apps → Purchased | `com_liferay_marketplace_store_web_portlet_MarketplacePurchasedPortlet` | `com.liferay.marketplace.store.web` | Store, App Manager | 0.95 | لیست افزونه‌های خریداری/دانلود شده از Marketplace. |
| 3 | **App Manager** | Product Menu → Control Panel → Apps → App Manager | `com_liferay_app_manager_web_portlet_AppManagerPortlet` | `com.liferay.app.manager.web` | Store, Purchased, License Manager | 0.97 | مدیریت ماژول‌ها و اپلیکیشن‌های نصب‌شده. امکان فعال/غیرفعال‌سازی و حذف ماژول‌ها. نمایش وضعیت (Active/Resolved) هر باند... |
| 4 | **License Manager** | Product Menu → Control Panel → Apps → License Manager | `com_liferay_license_manager_web_portlet_LicenseManagerPortlet` | `com.liferay.license.manager.web` | App Manager | 0.95 | مدیریت لایسنس‌ها. در نسخه CE معمولاً اطلاعات CE License نمایش داده می‌شود. |

## Control Panel → Configuration

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Virtual Instances** | Product Menu → Control Panel → Configuration → Virtual Instances | `com_liferay_portal_instances_web_portlet_PortalInstancesPortlet` | `com.liferay.portal.instances.web` | Instance Settings | 0.97 | مدیریت نمونه‌های مجازی پورتال. هر Virtual Instance یک پورتال مستقل با دامنه، کاربران و تنظیمات جداگانه است. |
| 2 | **Instance Settings** | Product Menu → Control Panel → Configuration → Instance Settings | `com_liferay_configuration_admin_web_portlet_InstanceSettingsPortlet` | `com.liferay.configuration.admin.web` | Virtual Instances, System Settings | 0.97 | تنظیمات سطح Instance. شامل دو بخش اصلی: Configuration (احراز هویت، ایمیل، زبان و...) و Miscellaneous (Terms of Use, D... |
| 3 | **System Settings** | Product Menu → Control Panel → Configuration → System Settings | `com_liferay_configuration_admin_web_portlet_SystemSettingsPortlet` | `com.liferay.configuration.admin.web` | Instance Settings, Components | 0.97 | تنظیمات سطح سیستم (سراسری). شامل دسته‌بندی‌های: Blogs, Collaboration, Content and Data, Foundation, Infrastructure, L... |
| 4 | **Components** | Product Menu → Control Panel → Configuration → Components | `com_liferay_configuration_admin_web_portlet_ComponentsPortlet` | `com.liferay.configuration.admin.web` | System Settings | 0.95 | مدیریت کامپوننت‌های OSGi. امکان فعال/غیرفعال‌سازی و پیکربندی کامپوننت‌ها. |
| 5 | **Workflow (Control Panel)** | Product Menu → Control Panel → Configuration → Workflow | `com_liferay_portal_workflow_web_portlet_PortalWorkflowPortlet` | `com.liferay.portal.workflow.web` | Workflow (Site Level) | 0.97 | مدیریت سراسری Workflow. شامل Process Builder (تعریف و آپلود فرآیندها) و Configuration (تخصیص Workflow به انواع محتوا ... |
| 6 | **OAuth 2 Administration** | Product Menu → Control Panel → Configuration → OAuth 2 Administration | `com_liferay_oauth2_provider_web_portlet_OAuth2AdminPortlet` | `com.liferay.oauth2.provider.web` | Service Access Policy | 0.97 | مدیریت اپلیکیشن‌های OAuth 2. امکان ثبت Client Application، تعریف Scopes و مدیریت Authorizations. |
| 7 | **Search (Control Panel)** | Product Menu → Control Panel → Configuration → Search | `com_liferay_portal_search_admin_web_portlet_SearchAdminPortlet` | `com.liferay.portal.search.admin.web` |  | 0.97 | مدیریت موتور جستجو. امکان Reindex کردن محتوا، مشاهده وضعیت ایندکس‌ها و Field Mappings. |
| 8 | **Custom Fields** | Product Menu → Control Panel → Configuration → Custom Fields | `com_liferay_expando_web_portlet_ExpandoPortlet` | `com.liferay.expando.web` |  | 0.97 | تعریف فیلدهای سفارشی برای موجودیت‌های مختلف: User, Organization, Role, Site, Page, Web Content, Document, Blog Entry ... |
| 9 | **Service Access Policy** | Product Menu → Control Panel → Configuration → Service Access Policy | `com_liferay_service_access_policy_web_portlet_SAPPortlet` | `com.liferay.service.access.policy.web` | OAuth 2 Administration | 0.97 | سیاست‌های دسترسی به سرویس‌ها. تعیین اینکه کدام API‌ها بدون احراز هویت یا با احراز هویت قابل دسترسی هستند. پیش‌فرض‌ها:... |
| 10 | **Gogo Shell** | Product Menu → Control Panel → Configuration → Gogo Shell | `com_liferay_gogo_shell_web_portlet_GogoShellPortlet` | `com.liferay.gogo.shell.web` | Server Administration, Components | 0.95 | خط فرمان OSGi Apache Felix Gogo Shell. امکان اجرای دستورات مدیریت باندل‌ها (lb, start, stop, install, uninstall) و بر... |
| 11 | **Server Administration** | Product Menu → Control Panel → Configuration → Server Administration | `com_liferay_server_admin_web_portlet_ServerAdminPortlet` | `com.liferay.server.admin.web` | Gogo Shell, System Settings | 0.97 | مدیریت سرور. تب‌ها: Resources (پاکسازی کش، اجرای GC)، Log Levels، Properties (Portal/System)، Data Migration، File Up... |
| 12 | **Adaptive Media (Control Panel)** | Product Menu → Control Panel → Configuration → Adaptive Media | `com_liferay_adaptive_media_web_portlet_AdaptiveMediaPortlet` | `com.liferay.adaptive.media.web` |  | 0.90 | مدیریت Adaptive Media. تعریف رزولوشن‌های مختلف تصویر برای نمایش بهینه در دستگاه‌های مختلف. |
| 13 | **Monitoring** | Control Panel → Configuration → Monitoring | `com_liferay_portal_monitoring_web_portlet_MonitoringPortlet` | `com.liferay.portal.monitoring.web` | Server Administration | 0.88 | مانیتورینگ عملکرد پورتال. نمایش تعداد کاربران آنلاین، session‌های فعال و آمار درخواست‌ها. برای نظارت بر وضعیت لحظه‌ای... |
| 14 | **Gogo Shell** | Control Panel → Configuration → Gogo Shell | `com_liferay_gogo_shell_web_portlet_GogoShellPortlet` | `com.liferay.gogo.shell.web` | Server Administration, App Manager, Components | 0.90 | شل تعاملی Apache Felix Gogo برای مدیریت باندل‌های OSGi. دستورات کلیدی: lb (لیست باندل‌ها)، scr:list (لیست کامپوننت‌ها... |
| 15 | **Audit** | Control Panel → Configuration → Audit | `com_liferay_portal_security_audit_web_portlet_AuditPortlet` | `com.liferay.portal.security.audit.web` | Server Administration, Users and Organizations | 0.82 | سیستم حسابرسی و ثبت رویدادها. ثبت لاگ فعالیت‌های کاربران (ورود، خروج، تغییر محتوا، تغییر مجوزها). در نسخه CE ممکن است... |
| 16 | **Components** | Control Panel → Configuration → Components | `com_liferay_configuration_admin_web_portlet_ComponentsPortlet` | `com.liferay.configuration.admin.web` | System Settings, Gogo Shell, App Manager | 0.80 | مدیریت کامپوننت‌های OSGi (SCR Components). نمایش لیست کامپوننت‌های ثبت‌شده، وضعیت فعال/غیرفعال و امکان فعال/غیرفعال‌س... |

## Site Administration → Content & Data

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Announcements and Alerts** | Site Administration → Content & Data → Announcements and Alerts | `com_liferay_announcements_web_portlet_AlertsPortlet` | `com.liferay.announcements.web` | Announcements, Alerts, Notifications | 0.95 | پنل مدیریت مرکزی اطلاعیه‌ها و هشدارها در سطح سایت. امکان ایجاد، ویرایش و حذف اطلاعیه‌ها. تعیین نوع (General، News و..... |
| 2 | **Blogs** | Site Administration → Content & Data → Blogs | `com_liferay_blogs_web_portlet_BlogsAdminPortlet` | `com.liferay.blogs.web` | Blogs (Widget), Asset Publisher, Categories, Tags, Comments, Ratings | 0.95 | مدیریت مطالب وبلاگ در سطح سایت. امکان ایجاد، ویرایش، حذف و زمان‌بندی انتشار پست‌ها. پشتیبانی از تصویر کاور، خلاصه، دس... |
| 3 | **Knowledge Base Admin** | Site Menu → Content & Data → Knowledge Base | `com_liferay_knowledge_base_web_portlet_AdminPortlet` | `com.liferay.knowledge.base.web` | Knowledge Base Display, Web Content, Workflow | 0.88 | مدیریت پایگاه دانش. ایجاد مقالات ساختاریافته با سلسله‌مراتب (parent/child). پشتیبانی از Markdown و HTML. امکان import... |

## Site Administration → Build

| # | Feature Name | Navigation Path | Portlet ID | Module | Related Features | Confidence | Notes |
|---|-------------|-----------------|------------|--------|-----------------|------------|-------|
| 1 | **Application Display Templates** | Site Menu → Build → Application Display Templates | `com_liferay_portlet_display_template_web_portlet_PortletDisplayTemplatePortlet` | `com.liferay.portlet.display.template.web` | Asset Publisher, Categories Navigation, Tags Navigation, Breadcrumb, Navigation Menu, Wiki, Media Gallery | 0.90 | قالب‌های نمایش اپلیکیشن (ADT). امکان سفارشی‌سازی نحوه نمایش ویجت‌ها با FreeMarker/Velocity بدون تغییر کد. قابل استفاد... |

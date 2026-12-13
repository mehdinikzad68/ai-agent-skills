# Liferay 7.1.3-CE-GA4 — API & Services Map

> **مرجع**: لیست کلاس‌ها و سرویس‌های جاوا
> **مخاطب اصلی**: Builder, Gatekeeper
> **نسخه**: 7.1.3-CE-GA4 | **تاریخ تولید**: 2026-04-10

## All API Services (Alphabetical)

| # | Service Class | Module(s) | Used By Features | Portal Area |
|---|--------------|-----------|-------------------|-------------|
| 1 | `AnnouncementsDeliveryLocalService` | `com.liferay.announcements.web` | Announcements and Alerts | Site Administration |
| 2 | `AnnouncementsEntryLocalService` | `com.liferay.announcements.web` | Alerts, Announcements, Announcements and Alerts | Site Administration, Widget / Deployable Portlet |
| 3 | `AnnouncementsEntryService` | `com.liferay.announcements.web` | Alerts, Announcements, Announcements and Alerts | Site Administration, Widget / Deployable Portlet |
| 4 | `AnnouncementsFlagLocalService` | `com.liferay.announcements.web` | Alerts, Announcements, Announcements and Alerts | Site Administration, Widget / Deployable Portlet |
| 5 | `AssetCategoryLocalService` | `com.liferay.asset.publisher.web` | Asset Publisher | Widget / Deployable Portlet |
| 6 | `AssetCategoryService` | `com.liferay.asset.categories.navigation.web` | Categories Navigation | Widget / Deployable Portlet |
| 7 | `AssetEntryLocalService` | `com.liferay.asset.publisher.web` | Asset Publisher, Related Assets, Recent Content | Widget / Deployable Portlet |
| 8 | `AssetEntryService` | `com.liferay.asset.publisher.web` | Asset Publisher, Related Assets, Highest Rated Assets, Most Viewed Assets, Recent Content | Widget / Deployable Portlet |
| 9 | `AssetLinkLocalService` | `com.liferay.asset.publisher.web` | Related Assets | Widget / Deployable Portlet |
| 10 | `AssetTagLocalService` | `com.liferay.asset.publisher.web` | Asset Publisher | Widget / Deployable Portlet |
| 11 | `AssetTagService` | `com.liferay.asset.tags.navigation.web` | Tags Navigation, Tag Cloud | Widget / Deployable Portlet |
| 12 | `AssetVocabularyService` | `com.liferay.asset.categories.navigation.web` | Categories Navigation | Widget / Deployable Portlet |
| 13 | `AuditEventLocalService` | `com.liferay.portal.security.audit.web` | Audit | Control Panel |
| 14 | `AuthPipeline` | `com.liferay.login.web` | Sign In | Widget / System Portlet |
| 15 | `BlogsEntryLocalService` | `com.liferay.blogs.web` | Blogs Aggregator, Blogs, Blogs (Widget), Blogs Aggregator, Recent Bloggers | Site Administration, Widget / Deployable Portlet |
| 16 | `BlogsEntryService` | `com.liferay.blogs.web` | Blogs Aggregator, Blogs, Blogs (Widget), Blogs Aggregator | Site Administration, Widget / Deployable Portlet |
| 17 | `BlogsStatsUserLocalService` | `com.liferay.blogs.web` | Recent Bloggers | Widget / Deployable Portlet |
| 18 | `BookmarksEntryLocalService` | `com.liferay.bookmarks.web` | Bookmarks | Widget / Deployable Portlet |
| 19 | `BookmarksEntryService` | `com.liferay.bookmarks.web` | Bookmarks | Widget / Deployable Portlet |
| 20 | `BookmarksFolderLocalService` | `com.liferay.bookmarks.web` | Bookmarks | Widget / Deployable Portlet |
| 21 | `BookmarksFolderService` | `com.liferay.bookmarks.web` | Bookmarks | Widget / Deployable Portlet |
| 22 | `CalendarBookingLocalService` | `com.liferay.calendar.web` | Calendar | Widget / Deployable Portlet |
| 23 | `CalendarBookingService` | `com.liferay.calendar.web` | Calendar | Widget / Deployable Portlet |
| 24 | `CalendarResourceLocalService` | `com.liferay.calendar.web` | Calendar | Widget / Deployable Portlet |
| 25 | `CalendarResourceService` | `com.liferay.calendar.web` | Calendar | Widget / Deployable Portlet |
| 26 | `CompanyLocalService` | `com.liferay.portal.instances.web` | Virtual Instances | Control Panel |
| 27 | `CompanyService` | `com.liferay.portal.instances.web` | Virtual Instances | Control Panel |
| 28 | `ConfigurationAdmin` | `com.liferay.configuration.admin.web` | System Settings | Control Panel |
| 29 | `ContactLocalService` | `com.liferay.my.account.web` | My Account | Widget / System Portlet |
| 30 | `DDLRecordService` | `com.liferay.dynamic.data.lists.web` | Dynamic Data Lists Display | Widget / Deployable Portlet |
| 31 | `DDLRecordSetService` | `com.liferay.dynamic.data.lists.web` | Dynamic Data Lists Display | Widget / Deployable Portlet |
| 32 | `DDMTemplateService` | `com.liferay.portlet.display.template.web` | Application Display Templates | Site Administration |
| 33 | `DLAppService` | `com.liferay.document.library.web` | Media Gallery | Widget / Deployable Portlet |
| 34 | `DLFileEntryService` | `com.liferay.document.library.web` | Media Gallery | Widget / Deployable Portlet |
| 35 | `ExpandoColumnLocalService` | `com.liferay.expando.web` | Custom Fields | Control Panel |
| 36 | `ExpandoValueLocalService` | `com.liferay.expando.web` | Custom Fields | Control Panel |
| 37 | `GroupLocalService` | `com.liferay.site.admin.web` | Sites | Control Panel |
| 38 | `GroupService` | `com.liferay.site.admin.web, com.liferay.site.my.sites.web` | Sites, My Sites | Control Panel, Widget / Deployable Portlet |
| 39 | `IndexSearcherHelper` | `com.liferay.portal.search.web` | Search Bar | Widget / Deployable Portlet |
| 40 | `IndexerRegistry` | `com.liferay.portal.search.admin.web` | Search (Control Panel) | Control Panel |
| 41 | `JournalArticleLocalService` | `com.liferay.journal.content.web` | Web Content Display | Widget / Deployable Portlet |
| 42 | `JournalArticleService` | `com.liferay.journal.content.web` | Web Content Display | Widget / Deployable Portlet |
| 43 | `KBArticleService` | `com.liferay.knowledge.base.web` | Knowledge Base Admin, Knowledge Base Display | Site Administration, Widget / Deployable Portlet |
| 44 | `KBFolderService` | `com.liferay.knowledge.base.web` | Knowledge Base Admin | Site Administration |
| 45 | `LayoutSetPrototypeLocalService` | `com.liferay.site.admin.web` | Site Templates | Control Panel |
| 46 | `LayoutSetPrototypeService` | `com.liferay.site.admin.web` | Site Templates | Control Panel |
| 47 | `OAuth2ApplicationLocalService` | `com.liferay.oauth2.provider.web` | OAuth 2 Administration | Control Panel |
| 48 | `OAuth2ApplicationService` | `com.liferay.oauth2.provider.web` | OAuth 2 Administration | Control Panel |
| 49 | `OAuth2AuthorizationService` | `com.liferay.oauth2.provider.web` | OAuth2 Authorizations | Widget / System Portlet |
| 50 | `OrganizationLocalService` | `com.liferay.blogs.web, com.liferay.users.admin.web` | Users and Organizations, Blogs Aggregator | Control Panel, Widget / Deployable Portlet |
| 51 | `OrganizationService` | `com.liferay.users.admin.web` | Users and Organizations | Control Panel |
| 52 | `PasswordPolicyLocalService` | `com.liferay.password.policies.admin.web` | Password Policies | Control Panel |
| 53 | `PollsQuestionService` | `com.liferay.polls.web` | Polls Display | Widget / Deployable Portlet |
| 54 | `PollsVoteService` | `com.liferay.polls.web` | Polls Display | Widget / Deployable Portlet |
| 55 | `PortalSettingsLocalService` | `com.liferay.configuration.admin.web` | Instance Settings | Control Panel |
| 56 | `RatingsStatsLocalService` | `com.liferay.asset.publisher.web` | Highest Rated Assets | Widget / Deployable Portlet |
| 57 | `RoleLocalService` | `com.liferay.roles.admin.web` | Roles | Control Panel |
| 58 | `RoleService` | `com.liferay.members.web, com.liferay.roles.admin.web` | Roles, Members | Control Panel, Widget / Deployable Portlet |
| 59 | `SAPEntryLocalService` | `com.liferay.service.access.policy.web` | Service Access Policy | Control Panel |
| 60 | `SAPEntryService` | `com.liferay.service.access.policy.web` | Service Access Policy | Control Panel |
| 61 | `SearchEngineHelper` | `com.liferay.portal.search.admin.web` | Search (Control Panel) | Control Panel |
| 62 | `SearchRequestBuilderFactory` | `com.liferay.portal.search.web` | Search Bar, Search Results | Widget / Deployable Portlet |
| 63 | `SearchResponseBuilderFactory` | `com.liferay.portal.search.web` | Search Results | Widget / Deployable Portlet |
| 64 | `ShoppingCartLocalService` | `com.liferay.shopping.web` | Cart | Widget / Deployable Portlet |
| 65 | `ShoppingItemLocalService` | `com.liferay.shopping.web` | Cart | Widget / Deployable Portlet |
| 66 | `ShoppingItemService` | `com.liferay.shopping.web` | Cart | Widget / Deployable Portlet |
| 67 | `ShoppingOrderService` | `com.liferay.shopping.web` | Cart | Widget / Deployable Portlet |
| 68 | `SiteNavigationMenuItemService` | `com.liferay.site.navigation.menu.web` | Navigation Menu Widget | Widget / Deployable Portlet |
| 69 | `SiteNavigationMenuService` | `com.liferay.site.navigation.menu.web` | Navigation Menu Widget | Widget / Deployable Portlet |
| 70 | `SocialActivityLocalService` | `com.liferay.social.activities.web` | Activities | Widget / Deployable Portlet |
| 71 | `SocialActivityService` | `com.liferay.social.activities.web` | Activities | Widget / Deployable Portlet |
| 72 | `SocialRelationLocalService` | `com.liferay.contacts.web` | Contacts Center | Widget / Deployable Portlet |
| 73 | `SocialRequestLocalService` | `com.liferay.contacts.web` | Contacts Center | Widget / Deployable Portlet |
| 74 | `SuggesterHelper` | `com.liferay.portal.search.web` | Suggestions | Widget / Deployable Portlet |
| 75 | `UserGroupLocalService` | `com.liferay.user.groups.admin.web` | User Groups | Control Panel |
| 76 | `UserGroupService` | `com.liferay.members.web, com.liferay.user.groups.admin.web` | User Groups, Members | Control Panel, Widget / Deployable Portlet |
| 77 | `UserLocalService` | `com.liferay.contacts.web, com.liferay.login.web, com.liferay.my.account.web, com.liferay.users.admin.web` | Users and Organizations, Contacts Center, Sign In, My Account | Control Panel, Widget / Deployable Portlet, Widget / System Portlet |
| 78 | `UserNotificationEventLocalService` | `com.liferay.notifications.web` | Notifications | Widget / System Portlet |
| 79 | `UserService` | `com.liferay.contacts.web, com.liferay.members.web, com.liferay.users.admin.web` | Users and Organizations, Members, Contacts Center | Control Panel, Widget / Deployable Portlet |
| 80 | `WorkflowDefinitionManager` | `com.liferay.portal.workflow.web` | Workflow (Control Panel) | Control Panel |
| 81 | `WorkflowInstanceManager` | `com.liferay.portal.workflow.web` | Workflow (Control Panel) | Control Panel |
| 82 | `WorkflowTaskManager` | `com.liferay.portal.workflow.web` | Workflow (Control Panel) | Control Panel |

## Feature → Service Mapping

| Feature Name | Portal Area | Services | Module |
|-------------|-------------|----------|--------|
| **Users and Organizations** | Control Panel | `UserService, UserLocalService, OrganizationService, OrganizationLocalService` | `com.liferay.users.admin.web` |
| **User Groups** | Control Panel | `UserGroupService, UserGroupLocalService` | `com.liferay.user.groups.admin.web` |
| **Roles** | Control Panel | `RoleService, RoleLocalService` | `com.liferay.roles.admin.web` |
| **Password Policies** | Control Panel | `PasswordPolicyLocalService` | `com.liferay.password.policies.admin.web` |
| **Sites** | Control Panel | `GroupService, GroupLocalService` | `com.liferay.site.admin.web` |
| **Site Templates** | Control Panel | `LayoutSetPrototypeService, LayoutSetPrototypeLocalService` | `com.liferay.site.admin.web` |
| **Virtual Instances** | Control Panel | `CompanyService, CompanyLocalService` | `com.liferay.portal.instances.web` |
| **Instance Settings** | Control Panel | `PortalSettingsLocalService` | `com.liferay.configuration.admin.web` |
| **System Settings** | Control Panel | `ConfigurationAdmin` | `com.liferay.configuration.admin.web` |
| **Workflow (Control Panel)** | Control Panel | `WorkflowDefinitionManager, WorkflowInstanceManager, WorkflowTaskManager` | `com.liferay.portal.workflow.web` |
| **OAuth 2 Administration** | Control Panel | `OAuth2ApplicationService, OAuth2ApplicationLocalService` | `com.liferay.oauth2.provider.web` |
| **Search (Control Panel)** | Control Panel | `SearchEngineHelper, IndexerRegistry` | `com.liferay.portal.search.admin.web` |
| **Custom Fields** | Control Panel | `ExpandoColumnLocalService, ExpandoValueLocalService` | `com.liferay.expando.web` |
| **Service Access Policy** | Control Panel | `SAPEntryService, SAPEntryLocalService` | `com.liferay.service.access.policy.web` |
| **Asset Publisher** | Widget / Deployable Portlet | `AssetEntryLocalService, AssetEntryService, AssetCategoryLocalService, AssetTagLocalService` | `com.liferay.asset.publisher.web` |
| **Web Content Display** | Widget / Deployable Portlet | `JournalArticleService, JournalArticleLocalService` | `com.liferay.journal.content.web` |
| **Calendar** | Widget / Deployable Portlet | `CalendarBookingService, CalendarBookingLocalService, CalendarResourceService, CalendarResourceLocalService` | `com.liferay.calendar.web` |
| **Blogs Aggregator** | Widget / Deployable Portlet | `BlogsEntryService, BlogsEntryLocalService` | `com.liferay.blogs.web` |
| **Navigation Menu Widget** | Widget / Deployable Portlet | `SiteNavigationMenuService, SiteNavigationMenuItemService` | `com.liferay.site.navigation.menu.web` |
| **Categories Navigation** | Widget / Deployable Portlet | `AssetCategoryService, AssetVocabularyService` | `com.liferay.asset.categories.navigation.web` |
| **Tags Navigation** | Widget / Deployable Portlet | `AssetTagService` | `com.liferay.asset.tags.navigation.web` |
| **Tag Cloud** | Widget / Deployable Portlet | `AssetTagService` | `com.liferay.asset.tags.navigation.web` |
| **Related Assets** | Widget / Deployable Portlet | `AssetEntryService, AssetEntryLocalService, AssetLinkLocalService` | `com.liferay.asset.publisher.web` |
| **Highest Rated Assets** | Widget / Deployable Portlet | `AssetEntryService, RatingsStatsLocalService` | `com.liferay.asset.publisher.web` |
| **Most Viewed Assets** | Widget / Deployable Portlet | `AssetEntryService` | `com.liferay.asset.publisher.web` |
| **Recent Content** | Widget / Deployable Portlet | `AssetEntryService, AssetEntryLocalService` | `com.liferay.asset.publisher.web` |
| **My Sites** | Widget / Deployable Portlet | `GroupService` | `com.liferay.site.my.sites.web` |
| **Members** | Widget / Deployable Portlet | `UserService, UserGroupService, RoleService` | `com.liferay.members.web` |
| **Activities** | Widget / Deployable Portlet | `SocialActivityService, SocialActivityLocalService` | `com.liferay.social.activities.web` |
| **Alerts** | Widget / Deployable Portlet | `AnnouncementsEntryService, AnnouncementsEntryLocalService, AnnouncementsFlagLocalService` | `com.liferay.announcements.web` |
| **Announcements** | Widget / Deployable Portlet | `AnnouncementsEntryService, AnnouncementsEntryLocalService, AnnouncementsFlagLocalService` | `com.liferay.announcements.web` |
| **Announcements and Alerts** | Site Administration | `AnnouncementsEntryService, AnnouncementsEntryLocalService, AnnouncementsFlagLocalService, AnnouncementsDeliveryLocalService` | `com.liferay.announcements.web` |
| **Blogs** | Site Administration | `BlogsEntryService, BlogsEntryLocalService` | `com.liferay.blogs.web` |
| **Blogs (Widget)** | Widget / Deployable Portlet | `BlogsEntryService, BlogsEntryLocalService` | `com.liferay.blogs.web` |
| **Blogs Aggregator** | Widget / Deployable Portlet | `BlogsEntryService, BlogsEntryLocalService, OrganizationLocalService` | `com.liferay.blogs.web` |
| **Bookmarks** | Widget / Deployable Portlet | `BookmarksEntryService, BookmarksEntryLocalService, BookmarksFolderService, BookmarksFolderLocalService` | `com.liferay.bookmarks.web` |
| **Recent Bloggers** | Widget / Deployable Portlet | `BlogsStatsUserLocalService, BlogsEntryLocalService` | `com.liferay.blogs.web` |
| **Cart** | Widget / Deployable Portlet | `ShoppingCartLocalService, ShoppingItemService, ShoppingItemLocalService, ShoppingOrderService` | `com.liferay.shopping.web` |
| **Contacts Center** | Widget / Deployable Portlet | `UserLocalService, UserService, SocialRelationLocalService, SocialRequestLocalService` | `com.liferay.contacts.web` |
| **Search Bar** | Widget / Deployable Portlet | `SearchRequestBuilderFactory, IndexSearcherHelper` | `com.liferay.portal.search.web` |
| **Search Results** | Widget / Deployable Portlet | `SearchRequestBuilderFactory, SearchResponseBuilderFactory` | `com.liferay.portal.search.web` |
| **Suggestions** | Widget / Deployable Portlet | `SuggesterHelper` | `com.liferay.portal.search.web` |
| **Media Gallery** | Widget / Deployable Portlet | `DLAppService, DLFileEntryService` | `com.liferay.document.library.web` |
| **Notifications** | Widget / System Portlet | `UserNotificationEventLocalService` | `com.liferay.notifications.web` |
| **Sign In** | Widget / System Portlet | `UserLocalService, AuthPipeline` | `com.liferay.login.web` |
| **My Account** | Widget / System Portlet | `UserLocalService, ContactLocalService` | `com.liferay.my.account.web` |
| **Knowledge Base Admin** | Site Administration | `KBArticleService, KBFolderService` | `com.liferay.knowledge.base.web` |
| **Knowledge Base Display** | Widget / Deployable Portlet | `KBArticleService` | `com.liferay.knowledge.base.web` |
| **Polls Display** | Widget / Deployable Portlet | `PollsQuestionService, PollsVoteService` | `com.liferay.polls.web` |
| **Dynamic Data Lists Display** | Widget / Deployable Portlet | `DDLRecordSetService, DDLRecordService` | `com.liferay.dynamic.data.lists.web` |
| **Application Display Templates** | Site Administration | `DDMTemplateService` | `com.liferay.portlet.display.template.web` |
| **Audit** | Control Panel | `AuditEventLocalService` | `com.liferay.portal.security.audit.web` |
| **OAuth2 Authorizations** | Widget / System Portlet | `OAuth2AuthorizationService` | `com.liferay.oauth2.provider.web` |

## All Modules

| # | Module Name | Portlet IDs | Features |
|---|------------|-------------|----------|
| 1 | `com.liferay.adaptive.media.web` | `com_liferay_adaptive_media_web_portlet_AdaptiveMediaPortlet` | Adaptive Media (Control Panel) |
| 2 | `com.liferay.announcements.web` | `com_liferay_announcements_web_portlet_AlertsPortlet`, `com_liferay_announcements_web_portlet_AnnouncementsPortlet` | Alerts, Announcements, Announcements and Alerts |
| 3 | `com.liferay.app.manager.web` | `com_liferay_app_manager_web_portlet_AppManagerPortlet` | App Manager |
| 4 | `com.liferay.asset.categories.navigation.web` | `com_liferay_asset_categories_navigation_web_portlet_AssetCategoriesNavigationPortlet` | Categories Navigation |
| 5 | `com.liferay.asset.publisher.web` | `com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet`, `com_liferay_asset_publisher_web_portlet_HighestRatedAssetsPortlet`, `com_liferay_asset_publisher_web_portlet_MostViewedAssetsPortlet`, `com_liferay_asset_publisher_web_portlet_RecentContentPortlet`, `com_liferay_asset_publisher_web_portlet_RelatedAssetsPortlet` | Asset Publisher, Related Assets, Highest Rated Assets, Most Viewed Assets, Recent Content |
| 6 | `com.liferay.asset.tags.navigation.web` | `com_liferay_asset_tags_navigation_web_portlet_AssetTagsCloudPortlet`, `com_liferay_asset_tags_navigation_web_portlet_AssetTagsNavigationPortlet` | Tags Navigation, Tag Cloud |
| 7 | `com.liferay.blogs.web` | `com_liferay_blogs_web_portlet_BlogsAdminPortlet`, `com_liferay_blogs_web_portlet_BlogsAgreggatorPortlet`, `com_liferay_blogs_web_portlet_BlogsPortlet`, `com_liferay_blogs_web_portlet_RecentBloggersPortlet` | Blogs Aggregator, Blogs, Blogs (Widget), Blogs Aggregator, Recent Bloggers |
| 8 | `com.liferay.bookmarks.web` | `com_liferay_bookmarks_web_portlet_BookmarksPortlet` | Bookmarks |
| 9 | `com.liferay.calendar.web` | `com_liferay_calendar_web_portlet_CalendarPortlet` | Calendar |
| 10 | `com.liferay.configuration.admin.web` | `com_liferay_configuration_admin_web_portlet_ComponentsPortlet`, `com_liferay_configuration_admin_web_portlet_InstanceSettingsPortlet`, `com_liferay_configuration_admin_web_portlet_SystemSettingsPortlet` | Instance Settings, System Settings, Components, Components |
| 11 | `com.liferay.contacts.web` | `com_liferay_contacts_web_portlet_ContactsCenterPortlet` | Contacts Center |
| 12 | `com.liferay.document.library.web` | `com_liferay_document_library_web_portlet_IGDisplayPortlet` | Media Gallery |
| 13 | `com.liferay.dynamic.data.lists.web` | `com_liferay_dynamic_data_lists_web_portlet_DDLDisplayPortlet` | Dynamic Data Lists Display |
| 14 | `com.liferay.expando.web` | `com_liferay_expando_web_portlet_ExpandoPortlet` | Custom Fields |
| 15 | `com.liferay.gogo.shell.web` | `com_liferay_gogo_shell_web_portlet_GogoShellPortlet` | Gogo Shell, Gogo Shell |
| 16 | `com.liferay.iframe.web` | `com_liferay_iframe_web_portlet_IFramePortlet` | IFrame |
| 17 | `com.liferay.journal.content.web` | `com_liferay_journal_content_web_portlet_JournalContentPortlet` | Web Content Display |
| 18 | `com.liferay.knowledge.base.web` | `com_liferay_knowledge_base_web_portlet_AdminPortlet`, `com_liferay_knowledge_base_web_portlet_DisplayPortlet` | Knowledge Base Admin, Knowledge Base Display |
| 19 | `com.liferay.license.manager.web` | `com_liferay_license_manager_web_portlet_LicenseManagerPortlet` | License Manager |
| 20 | `com.liferay.login.web` | `com_liferay_login_web_portlet_LoginPortlet` | Sign In |
| 21 | `com.liferay.marketplace.store.web` | `com_liferay_marketplace_store_web_portlet_MarketplacePurchasedPortlet`, `com_liferay_marketplace_store_web_portlet_MarketplaceStorePortlet` | Store, Purchased |
| 22 | `com.liferay.members.web` | `com_liferay_members_web_portlet_MembersPortlet` | Members |
| 23 | `com.liferay.monitoring.web` | `com_liferay_monitoring_web_portlet_MonitoringPortlet` | Monitoring |
| 24 | `com.liferay.my.account.web` | `com_liferay_my_account_web_portlet_MyAccountPortlet` | My Account |
| 25 | `com.liferay.nested.portlets.web` | `com_liferay_nested_portlets_web_portlet_NestedPortletsPortlet` | Nested Applications |
| 26 | `com.liferay.notifications.web` | `com_liferay_notifications_web_portlet_NotificationsPortlet` | Notifications |
| 27 | `com.liferay.oauth2.provider.web` | `com_liferay_oauth2_provider_web_portlet_OAuth2AdminPortlet`, `com_liferay_oauth2_provider_web_portlet_OAuth2AuthorizationsPortlet` | OAuth 2 Administration, OAuth2 Authorizations |
| 28 | `com.liferay.password.policies.admin.web` | `com_liferay_password_policies_admin_web_portlet_PasswordPoliciesAdminPortlet` | Password Policies |
| 29 | `com.liferay.polls.web` | `com_liferay_polls_web_portlet_PollsDisplayPortlet` | Polls Display |
| 30 | `com.liferay.portal.instances.web` | `com_liferay_portal_instances_web_portlet_PortalInstancesPortlet` | Virtual Instances |
| 31 | `com.liferay.portal.monitoring.web` | `com_liferay_portal_monitoring_web_portlet_MonitoringPortlet` | Monitoring |
| 32 | `com.liferay.portal.search.admin.web` | `com_liferay_portal_search_admin_web_portlet_SearchAdminPortlet` | Search (Control Panel) |
| 33 | `com.liferay.portal.search.web` | `com_liferay_portal_search_web_portlet_CategoryFacetPortlet`, `com_liferay_portal_search_web_portlet_CustomFacetPortlet`, `com_liferay_portal_search_web_portlet_FolderFacetPortlet`, `com_liferay_portal_search_web_portlet_LowLevelSearchOptionsPortlet`, `com_liferay_portal_search_web_portlet_ModifiedFacetPortlet`, `com_liferay_portal_search_web_portlet_SearchOptionsPortlet`, `com_liferay_portal_search_web_portlet_SearchResultsPortlet`, `com_liferay_portal_search_web_portlet_SiteFacetPortlet`, `com_liferay_portal_search_web_portlet_SortPortlet`, `com_liferay_portal_search_web_portlet_SuggestionsPortlet`, `com_liferay_portal_search_web_portlet_TagFacetPortlet`, `com_liferay_portal_search_web_portlet_TypeFacetPortlet`, `com_liferay_portal_search_web_portlet_UserFacetPortlet`, `com_liferay_portal_search_web_search_bar_portlet_SearchBarPortlet` | Search Bar, Search Results, Search Options, Suggestions, Sort, Low Level Search Options, Custom Facet, Modified Facet, Folder Facet, User Facet, Tag Facet, Type Facet, Site Facet, Category Facet |
| 34 | `com.liferay.portal.security.audit.web` | `com_liferay_portal_security_audit_web_portlet_AuditPortlet` | Audit |
| 35 | `com.liferay.portal.workflow.web` | `com_liferay_portal_workflow_web_portlet_PortalWorkflowPortlet` | Workflow (Control Panel) |
| 36 | `com.liferay.portlet.display.template.web` | `com_liferay_portlet_display_template_web_portlet_PortletDisplayTemplatePortlet` | Application Display Templates |
| 37 | `com.liferay.roles.admin.web` | `com_liferay_roles_admin_web_portlet_RolesAdminPortlet` | Roles |
| 38 | `com.liferay.rss.web` | `com_liferay_rss_web_portlet_RSSPortlet` | RSS Publisher |
| 39 | `com.liferay.server.admin.web` | `com_liferay_server_admin_web_portlet_ServerAdminPortlet` | Server Administration |
| 40 | `com.liferay.service.access.policy.web` | `com_liferay_service_access_policy_web_portlet_SAPPortlet` | Service Access Policy |
| 41 | `com.liferay.shopping.web` | `com_liferay_shopping_web_portlet_ShoppingCartPortlet` | Cart |
| 42 | `com.liferay.site.admin.web` | `com_liferay_site_admin_web_portlet_SiteAdminPortlet`, `com_liferay_site_admin_web_portlet_SiteTemplateAdminPortlet` | Sites, Site Templates |
| 43 | `com.liferay.site.my.sites.web` | `com_liferay_site_my_sites_web_portlet_MySitesPortlet` | My Sites |
| 44 | `com.liferay.site.navigation.breadcrumb.web` | `com_liferay_site_navigation_breadcrumb_web_portlet_SiteNavigationBreadcrumbPortlet` | Breadcrumb, Breadcrumb |
| 45 | `com.liferay.site.navigation.language.web` | `com_liferay_site_navigation_language_web_portlet_SiteNavigationLanguagePortlet` | Language Selector, Language Selector |
| 46 | `com.liferay.site.navigation.menu.web` | `com_liferay_site_navigation_menu_web_portlet_SiteNavigationMenuPortlet` | Navigation Menu Widget |
| 47 | `com.liferay.site.navigation.site.map.web` | `com_liferay_site_navigation_site_map_web_portlet_SiteNavigationSiteMapPortlet` | Site Map |
| 48 | `com.liferay.social.activities.web` | `com_liferay_social_activities_web_portlet_SocialActivitiesPortlet` | Activities |
| 49 | `com.liferay.user.groups.admin.web` | `com_liferay_user_groups_admin_web_portlet_UserGroupsAdminPortlet` | User Groups |
| 50 | `com.liferay.users.admin.web` | `com_liferay_users_admin_web_portlet_UsersAdminPortlet` | Users and Organizations |

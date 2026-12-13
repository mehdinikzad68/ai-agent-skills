# Authentication & Security — Liferay 7.1.3 CE GA4

> **Target Audience:** UI & Portal Administrator (Control Panel)
> **Version:** Liferay 7.1.3 CE GA4

---

## 1. Password Policies

Password Policies define rules for password complexity, expiration, lockout, and history. Liferay ships with a **Default Password Policy** that applies to all users unless a custom policy is assigned.

### Navigation Path
```
Control Panel → Security → Password Policies
```

### Managing the Default Password Policy
1. In **Password Policies**, click the **Actions** (three dots) next to "Default Password Policy" → **Edit**.
2. Configure the following sections:

| Section | Setting | Description |
|---------|---------|-------------|
| **Current** | Changeable | Allow users to change their password |
| | Change Required | Force password change on first login |
| | Minimum Age | Minimum time before password can be changed again |
| **Syntax** | Check Syntax | Enable regex-based password validation |
| | Allow Dictionary Words | Allow common dictionary words in passwords |
| | Min Length (default: 6) | Minimum password length |
| | Min Numbers (default: 1) | Minimum numeric characters |
| | Min Uppercase (default: 1) | Minimum uppercase characters |
| | Min Lowercase (default: 0) | Minimum lowercase characters |
| | Min Symbols (default: 0) | Minimum symbol characters |
| | Regex | Custom regex pattern for validation |
| **History** | History Enabled | Prevent reuse of previous passwords |
| | History Count (default: 6) | Number of previous passwords remembered |
| **Expiration** | Expireable | Enable password expiration |
| | Maximum Age (default: 8640000s / ~100 days) | Password lifetime |
| | Warning Time (default: 86400s / 1 day) | Days before expiry to warn user |
| | Grace Limit (default: 0) | Number of grace logins after expiry |
| **Lockout** | Lockout | Enable account lockout after failed attempts |
| | Max Failures (default: 3) | Failed attempts before lockout |
| | Lockout Duration (default: 0 = manual unlock) | Duration in seconds |
| | Reset Failure Count (default: 600s / 10 min) | Time window for counting failures |
| | Reset Ticket Max Age (default: 86400s / 1 day) | Validity of reset tickets |

### Creating a Custom Password Policy
1. Click **Add** (+) in the Password Policies screen.
2. Fill in a **Name** and configure the same settings as above.
3. Under **Assignments**, add users or organizations to apply the policy.
4. Click **Save**.

### Default Policy via portal-ext.properties (Pre-Initialization Only)
The default policy can be modified during **initial setup** using these properties in `portal-ext.properties`:
```properties
passwords.default.policy.lockout=true
passwords.default.policy.max.failure=5
passwords.default.policy.lockout.duration=600
passwords.default.policy.min.length=8
passwords.default.policy.min.uppercase=1
passwords.default.policy.min.numbers=1
passwords.default.policy.history=true
passwords.default.policy.history.count=6
```
> **Note:** Once the portal has been initialized and the policy is saved in the database, `portal-ext.properties` values are ignored in favor of DB values. Use the UI to make adjustments.

### Troubleshooting Login/Lockout Issues

| Symptom | Likely Cause | Solution |
|---------|-------------|----------|
| User locked out after 3 attempts | Default Max Failures = 3 | Edit Default Password Policy → Lockout → Increase Max Failures |
| User cannot reset password | Reset Ticket Max Age expired | Check `passwords.default.policy.reset.ticket.max.age` |
| User forced to change password every login | Change Required enabled | Disable **Change Required** in the policy |
| LDAP password policy conflict | LDAP password policy enabled | Control Panel → Settings → Authentication → LDAP → uncheck "Use LDAP Password Policy" |

---

## 2. Instance Settings (Authentication)

Instance Settings (formerly "Portal Settings") control authentication methods at the **Instance (Virtual Instance)** level.

### Navigation Path
```
Control Panel → Configuration → Instance Settings → Authentication
```

### 2.1 General Authentication

| Setting | Description |
|---------|-------------|
| **How do users authenticate?** | By Email Address (default), Screen Name, or User ID |
| **Allow strangers to create accounts?** | Enable/disable self-registration |
| **Resend email request limit** | Maximum number of password reset requests |
| **Email from address / name** | Sender details for authentication emails |

### 2.2 LDAP Configuration

LDAP integration allows Liferay to authenticate against an external directory (e.g., Active Directory, OpenLDAP).

#### Enabling LDAP
1. Navigate to **Control Panel → Configuration → Instance Settings → Authentication → LDAP**.
2. Check **Enabled**.
3. Configure the **General** and **Connection** tabs.

#### LDAP Server Configuration
Click **Add LDAP Server** and fill in:

| Field | Description | Example (AD) |
|-------|-------------|-------------|
| **Base Provider URL** | LDAP connection URL | `ldap://ad.company.com:389` |
| **Base DN** | Root search context | `dc=company,dc=com` |
| **Principal** | Bind user DN | `cn=admin,dc=company,dc=com` |
| **Credentials** | Bind user password | `********` |

**User Mapping Fields:**

| Liferay Field | LDAP Attribute |
|--------------|----------------|
| Screen Name | `cn` or `sAMAccountName` |
| Password | `userPassword` (do not import for SSO setups) |
| Email Address | `mail` |
| First Name | `givenName` |
| Last Name | `sn` |
| Group | `ou` |
| UUID | `uid` or `objectGUID` |

**Authentication & Import Settings:**
- **Authentication Search Filter:** `(&(objectClass=person)(sAMAccountName=@screen_name@))`
- **Import Search Filter:** `(objectClass=person)`
- **Import Enabled:** Check to enable periodic user sync (default interval: 10 minutes).
- **Enable LDAP Password Policy:** Check to use LDAP's own password policy instead of Liferay's.

#### LDAP Configuration via OSGi Config Files (Advanced)
In Liferay 7.1, LDAP settings are managed as OSGi configuration `.config` files (not `portal.properties`). The four config files are:
```
com.liferay.portal.security.ldap.authenticator.configuration.LDAPAuthConfiguration-{hash}.config
com.liferay.portal.security.ldap.configuration.LDAPServerConfiguration-{hash}.config
com.liferay.portal.security.ldap.exportimport.configuration.LDAPExportConfiguration-{hash}.config
com.liferay.portal.security.ldap.exportimport.configuration.LDAPImportConfiguration-{hash}.config
```
Place them in `{LIFERAY_HOME}/osgi/modules/`. The hash value is auto-generated by the UI.

### 2.3 SSO Configuration

Liferay 7.1 CE GA4 supports the following SSO methods:

| SSO Type | Configuration Path | Status in 7.1 CE GA4 |
|----------|-------------------|----------------------|
| **CAS** (Central Authentication Service) | Instance Settings → Authentication → CAS | Supported (requires CAS server) |
| **OpenSSO** / OpenAM | Instance Settings → Authentication → OpenSSO | Supported |
| **Token-Based SSO** | Instance Settings → Authentication → Token | Supported (uses request headers) |
| **LDAP SSO** (implicit) | Via LDAP configuration + web server auth | Indirect |

#### CAS Configuration Steps
1. Navigate to **Control Panel → Configuration → Instance Settings → Authentication → CAS**.
2. Enable CAS and provide:
   - **Login URL:** `https://cas-server/cas/login`
   - **Logout URL:** `https://cas-server/cas/logout`
   - **Server Name:** Your Liferay server name (e.g., `portal.company.com:8080`)
   - **Service URL:** (Optional) Custom service URL
3. **No Redirect:** If enabled, login redirects to CAS login page directly.
4. Click **Save**.

> **Security Note:** With SSO + LDAP, user passwords are never stored in Liferay's database, which improves security posture.

---

## 3. Service Access Policies

Service Access Policies (SAP) control access to Liferay's remote APIs (JSON-WS, SOAP, TunnelServlet). Unauthenticated or authenticated requests must be whitelisted by an active SAP.

### Navigation Path
```
Control Panel → Configuration → Service Access Policy
```

### Creating a New Policy
1. Click **Add** (+) button.
2. Configure:
   - **Name:** A unique identifier (e.g., `MY_API_POLICY`)
   - **Enabled:** Check to activate.
   - **Default:** If checked, applies to both authenticated and unauthenticated requests.
   - **Title:** A localized display name.
   - **Allowed Service Signatures:** Add service class names and method names.
3. Click **Save**.

### Service Signature Format
```
# Allow all methods of a service class
com.liferay.portal.kernel.service.UserService

# Allow specific method only
com.liferay.portlet.journal.service.JournalArticleService#getArticle

# Use wildcards
com.liferay.portlet.journal.service.*
```

### Built-in Default Policies
| Policy Name | Description |
|-------------|-------------|
| **SYSTEM_DEFAULT** | Grants access to essential portal services (user authentication, etc.) |
| **USER_DEFAULT** | Grants basic access for authenticated users |

### Troubleshooting "Access Denied" Errors

| Symptom | Cause | Solution |
|---------|-------|----------|
| `Access denied` for JSON-WS call | Service method not whitelisted | Create or edit a SAP to include the fully qualified class and method name |
| Unauthenticated users cannot call a service | No default policy covering the service | Create a new SAP, check **Enabled** and **Default**, add the service signature |
| Third-party app gets 403 on API calls | Missing or incorrect SAP entry | Verify the service class name + method name with wildcards if needed |

---

## 4. Quick Reference: Authentication Flow (7.1 CE GA4)

```
User Login Request
       │
       ▼
[1] Check Password Policy (lockout?)
       │
       ▼
[2] Check LDAP (if enabled) → Authenticate against LDAP
       │
       ▼
[3] Check SSO (if enabled) → Validate ticket/header
       │
       ▼
[4] Check Local DB Authentication (fallback)
       │
       ▼
[5] Apply Service Access Policies (for API calls)
```

---

## References
- Liferay Help: Configuring a Password Policy — https://learn.liferay.com/w/dxp/security-and-administration/users-and-permissions/roles-and-permissions/configuring-a-password-policy
- Liferay KB: How to change default values for Password Policy settings — https://learn.liferay.com/kb-article/how-to-change-the-default-values-available-for-password-policy-settings
- Liferay Dev Blog: LDAP with AD in Liferay — https://liferay.dev/b/ldap-with-ad-in-liferay
- Liferay Dev Blog: LDAP Configuration in 7.0/DXP — https://liferay.dev/b/ldap-configuration-in-7-0-dxp
- Liferay Dev Blog: Speeding up LDAP import process — https://liferay.dev/b/speeding-up-ldap-import-process-and-liferay-authentication
- Liferay Dev Blog: Keeping user password secure with LDAP integration — https://liferay.dev/blogs/-/blogs/6583930
- Liferay Learn: Setting Service Access Policies — https://learn.liferay.com/w/dxp/security-and-administration/security/securing-web-services/setting-service-access-policies
- Liferay Learn: Securing Web Services — https://learn.liferay.com/w/dxp/security-and-administration/security/securing-web-services
- Liferay KB: Unauthenticated user unable to view the JSON web service — https://learn.liferay.com/kb-article/unauthenticated-user-unable-to-view-the-json-web-service
- Liferay Dev Blog: Securing Liferay Chapter 4: More lockdown — https://liferay.dev/b/securing-liferay-chapter-4-more-lockdown

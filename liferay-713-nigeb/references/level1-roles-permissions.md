# Roles & Permissions Matrix — Liferay 7.1.3 CE GA4

> **Target Audience:** UI & Portal Administrator (Control Panel)
> **Version:** Liferay 7.1.3 CE GA4

---

## 1. Overview of Role Types

Liferay 7.1 CE GA4 has **three distinct role types**, each scoped to a different level of the portal hierarchy.

| Role Type | Scope | Applies To | Assigned Via |
|-----------|-------|------------|-------------|
| **Regular (Portal) Role** | Global (entire instance) | Any user in the portal | Users → Roles (direct assignment), or via User Groups |
| **Site Role** | Specific Site | Members of that Site only | Site → Memberships → Site Roles |
| **Organization Role** | Specific Organization | Members of that Organization only | Organization → Organization Roles |

---

## 2. Regular (Portal) Roles

### Description
Regular Roles grant permissions across the **entire portal instance** (all Sites, all Organizations, all pages). They are the broadest role type.

### Where to Manage
```
Control Panel → Users → Roles
```

### Key Characteristics
- Can be assigned to **any user**, regardless of Site/Organization membership.
- Permissions apply at the **Company scope**.
- Users assigned a Regular Role have those permissions **everywhere** in the portal.
- Built-in Regular Roles include: Administrator, Power User, User, Guest.

### Assignment Methods
| Method | Description |
|--------|-------------|
| **Direct Assignment** | Manually assign the role to individual users |
| **Via User Group** | Assign the role to a User Group → all members inherit the role (displayed as "Inherited Roles" in My Account) |

### Built-in Regular Roles (Default)

| Role | Description |
|------|-------------|
| **Administrator** | Full access to all Control Panel functions and Site Administration |
| **Power User** | Access to My Account, My Sites, and additional Control Panel sections |
| **User** | Default role for all authenticated users (mandatory, cannot be removed) |
| **Guest** | Default role for unauthenticated (anonymous) visitors |

---

## 3. Site Roles

### Description
Site Roles grant permissions **within a specific Site only**. They are ideal for delegating content management, page editing, and membership management for individual sites.

### Where to Manage
```
Site Administration → People → Memberships → Site Roles
```
or
```
Control Panel → Sites → [Select Site] → Site Roles
```

### Key Characteristics
- Can only be assigned to **Site Members**.
- Permissions are **scoped to the single Site** where the role is assigned.
- A user can have different Site Roles in different Sites.
- Built-in Site Roles include: Site Administrator, Site Content Reviewer, Site Member.

### Assignment Methods
| Method | Description |
|--------|-------------|
| **Direct Assignment** | Site Administration → People → Memberships → Assign Roles |
| **Via Organization** | If a user is a member of an Organization that is associated with the Site, they inherit Site membership but **not** the Site Role — Site Roles must be assigned separately. |

### Built-in Site Roles (Default)

| Role | Description |
|------|-------------|
| **Site Administrator** | Full administration of the Site (pages, content, members) |
| **Site Content Reviewer** | Can review and approve content in workflows |
| **Site Member** | Default role for all Site members |

---

## 4. Organization Roles

### Description
Organization Roles grant permissions **within a specific Organization**. Organizations mirror real-world company hierarchies and support delegation.

### Where to Manage
```
Control Panel → Users → Organizations → [Select Organization] → Organization Roles
```

### Key Characteristics
- Can only be assigned to **Organization Members**.
- Permissions are **scoped to that specific Organization**.
- Supports **hierarchical inheritance** — users in child Organizations inherit roles from parent Organizations (if configured).
- Built-in Organization Roles include: Organization Administrator, Organization User, Organization Owner.

### Organization Hierarchy & Inheritance
```
Parent Organization
    ├── Role: "Org Admin" → Assigned to User A
    │
    └── Child Organization
            ├── User A (inherits "Org Admin" from parent)
            └── User B (assigned "Org User" at child level)
```
> **Important:** Role inheritance in Organizations flows **top-down**. A user assigned a role in a parent Organization automatically has that role in all child Organizations.

### Built-in Organization Roles (Default)

| Role | Description |
|------|-------------|
| **Organization Administrator** | Manage the Organization, its users, and its Sites |
| **Organization Owner** | Owner-level access to the Organization |
| **Organization User** | Basic Organization membership |

---

## 5. Permission Inheritance Model

Understanding inheritance is crucial to troubleshooting permission-related portlet visibility errors.

### How Permissions Flow

```
User assigned to Regular Role "Content Manager"
    → Can manage content in ALL Sites (Company scope)

User is Member of Site "Marketing"
    → Assigned Site Role "Marketing Editor"
        → Can edit content only in "Marketing" Site (Site scope)

User is Member of Organization "ACME Corp"
    → Assigned Organization Role "Dept Admin"
        → Can manage "ACME Corp" Organization only (Organization scope)
```

### Inheritance Rules

| Scenario | Inherited? | Explanation |
|----------|-----------|-------------|
| Regular Role → All Sites | Yes | Company scope covers all Sites |
| Site Role → Other Sites | **No** | Site scope is limited to one Site |
| Organization Role → Child Organizations | Yes | Top-down inheritance within the Organization tree |
| Organization Role → Parent Organization | **No** | No upward inheritance |
| Organization Role → Associated Site | **Does Not** | An Organization role does NOT grant Site permissions automatically |
| User Group Role → All Members | Yes | All members of the User Group inherit the role |
| Site Role → Organization Members | **No** | Organization membership alone does not grant Site roles; the user must also be a Site Member |

### Common Misconception: Organization Role ≠ Site Role
If a user is a member of an Organization that is linked to a Site, the user's **Organization Role does NOT automatically grant permissions within the Site**. The user must be explicitly assigned a **Site Role** within that Site to access Site-scoped resources.

---

## 6. Comparison Table

| Feature | Regular Role | Site Role | Organization Role |
|---------|-------------|-----------|-------------------|
| **Scope** | Portal (Company) | Single Site | Single Organization |
| **Assignable to** | Any user | Site Members only | Organization Members only |
| **Applies to all Sites?** | Yes | No (only assigned Site) | No |
| **Applies to all Organizations?** | Yes | No | No (only assigned Org) |
| **Can manage Control Panel?** | Yes (if permission granted) | No (limited to Site Admin) | No (limited to Org Admin) |
| **DB Storage** | `Users_Roles` table | `UserGroupRole` table | `UserGroupRole` table |
| **Supports hierarchy?** | No (flat) | No (flat) | Yes (parent → child) |
| **Built-in defaults** | Administrator, Power User, User, Guest | Site Admin, Site Content Reviewer, Site Member | Org Admin, Org Owner, Org User |

---

## 7. Troubleshooting Portlet Visibility Errors

| Symptom | Root Cause | Solution |
|---------|-----------|----------|
| User cannot see a portlet on a Site page | Missing **Site Role** with View permission | Assign the user a Site Role that includes the portlet's View permission (Site Administration → People → Memberships) |
| User can see portlet but gets "Access Denied" | The portlet is accessible but the user lacks the specific action (e.g., Add, Edit) | Assign a role with the required action permission (Control Panel → Roles → [Role] → Define Permissions) |
| User sees "You do not have the roles required to access this portlet" | Portlet visibility is restricted to specific roles in page configuration | Edit the page → hover over the portlet → Permissions icon → add the user's role |
| User cannot access Control Panel | Missing **Regular Role** with Control Panel access | Assign a Regular Role that grants "Access in Control Panel" permission |
| Widget permissions reset after page import | Permissions are stored per-portlet per-page, not inherited dynamically | Reapply permissions after page import or use a Site Role with proper scope |
| "Guest" users see restricted content unexpectedly | Guest role has View permission on the resource | Go to Control Panel → Roles → Guest → Define Permissions → remove the undesired permission |

---

## 8. Role Management Best Practices

1. **Use Site Roles for content delegation** — Never give Regular "Administrator" for Site-level content management.
2. **Use Organization Roles for HR/org-chart delegation** — Empower Organization Admins to manage their own users.
3. **Use User Groups + Regular Roles for cross-site teams** — Assign a Regular Role to a User Group to give consistent permissions across all Sites.
4. **Apply the Principle of Least Privilege** — Start with minimal permissions (e.g., Site Member → Viewer) and grant more only as needed.
5. **Audit Guest Role permissions regularly** — The Guest role applies to **every unauthenticated visitor**; any permission granted here is public.
6. **Test with a sandbox user** — After configuring roles, log in as a test user to verify the exact experience.

---

## 9. Database Reference (for advanced troubleshooting)

| Table | Purpose |
|-------|---------|
| `Role_` | Stores all role definitions |
| `Users_Roles` | Maps Regular Roles to Users |
| `UserGroupRole` | Maps Site Roles / Organization Roles to Users |
| `ResourcePermission` | Stores actual permission settings per resource |
| `ResourceAction` | Defines available actions per resource |

---

## References
- Liferay Dev Blog: Deep dive in Roles and Permissions — https://liferay.dev/b/deep-dive-in-roles-and-permissions
- Liferay Dev Blog: Liferay Role Association with Users and Permissions Algorithm 6 — https://liferay.dev/b/liferay-role-association-with-users-and-permissions-algoritm-6
- Liferay Dev Blog: Working with Liferay User Roles — https://liferay.dev/b/working-with-liferay-user-roles
- Liferay Dev Blog: PermissionChecker Explained — https://liferay.dev/b/permissionchecker-explained
- Liferay Dev Blog: Grouping Users in Liferay — https://liferay.dev/b/grouping-users-in-liferay
- Liferay Dev Blog: The New Liferay Permission Algorithm (RBAC) — https://liferay.dev/b/the-new-liferay-permission-algorithm-a-k-a-5-a-k-a-rbac-
- Liferay Dev Blog: Liferay Permission Propagator — https://liferay.dev/b/liferay-permission-propagator
- Liferay Dev Blog: Runtime User Role Modifications (RoleContributor) — https://liferay.dev/b/runtime-user-role-modifications

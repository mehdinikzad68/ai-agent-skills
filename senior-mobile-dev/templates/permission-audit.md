# Permission & Sensitive-Access Audit — Android (senior-mobile-dev)

Run when adding any permission, special access, or sensitive capability — and before each major release.

## For EACH permission/access in the manifest, answer in writing:
1. **Why:** which user-visible feature dies without it? (No feature = remove it.)
2. **Least-privilege alternative checked?** Photo Picker instead of media permission; Contact Picker instead of contacts; approximate instead of precise location; `<queries>` instead of `QUERY_ALL_PACKAGES`; inexact instead of exact alarm.
3. **When requested:** at the moment of need, in context — never all at first launch.
4. **Denial path:** the app degrades gracefully and explains once, without nagging loops.
5. **Store declaration:** does a Play declaration form / Data Safety entry cover it?

## Special access — extra gates (Accessibility, Notification Listener, Overlay, Exact Alarm, All-Files, Install Packages)
- [ ] Play policy for this access re-read TODAY (policies change; memory is not evidence)
- [ ] Eligibility test passed in writing (e.g. `isAccessibilityTool` for accessibility: automation/assistant tools are NOT eligible as accessibility tools)
- [ ] Prominent disclosure + explicit consent implemented BEFORE the access is enabled
- [ ] Consent pattern for sensitive ACTIONS: **Explain → Confirm (exact read-back of what will happen) → Execute → Audit log**; confirmations single-use and short-lived where the action is irreversible
- [ ] The user can revoke and the app survives revocation

## Data-protection sweep
- [ ] Secrets/tokens: Android Keystore only (Jetpack Security Crypto is deprecated — do not add it); never in plain SharedPreferences, logs, or backups
- [ ] Backup rules exclude sensitive files/keys
- [ ] Log sweep: no tokens, message contents, personal data or full URLs with query secrets in any log statement

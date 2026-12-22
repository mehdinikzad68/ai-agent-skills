# Pre-Release Checklist — Android (senior-mobile-dev)

Run before EVERY production submission. Any unchecked box = do not ship.

## Build truth
- [ ] The exact release AAB was smoke-tested on a real device (Test APK ≠ Shipped App — R8 can break what all tests passed)
- [ ] `versionCode` strictly higher than every previous upload on EVERY track; `versionName` matches the changelog
- [ ] Release build signed via Play App Signing; upload key backed up outside the repo
- [ ] `mapping.txt` (and native symbols) for THIS versionCode archived and uploaded for crash symbolication
- [ ] No debug flags, test endpoints, staging URLs or verbose logging in the release variant

## Data & migrations
- [ ] Every Room schema change has a written, tested migration (upgrade path tested from the last shipped version)
- [ ] `fallbackToDestructiveMigration` absent from production code paths
- [ ] Data Safety form, privacy policy and actual data collection tell ONE identical truth

## Behaviour under platform pressure
- [ ] App tested with "Don't keep activities", process death & restore, rotation, font scale 1.3+, dark/light switch
- [ ] Background work uses WorkManager/FGS correctly; every foreground service declares its type + permission (Android 14+)
- [ ] Tested on at least one aggressive OEM device profile (Samsung/Xiaomi battery policies) or with force-idle Doze simulation

## Quality gates
- [ ] Unit + UI tests green on the release commit; screenshot matrix green (locales × themes)
- [ ] Baseline Profile regenerated if startup-critical code changed
- [ ] Crash/ANR budget: previous version's Android vitals within thresholds (crash ≤ 1.09%, ANR ≤ 0.47% daily sessions)

## Rollout plan
- [ ] Staged rollout ladder defined (e.g. 10% → 50% → 100%) with a named halt criterion
- [ ] Server-side kill switch / feature flag exists for the riskiest new feature (halt ≠ rollback; rollback = new higher versionCode)
- [ ] Release notes written (per locale), store listing screenshots current

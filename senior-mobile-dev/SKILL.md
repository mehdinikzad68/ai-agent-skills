# Senior Mobile Development — Android-first, senior-grade

The domain layer on top of `governed-vibe-coding`. The governed cycle (Context → Spec → Plan → TDD → Review) decides HOW work runs; this skill decides WHAT correct mobile work is. Primary stack: native Android, Kotlin, Jetpack Compose. Cross-platform judgement (Flutter / RN / KMP) is §10. Evidence hierarchy for every rule below: official docs (developer.android.com, kotlinlang.org, Play policy) → official samples (Now in Android) → community practice, which is always labelled with its consensus strength in `references/community-forums.md` and never overrides official sources.

Full depth lives in `references/` (load on demand, never all at once): `platform-kotlin.md`, `architecture-data.md`, `compose-ui.md`, `quality-performance.md`, `security-release.md`, `community-forums.md`, `youtube-learning.md`, `android-build-release.md`, `android-background-lifecycle.md`, `android-camera.md`, `android-permissions-ipc.md`, `android-ondevice-ai.md`, `android-testing-detail.md`. Action checklists live in `templates/`.

## 1. Platform truths (non-negotiable)

- The OS can kill your process at almost any time. Design every screen to survive process death: store the KEY in SavedStateHandle, never the data; re-derive the rest.
- The main thread renders at a 16 ms frame budget (8 ms at 120 Hz). Nothing blocks it: no I/O, no DB, no heavy compute, no lock waits.
- Background execution is a negotiated privilege, not a right: Doze, App Standby buckets and FGS contracts tighten every Android version. Default to WorkManager; a foreground service needs a declared type, its permission, and a user-visible reason.
- OEM behaviour (Samsung/Xiaomi/Huawei battery policies) is part of the platform. "Works on the emulator/Pixel" is not evidence of working.
- Exact alarms, accessibility, notification-listener and similar special access are policy surfaces, not just APIs — see §7.
- Process death is tested with `adb shell am kill` after backgrounding the app, not `force-stop`. Details in `references/android-background-lifecycle.md`.
- Live user-visible work (voice Live) runs as a typed foreground service; expedited WorkManager work is quota-limited and is not a substitute for it.

## 2. Concurrency discipline (Kotlin)

- Structured concurrency only: every coroutine belongs to a scope with an owner (viewModelScope, lifecycleScope, or a documented custom scope). `GlobalScope` is banned.
- `launch(SupervisorJob())` on an existing scope is a no-op trap — supervisor semantics come from `supervisorScope` or a scope BUILT with SupervisorJob.
- Cancellation is cooperative: never swallow `CancellationException`; long loops check `ensureActive()`.
- Dispatchers are injected, never hard-coded inside business logic (testability + main-safety).
- UI state = `StateFlow` via `stateIn(scope, SharingStarted.WhileSubscribed(5000), initial)`; one-shot effects = state, not events (§3). SharedFlow is for genuinely broadcast streams, with an explicit replay/buffer decision.
- Collect flows lifecycle-aware: `collectAsStateWithLifecycle` in Compose, `repeatOnLifecycle` elsewhere. `collectAsState` and `launchWhenStarted` are code-review findings.

## 3. Architecture defaults

- Follow Google's official app architecture: UI layer / (optional domain layer) / data layer, unidirectional data flow, single source of truth per data type. Know which recommendations are strong vs optional — the domain layer is OPTIONAL; add use cases only when logic is shared across ViewModels or genuinely complex (three-question test in `references/architecture-data.md`).
- Default pattern: MVVM with a single immutable `UiState` per screen. MVI/reducer only per-screen where a real state machine exists (e.g. a voice-conversation core) — never as a blanket project style.
- Do NOT send one-shot events from ViewModel to UI (no Channel/SharedFlow event buses). Model the result as state (e.g. `userMessage` in UiState) and clear it when consumed.
- Repository pattern with separated models (network / database / UI) when their change rates differ; a repository that only forwards DAO calls is deleted.
- Modularize by feature when build time or team size hurts — not before. Convention plugins in `build-logic`; feature modules never depend on each other; wiring lives in the app module.
- Hilt for DI: `@Binds` for interface bindings, constructor injection default, scope only what must be shared (`@Singleton` on everything is a finding).

## 4. Data rules

- Room is the SSOT for offline-first data; the network is a source that fills it, never the UI's direct supplier.
- EVERY schema change ships a written migration + a migration test from the last shipped version. `fallbackToDestructiveMigration` in production is a release blocker. Treat AutoMigration with suspicion — verify it cannot silently zero data.
- Token refresh belongs in an OkHttp `Authenticator`; errors are modelled as a sealed result type; HTTP caching is configured deliberately, not accidentally.
- Sync = queued, idempotent, WorkManager-driven, with an explicit conflict strategy (server-wins / last-write / merge) chosen per entity, and tombstones for deletions.

## 5. Compose & UI rules

- Performance first principles: keep parameters stable, defer state reads to the latest possible phase (lambda modifiers, `derivedStateOf`), give lazy lists stable keys + `contentType`, and never compute in composition what belongs in the ViewModel.
- Do NOT annotate classes `@Immutable` or swap `List`→`ImmutableList` blindly to "fix" recomposition — measure with the compiler reports and Layout Inspector first; the cure can cost more than the disease.
- After the BOM is upgraded to Compose 1.13, use `computedStateOf` instead of `derivedStateOf` for simple conditions (fast invalidation); keep `derivedStateOf` for heavy or multi-read calculations. Never add `@Stable`, `@Immutable` or `ImmutableList` to a collection model (Strong Skipping: `O(N)` equality beats `O(1)` instance equality).
- Compose performance is audited with the workflow code review → profile → diagnose → fix → verify; details in `references/android-testing-detail.md`.
- State hoisting: composables are stateless where practical (route/screen holds state, content renders it); `rememberSaveable` for anything the user typed.
- Baseline Profiles ship with the release (~30% startup/jank improvement) and are regenerated when startup-critical code changes.
- Bilingual/RTL discipline: zero hard-coded strings; plurals and locale formatters only; know what mirrors in RTL and what must not (media controls, charts, identifiers). Defence in depth against half-localized screens: pseudolocales in dev builds + screenshot matrix (locales × light/dark × font scale) in CI.
- Accessibility is a feature, not a pass at the end: semantics merged correctly, 48 dp touch targets, contrast checked in BOTH themes, TalkBack pass on the main flows, font scale 2.0 must not break layout.
- Dynamic color stays opt-in where brand matters; light and dark are two designed themes, not one inverted.

## 6. Quality gates (from `references/quality-performance.md`)

- Test pyramid, mobile shape: many unit tests (ViewModel/use case/repository with FAKES first — Google's ranking; mocks sparingly, spies effectively never), component/Compose UI tests on the semantics tree, screenshot tests for visual + localization regression, few hermetic E2E.
- Flaky tests are bugs: quarantine + fix, never retry-until-green in CI.
- Budgets are numbers, enforced in review: Android vitals bad-behaviour thresholds — crash ≤ 1.09%, ANR ≤ 0.47% of daily sessions; cold start flagged at 5 s. Performance claims require Macrobenchmark/Profiler output on a real device, release build. Debug builds are never profiled.
- LeakCanary runs in debug builds permanently; StrictMode in debug; Crashlytics (or equivalent) with mapping uploaded per release.
- Unit-test mechanics (backtick naming, `sut`, AAA, Turbine, parameterized tests) live in `references/android-testing-detail.md`; fakes-first stays the default.
- Evidence-based ANR auditing lives in `references/android-permissions-ipc.md`; only candidates that pass the thread and blocking checks are reported.
- Macrobenchmark measurement lives in `references/android-build-release.md`.

## 7. Security & permissions (from `references/security-release.md` + `templates/permission-audit.md`)

- Least privilege with the official direction of travel: pickers instead of permissions, approximate instead of precise, inexact instead of exact — every permission justified in writing by a user-visible feature.
- Special access (Accessibility, Notification Listener, Overlay, Exact Alarm) triggers the full permission audit template + a fresh re-read of the CURRENT Play policy. Automation/assistant functionality is NOT an accessibility tool under Play policy; design consent accordingly.
- Sensitive actions follow Explain → Confirm (exact read-back) → Execute → Audit-log, with single-use, short-lived confirmation where the action is irreversible.
- Secrets and tokens: Android Keystore directly. **Jetpack Security Crypto is deprecated (2025) — never add it to new code.** Nothing sensitive in logs, plain SharedPreferences, external storage, or backups (backup exclusion rules set explicitly).
- Certificate pinning only with a documented rotation plan (backup pin, pin the intermediate, expiry set) — otherwise Network Security Config defaults win.
- Permission-gap auditing and IPC hardening live in `references/android-permissions-ipc.md`; secure storage stays directly with Keystore, and deprecated Jetpack Security Crypto is never added.

## 8. Release discipline (from `templates/pre-release-checklist.md`)

- Promote, never rebuild: the artifact tested is the artifact shipped, track by track.
- `versionCode` is monotonic across ALL tracks; mapping.txt for every upload is archived before the rollout starts.
- Staged rollout is the only brake — halt ≠ rollback; recovery = a NEW higher versionCode, ideally behind a server kill switch for risky features.
- Data Safety form, privacy policy and actual collection are one truth, checked at every release.
- Release secrets live only in CI secrets; PR pipelines never receive them.
- AGP migration, R8 auditing and the release checklist live in `references/android-build-release.md`; target API 36 from 31 August 2026 and the vitals thresholds are pinned in the same reference.

## 9. OEM & field survival

- Test the background/battery story against aggressive OEM policies (dontkillmyapp rankings as the map): Samsung sleeping apps, Xiaomi autostart/battery gates, Huawei wake-lock caps.
- Layered survival: correct FGS type → WorkManager fallback → user-guided exemption ONLY where a feature truly needs it (an `OemPolicy` seam, applied per-OEM, never globally).
- ANR/battery mysteries are diagnosed by type first (input/broadcast/service), then thread, then third-party SDK Binder load — never by guessing.

## 10. Platform judgement & AI on mobile

- Deep system integration (accessibility, background services, device control) ⇒ native. Content/business apps for both stores as a solo dev ⇒ Flutter as the second platform. Existing native Android product needing iOS ⇒ KMP for logic first, UI native. Full criteria in `references/security-release.md` §6.
- AI features: choose the inference path per feature — on-device (privacy, latency, offline, thermal limits) vs cloud (quality, cost per call, streaming) — as a recorded decision, not a default. Voice pipelines budget for OEM audio routing, TTS language coverage and interruption handling.
- With AI-generated code, all governed-vibe-coding red lines apply unchanged, plus mobile-specific ones: no AI-written Room migration, permission flow, crypto/Keystore code or release configuration ships without line-by-line human-verified review.
- The read-only on-device AI reference lives in `references/android-ondevice-ai.md`; it has no current use in Lumi or SmartHealthAssistant, and device availability must be verified before any use.

## 11. Learning path (for the human)

`references/youtube-learning.md` holds the evaluated channel map and the prioritized mid→senior watch list (~60% conference talks, 25% official, 15% individual creators). Conference talks (KotlinConf, Android Dev Summit, droidcon) are the senior layer; tutorial channels are mid-level scaffolding and are labelled as such.

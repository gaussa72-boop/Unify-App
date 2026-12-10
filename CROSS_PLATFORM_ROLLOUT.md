# ULTIMA – Cross-platform app rollout matrix

Updated: 2026-12-01

## Scope

All 48 unique repositories currently visible in the three connected GitHub accounts are tracked in this rollout matrix. A per-repository `CROSS_PLATFORM_RELEASE.md` specification exists for the original inventory; newly discovered repositories are explicitly classified below before any app wrapper or build is planned.

Each product is planned for:
- Android APK/AAB
- iOS/iPadOS IPA, TestFlight and App Store
- macOS signed/notarized app
- Windows installer/MSIX
- Linux AppImage/deb/rpm
- PWA where a browser UI exists

## Private superadmin distribution policy

- Every project is initially prepared for the owner's private superadmin use only. Build outputs must use authenticated/private distribution; do not publish public download URLs or public release assets until the owner explicitly approves marketing/public release.
- Build each application only after inspecting its actual frontend, framework, backend/API, data model, permissions and platform capabilities. Backend-only or library-only repositories must not receive a fake app wrapper; document SDK/API distribution instead.
- Use project-specific builds and identities. Preserve each project's branding, data, accounts, AI personality and checkout boundaries.
- Installable targets where technically supported: Android APK/AAB, iOS/iPadOS IPA, macOS app, Windows installer, Linux package and PWA.
- Store signing and distribution are separate from internal owner builds and require the relevant developer accounts, signing credentials and store review.

## Repository inventory

- [ ] [ariandomimate-blip/Aktiv-Lyca](https://github.com/ariandomimate-blip/Aktiv-Lyca) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/Webshop.Parfum](https://github.com/ariandomimate-blip/Webshop.Parfum) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/sneaker](https://github.com/ariandomimate-blip/sneaker) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/rothshild-order](https://github.com/ariandomimate-blip/rothshild-order) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/Drop-shipping](https://github.com/ariandomimate-blip/Drop-shipping) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/Autokrypt-B-rse](https://github.com/ariandomimate-blip/Autokrypt-B-rse) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [ariandomimate-blip/Ate-Rea-Verm-chtnis-chronik](https://github.com/ariandomimate-blip/Ate-Rea-Verm-chtnis-chronik) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum.K](https://github.com/gaussa72-boop/Quantum.K) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum.AI.](https://github.com/gaussa72-boop/Quantum.AI.) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum.KI.Ultra.Pro.V2](https://github.com/gaussa72-boop/Quantum.KI.Ultra.Pro.V2) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/ultra-ki-v2](https://github.com/gaussa72-boop/ultra-ki-v2) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/UltraKI.AI](https://github.com/gaussa72-boop/UltraKI.AI) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/IONOS-7](https://github.com/gaussa72-boop/IONOS-7) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/IONOS-KI](https://github.com/gaussa72-boop/IONOS-KI) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/IPad-App.IONOS-7](https://github.com/gaussa72-boop/IPad-App.IONOS-7) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum.MIrror.Wonderland](https://github.com/gaussa72-boop/Quantum.MIrror.Wonderland) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/AI-Quantumlight](https://github.com/gaussa72-boop/AI-Quantumlight) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum-KI-CAT.CHAT.](https://github.com/gaussa72-boop/Quantum-KI-CAT.CHAT.) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/IONOS-8](https://github.com/gaussa72-boop/IONOS-8) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum_Singularity](https://github.com/gaussa72-boop/Quantum_Singularity) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/galactic-ai-v3](https://github.com/gaussa72-boop/galactic-ai-v3) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/codex-relay](https://github.com/gaussa72-boop/codex-relay) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Bullrun.Apparel](https://github.com/gaussa72-boop/Bullrun.Apparel) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/KI-Game-Mod](https://github.com/gaussa72-boop/KI-Game-Mod) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantenformel.QAI](https://github.com/gaussa72-boop/Quantenformel.QAI) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Note-KI](https://github.com/gaussa72-boop/Note-KI) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantenformel](https://github.com/gaussa72-boop/Quantenformel) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/QUANTUM-MIRROR-DARK-WONDERLAND](https://github.com/gaussa72-boop/QUANTUM-MIRROR-DARK-WONDERLAND) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Rea.Signature](https://github.com/gaussa72-boop/Rea.Signature) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Ultra_KI_Merge](https://github.com/gaussa72-boop/Ultra_KI_Merge) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Quantum-Shield](https://github.com/gaussa72-boop/Quantum-Shield) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Ate-Rea-](https://github.com/gaussa72-boop/Ate-Rea-) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Ate-Rea-Verm-chtnis](https://github.com/gaussa72-boop/Ate-Rea-Verm-chtnis) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Novatube](https://github.com/gaussa72-boop/Novatube) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Omega.Aurealis](https://github.com/gaussa72-boop/Omega.Aurealis) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Lichtkrieger](https://github.com/gaussa72-boop/Lichtkrieger) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/The-Lord](https://github.com/gaussa72-boop/The-Lord) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Unify-App](https://github.com/gaussa72-boop/Unify-App) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Aurealis-Trading](https://github.com/gaussa72-boop/Aurealis-Trading) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Kryptoaurora](https://github.com/gaussa72-boop/Kryptoaurora) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Aurealis-Creative-AI](https://github.com/gaussa72-boop/Aurealis-Creative-AI) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Aurelis-Creative-AI-Studio](https://github.com/gaussa72-boop/Aurelis-Creative-AI-Studio) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/ate-rea-characterverse](https://github.com/gaussa72-boop/ate-rea-characterverse) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Neuroforge](https://github.com/gaussa72-boop/Neuroforge) – release spec committed; app implementation, signing, builds and tests still pending
- [ ] [gaussa72-boop/Aurealis-Shopping-AI](https://github.com/gaussa72-boop/Aurealis-Shopping-AI) – release spec committed; app implementation, signing, builds and tests still pending

- [gaussa72-boop/ultima-cloud](https://github.com/gaussa72-boop/ultima-cloud) – newly discovered 2026-12-01; backend scaffold for ULTIMA Data Central. README confirms a locked service scaffold with no production database connections or profile reads. Classify as backend/API for now; do not create a fake native wrapper. Render service `ultima-data-central` is live; its admin UI and approved read-only adapters remain future work.
- [Itsanormalconversation/Autokrypt](https://github.com/Itsanormalconversation/Autokrypt) – newly discovered 2026-12-01; README describes a PHP pattern-recognition framework/library. Treat as SDK/library until an actual user-facing frontend is confirmed; review its licensing terms before commercial reuse.
- [Itsanormalconversation/ULTIMA-ONE](https://github.com/Itsanormalconversation/ULTIMA-ONE) – newly discovered 2026-12-01; repository is empty (GitHub reports no files). Hold platform classification and builds until source code is added.

## Required implementation order

1. Inspect each repository and determine if it is a frontend, full-stack application, backend/API, game, or infrastructure repository.
2. Frontend/full-stack products receive project-specific mobile, desktop and PWA clients. Backend-only repositories receive platform-specific client packages only where an actual user-facing product exists; otherwise document API/SDK integrations rather than wrapping an API as an app.
3. Preserve separate brand identity, accounts, databases, payment flows, AI personalities, data and permissions.
4. Use Capacitor for suitable web-based mobile clients, Tauri for desktop clients and PWA for web installation. Use native modules when product functionality requires them.
5. Build, test, sign and record actual APK/AAB, IPA, macOS, Windows and Linux artifacts. Store submission is separate and requires the appropriate developer accounts and review.
6. Keep ULTIMA project inventory synchronized for new repositories and new websites. Apply this matrix to every newly added user-owned website/repository by default.

## Deployment / current service status

Live Render API recheck on 2026-12-01: 94 services across the three connected workspaces — Workspace One 59, Adiphenex 10, Gauss 25. All 94 reported `not_suspended`; 93 had Auto Deploy enabled and one had Auto Deploy disabled. `not_suspended` is not proof of a healthy deployment.

Billing recovery check on 2026-12-01: `pipeline_minutes_exhausted` events were recorded for 56 Workspace One services and 25 Gauss services; none were found in Adiphenex. Subsequent successful builds/deployments on 2026-12-01 confirmed that the build pipeline was available again in Workspace One and Gauss. For 35 services whose newest deployment still showed `build_failed` on the newest commit, exactly one retry was started per service and commit. All 35 retries were subsequently verified as `live`. The remaining affected services already had a successful latest deployment and were not retried. No paid plans, service plans, secrets, or production databases were changed.

The 94-service inventory and latest deployment checks are a point-in-time snapshot. A `live` deployment does not replace application-level smoke tests, authenticated workflow tests, or database-integrity checks. Continue to verify each service's actual health endpoint and application behavior before marking a product fully tested.

## Important boundaries

Rothshild, Lyca, BullRun and Sneaker remain separate from the shared ULTIMA/Aurealis integrations where previously requested. Their own app packaging is still included; this does not authorize merging their accounts, databases, checkout, or AI systems.

## Evidence discipline

A repository specification is not a native app, installer, signed build, successful deployment or store approval. Mark each platform complete only after the actual build artifact and test evidence exist.


## Browser-App / PWA status (2026-11-28)
The following repositories received a project-specific web manifest and an install / ULTIMA Unify button in their primary HTML entry point:
- ariandomimate-blip/Aktiv-Lyca
- ariandomimate-blip/Webshop.Parfum
- ariandomimate-blip/sneaker
- ariandomimate-blip/Autokrypt-B-rse
- ariandomimate-blip/Drop-shipping (public/index.html)
- gaussa72-boop/IONOS-7
- gaussa72-boop/IONOS-KI
- gaussa72-boop/IPad-App.IONOS-7
- gaussa72-boop/Quantum.MIrror.Wonderland
- gaussa72-boop/Quantum-KI-CAT.CHAT.
- gaussa72-boop/Rea.Signature
- gaussa72-boop/Ate-Rea-Verm-chtnis
- gaussa72-boop/Novatube
- gaussa72-boop/Omega.Aurealis
- gaussa72-boop/Lichtkrieger
- gaussa72-boop/The-Lord
- gaussa72-boop/Aurealis-Creative-AI
- gaussa72-boop/Aurelis-Creative-AI-Studio
- gaussa72-boop/Neuroforge
- gaussa72-boop/Quantum.AI. (frontend/index.html)

Existing PWA implementation retained:
- gaussa72-boop/Unify-App (existing central manifest and service worker)
- ariandomimate-blip/rothshild-order (existing manifest/service worker and pre-existing install button)

This is a source-code integration record, not proof of a successful production deployment or browser installation. Some repositories in the 45-repository inventory are backend-only, API/library projects, or have no confirmed browser entry point; they are not represented as installable websites until their actual user-facing frontend and serving path are identified. All added PWA changes still require a compatible production deploy and browser/device verification.


Additional confirmed browser frontends receiving PWA manifests and install / ULTIMA Unify controls:
- gaussa72-boop/Quantum.KI.Ultra.Pro.V2 (Flask template: templates/index.html; manifest in static/)
- gaussa72-boop/ultra-ki-v2 (Flask template: templates/index.html; manifest in static/)
- gaussa72-boop/UltraKI.AI (Flask template: templates/index.html; manifest in static/)
- gaussa72-boop/AI-Quantumlight (Flask template: templates/index.html; manifest in static/)
- gaussa72-boop/Note-KI (Flask template: templates/index.html; manifest in static/)
- gaussa72-boop/Aurealis-Shopping-AI (public/index.html; manifest in public/)

Total source-level PWA button/manifest integrations in this pass: 26 repositories. Two further repositories (Unify-App and rothshild-order) already had PWA infrastructure and install controls before this pass. This does not imply all 45 repositories are websites: API-only, backend-only, libraries and game-engine repositories need their real frontend identified first.


## Newly discovered repository — 2026-12-05

- [gaussa72-boop/Mission-Archiv](https://github.com/gaussa72-boop/Mission-Archiv) — newly discovered 2026-12-05. README confirms a Python web application with a responsive journal/chat interface, SQLite draft storage, `/health` endpoint and `gunicorn app:app` start command. Classify as a full-stack web application candidate; PWA/browser packaging can be evaluated after inspecting its actual frontend and deployment. README explicitly says there are no user accounts, roles or publication workflow yet. SQLite requires a persistent volume; verify storage before production use. Keep it as a distinct editorial archive; do not merge private content or credentials into shared AI services. No native build, signed artifact, production health test or successful deploy is claimed by this matrix entry.

Render account-link audit on 2026-12-05: the three connected Render account links all resolve to the same workspace ID (Workspace One). Do not count them as three separate workspaces in operational reports.

## Newly discovered repository — 2026-12-10

- [gaussa72-boop/ultima-agent-intelligence](https://github.com/gaussa72-boop/ultima-agent-intelligence) — README inspected on 2026-12-10. Describes a Galactic AI agent command-center UI with 20 specialist roles, workflow builder, coordination UI, security and admin overview. README explicitly limits current capability to a browser-local demo: no production LLM, persistent database, authentication, or agent-execution backend is connected. Classify as frontend/UI prototype; assess PWA/browser packaging only after inspecting its actual frontend/build configuration. Do not represent it as a functioning production agent platform. External and financial actions remain approval-gated.

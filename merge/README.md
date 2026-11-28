# ULTIMA UNITY — Central Merge Hub

ULTIMA UNITY is the central federation and catalogue layer for the user's websites, applications, AI projects, GitHub repositories and Render services.

## Principles
- Preserve every existing repository, deployment, database, bot and project-specific AI personality.
- Centralize discovery, metadata, health/status links, rollout checklists and approved update orchestration.
- A catalogue entry is not proof of authentication, data sharing, a deployment or a completed integration.
- Commerce projects remain separate from shared identity, Premium and AI-network controls according to `PLATFORM_STANDARD.md`.
- Never provision paid resources or alter/delete services automatically.

## Current route
- Portal: `/merge/`
- Source inventory: `/data/project_registry.json`
- Future registrations: `/data/future_projects.json`

## Future repository registration
1. Copy `templates/ultima-register.yml` into a new repository at `.github/workflows/ultima-register.yml`.
2. Add repository secret `ULTIMA_REGISTRY_TOKEN`, a GitHub token that can dispatch an event to `gaussa72-boop/Unify-App`.
3. Set repository variables `ULTIMA_PROJECT_CATEGORY`, `ULTIMA_PROJECT_URL`, and optionally `ULTIMA_PROJECT_DESCRIPTION`.
4. Push to the default branch or run the workflow manually.
5. The central `.github/workflows/ultima-project-registry.yml` workflow validates and stores the project in `data/future_projects.json`.

A true account-wide automatic webhook for every newly created repository still requires a GitHub App or organization webhook. The connected GitHub integration currently exposes repository file/commit operations but no repository-creation or account-webhook installation action.

## Scope of current implementation
The dashboard reads the existing inventory snapshot and future registrations. It provides links to ULTIMA Central, Aurealis Omnia, QuantumShield/Cyber Shield, IONOS-KI and Quantum.AI. It does not claim that their authentication, databases, update pipelines or admin controls have already been technically unified.

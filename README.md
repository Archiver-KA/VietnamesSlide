# Easy Viet

This repository uses one pnpm workspace for the web backend, mobile shell, shared packages, authored lessons, and production tools. The Next.js web application and API have local integration coverage. The mobile shell and scene packages remain scaffolds.

**Release status — blocked.** See [Product readiness and remaining work](docs/product-readiness.md) for the v1.0 scope, outstanding decisions, checks and evidence. [Document 41](docs/specs/41_implementation_dependency_plan.md) owns dependency order.

| Area | Source of truth |
|---|---|
| Curriculum targets and vocabulary | `content/sources/` |
| 3D lesson drafts and prop planning | [Syllabus](content/sources/13b_curriculum_syllabus_full.md) and [export guide](tools/curriculum/SCENES.md) |
| Authored lessons and pedagogy reviews | `content/lessons/` |
| Web API and UI | `apps/web/` (Next.js Route Handlers own the backend) |
| iOS and Android shell | `apps/mobile/` (Vite/Capacitor) |
| Platform-independent code | `packages/` |
| Visual source and asset manifests | `assets/` and [shared 3D authoring](tools/scene3d/README.md) |
| Validators and TTS planning | `tools/` |
| Architecture and ADRs | `docs/` |

Run `pnpm check:content` after changing lesson data or its source catalogs. `pnpm report:coverage` and `pnpm report:tts` provide human-readable coverage and the planned speech inventory. See [workspace layout](docs/workspace-layout.md) for ownership and migration details.

There are 51 authored nodes. All have current AI pedagogy review hashes. All vocabulary entries have drafts. Specialist review, both IPA reviews and audio remain open under [spec 27](docs/specs/27_vocabulary_catalog_spec.md). Keep drafts out of the runtime database.

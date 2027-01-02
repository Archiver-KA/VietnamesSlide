# 41. Implementation dependency plan
Status — this document owns sequencing. The original documentation batches and their gates are recorded below. Later dated approvals apply only to the stated scope. See [product readiness](../product-readiness.md) for the current backlog and release evidence.
F1–F5/K6/K7: synchronize existing documents, ADR required, root AGENTS.md and module rules as needed, stop on conflicts, one documentation-only branch/PR, one authority per contract. No application code.
Order: audit and resolve document conflicts → canonical schemas and dependency compatibility → shared core/API and scene projection → platform adapters → acceptance and benchmarks → independent release gates.
The initial gates covered dependency versions, PixiJS measurements (23/40), RevenueCat and store review (39), camera and runtime limits (17/25), billing selection and cycle rules, and native session exchange. Apply the scoped approvals below. Keep unresolved work blocked and do not invent limits.
Designated authority: 01 system; 02 persistence; 03/03b curriculum/types; 10 domain invariants; 17 scene/projection; 18 renderer; 19 compiler; 20 lifecycle; 23 budgets; 24 renderer tests; 25 security/cache; 36 platform architecture; 37 viewport policy; 38 adapters; 39 release; 40 cross-platform tests; 41 sequencing. Existing curriculum and vocabulary unchanged.
Batches 01–05 added documents 36–41, ADRs and AGENTS.md, and appended synchronization amendments to legacy specifications. Projection/payment requirements were transferred to designated owners. Documentation boundary audit is recorded in 42. Physical schemas, provider-neutral state diagrams and implementation gates remain unresolved; no claim of implementation acceptance.

ADR-006 and `docs/workspace-layout.md` select the repository directory boundaries and move existing authoring data without changing JSON bytes. This layout does not close the dependency, schema, billing, renderer or release gates above.

2026-12-29 · B0–B2 web/API only. Follow the split GATE-01 in 39. Web OAuth,
profile, catalogue and FREE learning use local PostgreSQL above the PR 9 baseline.
Native exchange, release assets, billing and public deployment remain gated.

2026-12-29 · B3 and B4 local web/server approval. The reviewed decisions in
02 and 10 close the ranking, ID order, period, ownership and schema questions
for the local simulator only. Acceptance cases cover isolation, replay,
stale events, quota contention, arc bypass, refund, provider switch and expiry.
Real provider integration and publishing remain blocked.

2026-12-29 · Delegated XP, study duration and streak rules are documented in
10. Reuse B3 records and dashboard. No schema change. Vocabulary readiness
is audited under 27. Preserve expert review, IPA and audio requirements.

2026-12-29 · B5–B8 web integration. Use the existing web pins and internal
UI/API client workspaces. Authorize applying the two checked-in deltas to
Easy-Viet's private hosted schema (18 models). Prepare staging configuration
only. Verify the Google callback with a local simulated provider. Keep real
OAuth activation, real purchases, content publication, credentials and
native delivery outside this batch. No new roles or grants.

2026-12-29 · P0 B9–B13. Local web invariants, recovery, exercise components,
offline vocabulary drafts and cross-release consistency checks.
B12 now covers every level through C2. [Spec 27](27_vocabulary_catalog_spec.md)
tracks draft counts and outstanding specialist, IPA and audio review. No cloud
writes, build automation, native dependencies, new permissions or publication.
Retain the existing score units, session ownership and review gates.

B13 checked all 50 parent chains, 576 sessions, 3,456 scoped slide IDs and
4,535 unique vocabulary introductions. There are 2,299 keyed interactions
(2,195 scored), 343 ungraded writing prompts and 814 other steps. All 50
review hashes were current. The source for node_hn_l3_local_market P002-S04
contains two identical distractors. Keep the authored JSON and review hash
intact until editorial review. Proposed replacement for the repeated second
distractor to review in context is “Vậy cô cho cháu thêm hai quả trứng nhé.”
The web kit shows a repeated option only once. Any additional affected slide
fails the consistency test. The separate heuristic audit in tool 34 flagged
14 repeated prompt occurrences, 54 repeated distractor occurrences and 43
absolute-word pairs for editorial review. These counts can overlap.

ADR-008 authorizes phase 1 offline 3D standards, calibration and export only.
Runtime schema, camera limits, renderer selection and release gates remain open.

Phase 2 extends ADR-008 to the offline Sài Gòn sidewalk café, its characters,
reusable objects and a local visual review of the first FREE greeting. The
review tool has no app state or navigation authority. Publication remains gated.

Phase 3 covers an offline Blender rig and a local web trial of the first
FREE café greeting under ADR-009. Existing release and platform gates remain.

Phase 4 extends the local trial to reusable motion, a handoff and Vietnamese
mouth cues under ADR-010. Production TTS and publication remain gated by 35.

Phase 5 adds an offline character library and wardrobe to the authoring
workflow in ADR-011. Runtime, publication and voice gates remain unchanged.

Phase 6 refines the offline cast, clothing fit, footwear and a single-frame
bakery study under ADR-011. No changes to lessons, runtime or release gates.

Phase 7 adds separate offline full-body takes and contact checks under
ADR-012. The original café hierarchy and application gates stay in place.

Phase 8 adds an offline two-person bakery exchange and close-up expression
study under ADR-013. The release, platform and voice gates remain unchanged.

Phase 9 extends offline visual review to 11 human models and a separate
Buddy V7 copy under ADR-014. No changes to runtime or publication gates.

Phase 10 adds a silent, timed bakery dialogue and a shared facial performance
study for the human cast under ADR-015. Existing runtime, voice, content and
publication gates remain unchanged.

Phase 11 adds five offline prop interactions and a portable Blender prop
library under ADR-016. The application, Buddy V7 rig, authored lessons
and release gates remain unchanged.

Phase 12 compares an offline classroom render with three registered
layers, WebP sizes and optional motion under ADR-017. Application camera,
scene lifecycle, lessons, voice and publication gates remain unchanged.

Phase 13 adds linked Blender assets, metric support surfaces and two
offline room layouts under ADR-018. Runtime, Buddy source, curriculum,
voice and release gates remain unchanged.

Phase 14 adds configurable offline room batches and registered day/night
comparisons under ADR-019. Existing runtime, Buddy source, lesson, voice
and release gates remain unchanged.

Phase 15 combines two full-body tracks, seated prop contact and timed
dialogue in a linked offline room under ADR-020. Runtime, Buddy source,
curriculum, speech and release gates remain unchanged.

Phase 16 refines the seated host's elbow motion and sleeve clearance
under ADR-020, with frame-matched offline comparison against phase 15.
The rig, prop track, application and release gates remain unchanged.

Phase 16 also adapts the four seated solo interactions to metric furniture
and prop locations across the offline cast under ADR-021. Keep the authored
two-person visit separate. Application and release gates remain unchanged.

The 3D syllabus adaptation uses ADR-022 for offline casting and prop planning.
Reviewed lesson files, vocabulary, TTS, runtime and publication gates stay separate.

ADR-023 joins the offline cast and syllabus to proposed reusable film sets.
Studio derives task briefs, prop changes and solo scale checks from existing
sources. Production dressing and review remain open. App gates are unchanged.

Phase 17 uses ADR-024 for a linked offline street library, temporary
frontages and two scale views. Keep the lesson, app and release gates intact.

Phase 18 uses ADR-025 to link a metric vegetation library at the six
street sockets. Review both static shots before dressing the pavement.
The offline catalogue leaves lesson content and application gates unchanged.

Phases 19 to 22 use ADR-026 for sidewalk, vehicle and house libraries and the
linked Saigon film set. Start from `tools/scene3d/WORLD.md`. The learning index
only points at existing words, props and lessons; unmatched words stay pending.

2027-01-02 · The product owner approved one curriculum addition under ADR-027.
It adds the A2 node node_sg_l2_street_directions (v1.1, PRO, seven sessions)
and 56 vocabulary entries, including the street words that the learning index
listed as pending. Totals are now 51 nodes, 583 sessions, 3,498 slides and
4,591 words. The 50 earlier lessons, their review hashes, vocabulary IDs,
quotas and the v1.0 release stay unchanged. An independent AI pedagogy review
is recorded with its hash. Specialist language and IPA review, audio and
publication remain open.

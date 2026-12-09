# 24. Renderer Acceptance Tests

**Status:** Proposed verification contract  
**Related:** 10 Invariants and State Transitions, 16 Exploration Engine Architecture, 17 Scene Graph and Runtime Contract, 18 PixiJS Renderer Specification, 19 SVG Asset Compiler and Pipeline, 20 Nested Scene Lifecycle, 21 Tone Visualizer Specification, 22 Character Rig Runtime, 23 Rendering Performance Budget

## 1. Purpose

Define release-verifiable tests for the exploration renderer and its boundaries. Tests must validate externally observable behavior and invariants, not internal implementation details.

## 2. Test layers

- **Schema/unit:** IDs, graph integrity, transform validation, asset manifests, tone contours, rig compatibility.
- **Runtime integration:** scene loading, hit testing, camera transforms, event dispatch, disposal.
- **Application integration:** React lifecycle, localization, accessible hotspot controls, Learning Engine isolation.
- **End-to-end:** geographic entry, nested scene navigation, slide launch, back restoration, error recovery.
- **Visual regression:** deterministic scene snapshots at configured viewport/DPR combinations.
- **Performance:** benchmark fixtures and repeated-navigation memory tests per document 23.

## 3. Scene graph tests

| ID | Scenario | Expected result |
|---|---|---|
| SG-01 | Duplicate SceneNode ID | Build/runtime validation rejects scene |
| SG-02 | Dangling parent or child reference | Validation rejects scene |
| SG-03 | Parent/child cycle | Validation rejects scene |
| SG-04 | Missing asset reference | Validation rejects scene |
| SG-05 | Invalid hotspot target | Validation rejects scene |
| SG-06 | Decorative node receives pointer input | No hotspot event |
| SG-07 | Overlapping hotspots | Explicit priority resolves deterministically |
| SG-08 | Stale scene schema version | Safe rejection/fallback; no partial interaction |

## 4. Renderer tests

| ID | Scenario | Expected result |
|---|---|---|
| RN-01 | Mount renderer | Exactly one active scene surface is created |
| RN-02 | Resize viewport | Logical scene coordinates remain unchanged |
| RN-03 | Camera pan/zoom then hit test | Correct hotspot is selected after inverse transform |
| RN-04 | Drag across hotspot | No accidental click is emitted |
| RN-05 | Input disabled during transition | No hotspot intent is emitted |
| RN-06 | Renderer disposed then async load completes | Stale completion is ignored and resources released |
| RN-07 | Shared texture referenced by parent and child | Child disposal does not destroy shared texture |
| RN-08 | Renderer initialization failure | React fallback remains usable |
| RN-09 | Repeated mount/dispose | No duplicate canvas or retained listeners |

## 5. Nested navigation tests

| ID | Scenario | Expected result |
|---|---|---|
| NL-01 | Open valid child | Parent snapshot pushed once; child becomes active |
| NL-02 | Child asset preparation fails | Parent and stack remain unchanged |
| NL-03 | Activate same hotspot repeatedly | No duplicate stack entries |
| NL-04 | While child preparation is pending and parent input is disabled, inject a newer versioned parent-context update or superseding SceneManager request through the authorized application/test seam | Stale preparation cannot commit over newer state; stale resources are released; no duplicate stack entry is created |
| NL-05 | Back from child | Parent scene, camera, and selection restored |
| NL-06 | Back with empty stack | No state mutation |
| NL-07 | Stale load completion after back | Completion ignored; no unexpected navigation |
| NL-08 | Dispose child | Parent and shared assets remain valid |
| NL-09 | Existing backend unlock gate denies a gated target MapNode | Child is not prepared/committed; parent and stack remain unchanged; backend transaction has no partial progress/quota mutation |
| NL-10 | Client submits a fabricated or stale authorization result | Application ignores client claim and requires the backend result; no child commit occurs |

## 6. Learning isolation tests

| ID | Scenario | Expected result |
|---|---|---|
| LE-01 | Click navigation hotspot | No lesson completion or mastery mutation |
| LE-02 | Zoom/pan scene | No Learning Engine event |
| LE-03 | Open and close child scene | FSRS scheduling state unchanged |
| LE-04 | Complete an actual learning activity | Only validated Learning Engine result changes learning state |
| LE-05 | Scene references unknown MapNode | Navigation rejected; learning state unchanged |

## 7. SVG pipeline tests

Test malformed XML, scripts, event attributes, foreignObject, external references, CSS imports, entity expansion attempts, duplicate IDs, missing viewBox, invalid dimensions, unresolved local references, invalid hotspot bounds, and missing required character anchors. Each forbidden or malformed input must fail closed and must not be published to the runtime manifest.

Also verify deterministic output: identical source, compiler version, and configuration produce identical hashes.

## 8. Tone visualizer tests

- All six canonical tone IDs resolve to their definitions.
- Contour timestamps are strictly increasing and within audio duration.
- Playback pause freezes the curve at the same position.
- Seek updates the curve to the new audio position.
- Audio failure stops synchronized curve progression.
- Missing contour data displays an unavailable state, not an invented curve.
- Locale changes labels without changing tone identity.
- Reduced-motion mode retains readable tone information.

## 9. Character rig tests

- Required rig slots and anchors are validated.
- Incompatible outfit/expression combinations are rejected or use an explicit fallback.
- Draw order is deterministic.
- Appearance changes do not change character identity.
- Pronoun resolution is independent of rendered age, outfit, or expression.
- Missing required part produces a typed error; missing optional part follows configured omission behavior.

## 10. Accessibility and localization tests

- Every actionable hotspot has a stable accessible name.
- Every hotspot can be reached and activated without pointer input.
- Focus state is visible and synchronized with selected hotspot state.
- EN, JA, and KO labels resolve for all published hotspots.
- Missing translation keys are caught in build/content validation.
- Reduced-motion mode disables nonessential scene animation without hiding essential content.
- Scene meaning remains available through DOM text or equivalent slide content.

## 11. Visual and performance tests

Visual snapshots must use fixed scene manifest versions, viewport, DPR, locale, and animation clock. Mask only nondeterministic regions explicitly documented by the test. Unexpected visual differences require review.

Performance tests execute the fixtures in document 23. Record frame-time percentiles, input latency, transition latency, memory, bundle size, and test environment. Run repeated open/back cycles and assert that retained memory stabilizes within the validated tolerance.

## 12. Release gates

A renderer release is blocked when:
- any invariant or security validation test fails;
- navigation failure corrupts the active scene or stack;
- learning state changes from scene navigation alone;
- accessibility equivalents are missing;
- SVG pipeline accepts forbidden active content;
- validated performance budgets regress without an approved exception.

## 13. Test ownership

Scene Runtime owns graph, rendering, input, and disposal tests. Asset Pipeline owns SVG and manifest validation. Learning Engine owns learning-state tests. Application integration owns navigation routing, localization, and accessibility. A test may span components, but its authoritative assertion must remain with the subsystem that owns the state.


## 14. NL-04 concurrency test correction

Replace the earlier NL-04 scenario (“Open child, pan parent before commit race”) with:

| ID | Scenario | Expected result |
|---|---|---|
| NL-04 | While child preparation is pending and parent input is disabled, inject a newer versioned parent-context update or superseding SceneManager request through the authorized application/test seam | The stale preparation cannot commit over the newer state; acquired stale resources are released; no duplicate stack entry is created |

The test must not simulate a user pan during the input-disabled interval. A separate ordinary pan test belongs to the idle parent-scene input state.

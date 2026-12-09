# 23. Rendering Performance Budget

**Status:** Provisional targets; must be validated by benchmark  
**Related:** 01 System Architecture, 16 Exploration Engine Architecture, 18 PixiJS Renderer Specification, 19 SVG Asset Compiler and Pipeline, 24 Renderer Acceptance Tests

## 1. Purpose

Define measurable performance objectives for the exploration experience. Values in this document are initial engineering targets, not measured properties of the current repository. They must be validated on representative devices before being treated as release gates.

## 2. Device classes

Maintain at least two benchmark profiles:

- **Mobile baseline:** representative lower/mid-range Android device with constrained CPU, GPU, memory, and network.
- **Desktop baseline:** representative current laptop/desktop browser at a common viewport and device pixel ratio.

Record exact device, OS, browser version, viewport, DPR, network profile, scene ID, asset manifest version, and test duration with every benchmark.

## 3. Provisional targets

| Metric | Mobile target | Desktop target |
|---|---:|---:|
| Sustained frame rate in representative scene | >= 30 FPS | >= 55 FPS |
| Frame-time p95 | <= 33.3 ms | <= 18.2 ms |
| Input-to-visible-response p95 | <= 100 ms | <= 80 ms |
| Scene transition after assets are cached | <= 500 ms | <= 350 ms |
| Renderer memory attributable to active scene | <= 64 MB | <= 128 MB |
| Initial exploration JS transfer (compressed) | <= 250 KB | <= 250 KB |

These are provisional budgets. The JS target applies to incremental exploration-related code, not the entire Next.js application. Measure cold and warm loads separately. Network-dependent asset loading must be reported separately from cached scene activation.

## 4. Scene complexity guardrails

Initial authoring guardrails for benchmark fixtures:
- Mobile: target 300–500 visible sprite/display objects in a representative dense scene.
- Desktop: target 500–1,000 visible sprite/display objects.
- Mobile: target 5–10 simultaneously animated characters.
- Desktop: target 10–20 simultaneously animated characters.

These counts are not hard engine limits. Complexity depends on texture size, blend modes, filters, path complexity, overdraw, animation update cost, and device GPU. Do not approve content solely because it is below an object-count threshold.

## 5. Measurement method

Use deterministic benchmark scenes representing:
1. geographic overview using the existing map renderer;
2. medium-density city/street scene;
3. dense venue/object scene with hotspots;
4. character-heavy dialogue scene;
5. nested transition and back navigation.

Measure cold start, warm start, steady-state rendering, camera pan/zoom, hotspot hit testing, transition preparation, disposal, memory after repeated navigation, and recovery from load failure.

Collect frame-time distributions rather than average FPS alone. Record p50, p95, and p99. Run long enough to detect thermal throttling and memory growth. Repeat each test and report median results across runs.

## 6. Optimization constraints

Optimization must preserve the source-of-truth boundaries:
- do not move learning state into the renderer;
- do not replace authored SVG source with opaque generated-only assets;
- do not remove accessibility equivalents;
- do not change visual or interaction semantics to meet a benchmark without product/content approval.

Candidate techniques include texture reuse, batching, cached raster variants, reducing off-screen updates, and avoiding per-frame React updates. Apply only when profiling identifies the bottleneck.

## 7. Regression gates

A change passes only if:
- all required functional and visual tests pass;
- p95 frame time and input latency remain within the validated device budget;
- repeated navigation does not cause monotonic memory growth;
- bundle and asset transfer changes are recorded;
- no accessibility or reduced-motion behavior regresses.

If a budget cannot be met, record the device, scene, trace, bottleneck, and approved exception. Do not silently weaken thresholds.

## 8. Benchmark report format

Each report includes commit SHA, build mode, device/browser, test fixture versions, network conditions, measurement tool, sample count, p50/p95/p99, memory before/after, bundle size, known variance, and pass/fail status.

## 9. Acceptance criteria

- Every target is backed by reproducible measurements before release enforcement.
- Mobile and desktop are measured separately.
- Cached and uncached transitions are not conflated.
- Memory is measured across repeated open/back cycles.
- Budget changes are versioned and justified by benchmark evidence.


## 10. Metric definitions and benchmark acceptance

The terms in section 3 are measured as follows:

- Frame time: duration between consecutive presented frames, measured from browser performance/frame instrumentation; report p50/p95/p99. FPS is derived from presented frame intervals, not requested render-loop callbacks.
- Input-to-visible-response: elapsed time from timestamped pointer/keyboard input to the first presented frame showing the corresponding selection/feedback state.
- Transition latency: cached transition is measured from accepted transition request to committed child frame when all required assets are already resident. Uncached asset/network preparation is reported separately.
- Renderer memory attributable to active scene: report JS heap delta and GPU/texture memory separately where the platform exposes them; also report decoded image/texture bytes and retained resources after repeated open/back cycles. Do not combine these into an unlabeled single memory number.
- Compressed exploration JS transfer: sum of exploration-specific JavaScript chunks transferred over the network, reported separately for gzip and Brotli according to actual response encoding. Exclude unrelated Next.js application chunks and do not compare differently compressed builds.
- Visible display-object count: number of renderer display objects participating in the active scene render traversal; do not count DOM overlays, hidden pooled objects, or the d3-geo map in the Pixi scene count. Report those separately if relevant.

Every benchmark report must include exact device model, OS/build, browser/version, viewport CSS dimensions, DPR, power mode, network profile, scene/manifest hash, cold/warm cache state, run duration, sample count, and measurement tooling. A target becomes a release gate only after a baseline report records reproducible measurements on the stated device class. Provisional targets remain advisory until that evidence exists.

# 25. Runtime Security, Performance, Retry, and Resilience

**Status:** Proposed cross-cutting runtime contract  
**Scope:** Exploration Runtime, scene/asset loading, application request orchestration, and their boundaries  
**Related:** 01 System Architecture, 02 Database Schema, 03 Node Graph and Slide Schema, 03b Shared Types, 10 Invariants and State Transitions, 16 Exploration Engine Architecture, 17 Scene Graph and Runtime Contract, 18 PixiJS Renderer Specification, 19 SVG Asset Compiler and Pipeline, 20 Nested Scene Lifecycle, 23 Rendering Performance Budget, 24 Renderer Acceptance Tests

## 1. Purpose and authority

This document defines security and reliability constraints for the exploration experience. It consolidates cross-cutting requirements for untrusted inputs, asynchronous requests, retries, resource limits, caching, failure handling, and operational evidence.

It supplements the existing contracts. It does not create a new source of truth for:
- curriculum, mastery, progress, entitlement, monthly quota, or FSRS state;
- active scene, navigation stack, transition ownership, camera, or selection;
- persisted MapNode/VectorHotspot schema or published scene/asset manifests;
- renderer-specific performance targets already defined in document 23.

If this document conflicts with an owning contract, the owning contract controls. In particular, document 01 and the existing backend operation remain authoritative for gated MapNode access; document 17 owns scene graph and hotspot semantics; document 19 owns SVG sanitization and compilation; document 20 owns scene transition and disposal semantics; document 23 owns rendering performance budgets.

This is a specification, not evidence that controls are implemented. Any policy value not yet established by an owning contract is marked **TBD / implementation gate** and must be measured or explicitly approved before implementation.

## 2. Security objectives and threat model

### 2.1 Protected assets and state

Protect:
- authenticated user/session context and server-side authorization decisions;
- progress, mastery, entitlement, quota, purchases, and learning records;
- published scene definitions, asset manifests, and immutable asset versions;
- runtime memory, GPU resources, network capacity, and application availability;
- user-visible learning content, localized labels, and accessible interaction semantics.

### 2.2 Trust boundaries

Treat the following as untrusted until validated by the owning subsystem:
- browser input, route parameters, query parameters, client state, and renderer-emitted intents;
- all network responses, including responses from first-party services;
- SVG, Rive, image, audio, manifest, and scene data arriving from storage, a CDN, or a contributor workflow;
- cached entries whose identity, version, integrity, or authorization scope cannot be established;
- asynchronous completions arriving after cancellation, disposal, navigation, or a newer request.

A successful client-side check is never proof of authorization or integrity. A renderer event is a request, not a permission grant.

### 2.3 Attacker and failure capabilities

The design must tolerate malformed or oversized input, forged IDs, stale/replayed requests, duplicate activation, out-of-order responses, network interruption, timeout, partial asset acquisition, corrupted cache entries, and renderer initialization/disposal failures.

No assumption may be made about caller correctness, request ordering, network reliability, or the order in which external callbacks complete.

## 3. Security invariants

1. **Server authority:** gated MapNode access is decided by the existing backend node-open/unlock operation. The client must not calculate or override mastery, entitlement, quota, or progress authorization.
2. **Learning isolation:** navigation, renderer events, retries, cache hits, and recovery cannot mutate Learning Engine state. Only the existing validated learning flow may do so.
3. **Fail closed:** invalid identity, schema, signature/hash, version, permission, or required reference means reject the operation; do not silently downgrade to partially trusted content.
4. **Validate before use:** validate external data before parsing it into active runtime objects, dispatching intents, or allocating unbounded resources.
5. **No trust in client claims:** client-provided authorization results, ownership claims, prices, mastery values, quota counts, or progress snapshots are not authoritative.
6. **Immutable publication:** runtime consumes published, versioned asset/scene outputs. A published version is not mutated in place.
7. **Effects before interactions:** commit local state only after all required guards pass; perform external calls without holding partially committed navigation state. For transitions, preserve document 20's prepare-then-commit sequence.
8. **Bounded work:** every externally triggered operation has explicit limits for input size, resource use, concurrency, duration, and retry count. Numeric limits not already defined are TBD and must be set before implementation.
9. **No secret disclosure:** credentials, session tokens, authorization headers, payment secrets, and sensitive payloads must not enter client logs, telemetry, error messages, or URLs.
10. **Stable ownership:** a subsystem may release only resources it owns; shared assets remain valid while referenced.

## 4. Input, identity, and asset validation

### 4.1 Request and identifier validation

At the application/API boundary:
- validate required fields, type, length, encoding, and allowed enum values;
- reject unknown or malformed IDs and invalid scene/manifest versions;
- resolve target IDs against authoritative records; never infer a target from a label, array index, SVG position, or client-supplied display data;
- reject non-finite numeric values and out-of-range coordinates, dimensions, zoom, and transforms according to document 17;
- reject duplicate or unexpected fields where they could change authorization or routing semantics.

Validation must be repeated at the trust boundary that owns the operation. A UI validation result is not a substitute for backend validation.

### 4.2 Scene and manifest validation

Before runtime activation, verify:
- scene schema/runtime compatibility;
- scene ID, version, manifest hash, and asset references;
- graph integrity, unique IDs, parent/child references, and hotspot geometry according to document 17;
- asset identity, media type, version, and content hash against the approved manifest;
- bounded dimensions, path complexity, object counts, and decoded resource sizes.

Unknown required runtime features fail closed with the fallback behavior defined by the scene/runtime contract. Do not silently ignore a required feature if that changes interaction meaning.

### 4.3 SVG and Rive boundary

SVG parsing, sanitization, deterministic compilation, and SVG hotspot geometry are owned by document 19. Runtime must not load arbitrary source SVG as trusted executable content.

Rive is not processed by the SVG compiler. Rive remains a separate approved runtime format with explicit media type and version compatibility. Interactive Rive semantics remain unspecified unless a separate contract is approved; until then Rive is presentation-only and cannot emit curriculum navigation intents.

### 4.4 URL and external-resource handling

Runtime scene assets must resolve through the approved manifest. Do not allow scene data or SVG attributes to cause arbitrary network fetches, external CSS imports, remote fonts, or linked active content.

Any future server-side URL fetch feature requires a separate threat model and explicit allowlist, redirect policy, DNS/IP validation, response-size limit, timeout, and content-type validation before implementation. This document does not authorize such a feature.

## 5. Authorization and mutation boundaries

### 5.1 Gated MapNode access

For a gated target MapNode, call the existing backend node-open/unlock operation as specified by document 01. The backend remains the sole authority for parent mastery gate, entitlement, monthly quota, and progress creation under its existing atomic transaction.

The client must not:
- cache an authorization result as a permanent grant;
- infer access from a visible hotspot or a previously loaded scene;
- independently increment quota or create progress;
- retry around a denial using a different client-computed state;
- commit a child scene before the backend authorization result and scene preparation both succeed.

A denied authorization is a terminal result for that request. It leaves the active scene and stack unchanged and restores input as required by document 20.

### 5.2 Mutation safety

Any request that changes persistent state is a mutation, even if initiated by a scene interaction. Before retrying a mutation, the owning API must define its idempotency contract. If the API has no documented idempotency behavior, automatic retry is prohibited.

Do not move mutation responsibility into the renderer, cache, or retry coordinator. The subsystem that already owns the state remains the only writer.

## 6. Resource and workload limits

All limits must be enforced before expensive allocation where possible and rechecked at the component that performs the allocation.

Required limit categories:
- request body and decoded payload size;
- scene graph node count and nesting depth;
- SVG byte size, XML depth, element count, path-command complexity, and geometry count;
- image/audio dimensions, duration, decoded bytes, and concurrent decode count;
- number of simultaneous scene/asset preparations;
- active and retained display objects, textures, listeners, and animation callbacks;
- cache entry count and total byte budget;
- request duration, retry attempts, and aggregate retry traffic.

Document 23's renderer budgets remain the authority for frame time, input latency, transition latency, renderer memory, and exploration JavaScript transfer. The limits above are additional guardrails, not replacements for those measurements.

**TBD / implementation gate:** numeric limits for payload sizes, graph depth/count, asset complexity, decode concurrency, cache capacity, and request concurrency must be selected from representative content and device measurements. Do not invent production limits from provisional renderer targets.

When a limit is exceeded, reject the work with a typed, observable failure. Do not partially activate the scene or retain partially allocated resources.

## 7. Request lifecycle and concurrency

### 7.1 Request identity

Every asynchronous operation that can affect visible state must carry an operation identity or generation token. The identity is scoped to the owning state machine and is not an authorization token.

On completion:
1. verify the operation is still current;
2. verify the owner/context has not been disposed or superseded;
3. verify the expected scene/manifest version still matches;
4. only then allow the owning state machine to commit;
5. otherwise discard the result and release resources acquired by that operation.

A stale response must never overwrite newer state.

### 7.2 Cancellation

Cancellation is advisory to external work; it is not proof that the work stopped. The completion path must still perform stale-operation checks.

On cancellation or supersession:
- prevent the operation from committing;
- abort supported network/decode work where safe;
- release operation-owned partial resources;
- preserve shared resources still referenced by another owner;
- do not convert cancellation into a successful result.

Cancellation must not roll back an already committed independent Learning Engine mutation. The owning API's mutation result remains authoritative.

### 7.3 Ordering and duplicate activation

Only the existing transition owner may commit navigation state. Repeated clicks, keyboard activation, retries, or out-of-order completions must not create duplicate stack entries or duplicate transitions. Follow document 20's transition state machine and request-token rules.

## 8. Retry policy

### 8.1 Classification before retry

Classify a failure before deciding whether to retry.

| Failure class | Automatic retry | Required behavior |
|---|---|---|
| Invalid input, malformed schema, invalid asset | No | Reject; report validation failure |
| Authentication or authorization denial | No | Require the normal authentication/authorization flow; do not retry around denial |
| Not found or unsupported version/feature | No by default | Resolve authoritative target/version or use the documented fallback |
| Caller cancellation or stale operation | No | Discard completion and release owned resources |
| Network interruption / transient connection failure | Conditional | Retry only safe reads or explicitly idempotent operations |
| Timeout | Conditional | Treat outcome as unknown for mutations; query/reconcile before any repeat |
| Rate limit / server overload | Conditional | Honor server-provided retry guidance where available; remain within local retry budget |
| Server error | Conditional | Retry only when classified transient and operation semantics permit it |
| Integrity/hash mismatch | No | Reject asset; invalidate the affected cache entry and report integrity failure; do not repeatedly fetch unboundedly |

Unknown failure classes are non-retryable until classified.

### 8.2 Safe read retries

A read may be retried only when repeating it has no externally visible mutation and the result is still relevant to the current operation identity.

Use bounded exponential backoff with jitter to avoid synchronized retry bursts. The retry coordinator must enforce:
- a finite attempt budget;
- an overall deadline covering attempts and delays;
- a maximum delay;
- cancellation and stale-operation checks before each attempt;
- a concurrency/retry budget shared by the owning client or service boundary.

The actual attempt count, base delay, maximum delay, deadline, and jitter algorithm are **TBD / implementation gate**. They must be configured from service limits and observed latency, not guessed in this specification.

### 8.3 Mutation retries and idempotency

Do not automatically retry a mutation unless its owning API explicitly defines idempotency.

Before enabling mutation retry, that API contract must specify:
- idempotency key format and scope;
- which request fields are bound to the key;
- server-side deduplication behavior and atomicity;
- behavior when the same key is reused with a different payload;
- behavior when the first request commits but its response is lost;
- deduplication retention period and the maximum client retry horizon;
- how the caller retrieves or reconciles the original outcome.

The server, not the client, must enforce deduplication. Reusing a key with a different semantic request must be rejected. A timeout with unknown commit outcome must be reconciled through the owning API; it must not be treated as proof that the mutation failed.

This document does not introduce a new idempotency store, database table, endpoint, or mutation path. Those details belong to the existing API contract and require a separate schema/API change if absent.

### 8.4 Retry stop conditions

Stop retrying when any of the following occurs:
- operation is cancelled, stale, or its owner is disposed;
- authorization or validation fails;
- attempt budget or deadline is exhausted;
- response indicates a permanent failure;
- integrity verification fails;
- repeating the operation could duplicate a mutation and no idempotency contract exists.

On exhaustion, return a typed failure to the owning state machine. Do not silently continue retrying in the background.

## 9. Timeout, backpressure, and circuit behavior

Every network operation must have a finite timeout and an overall operation deadline. Per-attempt timeout must not extend the overall deadline indefinitely.

Concurrency must be bounded at the request/asset preparation boundary. When capacity is exhausted, queue only within a bounded queue policy or reject/defer work explicitly; never create unbounded pending promises, decodes, or asset allocations.

A circuit breaker may be introduced only at a clearly identified service boundary with defined open/half-open/closed transitions, thresholds, and recovery rules. This document does not prescribe or authorize a circuit breaker implementation where none exists.

**TBD / implementation gate:** timeout values, queue capacity, concurrency limits, and any circuit-breaker thresholds require service SLOs and measured workload evidence.

## 10. Cache integrity and consistency

### 10.1 Asset cache

Asset cache identity must include the canonical asset ID, immutable version, content hash, and any rendering variant that changes the bytes or decoded representation (for example raster scale). Do not key immutable assets by display name or mutable URL alone.

On cache read:
- verify that the entry matches the requested identity/version;
- reject entries with missing or inconsistent metadata;
- verify content integrity where required by the manifest contract;
- never interpret a cache hit as authorization to open a MapNode.

On integrity failure, evict the affected entry and fail the current operation. A subsequent fetch is allowed only through the approved manifest resolution path and remains subject to retry budgets.

### 10.2 Authorization-sensitive data

Authorization results, entitlement, quota, mastery, and progress must not be treated as globally reusable asset-cache data. Any application cache for such data must obey the owning API's freshness and user/session scope; it cannot replace a backend authorization check for a gated operation.

Do not leak one user's private response into another user's cache key or rendered state.

### 10.3 Cache ownership and disposal

The cache owns shared cached assets. A scene owns only its scene-specific references and display objects. Reference release must be balanced and idempotent. Child disposal must not destroy an asset still referenced by the parent or another active context, consistent with document 20.

## 11. Failure isolation and recovery

| Failure | Required state behavior | Recovery |
|---|---|---|
| Scene resolve fails | Keep current active scene and stack unchanged | Show recoverable error; allow a new user-initiated attempt |
| Backend authorization denies | Do not prepare/commit child; preserve parent | Return to normal access flow; no retry |
| Asset fetch/preparation fails | Do not commit child; release partial child resources | Retry only if transient and operation remains current |
| Stale completion arrives | No state mutation | Ignore and release operation-owned resources |
| Manifest/hash mismatch | Do not activate asset/scene | Evict invalid cache entry; report integrity failure |
| Renderer initialization fails | Preserve application fallback and instructional HTML/slide content | Retry renderer initialization only under an explicit bounded policy |
| Child disposal fails | Do not dispose parent/shared cache | Record failure; owner performs safe idempotent cleanup |
| Cache unavailable | Do not bypass authorization or manifest validation | Fetch through approved path or show recoverable unavailable state |
| Retry budget exhausted | No further automatic attempts | Surface typed failure and allow a new explicit operation where valid |

Recovery must be local to the failing subsystem. Renderer or asset failure must not corrupt Learning Engine state, entitlement, quota, or progress.

A failed child transition must preserve the parent exactly as required by document 20. Do not clear the active scene as a generic error-handling shortcut.

## 12. Observability and audit data

Emit structured events at subsystem boundaries for:
- request/operation type and opaque correlation ID;
- scene ID/version and asset ID/version/hash where applicable;
- outcome class, retry attempt number, elapsed time, and cancellation/stale status;
- cache hit/miss/integrity rejection;
- resource acquisition/release and measured resource counts;
- renderer fallback and transition failure.

Do not log raw access tokens, session cookies, authorization headers, secrets, payment credentials, full private user payloads, or unredacted personal data. Correlation IDs must not encode credentials or personal information.

Metrics must distinguish:
- first attempt latency from total operation latency;
- network/asset preparation time from cached activation time;
- retry attempts from successful logical operations;
- renderer memory from JS heap and GPU/texture memory;
- stale/cancelled completions from genuine operation failures.

Performance measurements must use the methodology and report fields in document 23. Security/reliability telemetry is evidence, not authorization input.

## 13. Acceptance tests

The following tests extend document 24. Test assertions must be made by the subsystem that owns the relevant state.

| ID | Scenario | Expected result |
|---|---|---|
| SR-01 | Client fabricates mastery, entitlement, quota, or authorization data | Backend result remains authoritative; no unauthorized scene commit |
| SR-02 | Malformed or oversized scene/manifest input | Rejected before unbounded parsing/allocation; current scene remains intact |
| SR-03 | SVG contains active content or external resource reference | Existing document 19 pipeline rejects it; no runtime publication |
| SR-04 | Asset manifest hash does not match fetched bytes | Asset is not activated; affected cache entry is evicted |
| SR-05 | Read request receives a classified transient network failure | Retry occurs only within configured attempt/deadline/concurrency budgets |
| SR-06 | Read request receives validation or authorization failure | No automatic retry |
| SR-07 | Mutation times out and idempotency contract is absent | No automatic repeat; outcome is reported as unknown/requires reconciliation |
| SR-08 | Mutation is retried with a documented idempotency key and identical semantic payload | Server returns/reconciles the original logical outcome without duplicate mutation |
| SR-09 | Same idempotency key is reused with a different semantic payload | Server rejects the conflicting reuse |
| SR-10 | Response completes after cancellation or newer request | Stale response cannot commit; operation-owned resources are released |
| SR-11 | Child preparation partially allocates resources and then fails | Parent and stack remain unchanged; partial child resources are released |
| SR-12 | Child is disposed while a shared parent asset remains referenced | Shared asset remains valid; disposal is idempotent |
| SR-13 | Cache contains data for a different version/hash or user scope | Entry is not reused |
| SR-14 | Retry budget/deadline is exhausted | No further automatic attempt; typed failure is surfaced |
| SR-15 | Renderer fails during scene activation | Application fallback remains usable; Learning Engine state is unchanged |
| SR-16 | Logs capture authentication or payment failure | Secrets and sensitive credentials are absent from logs |
| SR-17 | Repeated load/fail/back cycles execute on benchmark fixtures | Resource retention stabilizes within validated document 23 tolerances |

### 13.1 Test requirements

- Use deterministic fake network responses for ordering, timeout, duplicate, and stale-completion tests.
- Verify server-side idempotency with integration tests against the owning API; client-only mocks cannot prove deduplication.
- Verify authorization against the real backend operation or its authoritative integration test seam; a renderer unit test cannot prove access control.
- Verify resource release using observable ownership/reference counts or platform memory instrumentation.
- Do not claim numeric performance acceptance until document 23's benchmark evidence exists.

## 14. Release gates

A release is blocked if:
- any authorization, integrity, schema, or input-validation invariant fails;
- an unauthorized or stale operation can commit visible navigation state;
- a mutation can be duplicated by automatic retry;
- retry loops can exceed their configured attempt/deadline/concurrency budgets;
- stale completions leak resources or overwrite newer state;
- cache behavior bypasses authorization or mixes user-scoped data;
- renderer/asset failure mutates Learning Engine state;
- secrets or sensitive credentials appear in telemetry;
- validated document 23 performance budgets regress without an approved exception.

A proposed policy with TBD limits is not a passing implementation. Numeric values and service-specific semantics must be approved and tested before the corresponding feature is enabled.

## 15. Implementation checklist

- [ ] Existing backend authorization operation remains the only authority for gated MapNode access.
- [ ] External inputs and manifests are validated at their owning boundaries.
- [ ] Runtime loads only approved immutable asset versions.
- [ ] Resource and concurrency limits are defined and enforced before expensive allocation.
- [ ] Every asynchronous state-affecting operation has identity, deadline, cancellation handling, and stale-result rejection.
- [ ] Read retry classification and bounded backoff are configured.
- [ ] Mutations are not retried without a server-enforced idempotency contract.
- [ ] Timeout outcomes for mutations have an explicit reconciliation path.
- [ ] Cache keys include immutable identity/version/hash and do not grant authorization.
- [ ] Resource ownership and idempotent disposal are verified.
- [ ] Logs and metrics redact credentials and sensitive payloads.
- [ ] Acceptance tests in this document and document 24 pass.
- [ ] Document 23 benchmark evidence exists for any performance gate claimed as validated.

# 20. Nested Scene Lifecycle

**Status:** Proposed state-transition contract  
**Related:** 10 Invariants and State Transitions, 16 Exploration Engine Architecture, 17 Scene Graph and Runtime Contract, 18 PixiJS Renderer Specification

## 1. Purpose

Specify how a learner moves between parent and child scenes without losing parent camera, selection, or navigation context. A nested transition is a controlled state transition, not a mutation of the parent scene.

## 2. State model

The SceneManager is the single authority for the active scene and navigation stack.

```ts
type TransitionStatus =
  | "idle"
  | "resolving"
  | "preparing"
  | "committing"
  | "failed";

type SceneContextSnapshot = {
  sceneId: string;
  sceneVersion: number;
  camera: CameraState;
  selectedHotspotId: string | null;
  scrollOrFocusKey?: string | null;
};

type SceneNavigationState = {
  active: SceneContextSnapshot | null;
  stack: SceneContextSnapshot[];
  transition: {
    status: TransitionStatus;
    requestId: string | null;
    targetSceneId: string | null;
    errorCode: string | null;
  };
};
```

The shape is illustrative. Use the repository's canonical state conventions and avoid creating a parallel store if one already exists.

## 3. Open-child transition

1. Validate the source hotspot and target MapNode against the active scene manifest.
2. Create a unique transition request identity; set transition status to resolving and disable scene input before starting asynchronous work.
3. Determine whether the existing backend unlock gate applies (document 01: Layer >= 2). For a gated MapNode, request authorization from the existing backend node-open/unlock operation; do not trust client-calculated mastery, entitlement, quota, or progress state. If denied, clear the pending transition and restore parent input; leave the active scene and stack unchanged.
4. Resolve the authorized target MapNode to a SceneDefinition and published manifest version.
5. Preload required manifest assets and prepare the child runtime context.
6. Validate that the request is still current and the parent context has not been replaced.
7. Snapshot the committed parent context.
8. Atomically push the parent snapshot and commit the child as active.
9. Set the child camera to its authored initial state.
10. Re-enable input after the transition reaches its committed state.

Do not push the parent snapshot before successful preparation. Otherwise a failed child load can leave an invalid stack entry.

## 4. Back/close transition

1. Reject back if no parent snapshot exists.
2. Resolve and prepare the parent context if its runtime resources were evicted.
3. Validate the current request identity.
4. Commit the parent snapshot as active.
5. Pop exactly one stack entry as part of the same state transition.
6. Release child-owned resources after the parent is active.
7. Preserve shared cached resources still referenced elsewhere.

A close action must not reset the parent camera to defaults. It restores the exact committed snapshot unless the scene definition version is no longer compatible. In that case, apply an explicit migration or a safe default and record the fallback.

## 5. Concurrency and stale operations

External asset loading is asynchronous and untrusted with respect to ordering. Every request carries a request ID or generation token. A completion whose token is no longer current must be ignored and must release any resources it acquired.

Only one transition owner may commit navigation state. Double-clicks, repeated keyboard commands, or rapid hotspot activation must not create duplicate stack entries. The state machine must reject invalid transitions, including opening a child while a conflicting transition is committing.

## 6. Failure handling

On resolve, preload, or prepare failure:
- clear the pending transition state (including backend authorization denial);
- restore input to the previously active scene;
- keep the previous active context and stack unchanged;
- expose a localized, recoverable error;
- release partially acquired child resources.

Do not blank the active scene as a side effect of a child load failure. Do not report a successful transition before commit.

## 7. Resource ownership

Each scene context owns its scene-specific display objects and temporary resources. Shared textures/assets belong to a cache with explicit reference ownership. Disposing a child releases child-owned objects only. A renderer dispose operation must be idempotent. No child may dispose the parent's container or shared cache.

## 8. Learning-state isolation

Scene navigation is not lesson completion. A child-scene visit, hotspot click, or back action cannot update mastery, FSRS state, or curriculum unlocks. If a hotspot opens a learning activity, the Learning Engine processes the activity result independently and returns an explicit state update.

## 9. State transition table

| Current | Event | Guard | Next | Side effect |
|---|---|---|---|---|
| idle | OPEN_CHILD | target valid | resolving | create request token |
| resolving | RESOLVED | target exists | preparing | start asset preparation |
| preparing | PREPARED | token current | committing | snapshot parent |
| preparing | FAILED | token current | idle | preserve parent |
| committing | COMMIT_OK | token current | idle | activate child |
| idle | BACK | stack non-empty | preparing | prepare parent if needed |
| any pending | STALE_COMPLETION | token mismatch | unchanged | release stale resources |

The implementation may use more granular internal states, but externally observable invariants must remain equivalent.

## 10. Acceptance criteria

- Parent camera and selection restore exactly after back.
- Failed child preparation leaves parent and stack unchanged.
- Stale async completion cannot commit.
- Double activation cannot duplicate stack entries.
- Child disposal cannot destroy parent/shared assets.
- Learning state is unchanged by navigation alone.


## 11. Concurrency clarification: frozen parent during prepare

During resolving and preparing, parent scene input is disabled as specified in step 4. Therefore the parent camera cannot be panned by ordinary user input during that interval. The stale-parent guard protects against external state replacement, viewport/camera updates from the application shell, another authorized SceneManager command, or a superseding request—not against a user pan that the disabled input contract forbids.

A test for stale parent state must inject a versioned external SceneManager update or superseding request while preparation is pending. It must not ask a user to pan the parent while input is disabled. Parent snapshot creation remains after successful preparation and before the atomic child commit.

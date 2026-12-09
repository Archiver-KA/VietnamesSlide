# 16. Exploration Engine Architecture

**Status:** Proposed technical contract  
**Scope:** Interactive geographic and nested-scene exploration for VietSlide  
**Related documents:** 01 System Architecture, 03 Node Graph and Slide Schema, 03b Shared Types, 05 Design Style Guide, 10 Invariants and State Transitions, 12 Curriculum Mapping

## 1. Purpose

The Exploration Engine renders a navigable representation of Vietnam and its cultural contexts. A learner may move from a geographic overview to a city, street, venue, object, or cultural process. Examples include opening a city, entering a coffee shop, inspecting a phin filter, and following coffee origins or preparation steps.

The engine is a presentation and navigation subsystem. It does not own lesson completion, mastery, review scheduling, vocabulary truth, or curriculum unlock decisions.

## 2. Architectural boundaries

| Subsystem | Owns | Must not own |
|---|---|---|
| Curriculum/Learning Engine | Learning-node state, prerequisites, completion, mastery, FSRS scheduling | Camera, display objects, animation |
| Exploration Engine | Scene navigation requests, scene context, selection, camera state | Scores, mastery, unlocks |
| Scene Runtime | Runtime scene graph, hit testing, rendering, transitions | Persistent curriculum state |
| Asset Pipeline | Validated source SVG, compiled manifests, generated textures | Runtime learning decisions |
| Slide Renderer | Slide content and instructional interactions | Scene lifecycle or camera state |
| Localization | EN/JA/KO strings and locale resolution | Linguistic source-of-truth data |

The existing application stack remains authoritative: Next.js App Router, React, TypeScript, d3-geo/TopoJSON for geographic projection, SVG/Rive for authored visuals, Framer Motion for UI-level motion, and the existing persistence and learning services. PixiJS is an optional renderer for dense interactive scenes; it is not a replacement for React or the geographic map implementation.

## 3. Rendering composition

Use one application-level scene surface for the active exploration context. The React application owns surrounding navigation, text, dialogs, quizzes, accessibility controls, and slide presentation. The geographic map remains a d3-geo/TopoJSON view. A PixiJS runtime may render city/object scenes where batching, camera transforms, and hit testing justify it.

Do not create one canvas per nested scene. Nested scenes are represented as scene contexts and display containers under one runtime. Only the active scene context receives pointer input unless an explicit transition state says otherwise.

## 4. Domain model separation

The following concepts are distinct:

- `MapNode`: curriculum/exploration destination with stable identity and learning relationships.
- `SceneDefinition`: reusable visual environment and its authored scene-node data.
- `SceneNode`: visual object or group within a scene.
- `VectorHotspot`: persisted interactive hit region whose `targetNodeId` resolves to a `MapNode`, as defined in document 03.
- `SlideDefinition`: instructional content definition.
- `LessonSlide`: persisted or resolved lesson-slide instance.

A `MapNode` may reference a `SceneDefinition`. A scene may be reused by multiple map nodes and may contain multiple hotspots. Persisted `VectorHotspot` records in `MapNode.hotspotsJson` navigate to `MapNode` destinations only. Slide opening and contextual-information actions are separate application/slide-renderer intents; they are not encoded by overloading `VectorHotspot.targetNodeId`. A scene ID must not be used as a curriculum-node ID.

The root Vietnam map is an exploration entry point. It is not automatically a curriculum unit and must not be treated as completed or unlocked merely because it is visible.

## 5. Runtime ownership and state authority

A single `SceneManager`/scene store is the source of truth for active scene identity, navigation stack, selected hotspot, camera state, and transition state. Renderer objects are projections of this state. Mutating a PixiJS container must not silently mutate domain state.

Persistent learning state remains owned by the Learning Engine. A scene click, zoom, animation, or child-scene visit cannot mark a lesson complete. Only a validated learning interaction reported to the Learning Engine may change learning state.

## 6. Navigation flow

1. Resolve the destination and validate that the requested scene definition exists.
2. Ask the runtime to prepare the destination and required assets.
3. Keep the current scene state intact while preparation is pending.
4. Commit the transition only after preparation succeeds.
5. Push the prior scene context onto the navigation stack.
6. Activate the destination context and its input layer.
7. On close/back, restore the prior context snapshot.

A failed preparation leaves the current scene active and usable. Duplicate transition requests are rejected or coalesced by the transition owner; they must not create multiple stack entries.

## 7. Data flow

Authored SVG/Rive assets and scene metadata are validated at build time and emitted as versioned manifests. The application resolves a MapNode to a SceneDefinition, loads the manifest, and passes immutable scene data to the runtime. Runtime events are emitted as typed intents. The application routes learning-related intents to the Learning Engine and navigation intents to the SceneManager.

## 8. Accessibility and fallback

Every actionable hotspot must have a stable ID, localized accessible label, and equivalent keyboard/focusable control in the React layer. Essential instructional content must remain available as HTML text or slide content if the scene renderer fails or is unavailable. Canvas pixels are not the sole carrier of lesson meaning.

## 9. Non-goals

This document does not prescribe a full game engine, physics simulation, multiplayer state, free-form world editing, or a replacement for the current slide system. It does not assert that PixiJS is already integrated.

## 10. Acceptance invariants

- Learning state changes only through the Learning Engine.
- Scene state has one authoritative owner.
- MapNode, SceneDefinition, SceneNode, and SlideDefinition identities are not conflated.
- Geographic projection and object-scene rendering have explicit separate ownership.
- A failed scene load does not destroy the current scene.
- All interactive visual targets have stable IDs and accessible equivalents.


## 11. Canonical integration contract (normative)

### 11.1 MapNode resolution and persistence

MapNode.sceneAssetId remains the persisted scene lookup key defined by 02_database_schema.txt; no new scene foreign-key column is introduced. Its value resolves to the stable SceneDefinition.sceneId/published scene-manifest key. The resolver returns an immutable { sceneId, version, manifestHash } reference. Version and manifest hash belong to the published asset manifest, not to a client-generated value.

MapNode.hotspotsJson remains the serialized VectorHotspot[] defined in document 03. It is not replaced by a second runtime hotspot schema. The asset compiler emits a separate geometry index keyed by hotspotId; runtime joins that geometry to the persisted hotspot record by exact ID.

### 11.2 Authorization is server-authoritative

A renderer event such as OPEN_MAP_NODE is an untrusted request, not authorization and not an unlock result. For a MapNode subject to the existing unlock flow (document 01 specifies the gate for Layer >= 2), the application must call the existing backend node-open/unlock operation. That backend operation is the only authority for the parent mastery gate, entitlement, monthly quota, and progress creation, under the atomic transaction defined by documents 01 and 10. The transaction uses MapNode.passThresholdPct as the sole threshold source and the existing progress/entitlement records.

The client and renderer must not calculate, cache as authoritative, bypass, or override those checks. The application commits the child scene transition only after the backend returns an authorized result and scene preparation succeeds. A denied or failed request leaves the active scene and navigation stack unchanged. Reopening a node with existing progress follows the idempotent behavior in document 10; scene navigation does not create a second progress record or consume quota independently.

A non-curriculum visual context is outside the current MapNode unlock contract. Do not represent it as a fabricated MapNode or infer a new authorization path; its domain contract must be specified separately before implementation.

### 11.3 Canonical language and curriculum enums

Persisted/shared SourceLang values are "JA" | "KO" | "EN", matching Prisma and document 03b. UI locale strings ja | ko | en are boundary values and must be normalized at the localization/API boundary; they are not persisted enum values. CefrLevel includes PRE_A1 followed by A1–C2, matching Prisma and the curriculum CSV. Document 03 is updated to this canonical contract.

### 11.4 Renderer and learning state boundary

The SceneManager owns transient scene navigation only. It does not own the unlock decision, UserNodeProgress, mastery, score, vocabulary introduction, or FSRS state. A backend authorization response is a gate result, not a learning-state mutation by the renderer.

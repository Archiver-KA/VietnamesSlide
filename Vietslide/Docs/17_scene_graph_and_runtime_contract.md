# 17. Scene Graph and Runtime Contract

**Status:** Proposed technical contract  
**Related:** 03 Node Graph and Slide Schema, 03b Shared Types, 10 Invariants and State Transitions, 16 Exploration Engine Architecture

## 1. Purpose

Define the boundary between authored scene data, curriculum destinations, runtime display objects, and interaction events. This contract prevents scene rendering details from becoming a second source of curriculum truth.

## 2. Identity rules

All persisted entities use stable opaque IDs. IDs are not array indexes, display labels, localized strings, or generated from current ordering.

| Entity | Identity | Responsibility |
|---|---|---|
| MapNode | `mapNodeId` | Destination and learning relationships |
| SceneDefinition | `sceneId` | Reusable visual environment |
| SceneNode | `sceneNodeId` | Visual element in a scene |
| VectorHotspot | `hotspotId` | Input region and target intent |
| SlideDefinition | `slideId` | Instructional content |
| Asset | `assetId` | Versioned visual/audio resource |

A scene node may reference an asset. A hotspot may reference a MapNode or SlideDefinition. These references must be explicit typed references, not overloaded string fields.

## 3. Suggested TypeScript contract

The following is a conceptual contract. Reconcile names with `03b_shared_types.ts` before implementation; do not introduce duplicate canonical types if equivalent types already exist.

```ts
type Id = string;

type SceneReference = {
  sceneId: Id;
  version: number;
};

type MapNodeReference = {
  mapNodeId: Id;
};

type SlideReference = {
  slideId: Id;
};

type SceneTransform = {
  x: number;
  y: number;
  scaleX: number;
  scaleY: number;
  rotation: number;
  pivotX: number;
  pivotY: number;
};

type SceneNodeBase = {
  id: Id;
  parentId: Id | null;
  transform: SceneTransform;
  visible: boolean;
  zIndex: number;
};

type SceneAssetNode = SceneNodeBase & {
  kind: "asset";
  assetId: Id;
};

type SceneGroupNode = SceneNodeBase & {
  kind: "group";
  children: Id[];
};

type HotspotTarget =
  | { kind: "map-node"; target: MapNodeReference }
  | { kind: "slide"; target: SlideReference }
  | { kind: "info"; contentKey: string };

type VectorHotspot = {
  id: Id;
  sceneNodeId: Id;
  geometryAssetId: Id;
  target: HotspotTarget;
  accessibleLabelKey: string;
  enabled: boolean;
};

type SceneDefinition = {
  id: Id;
  version: number;
  viewport: { width: number; height: number };
  rootNodeIds: Id[];
  nodes: Record<Id, SceneNodeBase | SceneAssetNode | SceneGroupNode>;
  hotspots: Record<Id, VectorHotspot>;
  assetIds: Id[];
};
```

The snippet is illustrative and does not supersede the repository's existing shared types. Numeric transforms use scene-space units. The runtime must define and document the coordinate origin and transform order consistently.

## 4. Graph invariants

1. Every node ID is unique within a SceneDefinition.
2. Every non-null parent ID resolves to a group node in the same scene.
3. Every child reference resolves to exactly one node.
4. The parent/child graph is acyclic.
5. Every root node has `parentId = null`.
6. Every asset reference resolves in the scene's asset manifest.
7. Every hotspot references an existing scene node and valid geometry asset.
8. Every hotspot target resolves to the declared target type.
9. A scene cannot directly mutate another scene's graph.
10. Runtime-only display objects are never serialized as authored scene data.

## 5. Coordinate and hit-test contract

Scene geometry is authored in a fixed logical viewport. Renderer resolution and device pixel ratio affect rasterization, not authored coordinates. The runtime transforms pointer coordinates from screen space into scene space before hit testing.

Hit testing must use the hotspot geometry, not the visible illustration bounds unless those bounds are explicitly designated as the hit area. Decorative nodes are non-interactive by default. Overlapping hotspots require deterministic priority: explicit authored priority first, then stable ID ordering as a tie-breaker. Do not rely on incidental display-list insertion order.

## 6. Event contract

Runtime emits typed intents; it does not execute curriculum mutations.

```ts
type SceneIntent =
  | { type: "OPEN_MAP_NODE"; mapNodeId: Id; sourceHotspotId: Id }
  | { type: "OPEN_SLIDE"; slideId: Id; sourceHotspotId: Id }
  | { type: "SHOW_INFO"; contentKey: string; sourceHotspotId: Id }
  | { type: "SELECT_HOTSPOT"; hotspotId: Id }
  | { type: "REQUEST_BACK" };
```

The application validates the referenced target and current permission/state before dispatch. Unknown event types, missing IDs, stale scene versions, and invalid targets are rejected without changing state.

## 7. Versioning

SceneDefinition has an integer version. Runtime compatibility is explicit: a manifest declares the minimum runtime contract version it requires. Unknown required features fail closed with a readable fallback; they must not be silently ignored if doing so changes interaction meaning.

## 8. Validation

A build-time validator must check graph integrity, asset references, hotspot targets, geometry bounds, localization keys, duplicate IDs, and schema version. Invalid scenes fail the content build. Runtime validation repeats safety-critical reference checks for remotely loaded or user-controlled data.

## 9. Acceptance criteria

- Graph validation rejects cycles, dangling references, duplicate IDs, and invalid roots.
- Hit testing is independent of decorative SVG path bounds.
- Runtime emits intents and does not write learning state.
- Scene serialization contains domain data only, never renderer instances.
- A scene manifest can be versioned and validated independently of the application bundle.

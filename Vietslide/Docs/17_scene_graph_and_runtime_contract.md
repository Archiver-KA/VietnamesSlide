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
  rotation: number;        // radians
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

// VectorHotspot is the persisted type from document 03.
// SceneDefinition stores runtime geometry bindings, not a second persisted hotspot schema.
type RuntimeHotspotBinding = {
  hotspotId: Id;
  geometryId: Id;
  priority?: number;
};

type SceneDefinition = {
  id: Id;
  version: number;
  viewport: { width: number; height: number };
  rootNodeIds: Id[];
  nodes: Record<Id, SceneNode>;
  hotspotGeometry: Record<Id, RuntimeHotspotBinding>;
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


## 10. Canonical schema and runtime binding (normative)

### 10.1 Persisted hotspot contract

The persisted hotspot type is the existing VectorHotspot from document 03 and MapNode.hotspotsJson from document 02:

~~~ts
interface VectorHotspot {
  hotspotId: string;
  targetNodeId: string;
  label: LocalizedText;
}
~~~

Do not persist the illustrative id / sceneNodeId / geometryAssetId / target / accessibleLabelKey / enabled shape shown in the earlier conceptual snippet as a replacement. The SVG convention remains <g id="hotspot_<name>" data-target-node="<node_id>">; its id maps to hotspotId, and data-target-node maps to targetNodeId. label remains localized data from the canonical schema.

The compiler emits runtime-only geometry metadata keyed by hotspotId. The runtime binding is:

~~~ts
type RuntimeHotspotBinding = {
  hotspotId: string;
  geometryId: string;       // compiler output, not persisted in MapNode.hotspotsJson
  priority?: number;        // optional authored priority; no priority field is added to VectorHotspot
};
~~~

A hotspot is actionable only when the persisted hotspot, SVG/manifest geometry, and target MapNode all resolve. Missing or mismatched records fail closed. If no explicit priority is supplied, ties are resolved by stable lexical hotspotId order. Never infer the target from the SVG element's visual position.

### 10.2 Scene graph discriminated union

The earlier illustrative SceneNodeBase | SceneAssetNode | SceneGroupNode union is superseded. Every serialized node must have a concrete discriminator; a bare base node is invalid.

~~~ts
type SceneNodeBase = {
  sceneNodeId: string;
  parentId: string | null;
  transform: SceneTransform;
  visible: boolean;
  zIndex: number;
};

type SceneAssetNode = SceneNodeBase & {
  kind: "asset";
  assetId: string;
};

type SceneGroupNode = SceneNodeBase & {
  kind: "group";
  children: string[];
};

type SceneNode = SceneAssetNode | SceneGroupNode;
~~~

SceneDefinition.nodes is Record<string, SceneNode>; each record key must equal sceneNodeId. A group may contain only existing child IDs, and each child has at most one parent.

### 10.3 MapNode-to-scene resolver

The existing database field MapNode.sceneAssetId is retained. Its value is the stable lookup key for a published SceneDefinition/scene manifest; despite the historical field name, it is not a raw SVG file path. The resolver maps MapNode.id + MapNode.sceneAssetId to published SceneDefinition.id + version + manifestHash.

No new MapNode.sceneId field, duplicate scene pointer, or client-side inferred mapping is introduced. MapNode.hotspotsJson remains the canonical persisted hotspot array. Scene reuse is allowed only when the resolved manifest and hotspot geometry bindings are valid for that MapNode.

### 10.4 Camera and coordinate contract

~~~ts
type ViewportState = {
  widthCssPx: number;
  heightCssPx: number;
  devicePixelRatio: number;
};

type CameraState = {
  x: number;                // scene-space logical units
  y: number;                // scene-space logical units
  zoom: number;             // finite and > 0
  rotationRad: number;      // radians; defaults to 0
};

type RendererOptions = {
  viewport: ViewportState;
  clearColor?: number;
  clearAlpha?: number;      // finite, 0..1
  antialias?: boolean;
};
~~~

The authored logical viewport is SceneDefinition.viewport (normally 800×450 for scene artwork per document 05). Scene origin is top-left; +X points right and +Y points down; units are logical scene units. Viewport dimensions are CSS pixels; DPR affects backing-store resolution only. Apply transforms in this order: local pivot/scale/rotation/translation, parent transforms from child to root, camera transform, then viewport-to-CSS-pixel mapping. Hit testing applies the exact inverse transform chain from CSS pointer coordinates to scene coordinates. Camera rotation defaults to zero. Non-finite values, zero/negative zoom, and invalid viewport dimensions are rejected.

The geographic Layer 0 map continues to use d3-geo/TopoJSON and its geographic coordinate convention; these scene-space rules do not redefine map coordinates.

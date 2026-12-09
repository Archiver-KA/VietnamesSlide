# 18. PixiJS Renderer Specification

**Status:** Proposed; adoption is conditional on benchmark results  
**Related:** 01 System Architecture, 05 Design Style Guide, 16 Exploration Engine Architecture, 17 Scene Graph and Runtime Contract, 23 Rendering Performance Budget

## 1. Role

PixiJS is a candidate renderer for interactive city, venue, object, and process scenes. It is not the owner of application state, curriculum state, geographic projection, slide content, or localization. The existing d3-geo/TopoJSON map remains the geographic renderer unless a separately reviewed decision changes that boundary.

Do not add PixiJS merely to render static SVG slides. Use it only where scene density, camera movement, batching, or interaction performance provides a measured benefit over the current SVG/DOM implementation.

## 2. Runtime boundary

Expose a framework-neutral adapter to React:

```ts
interface SceneRenderer {
  mount(host: HTMLElement, options: RendererOptions): Promise<void>;
  loadScene(scene: SceneDefinition, assets: AssetManifest): Promise<void>;
  setViewport(viewport: ViewportState): void;
  setCamera(camera: CameraState): void;
  setSelection(hotspotId: string | null): void;
  setInputEnabled(enabled: boolean): void;
  dispose(): Promise<void>;
  subscribe(listener: (intent: SceneIntent) => void): () => void;
}
```

The adapter is a proposed boundary. Align its exact signature with the application lifecycle and existing type conventions before implementation. React owns creation and disposal. The renderer must not access React internals or mutate React state directly.

## 3. Display-list mapping

Map validated SceneDefinition nodes to renderer objects:

- Scene group -> Pixi Container.
- Static raster/vector asset -> Sprite or cached texture-backed display object.
- Dynamic primitive -> Graphics only when runtime drawing is required.
- Hotspot -> separate hit-area object or geometry index, not a visible art object.
- Camera -> transform on a dedicated world container.
- UI overlays -> React DOM, not the scene world container.

Keep the scene world under a single camera/world root. Keep screen-space overlays and debug controls outside that root. The scene renderer must not create a new canvas for each nested scene.

## 4. Asset strategy

SVG remains the authored source of truth. The build pipeline sanitizes and validates SVG, then emits a manifest and, where beneficial, scale-appropriate raster textures. Keep characters modular when outfit/expression changes are required. Avoid rasterizing text, critical line/shape details, or content that must scale beyond the validated texture resolution.

Texture cache keys include asset ID, asset version, and rasterization scale. Shared textures use reference counting or an equivalent ownership mechanism. A scene disposal releases only resources it owns; it must not destroy shared cached resources still referenced by another scene.

## 5. Camera contract

Camera state is domain data held by the SceneManager, not inferred from Pixi display-object transforms. The renderer receives camera state and applies it to the world root.

Camera state includes position, zoom, and optional rotation. Clamp zoom and translation to scene-defined bounds. Convert pointer coordinates through the inverse camera transform before hit testing. Resize updates the viewport mapping without changing the logical scene coordinate system.

## 6. Input contract

The renderer translates pointer/keyboard input into SceneIntent events. It must:
- ignore input while the scene is preparing or transitioning;
- ignore disabled hotspots;
- resolve overlaps deterministically per document 17;
- support pointer cancellation and lost focus;
- avoid firing a click after a drag/pan gesture;
- expose selected and focused hotspot state to the React accessibility layer.

## 7. Lifecycle and errors

Initialization, asset loading, and disposal are asynchronous and may fail. Every operation must be safe against stale completion after disposal. A renderer instance must reject scene updates after disposal. A load failure must preserve the previous committed scene where technically possible and report a typed error to the application.

No untrusted SVG string may be passed directly to an unsafe rendering or HTML injection API. Only build-validated assets from the approved manifest may be loaded.

## 8. Performance requirements

Follow document 23. Use batching and texture reuse only after profiling. Avoid per-frame React state updates. Render-loop callbacks must not allocate unbounded objects or perform network requests. Pause or reduce rendering when the scene is hidden, the document is backgrounded, or the user has left the exploration surface, subject to animation/audio synchronization requirements.

## 9. Decision gate

Before adoption, benchmark representative low-end mobile and desktop scenes against the current renderer. Compare frame time, input latency, memory, bundle impact, load time, and implementation complexity. If the measured benefit does not justify the extra runtime and maintenance cost, retain the existing SVG/DOM renderer.

## 10. Acceptance criteria

- One renderer surface supports nested scene contexts.
- Renderer has no authority over curriculum or persisted learning state.
- All input emits typed intents.
- Shared assets survive child-scene disposal.
- No unsafe dynamic SVG injection path exists.
- Renderer meets the provisional budgets in document 23 or the budgets are revised using recorded measurements.


## 11. Concrete adapter types and authority

The RendererOptions, ViewportState, and CameraState names in the adapter are defined by document 17, section 10.4 and the renderer's mount options contract. Document 17's logical scene coordinate system and transform order are normative for rendering and hit testing.

A call to loadScene is permitted only with a resolved, immutable scene manifest. A call to setCamera updates the renderer projection only; SceneManager remains the authoritative owner of camera state. The renderer must not commit a navigation request or treat OPEN_MAP_NODE as an authorization result. The application performs the backend gate defined in documents 01, 10, and 16 before committing a curriculum child MapNode.

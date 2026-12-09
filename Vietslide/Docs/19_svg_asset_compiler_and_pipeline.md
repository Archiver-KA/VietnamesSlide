# 19. SVG Asset Compiler and Pipeline

**Status:** Proposed production contract  
**Related:** 05 Design Style Guide, 08 SVG Production SOP and Prompts, 09 Character Rig System, 16 Exploration Engine Architecture, 17 Scene Graph and Runtime Contract

## 1. Purpose

Define a deterministic pipeline from authored vector assets to validated runtime assets. SVG is the editable source of truth. Runtime output may include sanitized SVG, raster textures, geometry metadata, and an asset manifest.

## 2. Pipeline stages

1. **Author:** Produce SVG according to the design style guide and the asset-specific SOP.
2. **Ingest:** Assign stable asset ID, source path, version, category, and ownership metadata.
3. **Parse:** Parse XML using a standards-compliant parser; reject malformed documents.
4. **Sanitize:** Remove scripts, event attributes, foreign content, external references, embedded active content, and unsupported elements.
5. **Validate:** Check dimensions, viewBox, path complexity, IDs, style rules, references, and category constraints.
6. **Normalize:** Normalize supported attributes and deterministic formatting without changing visual meaning.
7. **Compile:** Emit runtime SVG, hotspot geometry, optional raster variants, and manifest records.
8. **Verify:** Render snapshots at configured scales and run visual/structural regression checks.
9. **Publish:** Publish immutable versioned outputs and update the application asset manifest.

A failed stage stops publication of the affected asset. Do not silently publish a partially sanitized asset.

## 3. Source constraints

Use the existing style guide as the authority for visual rules, including lineless vector treatment, palette, gradient usage, and standard canvas dimensions. The known production dimensions (for example prop 120×120, character 120×220, scene 800×450) are category defaults, not permission to stretch an asset into a different aspect ratio.

Every source SVG must declare a valid viewBox. Prefer explicit fill/stroke values and controlled gradients. Do not use external fonts, linked images, remote CSS, scripts, event handlers, or network-loaded resources. Use stable semantic IDs only where downstream tooling needs them.

## 4. Security requirements

SVG is active XML content and must be treated as untrusted input, including assets submitted by internal contributors. The sanitizer must reject or remove:
- `script`, `foreignObject`, event-handler attributes, and embedded HTML;
- external `href` or `xlink:href` references;
- external CSS imports and URL references not resolved through the approved asset manifest;
- entity expansion and parser features that permit external entity access;
- unsupported filters, animation elements, or elements outside the allowlist.

Sanitization is not a substitute for output encoding. Runtime must load only compiler-produced assets from the approved manifest.

## 5. Geometry and hotspot separation

Visible artwork and interaction geometry are separate artifacts. A hotspot has a stable `hotspot_<name>` identity according to the style guide, but the hotspot geometry must be emitted as explicit metadata or a dedicated hit-area asset. Do not infer hit regions from arbitrary decorative SVG paths at runtime.

Geometry is stored in the same logical coordinate system as its SceneDefinition. The compiler verifies that hotspot geometry is finite, non-empty, and within allowed bounds. Overlapping hit regions are resolved by the stable lexical `hotspotId` ordering defined in document 17; do not emit or depend on an author-supplied priority field.

## 6. Character asset handling

Character assets must preserve the modular structure required by document 09. The compiler must not flatten body, clothing, hair, accessories, and expression layers when those layers are intended to vary independently. Each component must declare compatible anchors and a consistent coordinate system. Validate required anchors and missing-part behavior.

## 7. Output manifest

Each compiled asset record should contain:
- stable asset ID and source version;
- output path(s) and content hash;
- media type and logical dimensions;
- supported runtime features;
- optional raster scale variants;
- optional hotspot geometry references;
- compiler/schema version.

The manifest is immutable for a published version. Content hash changes when output bytes change. Runtime caches key assets by ID, version, and relevant raster scale.

## 8. Determinism and reproducibility

Given identical source bytes, compiler version, and configuration, output hashes must be identical. Avoid timestamps, random IDs, and environment-dependent ordering in compiled output. Record compiler version and configuration in build artifacts.

## 9. Quality gates

Build fails on malformed XML, forbidden active content, unresolved local references, duplicate IDs, invalid viewBox, out-of-bounds hotspot geometry, unsupported features, or missing required character anchors. Visual diffs require review when a compiler change alters rendered output.

## 10. Acceptance criteria

- Source SVG remains editable and traceable.
- Runtime consumes only validated, versioned outputs.
- No external network reference is required to render an asset.
- Hotspot geometry is explicit and independently testable.
- Character modularity survives compilation where required.
- Builds are deterministic and fail closed on invalid assets.


## 11. SVG and Rive format boundary

This document specifies the SVG compiler only. The existing architecture also permits authored Rive assets (document 01). Rive files are not parsed, sanitized, converted, or compiled by this SVG pipeline. They remain a distinct approved runtime asset format and must be referenced by the same immutable asset-manifest identity/version mechanism, with an explicit media type and runtime compatibility declaration.

The SVG compiler owns SVG security validation, deterministic SVG output, and SVG hotspot geometry extraction. This document does not define Rive state-machine inputs, Rive interaction semantics, Rive hotspot hit testing, or a Rive-to-SVG conversion. Rive content must not be used as a substitute for the canonical MapNode.hotspotsJson contract. If a Rive asset is interactive, its interaction contract must be specified separately before implementation; until then it is presentation-only and cannot emit curriculum navigation intents.

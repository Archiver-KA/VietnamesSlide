# 22. Character Rig Runtime

**Status:** Proposed runtime contract  
**Related:** 05 Design Style Guide, 09 Character Rig System, 16 Exploration Engine Architecture, 19 SVG Asset Compiler and Pipeline

## 1. Purpose

Define how modular character assets are assembled and displayed while preserving the existing character production rules. Character rendering is a presentation concern. It does not determine Vietnamese pronouns, relationship roles, age-based social permissions, or linguistic correctness.

## 2. Ownership boundary

- CharacterDefinition owns stable character identity and compatible visual parts.
- CharacterRigDefinition owns part slots, anchors, draw order, and compatibility rules.
- CharacterAppearance owns the selected outfit, expression, and optional accessories.
- CharacterRenderer assembles and renders the visual parts.
- PronounResolver owns context-sensitive Vietnamese address/pronoun resolution.
- Localization owns translated explanatory labels.
- Learning Engine owns learning outcomes.

The renderer must not derive a pronoun from a character's age group, appearance, gender presentation, or occupation.

## 3. Rig composition

Use the existing modular rig structure in document 09. Preserve independently variable layers such as body/base, hair, clothing, accessories, and expression where the source assets support them. Do not flatten modular parts during asset compilation if runtime variation is required.

A conceptual rig record:

```ts
type RigPartSlot =
  | "body"
  | "hair"
  | "outfit"
  | "accessory"
  | "expression";

type RigPart = {
  id: string;
  slot: RigPartSlot;
  assetId: string;
  anchorSetId: string;
  zIndex: number;
  compatibilityTags: string[];
};

type CharacterRigDefinition = {
  id: string;
  version: number;
  logicalSize: { width: number; height: number };
  parts: RigPart[];
  requiredSlots: RigPartSlot[];
};
```

Reconcile the slot names with the existing rig specification before implementation. This document does not authorize replacing existing character IDs or the documented age/expression/outfit categories.

## 4. Anchor contract

All interchangeable parts use the same logical coordinate system and named anchors. Required anchors must be present and finite. Examples include head, neck, shoulder-left, shoulder-right, hand-left, hand-right, hip, and foot baseline where applicable.

The rig compiler validates anchor compatibility between parts. Runtime must not guess offsets for missing required anchors. An incompatible outfit or expression is rejected or replaced by an explicitly configured fallback.

## 5. Assembly order

The rig definition controls draw order. Runtime assembly is deterministic and independent of object creation order. A part can be hidden only if the rig definition permits it. Missing optional parts may be omitted; missing required parts fail assembly with a typed error.

Changing expression or outfit updates the affected part set only. It must not recreate unrelated scene state or alter the character's stable identity.

## 6. Pronoun and address resolution

Vietnamese address terms are context-sensitive. Pronoun resolution must consider the relevant relationship and conversational context, not visual appearance alone. Inputs should be explicit and sourced from the dialogue/curriculum model, such as speaker, listener, relationship, relative age where known, formality, and dialect/context constraints.

The CharacterRenderer receives resolved visual appearance only. Dialogue content receives a separately resolved address term. A visual character template is never a linguistic source of truth.

## 7. Animation

Animations are presentation states such as idle, gesture, or expression transition. They must not change character identity, pronoun resolution, lesson state, or scene navigation. Animation state is deterministic for the same rig version, appearance, and requested animation. Respect reduced-motion preferences and pause nonessential animation when off-screen.

## 8. Asset and runtime validation

At build time validate required slots, asset references, anchor sets, compatible tags, draw order uniqueness, and supported dimensions. At runtime validate incoming appearance selections against the rig definition. Reject unknown part IDs and incompatible combinations.

## 9. Acceptance criteria

- Existing documented age/expression/outfit categories remain compatible.
- Modular parts remain independently selectable where required.
- Anchor validation prevents guessed alignment.
- Pronoun resolution is independent of character rendering.
- Appearance changes do not mutate learning or curriculum state.
- Invalid combinations fail predictably with an explicit fallback/error.


## 10. Canonical slot mapping to document 09

The broad slots in section 3 are grouping concepts only; they are not the serialized rig slot enum. The canonical source layers and their exact SVG IDs are defined by document 09. Runtime slot identity must preserve these layers:

| Canonical slot ID | Document 09 SVG layer | Group |
|---|---|---|
| shadowGround | char_shadow_ground | body |
| hairBack | char_hair_back | hair |
| legs | char_legs | body |
| torsoBase | char_torso_base | body |
| outfit | char_outfit | outfit |
| arms | char_arms | body |
| head | char_head | body |
| headShape | head_shape | body |
| eyes | face_eyes | expression |
| mouth | face_mouth | expression |
| hairFront | char_hair_front | hair |
| headgear | char_headgear | accessory |
| statusBadge | char_status_badge | accessory |

The serialized RigPartSlot union is the exact set of canonical slot IDs above:

~~~ts
type RigPartSlot =
  | "shadowGround"
  | "hairBack"
  | "legs"
  | "torsoBase"
  | "outfit"
  | "arms"
  | "head"
  | "headShape"
  | "eyes"
  | "mouth"
  | "hairFront"
  | "headgear"
  | "statusBadge";
~~~

A runtime schema must represent every listed layer; the five broad grouping labels must not collapse or discard the independently variable source layers. Existing age/base-rig, expression, outfit, and crop categories from document 09 remain unchanged.

### 10.1 Anchor set resolution

The compiled character-rig manifest defines the anchor-set record shape as:

~~~ts
type RigAnchorSet = {
  id: string;
  version: number;
  coordinateSpace: "CHARACTER_120x220" | "PORTRAIT_90x90";
  anchors: Record<string, { x: number; y: number }>;
};
~~~

anchorSetId refers to a versioned RigAnchorSet record in the compiled character-rig manifest, not an implicit constant from document 09. The record contains named finite coordinates in the 120×220 logical character coordinate system (or the documented portrait crop mapping). Every interchangeable part declares the anchor-set ID it was authored against. The compiler rejects missing IDs, missing required anchors, and incompatible anchor-set versions; runtime does not synthesize offsets. Exact anchor coordinates must be authored with the character asset and are not guessed by this specification.

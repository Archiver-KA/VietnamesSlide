# 21. Vietnamese Tone Visualizer Specification

**Status:** Proposed instructional subsystem contract  
**Related:** 01 System Architecture, 03b Shared Types, 05 Design Style Guide, 12 Curriculum Mapping

## 1. Purpose

Specify a reusable visualizer for the six Vietnamese lexical tones. The visualizer presents tone-related pitch movement synchronized with an audio example. It is an instructional aid, not a substitute for listening, pronunciation assessment, or dialect-aware linguistic content.

## 2. Separation of responsibilities

| Component | Owns |
|---|---|
| ToneDefinition | Stable tone ID, localized name/reference, authored contour data and instructional metadata |
| AudioAsset | Recorded or synthesized audio, duration, locale/dialect/speaker metadata |
| TonePlaybackController | Playback position and synchronization clock |
| ToneCurveRenderer | Rendering of supplied contour samples |
| Learning Engine | Quiz result, correctness, progress, mastery |
| Localization | EN/JA/KO labels and explanations |

The renderer must not infer tone identity from audio at runtime unless a separately specified analysis subsystem is introduced. A visual curve is not itself evidence that the learner pronounced the tone correctly.

## 3. Tone data model

Use six stable tone identifiers aligned with the existing curriculum/shared types. Do not create a second enum with different casing or naming. A conceptual data shape:

```ts
type ToneCurvePoint = {
  timeMs: number;
  pitchSemitones: number;
};

type ToneContour = {
  sampleRateMs: number;
  points: ToneCurvePoint[];
  normalization: "relative-to-speaker-baseline" | "absolute";
};

type ToneExample = {
  id: string;
  toneId: VietnameseToneId;
  audioAssetId: string;
  locale: string;
  dialect?: string;
  speakerId?: string;
  contour: ToneContour;
  source: "human-recording" | "tts" | "curated";
};
```

This shape is conceptual and must be reconciled with the repository's shared types. Preserve source provenance. Do not fabricate contour data or treat TTS pitch as a universal pronunciation reference.

## 4. Data validation

For each contour:
- points are ordered by strictly increasing `timeMs`;
- first time is non-negative and final time does not exceed the associated audio duration;
- pitch values are finite;
- the number of points is bounded by the content schema;
- the contour declares its normalization method;
- the audio asset and tone ID resolve;
- dialect/speaker metadata is retained when known.

Missing contour data must produce an explicit unavailable state, not a guessed curve.

## 5. Synchronization

Audio playback position is the authoritative clock. The curve renderer samples or interpolates the contour at the current playback position. Do not use an independent animation duration that can drift from audio.

On pause, the curve freezes at the current playback position. On seek, the curve updates to the seek position. On playback completion, it reaches the final valid sample and stops. If audio fails, the UI reports the failure and does not continue a misleading autonomous curve animation.

## 6. Visual presentation

Render the curve in a consistent coordinate system with labeled time and pitch axes where appropriate. The six tones must be distinguishable through more than color alone: use contour shape, labels, and accessible text. Keep the curve visually consistent with the VietSlide design system. Do not use color as the only carrier of meaning.

A simplified contour is an explanatory abstraction. Vietnamese tone realization varies with speaker, dialect, syllable context, phonation, and speaking style. The content must not claim that a single idealized curve fully describes all valid productions.

## 7. Interaction and assessment

The visualizer may support replay, slow playback where audio quality permits, and comparison between curated examples. It must not claim to score a learner's pronunciation unless a separately validated assessment service provides a result. Any assessment result is returned to the Learning Engine through the existing learning-result contract.

## 8. Localization

All labels, instructions, and explanatory text use localization keys for EN, JA, and KO. Tone IDs remain language-neutral. Avoid embedding translated strings in tone records. Locale selection must not change the underlying tone identity.

## 9. Accessibility

Provide text labels and a concise textual description of the contour. Playback controls must be keyboard accessible and expose playback state. Motion must respect reduced-motion preferences; disabling animation must not remove the underlying instructional information.

## 10. Acceptance criteria

- Six tone IDs reuse the canonical shared type.
- Curve timing is derived from audio playback position.
- Missing or invalid data does not produce an invented contour.
- Locale changes labels, not tone identity.
- Visualizer does not own assessment, mastery, or FSRS state.
- Content communicates dialect/context limitations and remains accessible without animation.


## 11. Canonical six-tone identifier

Document 03b is the canonical shared-type source for tone identity. It defines:

~~~ts
export type VietnameseToneId =
  | "NGANG"
  | "HUYEN"
  | "SAC"
  | "HOI"
  | "NGA"
  | "NANG";
~~~

All ToneDefinition.id and ToneExample.toneId values use this type. The order above is the canonical presentation order. Localized labels and explanatory text remain separate localization data. The existing VocabItem.tonePattern is pronunciation/content metadata and must not be reinterpreted as this enum or used as the visualizer's tone-definition ID.

### 11.1 Legacy contour compatibility

The current slide schema's legacy tone record contains svgPath, color, audioUrl, and explanatory fields. This specification does not silently reinterpret or delete those fields. Until a content migration is explicitly approved, the legacy record remains the persisted source; the visualizer may consume a ToneContour only when explicit contour samples and their provenance are present in the compiled content manifest. There is no automatic conversion from svgPath to pitch samples. Missing samples produce the unavailable state defined in section 4.

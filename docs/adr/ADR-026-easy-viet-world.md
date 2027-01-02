# ADR-026 · Easy Viet World libraries and film sets

Extend ADR-024 and ADR-025 with offline sidewalk, vehicle and house
libraries. `assets/source/world-v1/manifest.json` names each family, its
namespace, source files and library. `standards.json` records shared scale.
Sources stay split by subject so a task reads one file.

Set files in `sets/` own placement, cast and cameras. Venue recipes own the
shell, inside and front layers of a shop, which can be hidden separately.
Place every module at scene level because instance paint reads only the
outermost instance. Keep all library links relative.

`tools/scene3d/world.py` derives a learning index from exact matches to
existing words and prop IDs. Words without a catalogue entry stay in
`pendingWords`. Shots list current nodes under `lessons`; nodes set in other
places stay under `practice` until the syllabus owner approves the move.

Verify measured bounds, anchors, surface contacts for each shot, a 0.8 m
walkway and relocated links. Poses are still frames. Pedal contact, animation,
layered batch output and other localities belong to later phases.

These are offline reference renders. Lesson vocabulary, runtime camera
ownership, interaction mapping and publication gates remain unchanged.

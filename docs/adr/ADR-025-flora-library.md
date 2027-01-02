# ADR-025 · Reusable vegetation for offline sets

Extend ADR-024 with a soil-mounted collection library. The source catalogue
owns species, ordered variants, identifying features and model heights.
Keep the EV.Flora namespace stable for focused Studio queries. Generate
metric meshes from deterministic seeds and use scaled instances only for
catalogue previews.

A planting plan owns the choice of variant and yaw at each street socket.
Take location from the existing set and keep the linked street library
byte-identical when bundling the set. Verify relocated links, bounds,
surface intersections and sampled sightlines at frame one. Preserve both
orthographic projections and allow the cafe near plane to exclude the
opposite sidewalk.

These are offline reference renders. Lesson vocabulary, runtime camera
ownership, interaction mapping and publication gates remain unchanged.

# ADR-024 · Modular street sets

Extend ADR-008 and ADR-018 with a separate offline street library. Link
metric collections by relative path, keep rigs local, and store display
scale only on the catalogue instances. Use the EV.Street namespace in
focused Studio queries to distinguish these models from lesson props.

The street plan owns the three frontage lots, fixtures, actors and
offline camera presets. The layout builder owns the 20 m junction grid.
Derive the inventory from evaluated geometry and snapshot placements
alongside each set. Temporary frontage screens can be hidden independently
of the foundation and tree sockets. Validate the relocated links, preview
assets, actor grounding and street layout as a group.

The two views are scale studies. Generating lesson passes, runtime
navigation, approved curriculum, voice and publication remain separate.

# ADR-027 · Saigon directions lesson

Status: approved by the product owner on 2027-01-02. Independent AI
pedagogy review recorded the same day; specialist language and IPA review remain open.

Hanoi was the only place with a lesson on asking the way, and the 3D world
used everyday street words that the vocabulary catalogue lacked. Cover both
needs with one new node. Leave existing lesson JSON, review hashes,
vocabulary IDs and quotas untouched.

- `node_sg_l2_street_directions` is an A2, layer 2, PRO node in
  `arc_urban_living`, released in v1.1 after `node_life_grab_qr`. Keeping it
  out of v1.0 leaves the web release and its review queue positions unchanged.
- It has seven sessions, 42 slides and 56 new words. All words follow the
  catalogue rules in spec 27 and stay unreviewed drafts. Regional forms point
  to an existing entry through `variant_of` where there is a direct match.
- Every session uses the street plan in the lesson's `geography` note. A
  layout for `scene_sg_neighbourhood` should follow that plan, or the lesson
  needs a new review.
- CSV 07 keeps ownership of the graph, 04 and 13b of the plan, and 27 of the
  words. Validators keep exact totals of 51 nodes, 583 sessions, 3,498 slides
  and 4,591 words.

No runtime schema, permission, audio, seed or publication change is included.
The learning index in `assets/reference/world-v1` is derived data. Regenerate
it with `tools/scene3d/world.py --sync` after the catalogue changes.

# 100-slot authoring roster

The campaign has 100 slots: 34 office, 33 discovery and 33 learning assignments. Each has a distinct problem-family label and a dedicated batch ID. These are assignment reservations, not generated cases.

For a slot, run:

~~~bash
python tools/choose_brief.py --slot 0
~~~

Slots are zero-based in the CLI and in the V21 choose_brief campaign object. The visible slot IDs in the roster are one-based labels (CA-001 through CA-100). A run must use one slot only, generate one archive, and write the entire brief object into that archive's coverage receipt.

Do not mark a slot complete merely because an archive file exists. It is complete only after the actual archive has passed all applicable structural checks and the author has recorded truthful G1–G6 evidence, with external/native/semantic qualification gaps clearly pending.

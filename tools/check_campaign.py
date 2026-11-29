#!/usr/bin/env python3
"""Validate the 100-slot roster and its V21 brief identities."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from choose_brief import choose_brief


def main():
    roster = json.loads((ROOT / "campaign/roster.json").read_text(encoding="utf-8"))
    assignments = json.loads((ROOT / "campaign/assignments.lock.json").read_text(encoding="utf-8"))
    cycle, slots, locked = roster["cycle"], roster["slots"], assignments["assignments"]
    assert roster["slot_count"] == 100 == len(cycle) == len(slots) == len(locked)
    assert len({(x[0], x[1]) for x in cycle}) == 100, "track/family pairs must all be unique"
    assert len({x["family"] for x in slots}) == 100, "family labels must all be unique"
    assert [x["slot"] for x in slots] == list(range(100))
    assert [x["slot"] for x in locked] == list(range(100))
    briefs = []
    for slot, (track, family) in enumerate(cycle):
        brief = choose_brief(campaign={"id": roster["campaign_id"], "slot": slot, "cycle": cycle})
        briefs.append(brief)
        assert brief["track"] == track and brief["assigned_family"] == family
        assert brief["batch_id"] == locked[slot]["batch_id"], f"batch ID mismatch at slot {slot}"
    assert len({x["batch_id"] for x in briefs}) == 100
    assert all(x["state"] == "planned" for x in locked)
    print(json.dumps({
        "roster_check":"passed","slots":100,
        "track_counts":{t:sum(x[0] == t for x in cycle) for t in ("office","discovery","learning")},
        "unique_families":len(set(x[1] for x in cycle)),
        "unique_batch_ids":len({x["batch_id"] for x in briefs}),
        "produced_archives":0,"accepted_archives":0
    }, indent=2))


if __name__ == "__main__":
    main()

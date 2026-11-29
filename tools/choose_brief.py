#!/usr/bin/env python3
"""V21 choose_brief implementation and campaign-slot CLI."""
import argparse
import hashlib
import json
import random
import secrets
from pathlib import Path


def choose_brief(seed=None, track=None, family=None, campaign=None):
    tracks = ("office", "discovery", "learning")
    if family is not None and (not isinstance(family, str) or not family.strip()):
        raise ValueError("assigned family must be a nonempty string")
    if campaign is not None:
        name, slot, cycle = campaign["id"], campaign["slot"], campaign["cycle"]
        if not isinstance(name, str) or not name.strip() or type(slot) is not int or slot < 0:
            raise ValueError("invalid campaign ID or slot")
        if not isinstance(cycle, list) or not cycle or not all(
                isinstance(lane, list) and len(lane) == 2 and lane[0] in tracks and
                isinstance(lane[1], str) and lane[1].strip() for lane in cycle):
            raise ValueError("cycle must contain [track, problem family] pairs")
        assigned_track, assigned_family = cycle[slot % len(cycle)]
        if track not in (None, assigned_track) or family not in (None, assigned_family):
            raise ValueError("supplied brief conflicts with its reserved campaign slot")
        track, family = assigned_track, assigned_family
    nonce = str(seed) if seed is not None else ("assigned-slot" if campaign is not None else secrets.token_hex(16))
    identity = ["craftly-v21-brief", nonce, track, family, campaign]
    encoded = json.dumps(identity, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    digest = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
    rng = random.Random(int(digest, 16))
    chosen = rng.choice(tracks)
    if track is not None:
        if track not in tracks:
            raise ValueError("unknown track")
        chosen = track
    mechanisms = {
        "office": ["precedence over time", "disputed scope", "eligibility at a boundary",
                   "resource allocation", "audit reconciliation", "sensitivity to a missing input"],
        "discovery": ["counterexample to an invariant", "tight bound", "algorithmic equivalence",
                      "identifiability", "measurement uncertainty", "independent finite proof"],
        "learning": ["unit or scale error", "confusion of inverse operations", "misleading average",
                     "representation change", "boundary case", "transfer after a misconception"],
    }
    leads = rng.sample(mechanisms[chosen], 2)
    evidence = rng.choice(["ordered revisions", "partially overlapping sources", "a noisy observation",
                           "conflicting definitions", "a missing dependency", "two independent methods"])
    return {"seed": nonce, "batch_id": "v21-" + digest[:32], "track": chosen,
            "campaign": campaign, "assigned_family": family, "mechanism_leads": leads,
            "evidence_challenge": evidence, "primary_language": rng.choice(("bn", "en"))}


def main():
    parser = argparse.ArgumentParser(description="Print the V21 authoring brief for one campaign slot.")
    parser.add_argument("--slot", type=int, required=True, help="zero-based slot index (0..99)")
    parser.add_argument("--roster", default="campaign/roster.json")
    parser.add_argument("--seed", default=None, help="optional explicit replay seed")
    args = parser.parse_args()
    roster = json.loads(Path(args.roster).read_text(encoding="utf-8"))
    cycle = roster["cycle"]
    if args.slot < 0 or args.slot >= len(cycle):
        parser.error(f"--slot must be between 0 and {len(cycle)-1}")
    brief = choose_brief(seed=args.seed, campaign={"id": roster["campaign_id"], "slot": args.slot, "cycle": cycle})
    print(json.dumps(brief, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

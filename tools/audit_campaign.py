#!/usr/bin/env python3
"""Audit V21 archives and screen for cross-archive exact/normalised duplicates."""
import argparse
import hashlib
import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_v21 import check_v21_wire


def pairs_no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def parse_jsonl(raw, member):
    out = []
    for n, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not line.strip():
            raise ValueError(f"{member}:{n}: blank JSONL line")
        out.append(json.loads(line, object_pairs_hook=pairs_no_duplicates))
    return out


def normalise(value):
    if isinstance(value, str):
        return " ".join(unicodedata.normalize("NFKC", value).casefold().split())
    if isinstance(value, list):
        return [normalise(v) for v in value]
    if isinstance(value, dict):
        return {k: normalise(v) for k, v in value.items()}
    return value


def signature(value):
    payload = json.dumps(normalise(value), sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--archive-root", default="archives")
    ap.add_argument("--expected", type=int, default=100)
    args = ap.parse_args()
    if args.expected < 1:
        ap.error("--expected must be positive")
    root = Path(args.archive_root)
    missing, found = [], []
    for i in range(1, args.expected + 1):
        path = root / f"{i:03d}" / "corpus.zip"
        if path.is_file():
            found.append((i, path))
        else:
            missing.append(str(path))

    batch_ids, role_signatures, core_signatures = {}, {}, {}
    shared_exhibit_hashes, archive_results, errors = {}, [], []
    for slot, path in found:
        try:
            result = check_v21_wire(path)
            with zipfile.ZipFile(path) as zf:
                manifest = json.loads(zf.read("MANIFEST.json"), object_pairs_hook=pairs_no_duplicates)
                cases = parse_jsonl(zf.read("CASES.jsonl"), "CASES.jsonl")
                rows = parse_jsonl(zf.read("ROLE-CANDIDATES.jsonl"), "ROLE-CANDIDATES.jsonl")
                bid = manifest["batch_id"]
                if bid in batch_ids:
                    errors.append(f"duplicate batch_id {bid}: slots {batch_ids[bid]} and {slot}")
                batch_ids[bid] = slot
                for row in rows:
                    key = signature([row.get("operation"), row.get("input"), row.get("target")])
                    prior = role_signatures.get(key)
                    if prior is not None:
                        errors.append(f"cross-archive role duplicate: {prior} and slot {slot}, row {row.get('id')}")
                    else:
                        role_signatures[key] = f"slot {slot}, row {row.get('id')}"
                for case in cases:
                    if case.get("parent_case_id") is None:
                        key = signature(case.get("messages", []))
                        prior = core_signatures.get(key)
                        if prior is not None:
                            errors.append(f"cross-archive core dialogue duplicate: {prior} and slot {slot}, case {case.get('id')}")
                        else:
                            core_signatures[key] = f"slot {slot}, case {case.get('id')}"
                    for exhibit in case.get("exhibits", []):
                        h = exhibit.get("sha256")
                        if h:
                            shared_exhibit_hashes.setdefault(h, []).append(f"slot {slot}, case {case.get('id')}, exhibit {exhibit.get('id')}")
            archive_results.append({"slot":slot,"path":str(path),"wire_check":result["wire_check"],
                                    "reference_complete":result["reference_complete"],
                                    "cases":result["cases"],"role_candidates":result["role_candidates"]})
        except Exception as exc:
            errors.append(f"slot {slot} ({path}): {type(exc).__name__}: {exc}")

    repeated_hashes = {h: refs for h, refs in shared_exhibit_hashes.items()
                       if len({re.search(r"slot (\\d+)", ref).group(1) for ref in refs}) > 1}
    report = {
        "expected_archives":args.expected,"archives_found":len(found),
        "archives_missing":len(missing),"archives_structurally_complete":len(archive_results),
        "unique_batch_ids":len(batch_ids),
        "shared_exhibit_hashes_review_required":len(repeated_hashes),
        "missing_paths":missing,"shared_exhibit_hashes":repeated_hashes,
        "archive_results":archive_results,"errors":errors,
        "semantic_independence":"not established by this automated audit; requires independent review of mechanism, source lineage and reasoning",
        "campaign_complete":not missing and not errors and len(archive_results)==args.expected
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["campaign_complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

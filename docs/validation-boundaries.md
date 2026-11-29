# Validation boundaries

The V21 prompt distinguishes a structural reader compatibility check from semantic and downstream qualification.

## Archive gates

- G1: archive bytes, member allowlist, encoding, manifest paths, sizes and SHA-256 pins.
- G2: role wire structure, visibility and anti-leakage.
- G3: ledger accounting, dependencies and obligation closure.
- G4: independent computation and actual SYNTH execution.
- G5: hard/easy/moderate depth, languages, conversation and controlled augmentation.
- G6: editorial and domain quality, including appropriate language, evidence, assumptions, arithmetic, decision boundaries and format.

Every passing gate requires actual case-local evidence in checks.json and a matching negative-control witness. A gate is not passed by writing the word pass in coverage.json.

## What this repository checker can establish

tools/check_v21.py is copied verbatim from §9.4 of the supplied V21 prompt. It checks the ZIP's structure and candidate wire consistency. Its return value explicitly states structural_only=true and training_authorized=false.

tools/audit_campaign.py additionally compares available archives for identical normalised role input/target signatures and identical core dialogue signatures. This is an exact/normalised duplicate screen, not a semantic-independence proof.

## What remains separate

Unless actually executed and evidenced, native importer replay, tokenizer framing, external semantic review, actual proof checker agreement, scientific confirmation data, render/readback, rights approval, fleet operations and training/serving qualification must remain pending or not applicable with reasons. No fabricated run IDs, observations, signer identities, proof receipts or training results.

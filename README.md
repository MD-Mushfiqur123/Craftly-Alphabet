# Craftly Alphabet — R11.2 V21 Corpus Campaign

This repository coordinates 100 independent corpus authoring runs for Craftly Alphabet using the supplied R11.2 V21 authoring prompt.

**Current state: bootstrap only. 0/100 corpus archives have been produced or accepted.**
The roster, IDs, validator and audit tooling are infrastructure. They are not corpus data and are not evidence that any gate passed.

## Scope

Each slot is a separate authoring assignment and must produce its own corpus.zip. Each complete archive must meet the source prompt's per-archive requirements: at least three distinct core situations (hard-depth, easy and moderate), both Bangla and English original work, one anchor plus six controlled variants, a qualifying multi-turn conversation, eligible role projections, case-local ledgers/checks, a factual coverage receipt, and a manifest pinned to all other archive members.

The 100 assignments use distinct track/family pairs and reserved batch IDs. They are not permission to clone one source case, translate it mechanically, salt duplicate text, or mark an unexecuted check as passing.

## Repository layout

- reference/ — exact supplied V21 authoring prompt.
- campaign/roster.json — 100 reserved track/family slots and archive destinations.
- campaign/assignments.lock.json — reserved batch IDs and slot metadata.
- campaign/status.json — factual campaign progress.
- tools/choose_brief.py — source-compatible brief chooser.
- tools/check_v21.py — exact structural ZIP checker copied from §9.4 of the prompt.
- tools/audit_campaign.py — per-archive structural checks plus cross-archive duplicate checks.

## Quick start

Requires Python 3.10+ and no third-party packages.

~~~bash
python tools/check_campaign.py
python tools/choose_brief.py --slot 0
python tools/check_v21.py path/to/corpus.zip
python tools/audit_campaign.py --archive-root archives --expected 100
~~~

choose_brief.py prints the complete assignment brief for a slot. The authoring run must save that complete object to its archive's coverage.json as authoring_brief. Do not reuse the same slot for separate archives.

check_v21.py is structural only. The source prompt explicitly says it does not execute SYNTH kernels, independently review semantics, qualify the native importer/tokenizer, render presentations, qualify proof standing, establish rights, or authorise training. A successful structural check is not production admission.

## Acceptance and honest status

A corpus is counted as structurally checked only when the exact archive is reopened and the supplied checker passes. Independent semantic, evidence, provenance, execution and editorial checks remain separate. Each archive's coverage.json must report actual G1–G6 statuses and reference_complete truthfully. Any unrun mandatory check remains pending and the archive is not counted as complete.

The campaign auditor catches duplicate batch IDs, identical/normalised role input-target pairs and identical core dialogue signatures across archives. It cannot prove semantic independence by itself; human review of problem mechanisms, source lineage and reasoning is still required.

## Rights

Rights status must be recorded per archive based on the actual source and permission evidence. The repository does not assert that the supplied prompt or any generated data has been accepted by Craftly.

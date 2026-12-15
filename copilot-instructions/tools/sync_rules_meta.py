"""Build rules/manifest.json and rules/INDEX.md from the canonical pack/core files.

Run after editing any pack or core record:
    python copilot-instructions/tools/sync_rules_meta.py
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import (ROOT, RULES, PACK_META, PACK_BY_ID, PACK_ORDER, PACKS, CORE,
                          CORE_FILES, PROFILES, RULESET_VERSION, SCHEMA_VERSION, SHORTHAND,
                          CAPS, parse_records_from_file, pack_path, sha256_text)

# Core files carry compact summaries only; canonical records live in packs.
CORE_OWNER_FILES = {}

# Overlap/precedence map: explicit owner and rule for every declared overlap pair.
PRECEDENCE = [
    {"subject": "R-136 vs R-82/R-77", "owner": "R-136", "overlap": ["R-82", "R-77"], "precedence": "R-136 governs which extent a bound encodes; R-77 governs the membership predicate; R-82 governs the bound name and single source. All apply."},
    {"subject": "R-143 vs R-53/R-96", "owner": "R-143", "overlap": ["R-53", "R-96"], "precedence": "R-96 governs source-text ground truth; R-53 governs cross-domain layout agreement; R-143 governs properties decided by unexecuted steps (read the produced artifact). All apply."},
    {"subject": "R-140 vs R-13", "owner": "R-140", "overlap": ["R-13"], "precedence": "R-13 governs baseline verification before attribution/comparison; R-140 governs the role and scope of every reused artifact/instrument. Both apply to reused baselines."},
    {"subject": "R-141 vs R-18", "owner": "R-141", "overlap": ["R-18"], "precedence": "R-18 governs legitimate states the system can produce; R-141 governs the served population derived from the requirement. Both apply."},
    {"subject": "R-146..R-149", "owner": "R-146", "overlap": ["R-147", "R-148", "R-149"], "precedence": "Each owns its subject (warrant, specification truth, proof scope/value denotation, scrutiny/question adequacy); no rule subsumes another."},
    {"subject": "R-150..R-159", "owner": "R-150", "overlap": ["R-151", "R-152", "R-153", "R-154", "R-155", "R-156", "R-157", "R-158", "R-159"], "precedence": "Each owns its authored-output grain; they are additive, not alternatives."},
    {"subject": "R-160..R-163", "owner": "R-160", "overlap": ["R-161", "R-162", "R-163"], "precedence": "Each owns its relation defect (ambient precondition, masked alternate, investigative convergence, predicate width); all apply where triggered."},
    {"subject": "R-76 vs A-074", "owner": "R-76", "overlap": ["A-074"], "precedence": "R-76 governs guard dominance/placement over reads; A-074 governs what location the guard reads relative to the hazard producer. Both apply."},
    {"subject": "R-98.9..98.11 vs R-75/R-160", "owner": "R-98.11", "overlap": ["R-75", "R-160"], "precedence": "R-75 governs the immediate consumer's artifact on refusal; R-160 governs ambient preconditions; R-98.9-98.11 govern post-exit consumer state and declaration-backed member values. All apply."},
    {"subject": "R-99 vs R-115", "owner": "R-99", "overlap": ["R-115"], "precedence": "R-99 inventories relationship kinds; R-115 records the per-entity relationship answers. Both apply."},
    {"subject": "R-73 vs R-80 vs R-86", "owner": "R-80", "overlap": ["R-73", "R-86"], "precedence": "R-86 closes the edited unit; R-73 sweeps the same accessor/pattern module-wide; R-80 sweeps by primitive operation across all forms. All apply."},
    {"subject": "R-105 vs R-4 addendum", "owner": "R-105", "overlap": ["R-4"], "precedence": "R-4 addendum governs shared-state consumers; R-105 governs side-effecting calls and their observer ledger. Both apply."},
    {"subject": "R-109 vs R-110 vs R-126", "owner": "R-109", "overlap": ["R-110", "R-126"], "precedence": "R-109 names the generator for an absence claim; R-110 produces the member set for any quantifier; R-126 adds search surface, denominator, and sentinel control. All apply."},
    {"subject": "R-47 vs R-103", "owner": "R-47", "overlap": ["R-103"], "precedence": "R-47 governs state-machine lifecycle bifurcation; R-103 governs paired-signal balance across gates. Both apply."},
    {"subject": "R-136 vs R-21", "owner": "R-136", "overlap": ["R-21"], "precedence": "R-21 governs cross-artifact drift (one source or machine check); R-136 governs the governing extent a bound encodes. Both apply."},
    {"subject": "R-context vs R-9/R-13/R-91", "owner": "R-context", "overlap": ["R-9", "R-13", "R-91"], "precedence": "R-9/R-13/R-91 govern worktree diff logging, baseline hierarchy and full-tree change-set reporting; R-context governs the workspace context ledger and immutable per-run snapshots. All apply."},
]

HAZARDS = [
    ("F-001", "Stale baseline record", "05-security-and-integrity", ["R-17"]),
    ("F-005", "Fail-open gate or silent skip", "05-security-and-integrity", ["R-19"]),
    ("F-017", "Constant verdict", "02-evidence-and-epistemics", ["R-30"]),
    ("F-018", "Unverified external value/claim", "02-evidence-and-epistemics", ["R-31", "R-96"]),
    ("F-020", "Fail-open default", "04-guards-refusals-exits", ["R-33"]),
    ("F-025", "Throw in fault-tolerant path", "07-concurrency-async-lifecycle", ["R-38"]),
    ("F-031", "Self-defeating re-entrancy guard", "07-concurrency-async-lifecycle", ["R-65"]),
    ("F-037", "Synthetic fallback payload", "04-guards-refusals-exits", ["R-70"]),
    ("F-038", "Unchecked decode result", "04-guards-refusals-exits", ["R-71"]),
    ("F-040", "Partial-audit blindness", "02-evidence-and-epistemics", ["R-73"]),
    ("F-042", "Destroy during dispatch", "07-concurrency-async-lifecycle", ["A-068"]),
    ("F-043", "Late-dispatch owner invocation", "07-concurrency-async-lifecycle", ["A-069"]),
    ("F-045", "Incomplete teardown", "07-concurrency-async-lifecycle", ["A-071"]),
    ("F-046", "Partial guard coverage", "04-guards-refusals-exits", ["A-072"]),
    ("F-048", "False guard over unpaired subject", "04-guards-refusals-exits", ["A-074"]),
    ("F-050", "Derived-representation drift", "08-pipelines-state-numerics", ["A-076"]),
    ("F-057", "Partial guard pattern", "06-systems-memory-abi-binary", ["A-083"]),
    ("F-058", "Silent conditional non-activation", "05-security-and-integrity", ["A-084"]),
    ("F-066", "Refusal without a fallback", "04-guards-refusals-exits", ["R-75"]),
    ("F-067", "Non-dominant guard", "04-guards-refusals-exits", ["R-76"]),
    ("F-068", "Absence-only validity test", "04-guards-refusals-exits", ["R-77"]),
    ("F-070", "Partial signal or unfounded claim", "04-guards-refusals-exits", ["R-79"]),
    ("F-072", "Post-hoc validation of internal access", "04-guards-refusals-exits", ["R-81"]),
    ("F-077", "Decoy routing via memoized descriptors", "05-security-and-integrity", ["A-094"]),
    ("F-078", "Writable cadence and throttle steering", "05-security-and-integrity", ["A-095"]),
    ("F-082", "Subtype-flattening lifecycle drift", "08-pipelines-state-numerics", ["A-099"]),
    ("F-094", "Post-exit consumer state gap", "04-guards-refusals-exits", ["R-98.9"]),
    ("F-096", "Unchosen member value on an exit path", "04-guards-refusals-exits", ["R-98.11"]),
    ("F-140", "Ambient-precondition violation", "07-concurrency-async-lifecycle", ["R-160"]),
    ("F-141", "Masked failure by plausible substitute", "04-guards-refusals-exits", ["R-161"]),
]

TRIGGER_BY_PREFIX = {
    "A": ["addendum", "universal invariant"], "F": ["failure class", "catalogue"], "C": ["checklist", "post-edit"],
    "T": ["trigger protocol"], "AX": ["axiom"], "G": ["gate"], "R": ["rule"],
}

def collect_records():
    records = []
    for pid in PACK_ORDER:
        p = pack_path(pid)
        if not p.exists():
            continue
        for r in parse_records_from_file(p):
            r["pack"] = pid
            r["owner"] = f"rules/packs/{pid}.md"
            records.append(r)
    for rel, ids in CORE_OWNER_FILES.items():
        p = ROOT / "rules" / rel
        if not p.exists():
            continue
        for r in parse_records_from_file(p):
            r["pack"] = rel
            r["owner"] = f"rules/{rel}"
            records.append(r)
    return records

def main():
    records = collect_records()
    ids = [r["id"] for r in records]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        print("DUPLICATE RECORD IDS:", dup); sys.exit(1)
    out_records = []
    for r in records:
        pid = r["pack"]
        meta = PACK_BY_ID.get(pid)
        trig = list(meta["triggers"][:5]) if meta else ["core protocol"]
        refs = []
        refm = re.search(r"\*\*REFS:\*\*\s*(.+)", r["content"])
        if refm:
            refs = [x.rstrip(".,;:)") for x in re.findall(r"(?:R|A|F|C|T|AX|G)-[A-Za-z0-9.-]+", refm.group(1))]
        out_records.append({
            "id": r["id"], "legacy": r["legacy"], "title": r["title"], "pack": pid,
            "owner": r["owner"], "severity": r["severity"], "triggers": trig,
            "requires": list(meta["requires"]) if meta else [],
            "see_also": sorted(set(refs))[:20], "status": "active", "supersedes": [],
            "aliases": [r["legacy"]] if r["legacy"] and r["legacy"] != r["id"] else [],
            "schema_version": SCHEMA_VERSION, "content_hash": r["content_hash"],
        })
    # validate precedence references
    id_set = {r["id"] for r in out_records}
    def id_ok(token: str) -> bool:
        if token in id_set:
            return True
        if "." in token and token.rsplit(".", 1)[0] in id_set:
            return True
        return False
    for pr in PRECEDENCE:
        for x in [pr["owner"], *pr["overlap"]]:
            if not id_ok(x):
                print("PRECEDENCE references missing ID:", x); sys.exit(1)
    hazards = []
    for fid, title, pack, checks in HAZARDS:
        if fid not in id_set:
            print("HAZARD references missing F-id:", fid); sys.exit(1)
        for c in checks:
            if not id_ok(c):
                print("HAZARD references missing check:", c); sys.exit(1)
        hazards.append({"id": fid, "title": title, "pack": pack, "check": checks})
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "ruleset_version": RULESET_VERSION,
        "legacy_baseline": {
            "commit": "bd2ca2a209c355b480b1a2a50433c5bf7ecd4c7a",
            "copilot_sha256": "62dc266eef787a365a5350a6b29af96c4be4b8da46a02e145707ec372b07b792",
            "copilot_bytes": 1337620, "copilot_lines": 6209,
            "gemini_sha256": "8401acd1e23a6468a9055b9e5b9e08aca01ec6c2fa3e8aa38d6050fc3df0e0a1",
            "gemini_bytes": 1312772, "gemini_lines": 6132,
            "archive": "archive/legacy-instructions/legacy-editions.tar.gz",
            "sha256sums": "archive/legacy-instructions/SHA256SUMS",
        },
        "packs": [dict(p, path=f"rules/packs/{p['id']}.md",
                       budget_bytes_hard=CAPS["pack"]["hard_bytes"],
                       budget_bytes_target=CAPS["pack"]["target_bytes"]) for p in PACK_META],
        "core_files": CORE_FILES,
        "tiers": {tier: [p["id"] for p in PACK_META if p["tier"] == tier] for tier in ["T1", "T2", "T3"]} | {"T0": ["core"]},
        "shorthand": SHORTHAND,
        "exact_phrases": "rules/core/exact-phrases.json",
        "self_check": "rules/core/self-check-reconciliation.md",
        "precedence": PRECEDENCE,
        "hazards": hazards,
        "profiles": PROFILES,
        "legacy_map": "rules/reference/legacy-map.md",
        "index": "rules/INDEX.md",
        "records": out_records,
    }
    (RULES / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    # INDEX.md
    lines = ["# Rules Index (generated by copilot-instructions/tools/sync_rules_meta.py)", "",
             "| Legacy ID | ID | Title | Pack / Owner | Severity | Triggers | Aliases | Status |",
             "|---|---|---|---|---|---|---|---|"]
    for r in sorted(out_records, key=lambda x: (x["legacy"], x["id"])):
        aliases = "; ".join(r.get("aliases") or [])
        lines.append(f"| {r['legacy']} | {r['id']} | {r['title']} | {r['pack']} | {r['severity']} | "
                     f"{', '.join(r['triggers'][:3])} | {aliases} | {r['status']} |")
    (RULES / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"manifest: {len(out_records)} records, {len(PACK_META)} packs, {len(PRECEDENCE)} precedence rows, {len(hazards)} hazards")

if __name__ == "__main__":
    main()

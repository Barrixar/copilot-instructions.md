"""Deterministic task -> pack routing CLI.

Usage:
  python copilot-instructions/tools/load_rules.py --task "fix C++ pointer lifetime bug" --tags cpp,memory
  python copilot-instructions/tools/load_rules.py --task "review auth code" --mode review
  python copilot-instructions/tools/load_rules.py --check
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import ROOT, load_manifest, PACK_ORDER, public_path

def keyword_hit(text: str, kw: str) -> bool:
    kw = kw.lower().strip()
    if not kw: return False
    if kw in ("edit", "rule", "rules", "api", "ui"):  # avoid broad noise; these need explicit tags/mode
        if kw == "ui":
            return bool(re.search(r"\b(ui|user interface|web ui)\b", text))
        return bool(re.search(r"\b" + re.escape(kw) + r"s?\b", text))
    return bool(re.search(r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])", text))

def route(task: str, tags, mode: str = "edit"):
    m = load_manifest()
    text = (task + " " + " ".join(tags or [])).lower()
    selected = []
    # mode-based baseline
    if mode in ("edit", "review", "audit", "complex", "instruction"):
        selected += ["01-edit-and-verification", "04-guards-refusals-exits", "11-failure-catalogue", "12-addenda-universal"]
    if mode in ("review", "audit", "complex"):
        selected += ["02-evidence-and-epistemics", "03-change-set-audit"]
    if mode == "research":
        selected += ["02-evidence-and-epistemics", "04-guards-refusals-exits", "12-addenda-universal"]
    if mode == "instruction":
        selected += ["00-instruction-maintenance"]
    # trigger-based pack selection
    for p in m["packs"]:
        pid = p["id"]
        if pid in selected: continue
        if any(keyword_hit(text, t) for t in p["triggers"]):
            selected.append(pid)
    # if no domain pack matched under edit mode, apply the "when in doubt" general fallback
    if mode == "edit" and not any(p.startswith(("06-","07-","08-","09-","10-")) for p in selected):
        selected.append("10-general-swe-modernization")
    # if domain pack matched under edit mode, ensure T1 kernel present
    if mode == "edit" and any(p.startswith(("06-","07-","08-","09-","10-")) for p in selected):
        for base in ["01-edit-and-verification", "04-guards-refusals-exits", "11-failure-catalogue", "12-addenda-universal"]:
            if base not in selected: selected.append(base)
    if mode == "info":
        return []
    # requires closure
    changed = True
    byid = {p["id"]: p for p in m["packs"]}
    while changed:
        changed = False
        for pid in list(selected):
            for req in byid[pid].get("requires", []):
                if req not in selected:
                    selected.append(req); changed = True
    return sorted(set(selected), key=lambda x: PACK_ORDER.index(x) if x in PACK_ORDER else 999)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="")
    ap.add_argument("--tags", default="")
    ap.add_argument("--mode", default="edit", choices=["edit", "review", "audit", "complex", "instruction", "research", "info"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    tags = [t.strip() for t in a.tags.split(",") if t.strip()]
    m = load_manifest()
    if a.check:
        cases = [
            ("fix undefined pointer life in C++ memory", ["06-systems-memory-abi-binary", "01-edit-and-verification"], "edit", []),
            ("adjust React CSS canvas DPI typography", ["09-web-ui-client"], "edit", []),
            ("async thread teardown dispatch reentrancy", ["07-concurrency-async-lifecycle", "01-edit-and-verification"], "edit", []),
            ("rate limit auth crypto trust boundary", ["05-security-and-integrity", "01-edit-and-verification"], "edit", []),
            ("update copilot-instructions.md customization file", ["00-instruction-maintenance", "01-edit-and-verification"], "instruction", []),
            ("pipeline state machine simulation numerics geometry", ["08-pipelines-state-numerics"], "edit", []),
            ("review bug hunt audit", ["02-evidence-and-epistemics", "03-change-set-audit", "11-failure-catalogue"], "review", []),
            ("verify external claim benchmark version", ["02-evidence-and-epistemics", "04-guards-refusals-exits", "12-addenda-universal"], "research", ["06-systems-memory-abi-binary"]),
            ("plain informational question", [], "info", ["01-edit-and-verification", "02-evidence-and-epistemics"]),
            ("cleanup README typo", ["01-edit-and-verification"], "edit", ["05-security-and-integrity", "06-systems-memory-abi-binary", "09-web-ui-client"]),
            ("specialize agent-state.md ledger and backup baselines", ["00-instruction-maintenance", "01-edit-and-verification"], "edit", []),
        ]
        ok = True
        for task, expected, mode, forbidden in cases:
            got = route(task, [], mode)
            missing = [e for e in expected if e not in got]
            bad = [e for e in forbidden if e in got]
            if missing or bad:
                print(f"FAIL route [{mode}] {task!r}: missing {missing}; forbidden-present {bad}; got {got}")

                ok = False
        if not ok:
            sys.exit(1)
        print(f"load_rules --check: PASS ({len(cases)} route cases)")
        return
    if not a.task and not tags:
        ap.error("--task or --tags required (or --check)")
    sel = route(a.task, tags, a.mode)
    missing = [p for p in sel if not (ROOT / "rules/packs" / f"{p}.md").is_file()]
    if missing:
        print("ERROR: selected pack file(s) missing: " + ", ".join(missing), file=sys.stderr)
        return 1
    if a.json:
        print(json.dumps({"mode": a.mode, "packs": sel, "paths": [public_path(f"rules/packs/{p}.md") for p in sel]}, indent=2))
    else:
        print("Selected packs (read each in full before substantive action):")
        for p in sel:
            print(f"- {p} ({public_path(f'rules/packs/{p}.md')})")
        if a.mode == "edit":
            print("Note: T2 (02-evidence-and-epistemics, 03-change-set-audit) is required before the verification/completion gate.")

if __name__ == "__main__":
    sys.exit(main())

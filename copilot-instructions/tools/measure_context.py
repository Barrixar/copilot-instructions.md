"""Measure bytes, lines, and estimated tokens for cores, packs, profiles, and bundles; fail on hard caps."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import (ROOT, PROFILES, PACK_ORDER, pack_path, estimate_tokens, CAPS, PACK_META,
                          target_path, mirror_path, mirror_rel, public_path, required_root_targets)

def measure_file(p: Path):
    raw = p.read_bytes()
    text = raw.decode("utf-8")
    return len(raw), len(text.splitlines()), estimate_tokens(text)

def main():
    failures = []
    warnings = []
    print("Token estimator: conservative ceil(utf8_bytes / 4), estimator_version=conservative-bytes-4-v1; target tokenizers unavailable in this environment.")
    print("== Artifacts ==")
    sizes = {}
    for rel in [".github/copilot-instructions.md", "GEMINI.md"]:
        p = mirror_path(rel)
        label = public_path(mirror_rel(rel))
        if not p.exists():
            failures.append(f"missing generated target {label}")
            continue
        b, l, t = measure_file(p)
        sizes[rel] = b
        if rel == ".github/copilot-instructions.md":
            sizes["copilot-instructions.md"] = b
        print(f"{label}: {b} bytes, {l} lines, ~{t} tokens")
    for pid in PACK_ORDER:
        p = pack_path(pid)
        if not p.exists():
            failures.append(f"missing pack {pid}")
            continue
        b, l, t = measure_file(p)
        sizes[pid] = b
        status = "OK"
        if b > CAPS["pack"]["hard_bytes"] or t > CAPS["pack"]["hard_tokens"]:
            status = "FAIL"; failures.append(f"pack {pid} over hard cap: {b} B / ~{t} tok")
        elif b > CAPS["pack"]["target_bytes"]:
            status = "WARN-target"
        print(f"pack {pid}: {b} bytes, {l} lines, ~{t} tokens [{status}]")

    def check_core(rel, key):
        p = mirror_path(rel)
        if not p.exists(): return
        b, l, t = measure_file(p)
        c = CAPS[key]
        if b > c["hard_bytes"] or t > c["hard_tokens"]:
            failures.append(f"core {public_path(mirror_rel(rel))} over hard cap: {b} B / ~{t} tok (hard {c['hard_bytes']} B / {c['hard_tokens']} tok)")
        elif b > c["target_bytes"] or t > c["target_tokens"]:
            warnings.append(f"core {public_path(mirror_rel(rel))} above target: {b} B / ~{t} tok (target {c['target_bytes']} B / {c['target_tokens']} tok)")
    print("\n== Platform cores ==")
    check_core(".github/copilot-instructions.md", "core_vscode")
    check_core("GEMINI.md", "core_gemini")

    # required generated root entry points must match package mirrors
    try:
        required_roots = required_root_targets()
    except ValueError as exc:
        failures.append(f"installed-platforms.json is {exc}")
        required_roots = {".github/copilot-instructions.md", "GEMINI.md"}
    for rel, mirror_rel_path in [(".github/copilot-instructions.md", "copilot-instructions.md"),
                                 ("GEMINI.md", "GEMINI.md")]:
        if rel not in required_roots:
            continue
        root_copy = target_path(rel)
        package_mirror = ROOT / mirror_rel_path
        if not root_copy.exists():
            failures.append(f"missing required root entry {rel}")
        elif package_mirror.exists() and root_copy.read_bytes() != package_mirror.read_bytes():
            failures.append(f"{rel} differs from package mirror {public_path(mirror_rel_path)}")

    # profiles (defined once in rules_common.PROFILES)
    def profile_size(packs, core_bytes):
        b = core_bytes + sum(sizes.get(p, 0) for p in packs)
        return b, (b + 3) // 4
    core_b = max(sizes.get(".github/copilot-instructions.md", 0), sizes.get("GEMINI.md", 0))
    print("\n== Tiers ==")
    for tier in ("T1", "T2", "T3"):
        ids = [p["id"] for p in PACK_META if p["tier"] == tier]
        print(f"tier {tier}: {', '.join(ids)}")

    print("\n== Profiles (worst-case core bytes + selected packs) ==")
    for name, entries in PROFILES.items():
        packs = [p for p in entries if p != "core"]
        if name == "core_only":
            b, t = core_b, (core_b + 3) // 4
            print(f"profile core_only: {b} bytes, ~{t} tokens [OK]")
            print("  packs: core")
            continue
        b, t = profile_size(packs, core_b)
        if name == "full_audit":
            cap = CAPS["profile_full"]
        elif name == "t2_review":
            cap = CAPS["profile_t2"]
        else:
            cap = CAPS["profile_t1"]
        status = "OK"
        if b > cap["hard_bytes"] or t > cap["hard_tokens"]:
            status = "FAIL"; failures.append(f"profile {name} over hard cap: {b} B / ~{t} tok")
        elif b > cap["target_bytes"]:
            status = "WARN-target"
        print(f"profile {name}: {b} bytes, ~{t} tokens [{status}]")
        print(f"  packs: core, {', '.join(packs)}")

    print("\n== Bundles ==")
    for rel in ["dist/copilot-instructions.full.md", "dist/GEMINI.full.md"]:
        p = target_path(rel)
        if not p.exists():
            warnings.append(f"bundle {rel} not built yet")
            continue
        b, l, t = measure_file(p)
        status = "OK"
        if b > CAPS["bundle"]["hard_bytes"] or t > CAPS["bundle"]["hard_tokens"]:
            status = "FAIL"; failures.append(f"bundle {rel} over hard cap: {b} B / ~{t} tok")
        elif b > CAPS["bundle"]["target_bytes"]:
            status = "WARN-target"
        text = p.read_text(encoding="utf-8")
        for pid in PACK_ORDER:
            if f"INLINE PACK {pid}" not in text:
                failures.append(f"bundle {rel} missing inline pack marker {pid}")
        print(f"bundle {rel}: {b} bytes, {l} lines, ~{t} tokens [{status}]")

    if warnings:
        print("\nWARNINGS:")
        for w in warnings: print(" -", w)
    if failures:
        print("\nFAILURES:")
        for f in failures: print(" -", f)
        sys.exit(1)
    print("\nmeasure_context: PASS (hard caps)")

if __name__ == "__main__":
    main()

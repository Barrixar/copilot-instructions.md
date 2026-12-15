"""Build generated platform cores, package mirrors, single-file fallback bundles, and hashes."""
from __future__ import annotations
import hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import ROOT, REPO_ROOT, PACK_ORDER, RULESET_VERSION, pack_path, load_manifest, public_path

COPILOT_HEADER = "Author: Barrixar // Project URL: https://github.com/Barrixar/copilot-instructions.md // License: The Unlicense\n\n# Copilot Agent — Mandatory Quality Discipline (Tiered Edition)\n\n"
GEMINI_HEADER = "Author: Barrixar (Optimized for Google Antigravity & Gemini 4) // Project URL: https://github.com/Barrixar/copilot-instructions.md // License: The Unlicense\n\n# Gemini 4 — Mandatory Quality Discipline (Antigravity Edition, Tiered)\n\n"

def read_core(rel):
    p = ROOT / "rules" / rel
    return p.read_text(encoding="utf-8").rstrip() + "\n\n"

def pack_index(manifest):
    lines = []
    for p in manifest["packs"]:
        lines.append(f"- {p['id']} ({p['tier']}) {p['title']}: {', '.join(p['triggers'])} [{public_path(p['path'])}]")
    return "\n".join(lines) + "\n"

def hazard_menu(manifest):
    lines = []
    for h in manifest["hazards"]:
        lines.append(f"- {h['id']} {h['title']} [{h['pack'][:2]}; {', '.join(h['check'])}]")
    return "\n".join(lines) + "\n"

def expand_placeholders(text, manifest):
    return text.replace("<!-- PACK_TRIGGER_INDEX -->", pack_index(manifest)).replace("<!-- HAZARD_MENU -->", hazard_menu(manifest))

def verify_exact_phrases(text: str, platform: str, label: str) -> None:
    reg = json.loads((ROOT / "rules/core/exact-phrases.json").read_text(encoding="utf-8"))
    allowed = {"vscode": {"both", "vscode", "vscode-copilot"},
               "gemini": {"both", "gemini", "antigravity-gemini"}}[platform]
    for ph in reg.get("phrases", []):
        if ph.get("platform") not in allowed:
            continue
        if ph.get("exact") and ph["exact"] not in text:
            raise ValueError(f"{label} missing exact phrase {ph['id']}: {ph['exact']!r}")
        if ph.get("pattern") and not re.search(ph["pattern"], text):
            raise ValueError(f"{label} missing exact phrase pattern {ph['id']}: {ph['pattern']!r}")

def build_core(platform: str, manifest) -> str:
    header = COPILOT_HEADER if platform == "vscode" else GEMINI_HEADER
    parts = [header]
    for rel in ["core/protocol.md", "core/universal-kernel.md", "core/router.md", "core/output-contract.md",
                "core/platform-vscode.md" if platform == "vscode" else "core/platform-antigravity.md"]:
        parts.append(read_core(rel))
    text = "".join(parts)
    text = expand_placeholders(text, manifest)
    verify_exact_phrases(text, platform, f"generated {platform} core")
    return text.rstrip() + "\n"

def build_bundle(platform: str, manifest, core_text: str) -> str:
    header = COPILOT_HEADER if platform == "vscode" else GEMINI_HEADER
    parts = [header,
             f"> **Inline bundle mode.** This single-file fallback contains the complete core and all rule packs. "
             f"No external pack reads are required; record `PackReads: inline-bundle@{RULESET_VERSION} (path=<this file>, lines=<n>, anchor=<heading>)` and apply the same routing, pre-action, and completion gates as the installed tree.\n\n"]
    parts.append(core_text.replace(header, "", 1).lstrip("\n") + "\n")
    parts.append("---\n\n# Pre-send Self-Check Reconciliation\n\n")
    parts.append(read_core("core/self-check-reconciliation.md"))
    parts.append("---\n\n# Inline Rule Packs\n\n")
    for pid in PACK_ORDER:
        p = pack_path(pid)
        parts.append(f"\n<!-- INLINE PACK {pid} -->\n\n")
        parts.append(p.read_text(encoding="utf-8").strip() + "\n\n")
    return "".join(parts).rstrip() + "\n"

def build_targets():
    manifest = load_manifest()
    vscode = build_core("vscode", manifest)
    gemini = build_core("gemini", manifest)
    targets = {
        ".github/copilot-instructions.md": vscode,
        "GEMINI.md": gemini,
        public_path("copilot-instructions.md"): vscode,
        public_path("GEMINI.md"): gemini,
        public_path("dist/copilot-instructions.full.md"): build_bundle("vscode", manifest, vscode),
        public_path("dist/GEMINI.full.md"): build_bundle("gemini", manifest, gemini),
    }
    return targets


def main():
    targets = build_targets()
    for rel, content in targets.items():
        p = REPO_ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {rel} ({len(content.encode('utf-8'))} bytes, {content.count(chr(10))} lines)")
    sums = []
    for rel in ["dist/copilot-instructions.full.md", "dist/GEMINI.full.md"]:
        data = (ROOT / rel).read_bytes()
        sums.append(f"{hashlib.sha256(data).hexdigest()} *{rel}")
    (ROOT / "dist" / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {public_path('dist/SHA256SUMS')}")

if __name__ == "__main__":
    main()

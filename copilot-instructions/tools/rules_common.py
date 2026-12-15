"""Shared metadata, parsing, and size helpers for the rule corpus tools."""
from __future__ import annotations
from pathlib import Path
import hashlib, json, math, re

ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = ROOT.parent
PACKAGE_NAME = ROOT.name
RULES = ROOT / "rules"
PACKS = RULES / "packs"
CORE = RULES / "core"


def public_path(rel: str) -> str:
    rel = rel.replace("\\", "/").lstrip("/")
    prefix = PACKAGE_NAME + "/"
    return rel if rel.startswith(prefix) else prefix + rel


def mirror_rel(rel: str) -> str:
    rel = rel.replace("\\", "/")
    return "copilot-instructions.md" if rel == ".github/copilot-instructions.md" else rel


def mirror_path(rel: str) -> Path:
    """Resolve a generated core/bundle mirror inside the package root."""
    return ROOT / mirror_rel(rel)


def target_path(rel: str) -> Path:
    """Resolve a generated target relative to the repository/package layout."""
    rel = rel.replace("\\", "/")
    if rel in (".github/copilot-instructions.md", "GEMINI.md"):
        return REPO_ROOT / rel
    return ROOT / rel


ROOT_TARGET_PLATFORMS = {".github/copilot-instructions.md": "copilot", "GEMINI.md": "gemini"}

PROJECT_ROOT_DOC_SIGNATURES = {
    "README.md": "# `copilot-instructions.md` & `GEMINI.md`",
    "MAINTAINING.md": "This is the repository-level maintenance guide for changing the instruction corpus,",
    "DEPLOYMENT.md": "The project keeps all runtime support assets inside one package folder: `copilot-instructions/`.",
    "MIGRATION.md": "Migration Notes - Tiered Rule Corpus",
    "CHANGELOG.md": "## 2026.12.1 - Tiered rule corpus compaction",
    "LICENSE": "This is free and unencumbered software released into the public domain.",
}
SOURCE_CHECKOUT_DOC_NAMES = ("README.md", "MAINTAINING.md", "DEPLOYMENT.md", "MIGRATION.md", "CHANGELOG.md")


def is_project_root_doc(path: Path) -> bool:
    signature = PROJECT_ROOT_DOC_SIGNATURES.get(path.name)
    if not signature or not path.is_file():
        return False
    try:
        return signature in path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return False


def project_root_docs():
    names = PROJECT_ROOT_DOC_SIGNATURES if is_source_checkout() else SOURCE_CHECKOUT_DOC_NAMES
    return [REPO_ROOT / name for name in names if is_project_root_doc(REPO_ROOT / name)]


def is_source_checkout() -> bool:
    """True for this repository checkout (unique project docs or package CI workflow present)."""
    if any(is_project_root_doc(REPO_ROOT / name) for name in SOURCE_CHECKOUT_DOC_NAMES):
        return True
    workflow = REPO_ROOT / ".github" / "workflows" / "validate.yml"
    if not workflow.is_file():
        return False
    try:
        text = workflow.read_text(encoding="utf-8")
        return "name: Validate Rule Corpus" in text and "copilot-instructions/tools/validate_rules.py" in text
    except (OSError, UnicodeError):
        return False


def required_root_targets():
    """Return the root entry targets required for this checkout/install."""
    marker = ROOT / "installed-platforms.json"
    if not marker.exists():
        return set(ROOT_TARGET_PLATFORMS)
    try:
        data = json.loads(marker.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"unreadable: {exc}") from exc
    platforms = data.get("platforms") if isinstance(data, dict) else None
    if not isinstance(platforms, list) or not platforms or any(p not in {"copilot", "gemini"} for p in platforms):
        raise ValueError(f"malformed: {data!r}")
    return {rel for rel, platform in ROOT_TARGET_PLATFORMS.items() if platform in platforms}

RULESET_VERSION = "2026.12.2"
SCHEMA_VERSION = "1.0.0"

PACK_META = [
    {"id": "01-edit-and-verification", "title": "Edit and Verification Kernel", "tier": "T1",
     "triggers": ["edit", "code change", "refactor", "bug fix", "verification", "regression", "tests", "comments", "trigger protocol"],
     "requires": ["04-guards-refusals-exits", "11-failure-catalogue", "12-addenda-universal"], "see_also": ["02-evidence-and-epistemics", "03-change-set-audit"]},
    {"id": "02-evidence-and-epistemics", "title": "Evidence and Epistemics", "tier": "T2",
     "triggers": ["evidence", "epistemics", "verification", "review", "audit", "research", "external claim", "failure class", "code review"],
     "requires": [], "see_also": ["03-change-set-audit", "01-edit-and-verification"]},
    {"id": "03-change-set-audit", "title": "Change-Set Audit and Verification Discipline", "tier": "T2",
     "triggers": ["change set", "audit", "review", "multi-edit", "diff", "span", "rationale", "proof", "annotation", "write-back", "disclosure"],
     "requires": [], "see_also": ["02-evidence-and-epistemics", "01-edit-and-verification"]},
    {"id": "04-guards-refusals-exits", "title": "Guards, Refusals and Exit Invariants", "tier": "T1",
     "triggers": ["guard", "refusal", "exit", "early return", "fallback", "decode", "parser", "validation", "bounds", "membership"],
     "requires": [], "see_also": ["01-edit-and-verification", "03-change-set-audit"]},
    {"id": "05-security-and-integrity", "title": "Security and Integrity", "tier": "T3",
     "triggers": ["security", "auth", "authorization", "crypto", "validation", "trust boundary", "integrity", "rate limit", "secret", "session", "audit gate"],
     "requires": ["01-edit-and-verification"], "see_also": ["06-systems-memory-abi-binary", "03-change-set-audit"]},
    {"id": "06-systems-memory-abi-binary", "title": "Systems, Memory, ABI and Binary", "tier": "T3",
     "triggers": ["C++", "Rust", "C", "Zig", "Go", "memory", "pointer", "ABI", "binary", "syscall", "OS API", "compiler", "linker", "layout", "span", "buffer", "unwind", "patch"],
     "requires": ["01-edit-and-verification"], "see_also": ["07-concurrency-async-lifecycle"]},
    {"id": "07-concurrency-async-lifecycle", "title": "Concurrency, Async and Lifecycle", "tier": "T3",
     "triggers": ["thread", "async", "concurrency", "event loop", "queue", "lifecycle", "dispatch", "teardown", "reentrancy", "callback", "scheduler", "destruction"],
     "requires": ["01-edit-and-verification"], "see_also": ["06-systems-memory-abi-binary", "08-pipelines-state-numerics"]},
    {"id": "08-pipelines-state-numerics", "title": "Pipelines, State Machines and Numerics", "tier": "T3",
     "triggers": ["state machine", "pipeline", "simulation", "numeric", "geometry", "vector", "accumulator", "topology", "invariant", "transform", "phase", "physics"],
     "requires": ["01-edit-and-verification"], "see_also": ["07-concurrency-async-lifecycle"]},
    {"id": "09-web-ui-client", "title": "Web, UI and Client", "tier": "T3",
     "triggers": ["JavaScript", "TypeScript", "CSS", "HTML", "React", "Vue", "UI", "canvas", "DOM", "browser", "DPI", "input", "render", "window", "modal"],
     "requires": ["01-edit-and-verification"], "see_also": ["10-general-swe-modernization"]},
    {"id": "10-general-swe-modernization", "title": "General SWE and Modernization", "tier": "T3",
     "triggers": ["API", "SDK", "framework", "refactor", "modernization", "legacy", "Python", "Java", "backend", "interface", "declarative", "feature"],
     "requires": ["01-edit-and-verification"], "see_also": ["02-evidence-and-epistemics"]},
    {"id": "11-failure-catalogue", "title": "Failure-Class Catalogue", "tier": "T1",
     "triggers": ["failure catalogue", "bug hunt", "review", "audit", "regression", "defect enumeration"],
     "requires": [], "see_also": ["01-edit-and-verification"]},
    {"id": "12-addenda-universal", "title": "Universal Rule 0.58 Addenda", "tier": "T1",
     "triggers": ["universal", "anti-satisficing", "pre-write", "modernization", "architecture", "standards", "dependency", "interface", "exhaustion"],
     "requires": [], "see_also": ["01-edit-and-verification"]},
    {"id": "00-instruction-maintenance", "title": "Instruction Maintenance and Core Protocol Records", "tier": "T3",
     "triggers": ["instruction file", "customization", "copilot-instructions", "GEMINI.md", "AGENTS.md", "rules maintenance", "customization file", "agent-state"],
     "requires": ["01-edit-and-verification"], "see_also": ["12-addenda-universal"]},
]
PACK_BY_ID = {p["id"]: p for p in PACK_META}
PACK_ORDER = [p["id"] for p in PACK_META]

PROFILES = {
    "core_only": ["core"],
    "t1_edit": ["core", "01-edit-and-verification", "04-guards-refusals-exits",
                "11-failure-catalogue", "12-addenda-universal", "10-general-swe-modernization"],
    "t1_security": ["core", "01-edit-and-verification", "04-guards-refusals-exits",
                    "11-failure-catalogue", "12-addenda-universal", "05-security-and-integrity"],
    "t1_systems": ["core", "01-edit-and-verification", "04-guards-refusals-exits",
                   "11-failure-catalogue", "12-addenda-universal", "06-systems-memory-abi-binary"],
    "t1_concurrency": ["core", "01-edit-and-verification", "04-guards-refusals-exits",
                       "11-failure-catalogue", "12-addenda-universal", "07-concurrency-async-lifecycle"],
    "research": ["core", "02-evidence-and-epistemics", "04-guards-refusals-exits", "12-addenda-universal"],
    "t2_review": ["core", "01-edit-and-verification", "04-guards-refusals-exits",
                  "11-failure-catalogue", "12-addenda-universal", "10-general-swe-modernization",
                  "02-evidence-and-epistemics", "03-change-set-audit"],
    "full_audit": ["core"] + PACK_ORDER,
}

CORE_FILES = [
    "rules/core/protocol.md",
    "rules/core/universal-kernel.md",
    "rules/core/router.md",
    "rules/core/output-contract.md",
    "rules/core/self-check-reconciliation.md",
    "rules/core/platform-vscode.md",
    "rules/core/platform-antigravity.md",
    "rules/core/exact-phrases.json",
]

SHORTHAND = {
    "@@ALL-SCOPE": "every language/platform/framework/architecture; omitted example is not exemption.",
    "@@NO-EXEMPT": "old, widely used, pre-existing, documented, or build-passing code earns no exemption; only named code path or quoted authority exempts.",
    "@@EVIDENCE": "inspectable artifact: file/line + quote, command + output, search scope + count, or derivation.",
    "@@FAIL-SIG": "recognizable failure shape to test for.",
    "@@OWNER": "the one rule/addendum owning an obligation; others cross-reference.",
}

# Byte budgets (hard caps) and targets in bytes; tokens estimated conservatively at 4 bytes/token.
KB = 1000
CAPS = {
    "core_vscode": {"hard_bytes": 30 * KB, "target_bytes": 26 * KB, "hard_tokens": 10000, "target_tokens": 8000, "min_target": 18 * KB},
    "core_gemini": {"hard_bytes": 22000, "target_bytes": 20 * KB, "hard_tokens": 7000, "target_tokens": 5500, "min_target": 14 * KB},
    "pack": {"hard_bytes": 32 * KB, "target_bytes": 24 * KB, "hard_tokens": 8000, "min_target": 10 * KB},
    "profile_t1": {"hard_bytes": 190 * KB, "target_bytes": 146 * KB, "hard_tokens": 50000, "target_tokens": 38000},
    "profile_t2": {"hard_bytes": 260 * KB, "target_bytes": 200 * KB, "hard_tokens": 65000, "target_tokens": 50000},
    "profile_full": {"hard_bytes": 500 * KB, "target_bytes": 420 * KB, "hard_tokens": 125000, "target_tokens": 105000},
    "bundle": {"hard_bytes": 500 * KB, "target_bytes": 420 * KB, "hard_tokens": 125000, "target_tokens": 105000},
}

def estimate_tokens(text: str) -> int:
    """Documented conservative estimator when no target tokenizer is installed: ceil(utf8_bytes / 4)."""
    return math.ceil(len(text.encode("utf-8")) / 4)

RECORD_HEADING_RE = re.compile(r"^### (.+?) / ((?:R|A|F|C|T|AX|G)-[A-Za-z0-9.-]+) \[(P[0-2])\](?: - (.*))?$")
F_ITEM_RE = re.compile(r"^- (F-\d{3}): (.*)$")

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def parse_records_from_file(path: Path):
    """Return ordered list of records {id, legacy, severity, title, content, line_start, line_end}."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    out = []
    cur = None
    for i, line in enumerate(lines):
        m = RECORD_HEADING_RE.match(line.rstrip("\n"))
        fm = F_ITEM_RE.match(line.rstrip("\n"))
        if m:
            if cur: out.append(cur)
            cur = {"id": m.group(2), "legacy": m.group(1).strip(), "severity": m.group(3),
                   "title": (m.group(4) or m.group(1)).strip(), "line_start": i + 1, "lines": [line]}
        elif fm:
            if cur: out.append(cur)
            cur = {"id": fm.group(1), "legacy": f"Rule 29 Item {int(fm.group(1).split('-')[1])}",
                   "severity": "P1", "title": fm.group(2).strip(), "line_start": i + 1, "lines": [line]}
        elif cur is not None:
            # stop a record body at the next markdown heading of level <=3 or separator
            if re.match(r"^#{1,3} ", line) or line.strip() == "---":
                cur["lines"].append(line) if line.strip() == "---" else None
                out.append(cur); cur = None
            else:
                cur["lines"].append(line)
    if cur: out.append(cur)
    for r in out:
        content = "".join(r.pop("lines"))
        r["content"] = content.rstrip("\n") + "\n"
        r["content_hash"] = sha256_text(r["content"])
        r["bytes"] = len(r["content"].encode("utf-8"))
    return out

def pack_path(pack_id: str) -> Path:
    return PACKS / f"{pack_id}.md"

def load_manifest():
    return json.loads((RULES / "manifest.json").read_text(encoding="utf-8"))

"""Validate the compacted rule corpus, generated targets, bundles, archive, and legacy map."""
from __future__ import annotations
import hashlib, json, re, sys, tarfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import (ROOT, REPO_ROOT, RULES, CORE, PACKS, CAPS, PACK_META, PACK_ORDER, PACK_BY_ID,
                          PROFILES, RULESET_VERSION, SCHEMA_VERSION, SHORTHAND, load_manifest,
                          pack_path, parse_records_from_file, sha256_text, target_path, public_path,
                          mirror_path, ROOT_TARGET_PLATFORMS, PACKAGE_NAME, project_root_docs,
                          PROJECT_ROOT_DOC_SIGNATURES, is_project_root_doc, is_source_checkout,
                          required_root_targets as shared_required_root_targets)
import build_instruction_bundles as bib
import measure_context as mc

ERRORS: list[str] = []

def fail(msg: str):
    ERRORS.append(msg)

def _id_ok(token, ids, aliases=None):
    if token in ids or (aliases and token in aliases):
        return True
    # legacy checklist sublabels appear inside Rule 5 Checklist headings
    if token in {"A-pre", "D-pre"}:
        return True
    # compound range forms: R-75-R-83, R-135-137, R-98.1-98.11, R-0.10.1-6
    parts = re.split(r"(?<=[A-Za-z0-9])-(?=(?:R|A|F|C|T|AX|G)-)", token)
    if len(parts) > 1:
        return all(_id_ok(p, ids, aliases) for p in parts)
    mrange = re.match(r"^((?:R|A|F|C)-[A-Za-z0-9.]+?)-(\d+(?:\.\d+)?)$", token)
    if mrange:
        start, suf = mrange.group(1), mrange.group(2)
        if "." in suf:
            end = token.split("-", 1)[0] + "-" + suf
        elif "." in start:
            end = start.rsplit(".", 1)[0] + "." + suf
        else:
            end = token.split("-", 1)[0] + "-" + suf
        return _id_ok(start, ids, aliases) and _id_ok(end, ids, aliases)
    if "." in token:
        prefix, *suffix = token.split(".")
        return prefix in ids and all(p.isdigit() for p in suffix)
    return False

def check_manifest_schema(manifest):
    required_top = ["schema_version", "ruleset_version", "legacy_baseline", "packs", "core_files",
                    "tiers", "shorthand", "exact_phrases", "self_check", "precedence", "hazards",
                    "profiles", "legacy_map", "index", "records"]
    for key in required_top:
        if key not in manifest:
            fail(f"manifest missing top-level key {key}")
    rec_fields = ["id", "legacy", "title", "pack", "owner", "severity", "triggers",
                  "requires", "see_also", "status", "supersedes", "aliases",
                  "schema_version", "content_hash"]
    ids = set()
    alias_owner = {}
    legacy_owner = {}
    for r in manifest.get("records", []):
        rid = r.get("id")
        if rid in ids:
            fail(f"manifest duplicate record id {rid}")
        ids.add(rid)
        legacy = r.get("legacy")
        if isinstance(legacy, str) and legacy:
            if legacy in legacy_owner and legacy_owner[legacy] != rid:
                fail(f"legacy label {legacy!r} owned by both {legacy_owner[legacy]} and {rid}")
            legacy_owner[legacy] = rid
        for f in rec_fields:
            if f not in r:
                fail(f"record {rid} missing field {f}")
        for text_field in ("id", "legacy", "title", "pack", "owner", "content_hash"):
            if not isinstance(r.get(text_field), str) or not r.get(text_field).strip():
                fail(f"record {rid} empty or non-string {text_field}")
        if r.get("severity") not in {"P0", "P1", "P2"}:
            fail(f"record {rid} bad severity {r.get('severity')}")
        if r.get("status") not in {"active", "deprecated", "superseded"}:
            fail(f"record {rid} bad status {r.get('status')}")
        if r.get("schema_version") != SCHEMA_VERSION:
            fail(f"record {rid} schema_version mismatch")
        if not isinstance(r.get("triggers"), list) or not r.get("triggers"):
            fail(f"record {rid} triggers must be non-empty list")
        if not isinstance(r.get("see_also"), list) or not isinstance(r.get("requires"), list):
            fail(f"record {rid} see_also/requires must be lists")
        owner = r.get("owner", "")
        if owner and not (ROOT / owner).exists():
            fail(f"record {rid} owner path missing: {owner}")
        for a in r.get("aliases", []) or []:
            if not isinstance(a, str) or not a.strip():
                fail(f"record {rid} empty alias")
                continue
            if a in ids:
                fail(f"alias {a} on {rid} duplicates an existing record id")
            if a in alias_owner and alias_owner[a] != rid:
                fail(f"duplicate alias {a} owned by {alias_owner[a]} and {rid}")
            alias_owner[a] = rid
    if manifest.get("ruleset_version") != RULESET_VERSION:
        fail("manifest ruleset_version mismatch")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        fail("manifest schema_version mismatch")
    final_ids = set(ids)
    for r in manifest.get("records", []):
        rid = r.get("id")
        for a in r.get("aliases", []) or []:
            if a in final_ids:
                fail(f"alias {a} on {rid} duplicates a real record id")
        for sup in r.get("supersedes", []) or []:
            if not isinstance(sup, str) or not _id_ok(sup, final_ids, alias_owner):
                fail(f"record {rid} supersedes unknown id {sup}")
    # packs exact match
    packs = manifest.get("packs", [])
    if [p.get("id") for p in packs] != PACK_ORDER:
        fail("manifest packs list does not exactly match PACK_ORDER")
    for p in packs:
        pid = p.get("id", "")
        meta = PACK_BY_ID.get(pid)
        if not meta:
            fail(f"manifest pack {pid} unknown")
            continue
        if p.get("tier") != meta["tier"]:
            fail(f"manifest pack {pid} tier mismatch")
        if not (ROOT / p.get("path", "")).is_file():
            fail(f"manifest pack path missing for {pid}: {p.get('path')}")
        if p.get("title") != meta["title"] or p.get("triggers") != meta["triggers"]:
            fail(f"manifest pack {pid} metadata differs from PACK_META")
        if p.get("requires") != meta["requires"] or p.get("see_also") != meta["see_also"]:
            fail(f"manifest pack {pid} requires/see_also differs from PACK_META")
        if p.get("budget_bytes_hard") != CAPS["pack"]["hard_bytes"] or p.get("budget_bytes_target") != CAPS["pack"]["target_bytes"]:
            fail(f"manifest pack {pid} budget metadata differs from CAPS")
    # core files
    for rel in manifest.get("core_files", []):
        if not (ROOT / rel).is_file():
            fail(f"manifest core file missing: {rel}")
    actual_core = {p.relative_to(ROOT).as_posix() for p in (RULES / "core").iterdir() if p.is_file()}
    if set(manifest.get("core_files", [])) != actual_core:
        fail(f"manifest core_files differs from rules/core contents: {sorted(actual_core)}")
    # tiers
    tiers = manifest.get("tiers", {})
    if set(tiers) != {"T0", "T1", "T2", "T3"}:
        fail("manifest tiers must define T0-T3")
    for tier in ("T1", "T2", "T3"):
        expected = [p["id"] for p in PACK_META if p["tier"] == tier]
        if tiers.get(tier) != expected:
            fail(f"manifest tier {tier} does not match PACK_META")
    # profiles
    if manifest.get("profiles") != PROFILES:
        fail("manifest profiles differ from rules_common.PROFILES")
    # shorthand and definitions
    if manifest.get("shorthand") != SHORTHAND:
        fail("manifest shorthand differs from rules_common.SHORTHAND")
    kernel = (ROOT / "rules/core/universal-kernel.md").read_text(encoding="utf-8")
    for token, definition in SHORTHAND.items():
        if token not in kernel:
            fail(f"shorthand {token} missing from universal-kernel.md")
        if kernel.count(token) != 1:
            fail(f"shorthand {token} must be defined exactly once in universal-kernel.md (found {kernel.count(token)})")
        if definition not in kernel:
            fail(f"shorthand {token} definition text drift in universal-kernel.md")
    # precedence
    for pr in manifest.get("precedence", []):
        for key in ("subject", "owner", "overlap", "precedence"):
            if key not in pr:
                fail(f"precedence row missing {key}")
        for x in [pr.get("owner", "")] + list(pr.get("overlap", [])):
            if not _id_ok(x, ids, alias_owner):
                fail(f"precedence references unknown id {x}")
    # hazards
    hz = manifest.get("hazards", [])
    if not (30 <= len(hz) <= 40):
        fail(f"hazard menu must contain 30-40 entries (found {len(hz)})")
    seen_h = set()
    for h in hz:
        hid = h.get("id", "")
        if hid in seen_h:
            fail(f"duplicate hazard id {hid}")
        seen_h.add(hid)
        if hid not in ids:
            fail(f"hazard {hid} is not a manifest record")
        if h.get("pack") not in PACK_BY_ID:
            fail(f"hazard {hid} references unknown pack {h.get('pack')}")
        if not isinstance(h.get("check"), list) or not h.get("check"):
            fail(f"hazard {hid} check must be a non-empty list")
            continue
        for chk in h.get("check", []):
            if not _id_ok(chk, ids, alias_owner):
                fail(f"hazard {hid} references unknown check {chk}")
    for path_key in ("exact_phrases", "self_check", "legacy_map", "index"):
        if not (ROOT / manifest.get(path_key, "")).is_file():
            fail(f"manifest {path_key} path missing: {manifest.get(path_key)}")

def disk_records():
    out = []
    for pid in PACK_ORDER:
        p = pack_path(pid)
        if not p.exists():
            fail(f"missing pack file {p}")
            continue
        for r in parse_records_from_file(p):
            r["pack"] = pid
            r["owner"] = f"rules/packs/{pid}.md"
            out.append(r)
    return out

def _field_value(content, name):
    m = re.search(r"\*\*" + re.escape(name) + r":\*\*\s*(.*)", content)
    return m.group(1).strip() if m else ""

def check_disk_vs_manifest(manifest):
    manifest_by_id = {}
    for r in manifest.get("records", []):
        if r.get("id") in manifest_by_id:
            fail(f"manifest duplicate record id {r.get('id')}")
        manifest_by_id[r.get("id")] = r
    disk = disk_records()
    seen = {}
    for r in disk:
        if r["id"] in seen:
            fail(f"duplicate owner for {r['id']}: {seen[r['id']]} and {r['owner']}")
        seen[r["id"]] = r["owner"]
    disk_by_id = {r["id"]: r for r in disk}
    for rid, r in disk_by_id.items():
        mr = manifest_by_id.get(rid)
        if not mr:
            fail(f"disk record {rid} missing from manifest")
            continue
        if mr.get("content_hash") != r["content_hash"]:
            fail(f"content hash drift for {rid}: run copilot-instructions/tools/sync_rules_meta.py")
        if mr.get("pack") != r["pack"] or mr.get("owner") != r["owner"]:
            fail(f"owner mismatch for {rid}")
        if mr.get("severity") != r["severity"]:
            fail(f"severity mismatch for {rid}")
        if mr.get("title") != r["title"]:
            fail(f"title mismatch for {rid}: manifest={mr.get('title')!r} disk={r['title']!r}")
        if rid.startswith("F-"):
            if not r["title"] or len(r["title"]) < 8:
                fail(f"catalogue record {rid} has empty or overly short title")
            continue
        c = r["content"]
        for fld in ("TRIGGER", "MUST", "EVIDENCE", "RED FLAG", "REFS"):
            if f"**{fld}:**" not in c:
                fail(f"record {rid} missing schema field {fld}")
        ev = _field_value(c, "EVIDENCE")
        rf = _field_value(c, "RED FLAG")
        fs = _field_value(c, "REFS")
        for label, val in (("EVIDENCE", ev), ("RED FLAG", rf)):
            lower = val.lower().strip()
            if not val or lower in {"must", "must.", "none", "todo", "n/a"} or lower.startswith(("see must", "per must")):
                fail(f"record {rid} has placeholder {label}: {val!r}")
            if len(val) < 8:
                fail(f"record {rid} has overly short {label}: {val!r}")
        lower_refs = fs.lower().strip()
        if not fs or lower_refs in {"must", "must.", "none", "todo", "n/a"} or lower_refs.startswith(("see must", "per must")):
            fail(f"record {rid} has placeholder REFS: {fs!r}")
        if "**REFS:**" in rf:
            fail(f"record {rid} has REFS marker embedded inside RED FLAG")
    for rid in manifest_by_id:
        if rid not in disk_by_id:
            fail(f"manifest record {rid} not found on disk (owner {manifest_by_id[rid].get('owner')})")
    # pack size caps
    cap = CAPS["pack"]["hard_bytes"]
    for pid in PACK_ORDER:
        p = pack_path(pid)
        if p.exists() and p.stat().st_size > cap:
            fail(f"pack {pid} is {p.stat().st_size} B > hard cap {cap} B")

def baseline_member(name: str) -> str:
    tar = ROOT / "archive/legacy-instructions/legacy-editions.tar.gz"
    if not tar.exists():
        fail("archive tarball missing")
        return ""
    with tarfile.open(tar, "r:gz") as tf:
        return tf.extractfile(name).read().decode("utf-8")

def baseline_text():
    return baseline_member("copilot-instructions.md")

def baseline_first_line(name: str) -> str:
    text = baseline_member(name)
    return text.splitlines()[0] if text else ""

def check_legacy_coverage(manifest):
    text = baseline_text()
    if not text:
        return
    ids = {r["id"] for r in manifest.get("records", [])}
    # Rule headings in both baseline editions
    for edition in ("copilot-instructions.md", "GEMINI.md"):
        edition_text = baseline_member(edition)
        for line in edition_text.splitlines():
            m = re.match(r"^## Rule (\d+(?:\.\d+)?|2A)\b", line)
            if m:
                rid = "R-" + m.group(1)
                if rid not in ids:
                    fail(f"missing legacy rule record {rid} ({edition})")
            m2 = re.match(r"^### Rule (0\.10\.\d+)", line)
            if m2:
                rid = "R-" + m2.group(1)
                if rid not in ids:
                    fail(f"missing subrule record {rid} ({edition})")
            m3 = re.match(r"^### (2A\.\d+)\b", line)
            if m3:
                rid = "R-" + m3.group(1)
                if rid not in ids:
                    fail(f"missing 2A subrule record {rid} ({edition})")
    # 110 Rule 0.58 addenda
    for n in range(1, 111):
        rid = f"A-{n:03d}"
        if rid not in ids:
            fail(f"missing addendum record {rid}")
    # 143 catalogue items
    for n in range(1, 144):
        rid = f"F-{n:03d}"
        if rid not in ids:
            fail(f"missing catalogue item {rid}")
    # 42 checklist items
    letters = ["A-pre"] + [chr(c) for c in range(ord("A"), ord("Z") + 1)] + ["D-pre"]
    letters += [f"A{x}" for x in "ABCDEFGHIJKLMN"]
    for lab in letters:
        rid = f"C-{lab}"
        if rid not in ids:
            fail(f"missing checklist record {rid}")
    # triggers, gates, axioms
    for rid in ["T-regressions", "T-code-review", "T-noncompliance",
                "G-enforcement", "G-closing", "G-axioms", "G-scope-binding"] + [f"AX-{x}" for x in ["I", "II", "III", "IV", "V", "VI", "VII"]]:
        if rid not in ids:
            fail(f"missing record {rid}")
    for rid in ["R-start", "R-stepzero", "R-0.56a", "R-0.59a", "R-0.9a", "R-0.9b",
                "R-0.10.1", "R-0.10.2", "R-0.10.3", "R-0.10.4", "R-0.10.5", "R-0.10.6"]:
        if rid not in ids:
            fail(f"missing core protocol record {rid}")

def all_pack_text():
    chunks = []
    for pid in PACK_ORDER:
        p = pack_path(pid)
        if p.exists():
            chunks.append((p, p.read_text(encoding="utf-8")))
    for rel in ["rules/core/protocol.md", "rules/core/universal-kernel.md", "rules/core/router.md",
                "rules/core/output-contract.md", "rules/core/platform-vscode.md",
                "rules/core/platform-antigravity.md"]:
        p = ROOT / rel
        if p.exists():
            chunks.append((p, p.read_text(encoding="utf-8")))
    return chunks

def check_refs_and_shorthand(manifest):
    ids = {r["id"] for r in manifest.get("records", [])}
    aliases = {}
    for r in manifest.get("records", []):
        for a in r.get("aliases", []) or []:
            aliases[a] = r["id"]
    id_re = re.compile(r"(?<![A-Za-z0-9-])(?:R|A|F|C|T|AX|G)-[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*")
    for path, text in all_pack_text():
        for m in id_re.finditer(text):
            tok = m.group(0).rstrip(".,;:)")
            if not _id_ok(tok, ids, aliases):
                fail(f"unresolved reference {tok} in {path.relative_to(ROOT)}")
        for tok in re.findall(r"@@[A-Z-]+", text):
            if tok not in SHORTHAND:
                fail(f"unknown shorthand {tok} in {path.relative_to(ROOT)}")
    # see_also and aliases in manifest must resolve now that the full id set exists
    for r in manifest.get("records", []):
        rid = r.get("id")
        for dep in r.get("see_also", []) or []:
            if not _id_ok(dep, ids, aliases):
                fail(f"record {rid} see_also references unknown id {dep}")
        for a in r.get("aliases", []) or []:
            if a in aliases and aliases[a] != rid:
                fail(f"alias {a} resolves to both {aliases[a]} and {rid}")

def required_root_targets():
    try:
        return shared_required_root_targets()
    except ValueError as exc:
        fail(f"installed-platforms.json is {exc}")
        return set(ROOT_TARGET_PLATFORMS)

def check_exact_phrases_and_targets(manifest):
    reg = json.loads((ROOT / "rules/core/exact-phrases.json").read_text(encoding="utf-8"))
    if reg.get("schema_version") != SCHEMA_VERSION:
        fail("exact-phrases schema_version mismatch")
    seen_ids = set()
    for ph in reg.get("phrases", []):
        pid = ph.get("id")
        if not pid or pid in seen_ids:
            fail(f"exact phrase id missing or duplicate: {pid}")
        seen_ids.add(pid)
        if ph.get("platform") not in {"both", "vscode", "gemini", "vscode-copilot", "antigravity-gemini"}:
            fail(f"exact phrase {pid} has unknown platform {ph.get('platform')}")
        if not ph.get("exact") and not ph.get("pattern"):
            fail(f"exact phrase {pid} has neither exact nor pattern")
        if ph.get("pattern"):
            try:
                re.compile(ph["pattern"])
            except re.error as exc:
                fail(f"exact phrase {pid} invalid regex: {exc}")
    try:
        targets = bib.build_targets()
    except Exception as exc:
        fail(f"generated targets cannot be built: {exc}")
        return
    required_roots = required_root_targets()
    root_targets = set(ROOT_TARGET_PLATFORMS)
    for rel, content in targets.items():
        if rel in root_targets and rel not in required_roots:
            continue
        p = REPO_ROOT / rel
        if not p.exists():
            fail(f"generated target missing: {rel} (run copilot-instructions/tools/build_instruction_bundles.py)")
            continue
        if p.read_bytes() != content.encode("utf-8"):
            fail(f"generated target drift: {rel} (run copilot-instructions/tools/build_instruction_bundles.py)")
    cop = mirror_path(".github/copilot-instructions.md")
    gem = mirror_path("GEMINI.md")
    cop_root = target_path(".github/copilot-instructions.md")
    gem_root = target_path("GEMINI.md")
    if ".github/copilot-instructions.md" in required_roots and cop_root.exists() and cop.exists() and cop_root.read_bytes() != cop.read_bytes():
        fail(".github/copilot-instructions.md differs from package mirror copilot-instructions/copilot-instructions.md")
    if "GEMINI.md" in required_roots and gem_root.exists() and gem.exists() and gem_root.read_bytes() != gem.read_bytes():
        fail("GEMINI.md differs from package mirror copilot-instructions/GEMINI.md")
    if not cop.exists() or not gem.exists():
        return
    cu = cop.read_text(encoding="utf-8")
    gu = gem.read_text(encoding="utf-8")
    if not cu.startswith(bib.COPILOT_HEADER):
        fail("Copilot core header differs from generated header")
    if not gu.startswith(bib.GEMINI_HEADER):
        fail("GEMINI core header differs from generated header")
    if cu.splitlines()[0] != baseline_first_line("copilot-instructions.md"):
        fail("Copilot core author/project/license line differs from archived baseline")
    if gu.splitlines()[0] != baseline_first_line("GEMINI.md"):
        fail("GEMINI core author/project/license line differs from archived baseline")
    for ph in reg.get("phrases", []):
        platform = ph.get("platform", "both")
        def present(text):
            ok = (ph.get("exact", "") in text) if ph.get("exact") else True
            if ph.get("pattern"):
                ok = ok and bool(re.search(ph["pattern"], text))
            return ok
        if platform in ("both", "vscode", "vscode-copilot"):
            if not present(cu):
                fail(f"exact phrase missing in Copilot core: {ph['id']}")
            if not present((ROOT / "rules/core/platform-vscode.md").read_text(encoding="utf-8")):
                fail(f"exact phrase missing from Copilot adapter source: {ph['id']}")
        if platform in ("both", "gemini", "antigravity-gemini"):
            if not present(gu):
                fail(f"exact phrase missing in GEMINI core: {ph['id']}")
            if not present((ROOT / "rules/core/platform-antigravity.md").read_text(encoding="utf-8")):
                fail(f"exact phrase missing from Gemini adapter source: {ph['id']}")
    # core caps measured on actual disk bytes (platform line endings included)
    if cop.stat().st_size > CAPS["core_vscode"]["hard_bytes"]:
        fail(f"Copilot core {cop.stat().st_size} B exceeds hard cap")
    if gem.stat().st_size > CAPS["core_gemini"]["hard_bytes"]:
        fail(f"GEMINI core {gem.stat().st_size} B exceeds hard cap")
    # repository-relative rule and tool paths mentioned in generated cores must resolve
    for label, text in (("Copilot", cu), ("GEMINI", gu)):
        path_re = re.compile(r"(?<![A-Za-z0-9._/-])(?:(?P<prefix>" + re.escape(PACKAGE_NAME) +
                             r")/)?(?P<rel>(?:rules/(?:packs|core|reference|templates)|tools)/[A-Za-z0-9._/-]+)")
        for m in path_re.finditer(text):
            if not m.group("prefix"):
                fail(f"{label} core path missing {PACKAGE_NAME}/ prefix: {m.group('rel')}")
                continue
            rel = m.group("rel").rstrip(".,;:)`")
            if not (ROOT / rel).exists():
                fail(f"{label} core references missing path {rel}")
        for p in manifest.get("packs", []):
            ppath = public_path(p["path"])
            if ppath not in text or p["id"] not in text:
                fail(f"{label} core pack discovery missing {p['id']} / {ppath}")
    # shared core must be byte-identical in both generated targets; only headers/adapters differ
    shared = "".join(bib.read_core(rel) for rel in
                     ["core/protocol.md", "core/universal-kernel.md", "core/router.md", "core/output-contract.md"])
    shared = bib.expand_placeholders(shared, manifest)
    if shared not in cu or shared not in gu:
        fail("generated platform targets differ outside declared headers/adapters")

def check_index(manifest):
    p = ROOT / "rules/INDEX.md"
    if not p.exists():
        fail("rules/INDEX.md missing")
        return
    rows = {}
    index_text = p.read_text(encoding="utf-8")
    for line in index_text.splitlines():
        if not line.startswith("| ") or line.startswith("| Legacy ID") or re.match(r"^\|[-| ]+\|$", line):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) != 8:
            fail(f"INDEX.md malformed row: {line!r}")
            continue
        legacy, rid, title, pack, sev, trig, aliases, status = cols
        if rid in rows:
            fail(f"INDEX.md duplicate record row {rid}")
        rows[rid] = (legacy, title, pack, sev, trig, aliases, status)
    recs = manifest.get("records", [])
    for r in recs:
        rid = r.get("id")
        expected = (r.get("legacy"), r.get("title"), r.get("pack"), r.get("severity"),
                    ", ".join((r.get("triggers") or [])[:3]), "; ".join(r.get("aliases") or []),
                    r.get("status"))
        if rows.get(rid) != expected:
            fail(f"INDEX.md drift for {rid}: run copilot-instructions/tools/sync_rules_meta.py")
        for alias in r.get("aliases", []) or []:
            if alias not in index_text:
                fail(f"INDEX.md missing alias {alias!r} for {rid}")
    extra = set(rows) - {r.get("id") for r in recs}
    if extra:
        fail(f"INDEX.md contains unknown record rows: {sorted(extra)[:8]}")

def check_bundles():
    sums = ROOT / "dist" / "SHA256SUMS"
    if not sums.exists():
        fail("dist/SHA256SUMS missing")
        return
    recorded = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([0-9a-f]{64}) \*(.+)$", line)
        if not m:
            fail(f"dist/SHA256SUMS malformed line: {line!r}")
            continue
        recorded[m.group(2)] = m.group(1)
    expected_bundles = {"dist/copilot-instructions.full.md", "dist/GEMINI.full.md"}
    if set(recorded) != expected_bundles:
        fail(f"dist/SHA256SUMS row set differs from expected bundles: {sorted(recorded)}")
    reg = json.loads((ROOT / "rules/core/exact-phrases.json").read_text(encoding="utf-8"))
    for rel in sorted(expected_bundles):
        p = ROOT / rel
        if not p.exists():
            fail(f"missing bundle {rel}")
            continue
        reader = p.read_bytes()
        h = hashlib.sha256(reader).hexdigest()
        if recorded.get(rel) != h:
            fail(f"bundle hash mismatch for {rel}")
        if len(reader) > CAPS["bundle"]["hard_bytes"]:
            fail(f"bundle {rel} exceeds hard cap")
        txt = reader.decode("utf-8")
        header = bib.COPILOT_HEADER if "copilot" in rel else bib.GEMINI_HEADER
        if not txt.startswith(header):
            fail(f"bundle {rel} missing exact edition header")
        baseline_file = "copilot-instructions.md" if "copilot" in rel else "GEMINI.md"
        if txt.splitlines()[0] != baseline_first_line(baseline_file):
            fail(f"bundle {rel} author/project/license line differs from archived baseline")
        if "inline bundle mode" not in txt.lower() or f"inline-bundle@{RULESET_VERSION}" not in txt:
            fail(f"bundle {rel} missing inline bundle mode declaration")
        platform_set = ("both", "vscode", "vscode-copilot") if "copilot" in rel else ("both", "gemini", "antigravity-gemini")
        for ph in reg.get("phrases", []):
            if ph.get("platform") in platform_set:
                if ph.get("exact") and ph["exact"] not in txt:
                    fail(f"bundle {rel} missing exact phrase {ph['id']}")
                if ph.get("pattern") and not re.search(ph["pattern"], txt):
                    fail(f"bundle {rel} missing exact phrase pattern {ph['id']}")
        for pid in PACK_ORDER:
            if f"<!-- INLINE PACK {pid} -->" not in txt:
                fail(f"bundle {rel} missing inline pack marker {pid}")
            pack_text = pack_path(pid).read_text(encoding="utf-8").strip()
            if pack_text not in txt:
                fail(f"bundle {rel} does not contain full pack content for {pid}")

def check_archive():
    tar = ROOT / "archive/legacy-instructions/legacy-editions.tar.gz"
    sums = ROOT / "archive/legacy-instructions/SHA256SUMS"
    if not tar.exists() or not sums.exists():
        fail("archive baseline missing")
        return
    with tarfile.open(tar, "r:gz") as tf:
        members = {m.name: tf.extractfile(m).read() for m in tf.getmembers() if m.isfile()}
    expected_members = {"copilot-instructions.md", "GEMINI.md", "README.md", "LICENSE"}
    if set(members) != expected_members:
        fail(f"archive members differ: {sorted(members)}")
    rows = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([0-9a-f]{64})\s*\|$", line)
        if m:
            rows[m.group(1)] = (int(m.group(2)), int(m.group(3)), m.group(4))
    if set(rows) - {"plan.md (untracked migration plan, not a rule baseline)"} != expected_members:
        fail(f"archive SHA256SUMS rows differ from expected baseline files: {sorted(rows)}")
    for name in sorted(expected_members):
        data = members.get(name, b"")
        computed = (len(data), len(data.decode("utf-8").splitlines()), hashlib.sha256(data).hexdigest())
        rec = rows.get(name)
        if rec != computed:
            fail(f"archive baseline mismatch for {name}: recorded={rec} computed={computed}")
    manifest = load_manifest()
    lb = manifest.get("legacy_baseline", {})
    if lb.get("copilot_sha256") != hashlib.sha256(members.get("copilot-instructions.md", b"")).hexdigest():
        fail("manifest legacy_baseline Copilot hash mismatch")
    if lb.get("gemini_sha256") != hashlib.sha256(members.get("GEMINI.md", b"")).hexdigest():
        fail("manifest legacy_baseline GEMINI hash mismatch")
    if lb.get("copilot_bytes") != len(members.get("copilot-instructions.md", b"")):
        fail("manifest legacy_baseline Copilot byte count mismatch")
    if lb.get("gemini_bytes") != len(members.get("GEMINI.md", b"")):
        fail("manifest legacy_baseline GEMINI byte count mismatch")
    if lb.get("copilot_lines") != len(members.get("copilot-instructions.md", b"").decode("utf-8").splitlines()):
        fail("manifest legacy_baseline Copilot line count mismatch")
    if lb.get("gemini_lines") != len(members.get("GEMINI.md", b"").decode("utf-8").splitlines()):
        fail("manifest legacy_baseline GEMINI line count mismatch")
    for key in ("archive", "sha256sums"):
        if not (ROOT / lb.get(key, "")).exists():
            fail(f"manifest legacy_baseline {key} path missing: {lb.get(key)}")

def check_legacy_map():
    p = ROOT / "rules/reference/legacy-map.md"
    if not p.exists():
        fail("legacy-map missing")
        return
    text = p.read_text(encoding="utf-8")
    baselines = {
        "copilot-instructions.md": baseline_member("copilot-instructions.md").splitlines(),
        "GEMINI.md": baseline_member("GEMINI.md").splitlines(),
    }
    if not baselines["copilot-instructions.md"] or not baselines["GEMINI.md"]:
        return
    if "## GEMINI baseline edition mapping" not in text:
        fail("legacy-map missing GEMINI baseline edition mapping section")
    manifest_records = {r["id"]: r for r in load_manifest().get("records", [])}
    manifest_ids = set(manifest_records)
    rows = []
    post_rows = []
    current_source = "copilot-instructions.md"
    post_section = False
    for line in text.splitlines():
        if line.startswith("## GEMINI baseline edition mapping"):
            current_source = "GEMINI.md"
            post_section = False
            continue
        if line.startswith("## Post-baseline records"):
            post_section = True
            continue
        if post_section and line.startswith("## "):
            post_section = False
            continue
        if post_section:
            if line.startswith("| ") and not line.startswith("| Record") and not re.match(r"^\|[-| ]+\|$", line):
                post_rows.append(line)
            continue
        if re.match(r"^\| [0-9.]+ \|", line):
            rows.append((current_source, line))
    if len(rows) < 2000:
        fail(f"legacy-map unexpectedly short: {len(rows)} rows")
    mapped_records = set()
    allowed_disp = {"preserved-verbatim", "compressed-same-obligation", "relocated-reference",
                    "merged-into-owner", "duplicate", "platform-delta", "obsolete", "container"}
    seen_row_ids = set()
    covered = {name: set() for name in baselines}
    platform_rows = {name: 0 for name in baselines}
    for idx, (source, row) in enumerate(rows):
        cols = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cols) != 7:
            fail(f"legacy-map row {idx+1} has {len(cols)} columns, expected 7")
            continue
        num, span, fp, disp, dest, rec, signoff = cols
        if num in seen_row_ids:
            fail(f"legacy-map duplicate row id {num}")
        seen_row_ids.add(num)
        blines = baselines[source]
        m = re.match(r"^L(\d+)-L(\d+)$", span)
        if not m:
            fail(f"legacy-map row {num} invalid span {span}")
        else:
            s, e = int(m.group(1)), int(m.group(2))
            if s < 1 or e < s or e > len(blines):
                fail(f"legacy-map row {num} span out of {source} bounds: {span}")
            else:
                body = "\n".join(blines[s - 1:e])
                want_fp = hashlib.sha256(re.sub(r"\s+", " ", body.strip()).encode("utf-8")).hexdigest()[:16]
                if fp != want_fp:
                    fail(f"legacy-map row {num} fingerprint mismatch for {source} {span}")
                covered[source].update(range(s, e + 1))
        if disp not in allowed_disp:
            fail(f"legacy-map row {num} invalid disposition {disp}")
        if disp == "platform-delta":
            platform_rows[source] += 1
        if disp == "merged-into-owner":
            rec_ok = rec in manifest_ids if rec else False
            prec = any(rec and (pr.get("owner") == rec or rec in (pr.get("overlap") or []))
                       for pr in load_manifest().get("precedence", []))
            merge_text = (ROOT / "rules/reference/merge-equivalence.md").read_text(encoding="utf-8")
            if not rec_ok or rec not in merge_text or not prec:
                fail(f"legacy-map merge row {num} lacks equivalence record/precedence entry for {rec}")
        if not signoff or "signed-off:" not in signoff or not signoff.split("signed-off:", 1)[1].strip():
            fail(f"legacy-map row {num} missing review sign-off")
        if dest != "archive/legacy-instructions/legacy-editions.tar.gz" and not (ROOT / dest).exists():
            fail(f"legacy-map row {num} destination missing: {dest}")
        if rec:
            if rec not in manifest_ids:
                fail(f"legacy-map row {num} record {rec} absent from manifest")
            mapped_records.add(rec)
    for source, blines in baselines.items():
        missing_lines = [i + 1 for i, line in enumerate(blines) if line.strip() and (i + 1) not in covered[source]]
        if missing_lines:
            fail(f"legacy-map misses {len(missing_lines)} non-empty {source} lines (first: {missing_lines[:8]})")
        if platform_rows[source] == 0:
            fail(f"legacy-map has no platform-delta rows for {source}")
    post_mapped = set()
    for idx, row in enumerate(post_rows):
        cols = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cols) != 4:
            fail(f"legacy-map post-baseline row {idx+1} has {len(cols)} columns, expected 4")
            continue
        rec, disp, dest, signoff = cols
        if disp != "post-baseline":
            fail(f"legacy-map post-baseline row {rec} invalid disposition {disp}")
        if not signoff or "signed-off:" not in signoff or not signoff.split("signed-off:", 1)[1].strip():
            fail(f"legacy-map post-baseline row {rec} missing review sign-off")
        if dest != "archive/legacy-instructions/legacy-editions.tar.gz" and not (ROOT / dest).exists():
            fail(f"legacy-map post-baseline destination missing: {dest}")
        if rec not in manifest_ids:
            fail(f"legacy-map post-baseline record {rec} absent from manifest")
        else:
            expected_dest = manifest_records[rec].get("owner")
            if dest != expected_dest:
                fail(f"legacy-map post-baseline destination mismatch for {rec}: {dest} != {expected_dest}")
        if rec in mapped_records:
            fail(f"legacy-map post-baseline record {rec} also mapped in baseline rows")
        if rec in post_mapped:
            fail(f"legacy-map duplicate post-baseline record {rec}")
        post_mapped.add(rec)
    missing = sorted(manifest_ids - mapped_records - post_mapped)
    if missing:
        fail(f"legacy-map missing manifest record coverage for {len(missing)} ids: {missing[:12]}")

def check_self_check(manifest):
    p = ROOT / manifest.get("self_check", "")
    if not p.is_file():
        fail("self-check reconciliation file missing")
        return
    text = p.read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    if len(rows) != 17:
        fail(f"self-check reconciliation must have 17 numbered rows (found {len(rows)})")
    for i, row in enumerate(rows, 1):
        if not row.startswith(f"| {i} |"):
            fail(f"self-check reconciliation row {i} is out of sequence")
    for term in ("Copilot", "Gemini", "platform-delta"):
        if term not in text:
            fail(f"self-check reconciliation missing {term}")

def check_project_docs():
    if not is_source_checkout():
        return
    for name in PROJECT_ROOT_DOC_SIGNATURES:
        p = REPO_ROOT / name
        if not p.is_file():
            fail(f"project root doc missing: {name}")
        elif not is_project_root_doc(p):
            fail(f"project root doc signature mismatch: {name}")

def check_links():
    skip_parts = {".git", "archive", "__pycache__"}
    candidates = set(ROOT.rglob("*.md"))
    candidates.update(project_root_docs())
    candidates.update(target_path(rel) for rel in required_root_targets())
    for p in sorted(candidates):
        if not p.exists() or any(part in skip_parts for part in p.parts):
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
            target = m.group(1).strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            candidate = (p.parent / path_part).resolve()
            try:
                candidate.relative_to(REPO_ROOT.resolve())
            except ValueError:
                fail(f"{rel} link escapes repository: {target}")
                continue
            if not candidate.exists():
                ln = text.count("\n", 0, m.start()) + 1
                fail(f"{rel}:{ln} broken local link: {target}")

def main():
    manifest = load_manifest()
    check_manifest_schema(manifest)
    check_disk_vs_manifest(manifest)
    check_legacy_coverage(manifest)
    check_refs_and_shorthand(manifest)
    check_exact_phrases_and_targets(manifest)
    check_index(manifest)
    check_bundles()
    check_archive()
    check_legacy_map()
    check_self_check(manifest)
    check_project_docs()
    check_links()
    # profile caps through measure_context
    try:
        rc = mc.main()
    except SystemExit as exc:
        rc = exc.code
    if rc not in (0, None):
        fail("measure_context reported cap or profile violations")
    if ERRORS:
        print(f"VALIDATION FAILED ({len(ERRORS)} errors):")
        for e in ERRORS:
            print(" -", e)
        return 1
    print("VALIDATION PASSED")
    print(f"packs={len(PACK_ORDER)} records={len(manifest.get('records', []))} "
          f"core_copilot={ mirror_path('.github/copilot-instructions.md').stat().st_size } B "
          f"core_gemini_return={ mirror_path('GEMINI.md').stat().st_size } B")
    return 0

if __name__ == "__main__":
    sys.exit(main())

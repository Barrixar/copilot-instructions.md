"""Fixture tests for copilot-instructions/tools/validate_rules.py.

Each fixture copies the package and generated root entry mirrors into a temp
workspace, applies one targeted corruption or edge scenario, and asserts the
expected validation or installer result.
Run: python copilot-instructions/tools/test_validator.py
"""
from __future__ import annotations
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = ROOT.parent
PACKAGE = "copilot-instructions"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import PROJECT_ROOT_DOC_SIGNATURES, is_project_root_doc
SYNTHETIC_README = """# `copilot-instructions.md` & `GEMINI.md`

Rules 1-163

- `copilot-instructions/tools/validate_rules.py`
- `copilot-instructions/tools/load_rules.py`
- `copilot-instructions/tools/install_rules.py`
- `copilot-instructions/tools/measure_context.py`
- `copilot-instructions/tools/build_instruction_bundles.py`
- `copilot-instructions/rules/manifest.json`
- `MIGRATION.md`
- `copilot-instructions/dist/copilot-instructions.full.md`

<!-- RULE_STATS_START -->
<!-- RULE_STATS_END -->
"""
SYNTHETIC_ROOT_DOCS = {
    "README.md": SYNTHETIC_README,
    "MAINTAINING.md": "# Maintaining the Instruction System\n\nThis is the repository-level maintenance guide for changing the instruction corpus,\n",
    "DEPLOYMENT.md": "# Deployment\n\nThe project keeps all runtime support assets inside one package folder: `copilot-instructions/`.\n",
    "MIGRATION.md": "# Migration Notes - Tiered Rule Corpus\n",
    "CHANGELOG.md": "## 2026.12.1 - Tiered rule corpus compaction\n",
    "LICENSE": "This is free and unencumbered software released into the public domain.\n",
}

def make_fixture(tmp: Path) -> Path:
    dest = tmp / "ws"
    dest.mkdir()
    shutil.copytree(ROOT, dest / PACKAGE, ignore=shutil.ignore_patterns("__pycache__"))
    marker = dest / PACKAGE / "installed-platforms.json"
    if marker.exists():
        marker.unlink()
    for name in PROJECT_ROOT_DOC_SIGNATURES:
        src = REPO_ROOT / name
        if is_project_root_doc(src):
            shutil.copy2(src, dest / name)
        elif name in SYNTHETIC_ROOT_DOCS:
            (dest / name).write_text(SYNTHETIC_ROOT_DOCS[name], encoding="utf-8", newline="\n")
    subprocess.run([sys.executable, str(dest / PACKAGE / "tools/sync_readme_figures.py")],
                   cwd=dest, capture_output=True, text=True, encoding="utf-8", errors="replace")
    for rel, mirror_rel in [(".github/copilot-instructions.md", "copilot-instructions.md"),
                            ("GEMINI.md", "GEMINI.md")]:
        dst = dest / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dest / PACKAGE / mirror_rel, dst)
    return dest

def run_validator(ws: Path):
    return subprocess.run([sys.executable, str(ws / PACKAGE / "tools/validate_rules.py")], cwd=ws,
                          capture_output=True, text=True, encoding="utf-8", errors="replace")

def mutate_json(path: Path, fn):
    d = json.loads(path.read_text(encoding="utf-8"))
    fn(d)
    path.write_text(json.dumps(d, indent=2), encoding="utf-8")

def case_clean(tmp):
    ws = make_fixture(tmp)
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout + r.stderr
    return "clean baseline passes"

def case_missing_id(tmp):
    ws = make_fixture(tmp)
    def fn(d):
        d["records"] = [r for r in d["records"] if r["id"] != "F-001"]
    mutate_json(ws / PACKAGE / "rules/manifest.json", fn)
    r = run_validator(ws)
    assert r.returncode != 0 and "F-001" in r.stdout, r.stdout
    return "missing catalogue ID fails"

def case_duplicate_owner(tmp):
    ws = make_fixture(tmp)
    # duplicate an existing record heading into another pack
    src = ws / PACKAGE / "rules/packs/01-edit-and-verification.md"
    dst = ws / PACKAGE / "rules/packs/10-general-swe-modernization.md"
    m = re.search(r"(?ms)^### Rule 1 / R-1 .*?(?=^### |\Z)", src.read_text(encoding="utf-8"))
    assert m
    dst.write_text(dst.read_text(encoding="utf-8") + "\n" + m.group(0) + "\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "duplicate owner" in r.stdout.lower(), r.stdout
    return "duplicate owner fails"

def case_broken_ref(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/packs/10-general-swe-modernization.md"
    p.write_text(p.read_text(encoding="utf-8").replace("## ", "## ", 1) + "\nBROKEN REF R-9999.\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "R-9999" in r.stdout, r.stdout
    return "unresolved reference fails"

def case_unknown_shorthand(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/packs/10-general-swe-modernization.md"
    p.write_text(p.read_text(encoding="utf-8") + "\n@@UNKNOWN-TOKEN\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "UNKNOWN-TOKEN" in r.stdout, r.stdout
    return "unknown shorthand fails"

def case_missing_phrase(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "copilot-instructions.md"
    p.write_text(p.read_text(encoding="utf-8").replace("Reading instructions file in full.", "READ SOMETHING"), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "exact phrase" in r.stdout.lower(), r.stdout
    return "missing exact phrase fails"

def case_over_budget_core(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "GEMINI.md"
    p.write_text(p.read_text(encoding="utf-8") + ("x" * 5000), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and ("exceeds hard cap" in r.stdout or "GEMINI" in r.stdout), r.stdout
    return "over-budget Gemini core fails"

def case_over_budget_pack(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/packs/10-general-swe-modernization.md"
    p.write_text(p.read_text(encoding="utf-8") + ("x" * 40000), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "hard cap" in r.stdout, r.stdout
    return "over-budget pack fails"

def case_schema_invalid(tmp):
    ws = make_fixture(tmp)
    def fn(d):
        d["records"][0]["severity"] = "P9"
    mutate_json(ws / PACKAGE / "rules/manifest.json", fn)
    r = run_validator(ws)
    assert r.returncode != 0 and "severity" in r.stdout.lower(), r.stdout
    return "schema-invalid record fails"

def case_target_drift(tmp):
    ws = make_fixture(tmp)
    p = ws / "GEMINI.md"
    p.write_text(p.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "drift" in r.stdout.lower(), r.stdout
    return "generated target drift fails"

def case_bundle_hash(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "dist/copilot-instructions.full.md"
    p.write_text(p.read_text(encoding="utf-8") + "\ntamper\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and ("hash" in r.stdout.lower() or "drift" in r.stdout.lower()), r.stdout
    return "bundle hash mismatch fails"

def case_stale_readme(tmp):
    ws = make_fixture(tmp)
    p = ws / "README.md"
    p.write_text(p.read_text(encoding="utf-8").replace("Rules 1-163", "Rules 1-125"), encoding="utf-8")
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0, r.stdout + r.stderr
    return "stale README figures fail"

def case_readme_figures_ignore_crlf_checkout(tmp):
    ws = make_fixture(tmp)
    sync = str(ws / PACKAGE / "tools/sync_readme_figures.py")
    artifacts = [
        ws / "README.md",
        ws / PACKAGE / "copilot-instructions.md",
        ws / PACKAGE / "GEMINI.md",
        *sorted((ws / PACKAGE / "rules/packs").glob("*.md")),
        ws / PACKAGE / "dist/copilot-instructions.full.md",
        ws / PACKAGE / "dist/GEMINI.full.md",
    ]
    for p in artifacts:
        p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n"))
    r = subprocess.run([sys.executable, sync], cwd=ws, capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    for p in artifacts:
        p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))
    r = subprocess.run([sys.executable, sync, "--check"], cwd=ws, capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return "README figures ignore CRLF checkout line endings"

def case_readme_stale_figure_fails(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/packs/10-general-swe-modernization.md"
    p.write_bytes(p.read_bytes() + b"\n")
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "RULE_STATS block is stale" in r.stdout, r.stdout + r.stderr
    return "stale RULE_STATS figures fail"

def case_dead_alias(tmp):
    ws = make_fixture(tmp)
    def fn(d):
        d["records"][0]["aliases"].append("R-1")
    mutate_json(ws / PACKAGE / "rules/manifest.json", fn)
    r = run_validator(ws)
    assert r.returncode != 0 and "duplicates a real record id" in r.stdout, r.stdout
    return "alias colliding with record ID fails"

def case_duplicate_alias(tmp):
    ws = make_fixture(tmp)
    def fn(d):
        d["records"][1]["aliases"].append(d["records"][0]["aliases"][0])
    mutate_json(ws / PACKAGE / "rules/manifest.json", fn)
    r = run_validator(ws)
    assert r.returncode != 0 and "duplicate alias" in r.stdout.lower(), r.stdout
    return "duplicate alias fails"

def case_broken_link(tmp):
    ws = make_fixture(tmp)
    p = ws / "README.md"
    p.write_text(p.read_text(encoding="utf-8") + "\n[broken](./no-such-file.md)\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "broken local link" in r.stdout, r.stdout
    return "broken local link fails"

def case_over_budget_profile(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "tools/rules_common.py"
    p.write_text(p.read_text(encoding="utf-8").replace('"profile_t1": {"hard_bytes": 190 * KB', '"profile_t1": {"hard_bytes": 1'), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "profile t1_edit over hard cap" in r.stdout, r.stdout
    return "over-budget profile fails"

def case_index_drift(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/INDEX.md"
    p.write_text(p.read_text(encoding="utf-8") + "| x | R-9999 | 01-edit-and-verification | P0 | rule | active |\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "INDEX.md" in r.stdout, r.stdout
    return "INDEX drift fails"

def case_broken_anchor(tmp):
    ws = make_fixture(tmp)
    p = ws / "README.md"
    p.write_text(p.read_text(encoding="utf-8") + "\n[broken](#no-such-heading)\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "anchor" in r.stdout.lower(), r.stdout + r.stderr
    return "broken README heading anchor fails"

def case_missing_gemini_map(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    marker = "## GEMINI baseline edition mapping"
    assert marker in text
    p.write_text(text.split(marker, 1)[0], encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "GEMINI baseline" in r.stdout, r.stdout
    return "missing GEMINI edition legacy map fails"

def case_post_baseline_record_missing(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    row = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    assert row in text
    p.write_text(text.replace(row, ""), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "missing manifest record coverage" in r.stdout and "R-context" in r.stdout, r.stdout
    return "missing post-baseline legacy-map record fails"

def case_post_baseline_record_unknown(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    row = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    assert row in text
    p.write_text(text.replace(row, row + "\n| R-ghost | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: test |"), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "absent from manifest" in r.stdout and "R-ghost" in r.stdout, r.stdout
    return "unknown post-baseline legacy-map record fails"

def case_post_baseline_record_wrong_destination(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-context | post-baseline | rules/packs/01-edit-and-verification.md | signed-off: context-guard-integration |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "destination mismatch" in r.stdout, r.stdout
    return "post-baseline destination mismatch fails"

def case_post_baseline_record_invalid_disposition(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-context | baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "invalid disposition" in r.stdout, r.stdout
    return "post-baseline invalid disposition fails"

def case_post_baseline_record_duplicate_baseline(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-1 | post-baseline | rules/packs/01-edit-and-verification.md | signed-off: context-guard-integration |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "also mapped in baseline rows" in r.stdout, r.stdout
    return "post-baseline duplicate baseline mapping fails"

def case_post_baseline_trailing_section_ignored(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    marker = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    assert marker in text
    p.write_text(text + "\n\n## Later notes\n\n| a | b |\n| --- | --- |\n", encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout
    return "post-baseline parser stops at later section"

def case_post_baseline_record_malformed(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "expected 4" in r.stdout, r.stdout
    return "malformed post-baseline row fails"

def case_post_baseline_record_missing_signoff(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | reviewed |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "missing review sign-off" in r.stdout, r.stdout
    return "post-baseline missing review sign-off fails"

def case_post_baseline_record_missing_destination(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    new = "| R-context | post-baseline | rules/packs/99-missing.md | signed-off: context-guard-integration |"
    assert old in text
    p.write_text(text.replace(old, new), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "post-baseline destination missing" in r.stdout, r.stdout
    return "post-baseline missing destination fails"

def case_post_baseline_record_duplicate_post(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/reference/legacy-map.md"
    text = p.read_text(encoding="utf-8")
    old = "| R-context | post-baseline | rules/packs/00-instruction-maintenance.md | signed-off: context-guard-integration |"
    assert old in text
    p.write_text(text.replace(old, old + "\n" + old), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "duplicate post-baseline record" in r.stdout, r.stdout
    return "duplicate post-baseline record fails"

def case_archive_line_count(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "archive/legacy-instructions/SHA256SUMS"
    text = p.read_text(encoding="utf-8")
    old = "| copilot-instructions.md | 1337620 | 6209 |"
    assert old in text
    p.write_text(text.replace(old, "| copilot-instructions.md | 1337620 | 6208 |"), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "archive baseline mismatch" in r.stdout, r.stdout
    return "archive baseline line-count mismatch fails"

def case_load_rules_missing_pack(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "rules/packs/05-security-and-integrity.md"
    p.unlink()
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/load_rules.py"), "--task", "security audit", "--tags", "security"],
                       cwd=ws, capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "missing" in (r.stdout + r.stderr).lower(), r.stdout + r.stderr
    return "missing selected pack fails loudly"

def case_install_tree_layout(tmp):
    ws = make_fixture(tmp)
    target = tmp / "target"
    target.mkdir()
    installer = str(ws / PACKAGE / "tools/install_rules.py")
    r = subprocess.run([sys.executable, installer, str(target), "--platform", "both"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    assert (target / PACKAGE / "rules/packs/01-edit-and-verification.md").exists()
    assert (target / ".github/copilot-instructions.md").exists()
    assert (target / "GEMINI.md").exists()
    r = subprocess.run([sys.executable, installer, str(target), "--platform", "both"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "refusing" in (r.stdout + r.stderr).lower(), r.stdout + r.stderr
    bundle_target = tmp / "bundle"
    bundle_target.mkdir()
    r = subprocess.run([sys.executable, installer, str(bundle_target), "--platform", "both", "--bundle"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    assert (bundle_target / ".github/copilot-instructions.md").exists()
    assert (bundle_target / "GEMINI.md").exists()
    assert not (bundle_target / PACKAGE).exists()
    return "installer copies combined package, refuses overwrite, and supports bundles"

def case_install_single_platforms_validate(tmp):
    ws = make_fixture(tmp)
    installer = str(ws / PACKAGE / "tools/install_rules.py")
    for platform, present, absent in [
        ("copilot", ".github/copilot-instructions.md", "GEMINI.md"),
        ("gemini", "GEMINI.md", ".github/copilot-instructions.md"),
    ]:
        target = tmp / f"target-{platform}"
        target.mkdir()
        r = subprocess.run([sys.executable, installer, str(target), "--platform", platform], cwd=ws,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        assert r.returncode == 0, r.stdout + r.stderr
        assert (target / present).exists()
        assert not (target / absent).exists()
        validator = str(target / PACKAGE / "tools/validate_rules.py")
        r = subprocess.run([sys.executable, validator], cwd=target,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        assert r.returncode == 0, f"{platform}: {r.stdout}{r.stderr}"
    return "single-platform installs validate cleanly"

def case_missing_root_target_requires_marker(tmp):
    ws = make_fixture(tmp)
    (ws / "GEMINI.md").unlink()
    r = run_validator(ws)
    assert r.returncode != 0 and "generated target missing: GEMINI.md" in r.stdout, r.stdout
    return "missing root entry fails without install marker"

def case_missing_public_path_prefix(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "copilot-instructions.md"
    text = p.read_text(encoding="utf-8")
    needle = "copilot-instructions/rules/core/router.md"
    assert needle in text
    p.write_text(text.replace(needle, "rules/core/router.md", 1), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "prefix" in r.stdout.lower(), r.stdout
    return "unprefixed core rule path fails validation"

def case_missing_tool_path(tmp):
    ws = make_fixture(tmp)
    p = ws / PACKAGE / "copilot-instructions.md"
    text = p.read_text(encoding="utf-8")
    needle = "copilot-instructions/tools/load_rules.py"
    assert needle in text
    p.write_text(text.replace(needle, "copilot-instructions/tools/missing.py", 1), encoding="utf-8")
    r = run_validator(ws)
    assert r.returncode != 0 and "missing path" in r.stdout.lower(), r.stdout
    return "missing generated-core tool path fails validation"

def case_install_subtree_refusal(tmp):
    ws = make_fixture(tmp)
    target = ws / "nested-target"
    target.mkdir()
    installer = str(ws / PACKAGE / "tools/install_rules.py")
    r = subprocess.run([sys.executable, installer, str(target), "--platform", "copilot"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "inside it" in (r.stdout + r.stderr).lower(), r.stdout + r.stderr
    assert not (target / PACKAGE).exists()
    return "installer refuses targets inside the source repository"

def case_single_platform_ignores_unrelated_root(tmp):
    ws = make_fixture(tmp)
    target = tmp / "target-copilot"
    target.mkdir()
    installer = str(ws / PACKAGE / "tools/install_rules.py")
    r = subprocess.run([sys.executable, installer, str(target), "--platform", "copilot"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    (target / "GEMINI.md").write_text("[broken](./missing.md)\n", encoding="utf-8")
    validator = str(target / PACKAGE / "tools/validate_rules.py")
    r = subprocess.run([sys.executable, validator], cwd=target,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return "single-platform install ignores unrelated non-selected root file"

def case_install_excludes_project_docs(tmp):
    ws = make_fixture(tmp)
    target = tmp / "target-docs"
    target.mkdir()
    installer = str(ws / PACKAGE / "tools/install_rules.py")
    r = subprocess.run([sys.executable, installer, str(target), "--platform", "both"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        assert not (target / PACKAGE / doc).exists(), f"deployed package unexpectedly contains project doc {doc}"
        assert not (ws / PACKAGE / doc).exists(), f"source package unexpectedly contains project doc {doc}"
    return "installer keeps project documentation and license out of the deployment folder"

def case_readme_check_ignores_foreign_readme(tmp):
    ws = make_fixture(tmp)
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        p = ws / doc
        if p.exists():
            p.unlink()
    (ws / "README.md").write_text("# User project README\n[broken](./missing.md)\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout + r.stderr
    return "installed tools skip a foreign workspace README"

def case_missing_project_doc_fails(tmp):
    ws = make_fixture(tmp)
    (ws / "LICENSE").unlink()
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc missing: LICENSE" in r.stdout, r.stdout
    return "missing project root doc fails validation"

def case_missing_readme_in_source_fails(tmp):
    ws = make_fixture(tmp)
    (ws / "README.md").unlink()
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "README missing" in (r.stdout + r.stderr), r.stdout + r.stderr
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc missing: README.md" in r.stdout, r.stdout
    return "missing root README in source checkout fails tools"

def case_project_doc_signature_mismatch_fails(tmp):
    ws = make_fixture(tmp)
    (ws / "README.md").write_text("# User Project README\n", encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "README missing" in (r.stdout + r.stderr), r.stdout + r.stderr
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc signature mismatch: README.md" in r.stdout, r.stdout
    return "corrupted project root doc signature fails validation"

def case_maintaining_source_doc_required(tmp):
    ws = make_fixture(tmp)
    p = ws / "MAINTAINING.md"
    p.unlink()
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc missing: MAINTAINING.md" in r.stdout, r.stdout
    p.write_text("# Maintaining the Instruction System\n\nUnrelated content.\n", encoding="utf-8", newline="\n")
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc signature mismatch: MAINTAINING.md" in r.stdout, r.stdout
    return "source checkout requires MAINTAINING.md and checks its unique signature"

def case_user_maintaining_heading_does_not_trigger_source_mode(tmp):
    ws = make_fixture(tmp)
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        p = ws / doc
        if p.exists():
            p.unlink()
    (ws / "MAINTAINING.md").write_text(
        "# Maintaining the Instruction System\n\nUser maintainer notes for an unrelated project.\n",
        encoding="utf-8", newline="\n")
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout + r.stderr
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return "user MAINTAINING.md heading does not trigger source-checkout rules"

def case_installed_user_docs_do_not_trigger_source_mode(tmp):
    ws = make_fixture(tmp)
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        p = ws / doc
        if p.exists():
            p.unlink()
    (ws / "README.md").write_text("# User Project README\n", encoding="utf-8", newline="\n")
    (ws / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8", newline="\n")
    (ws / "LICENSE").write_text("This is free and unencumbered software released into the public domain.\n",
                                encoding="utf-8", newline="\n")
    workflow = ws / ".github" / "workflows" / "validate.yml"
    workflow.parent.mkdir(parents=True, exist_ok=True)
    workflow.write_text("name: User CI\nsteps:\n  - run: python copilot-instructions/tools/validate_rules.py\n",
                        encoding="utf-8", newline="\n")
    (ws / PACKAGE / "installed-platforms.json").write_text('{"platforms": ["copilot", "gemini"]}\n',
                                                           encoding="utf-8", newline="\n")
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout + r.stderr
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return "installed workspace user docs and Unlicense do not trigger source-checkout rules"

def case_source_workflow_marker_requires_project_docs(tmp):
    ws = make_fixture(tmp)
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        p = ws / doc
        if p.exists():
            p.unlink()
    workflow_src = REPO_ROOT / ".github" / "workflows" / "validate.yml"
    if not workflow_src.is_file():
        return "source workflow marker branch skipped: no source workflow"
    workflow_dst = ws / ".github" / "workflows" / "validate.yml"
    workflow_dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(workflow_src, workflow_dst)
    r = run_validator(ws)
    assert r.returncode != 0 and "project root doc missing: README.md" in r.stdout, r.stdout
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0 and "README missing" in (r.stdout + r.stderr), r.stdout + r.stderr
    return "source workflow marker requires full project root documentation"

def case_binary_user_docs_do_not_crash(tmp):
    ws = make_fixture(tmp)
    for doc in PROJECT_ROOT_DOC_SIGNATURES:
        p = ws / doc
        if p.exists():
            p.unlink()
    (ws / "README.md").write_bytes(b"# \xff\xfe\x00\n")
    (ws / "LICENSE").write_bytes(b"\xff\xfe\x00")
    (ws / PACKAGE / "installed-platforms.json").write_text('{"platforms": ["copilot", "gemini"]}\n',
                                                           encoding="utf-8", newline="\n")
    r = run_validator(ws)
    assert r.returncode == 0, r.stdout + r.stderr
    r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools/sync_readme_figures.py"), "--check"], cwd=ws,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return "non-UTF8 user docs in deployed workspace are ignored safely"

def case_generators_reproduce_committed_outputs(tmp):
    ws = make_fixture(tmp)
    tracked = [
        ws / PACKAGE / "rules/manifest.json",
        ws / PACKAGE / "rules/INDEX.md",
        ws / PACKAGE / "copilot-instructions.md",
        ws / PACKAGE / "GEMINI.md",
        ws / PACKAGE / "dist/copilot-instructions.full.md",
        ws / PACKAGE / "dist/GEMINI.full.md",
        ws / PACKAGE / "dist/SHA256SUMS",
        ws / ".github/copilot-instructions.md",
        ws / "GEMINI.md",
    ]
    before = {p: p.read_bytes() for p in tracked}
    for script in ("sync_rules_meta.py", "build_instruction_bundles.py"):
        r = subprocess.run([sys.executable, str(ws / PACKAGE / "tools" / script)], cwd=ws,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        assert r.returncode == 0, f"{script}: {r.stdout}{r.stderr}"
    changed = [p.relative_to(ws).as_posix() for p in tracked if p.read_bytes() != before[p]]
    assert not changed, f"generators changed committed outputs: {changed}"
    return "metadata and bundle generators reproduce committed outputs"

CASES = [case_clean, case_missing_id, case_duplicate_owner, case_broken_ref, case_unknown_shorthand,
         case_missing_phrase, case_over_budget_core, case_over_budget_pack, case_install_excludes_project_docs,
         case_schema_invalid, case_target_drift, case_bundle_hash, case_stale_readme,
         case_readme_figures_ignore_crlf_checkout, case_readme_stale_figure_fails, case_dead_alias,
         case_duplicate_alias, case_broken_link, case_over_budget_profile, case_index_drift,
         case_broken_anchor, case_missing_gemini_map, case_post_baseline_record_missing,
         case_post_baseline_record_unknown, case_post_baseline_record_wrong_destination,
         case_post_baseline_record_invalid_disposition, case_post_baseline_record_duplicate_baseline,
         case_post_baseline_trailing_section_ignored, case_post_baseline_record_malformed,
         case_post_baseline_record_missing_signoff, case_post_baseline_record_missing_destination,
         case_post_baseline_record_duplicate_post,
         case_archive_line_count, case_load_rules_missing_pack,
         case_install_tree_layout, case_install_single_platforms_validate,
         case_missing_root_target_requires_marker, case_missing_public_path_prefix,
         case_missing_tool_path, case_install_subtree_refusal, case_single_platform_ignores_unrelated_root,
         case_readme_check_ignores_foreign_readme, case_missing_project_doc_fails,
         case_missing_readme_in_source_fails, case_project_doc_signature_mismatch_fails,
         case_maintaining_source_doc_required, case_installed_user_docs_do_not_trigger_source_mode,
         case_user_maintaining_heading_does_not_trigger_source_mode,
         case_source_workflow_marker_requires_project_docs, case_binary_user_docs_do_not_crash,
         case_generators_reproduce_committed_outputs]

def main():
    passed = 0
    for fn in CASES:
        with tempfile.TemporaryDirectory() as td:
            try:
                msg = fn(Path(td))
                print(f"PASS {fn.__name__}: {msg}")
                passed += 1
            except AssertionError as e:
                print(f"FAIL {fn.__name__}: {e}")
                return 1
    print(f"all {passed} validator fixture tests passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())

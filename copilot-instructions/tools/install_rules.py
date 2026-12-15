"""Install the compact rule corpus into a target repository.

Tree mode (default): copies the combined `copilot-instructions/` package
directory into the target repository and places generated platform entry
points at `<target>/.github/copilot-instructions.md` and `<target>/GEMINI.md`.
Existing target package directories or entry files are refused unless
`--force` is passed. Tree mode records the selected platforms in
`<target>/copilot-instructions/installed-platforms.json`.
Bundle mode (`--bundle`): copies single-file bundles to the platform entry
points without installing the package tree.
"""
from __future__ import annotations
import argparse, hashlib, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = ROOT.parent
PACKAGE_NAME = ROOT.name
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules_common import PACK_ORDER, mirror_path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _prepare_dir(dst: Path, force: bool) -> bool:
    if dst.exists() and not dst.is_dir():
        if not force:
            print(f"refusing to overwrite existing file {dst}; pass --force to replace it", file=sys.stderr)
            return False
        dst.unlink()
    elif dst.exists() and any(dst.iterdir()):
        if not force:
            print(f"refusing to overwrite existing non-empty directory {dst}; pass --force to replace it", file=sys.stderr)
            return False
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    return True


def _prepare_entry(dst: Path, force: bool) -> bool:
    if dst.exists():
        if dst.is_dir():
            if not force:
                print(f"refusing to overwrite existing directory {dst}; pass --force to replace it", file=sys.stderr)
                return False
            shutil.rmtree(dst)
        elif not force:
            print(f"refusing to overwrite existing {dst}; pass --force to replace it", file=sys.stderr)
            return False
    try:
        dst.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"cannot prepare parent directory for {dst}: {exc}", file=sys.stderr)
        return False
    return True


def install_tree(target: Path, platforms: list[str], force: bool) -> int:
    package_dst = target / PACKAGE_NAME
    entries = []
    for platform in platforms:
        if platform == "copilot":
            entries.append((mirror_path(".github/copilot-instructions.md"),
                            target / ".github" / "copilot-instructions.md"))
        else:
            entries.append((mirror_path("GEMINI.md"), target / "GEMINI.md"))
    for src, dst in entries:
        if not src.is_file():
            print(f"missing generated entry mirror: {src}", file=sys.stderr)
            return 1
        if dst.parent.exists() and not dst.parent.is_dir():
            print(f"cannot install entry {dst}: parent {dst.parent} is not a directory", file=sys.stderr)
            return 1
    if package_dst.exists() and (not package_dst.is_dir() or any(package_dst.iterdir())) and not force:
        print(f"refusing to overwrite existing {package_dst}; pass --force to replace it", file=sys.stderr)
        return 1
    for src, dst in entries:
        if dst.exists() and not force:
            print(f"refusing to overwrite existing {dst}; pass --force to replace it", file=sys.stderr)
            return 1
    if not _prepare_dir(package_dst, force):
        return 1
    shutil.copytree(ROOT, package_dst, ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)
    for src, dst in entries:
        if not _prepare_entry(dst, force):
            return 1
        shutil.copy2(src, dst)
        if sha(dst) != sha(src):
            print(f"installed file hash mismatch: {dst}", file=sys.stderr)
            return 1
    marker = package_dst / "installed-platforms.json"
    marker.write_text(json.dumps({"platforms": platforms}, indent=2) + "\n", encoding="utf-8", newline="\n")
    for pid in PACK_ORDER:
        p = package_dst / "rules" / "packs" / f"{pid}.md"
        if not p.exists():
            print(f"missing installed pack {p}", file=sys.stderr)
            return 1
    print(f"installed {PACKAGE_NAME}/ package into {target} for {', '.join(platforms)}; {len(PACK_ORDER)} packs verified")
    return 0


def install_bundle(target: Path, platforms: list[str], force: bool) -> int:
    destinations = []
    for platform in platforms:
        if platform == "copilot":
            src = ROOT / "dist" / "copilot-instructions.full.md"
            destinations.append((src, target / ".github" / "copilot-instructions.md"))
        else:
            destinations.append((ROOT / "dist" / "GEMINI.full.md", target / "GEMINI.md"))
    for src, dst in destinations:
        if not src.is_file():
            print(f"missing generated bundle: {src}", file=sys.stderr)
            return 1
        if dst.parent.exists() and not dst.parent.is_dir():
            print(f"cannot install bundle {dst}: parent {dst.parent} is not a directory", file=sys.stderr)
            return 1
        if dst.exists() and not force:
            print(f"refusing to overwrite existing {dst}; pass --force to replace it", file=sys.stderr)
            return 1
    for src, dst in destinations:
        if not _prepare_entry(dst, force):
            return 1
        shutil.copy2(src, dst)
        if sha(dst) != sha(src):
            print(f"installed file hash mismatch: {dst}", file=sys.stderr)
            return 1
    print(f"installed single-file bundle into {target} for {', '.join(platforms)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="target repository directory")
    ap.add_argument("--platform", choices=["copilot", "gemini", "both"], default="both")
    ap.add_argument("--bundle", action="store_true", help="install single-file bundle instead of tree")
    ap.add_argument("--force", action="store_true", help="replace existing package directory or target entry files")
    args = ap.parse_args()
    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"target directory does not exist: {target}", file=sys.stderr)
        return 1
    source_root = REPO_ROOT.resolve()
    if target == source_root or target.is_relative_to(source_root):
        print("refusing to install into the source repository or a path inside it", file=sys.stderr)
        return 1
    platforms = ["copilot", "gemini"] if args.platform == "both" else [args.platform]
    return install_bundle(target, platforms, args.force) if args.bundle else install_tree(target, platforms, args.force)


if __name__ == "__main__":
    sys.exit(main())

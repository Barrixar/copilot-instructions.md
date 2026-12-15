# Deployment Guide - One Combined Project Folder

The project keeps all runtime support assets inside one package folder: `copilot-instructions/`.
That package contains `rules/`, `dist/`, `archive/`, `tools/`, `validation/`, and the local
core mirrors. The repository's project documentation and license (`README.md`, `MAINTAINING.md`,
`DEPLOYMENT.md`, `MIGRATION.md`, `CHANGELOG.md`, `LICENSE`) stay at the repository root and are
not copied into developer workspaces. Add future support folders and generated assets inside
this package too; at install time only the auto-loaded platform entry points live at the workspace
root. Copying the package into a target repository does not scatter new folders across the
repository root; the embedded Agent Context Guard runtime later creates workspace-root
`.agent-state.md` and `.agent-backup/` runtime state (not package assets) by design.

Two generated entry files must sit at the target repository root because the IDEs auto-load
them from fixed locations:

```text
<target-repository>/.github/copilot-instructions.md   (VS Code GitHub Copilot)
<target-repository>/GEMINI.md                         (Google Antigravity / Gemini)
```

The generated entry cores route into `copilot-instructions/rules/` using the public package
paths printed in the core. The source repository's CI workflow remains at
`.github/workflows/validate.yml` because GitHub Actions only discovers workflows there; it runs
the package tools from the repository root.

## Option 1 - Installer (recommended)

From a checkout of this repository, run one command per target repository:

```powershell
# Both platforms, full package + generated entry points
python copilot-instructions/tools/install_rules.py <target-repository> --platform both

# Or one platform
python copilot-instructions/tools/install_rules.py <target-repository> --platform copilot
python copilot-instructions/tools/install_rules.py <target-repository> --platform gemini
```

The installer copies:

```text
<target-repository>/
├── .github/
│   └── copilot-instructions.md
├── GEMINI.md
└── copilot-instructions/
    ├── archive/
    ├── dist/
    ├── rules/
    ├── tools/
    ├── validation/
    ├── copilot-instructions.md
    ├── GEMINI.md
    └── installed-platforms.json
```

It refuses to overwrite an existing non-empty `copilot-instructions/` directory or existing
entry files unless `--force` is passed. It verifies every installed pack and entry-file hash
and records the installed platform set in `copilot-instructions/installed-platforms.json`.

## Option 2 - Manual tree copy

The `copilot-instructions/` folder is the combined copy set; its package-local
`copilot-instructions.md` and `GEMINI.md` are byte-identical mirrors of the generated entry
points.

1. Copy the entire `copilot-instructions/` folder from this repository into the target
   repository root, so the target has `<target-repository>/copilot-instructions/`.
2. Create `<target-repository>/.github/` if needed and copy
   `copilot-instructions/copilot-instructions.md` to
   `<target-repository>/.github/copilot-instructions.md`.
3. Copy `copilot-instructions/GEMINI.md` to `<target-repository>/GEMINI.md` if the target uses
   Antigravity/Gemini.
4. Copying both entry files needs no marker. For a single-platform manual copy, create
   `copilot-instructions/installed-platforms.json` containing
   `{"platforms": ["copilot"]}` or `{"platforms": ["gemini"]}` so validation knows which root
   entry is expected; the installer writes this file automatically.
5. Commit the package folder and the entry file(s). Do not hand-edit generated files; edit
   sources under `copilot-instructions/rules/core/` or `copilot-instructions/rules/packs/`
   and regenerate with the tools below.

## Option 3 - Single-file bundle (no package tree)

If a workspace should contain only the two entry files, use the generated bundles instead of
the package tree:

```powershell
python copilot-instructions/tools/install_rules.py <target-repository> --platform both --bundle
```

Or copy manually:

```text
copilot-instructions/dist/copilot-instructions.full.md -> <target-repository>/.github/copilot-instructions.md
copilot-instructions/dist/GEMINI.full.md              -> <target-repository>/GEMINI.md
```

Bundle mode is self-contained but does not provide on-demand pack routing or the package
tools inside the target repository, and it omits `copilot-instructions/rules/templates/agent-state.md`;
the embedded contract's when-present fallback creates the six ledger sections directly.

## Agent Context Guard runtime artifacts

The generated entry cores embed a slim [Agent Context Guard](https://github.com/Barrixar/agent-context-guard)
contract that works without scripts or installer changes. On the first mutating task in a target
workspace the agent specializes `<target-repository>/.agent-state.md` from
`copilot-instructions/rules/templates/agent-state.md` when present and creates immutable pre-edit
snapshots under `<target-repository>/.agent-backup/<run-id>/`. Add `.agent-backup/` to the target
repository's `.gitignore`; `.agent-state.md` is the durable workspace ledger and may be committed
or ignored per team policy. The optional upstream `tools/context_guard.py` helper and the full
`.context-guard.md` / `.crash-remediation.md` files are not copied by the installer; copy them
from the upstream project only when a workspace wants that extra tooling.

## Verify and update an installed package

Run these commands from the target repository root:

```powershell
python copilot-instructions/tools/load_rules.py --task "fix a bug" --tags code
python copilot-instructions/tools/validate_rules.py
python copilot-instructions/tools/test_validator.py
python copilot-instructions/tools/measure_context.py
python copilot-instructions/validation/corpus/run_corpus.py
```

When updating the package, replace the installed `copilot-instructions/` folder and copy its
package-local `copilot-instructions.md` / `GEMINI.md` mirrors to the root entry points (or
rerun the installer with `--force`). The generated cores reference paths under
`copilot-instructions/rules/`, so keep the package folder name unchanged.

## Repository maintenance (source checkout)

Generated targets are produced from the package sources; `sync_readme_figures.py` updates the
project README at the repository root, not a deployed package:

```powershell
python copilot-instructions/tools/sync_rules_meta.py
python copilot-instructions/tools/build_instruction_bundles.py
python copilot-instructions/tools/sync_readme_figures.py
```

The workspace-level CI workflow lives at `.github/workflows/validate.yml` and runs the package
tools from the repository root.

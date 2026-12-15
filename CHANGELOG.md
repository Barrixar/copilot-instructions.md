# Changelog

## 2026.12.1 - Tiered rule corpus compaction

- Replaced monolithic ~1.3 MB editions with a generated small Tier 0 core and 13 on-demand packs (`copilot-instructions/rules/packs/00`-`12`).
- Preserved all legacy rule/addendum/catalogue/checklist/trigger/axiom/gate IDs in `copilot-instructions/rules/manifest.json` with a paragraph-level disposition map in `copilot-instructions/rules/reference/legacy-map.md`.
- Split long failure narratives, case studies, and rationale into `copilot-instructions/rules/reference/`.
- Added deterministic router (`copilot-instructions/tools/load_rules.py`), metadata sync, bundle/instruction generation, context measurement, full validation, validator fixtures, README figure sync, and installer.
- Added exact-phrase registry (`copilot-instructions/rules/core/exact-phrases.json`), templates (`copilot-instructions/rules/templates/`), archive baseline (`copilot-instructions/archive/legacy-instructions/`), single-file bundles (`copilot-instructions/dist/`), and CI workflow (`.github/workflows/validate.yml`).
- Consolidated runtime support assets under the `copilot-instructions/` package root; project documentation and license stay at the repository root; generated workspace-root entry points remain `.github/copilot-instructions.md` and `GEMINI.md`, with byte-identical package mirrors (`copilot-instructions/copilot-instructions.md`, `copilot-instructions/GEMINI.md`) and deployment instructions in root `DEPLOYMENT.md`.
- Hardened validator fixtures (39 cases including single-platform installs, deployment-folder boundaries, root project-doc presence/signatures, generic user-doc non-detection, public-path prefix checks, missing core tool paths, alias collisions, broken links, over-budget profiles, INDEX drift, and metadata/bundle generator reproducibility) and installed-rules overwrite guards; restored Gemini core within its 20,000 B target while retaining hard caps and exact headers.
- Kept project documentation and license at the repository root instead of the deployment package, with validation and README tooling scoped to project docs only.
- Added `MAINTAINING.md` with the history-informed maintainer workflow for hardening rules, validation, deployment packaging, and documentation.
- Corrected README drift: rule ranges (`Rules 1-163`), catalogue size (`143`), checklist (`A-pre`-`AN`), `Rule 2A` range (`2A.1-2A.11`), evidence labels (`read`/`ran`/`searched`/`reasoned`/`assumed`), and generated-core sizes.

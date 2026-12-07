# Workspace Rules (`tao2022-remark116-natural-density`)

## 1. KaTeX & Markdown Math Hygiene
- **Never use custom LaTeX preamble `\newcommand` macros inside `$...$` or `$$...$$` math spans** in chat responses, Markdown files (`.md`), or artefacts. Always expand macros to standard KaTeX / LaTeX primitives (`\mathbb{N}`, `\mathbb{Z}`, `\mathbb{Q}`, `\mathbb{R}`).

## 2. Lean 4 Build, Modularity (`< 1,000` Lines), & Verification Sync Discipline
- **Mandatory Lean 4 Skills:** Before writing, editing, or refactoring any `.lean` module, read and enforce global skills `lean4_formalization`, `lean4_refactoring`, `lean4_theorem_prover`, and `lean_proof_auditor`.
- **Modularity & File-Size Ceiling (`< 1,000` lines):** Target `250-750` lines per `.lean` file (`< 1,000`-line hard cap; split before adding to files `>= 800` lines). Never duplicate `private` helper lemmas across files; promote shared helpers cleanly into foundational modules and extract sub-lemmas instead of raising `maxHeartbeats`. Run `~/.gemini/config/skills/lean4_refactoring/scripts/scan_lean4_refactor_needs.py` before and after major Lean 4 refactors.
- Run plain `lake build` inside `lean4/` (builds `defaultTargets = ["KernelVerification"]`) and audit via `python3 simulations/verify_lean4_kernel.py --rebuild`.
- Keep zero `sorryAx` and zero `Lean.ofReduceBool` (`native_decide`) across all formalisations, depending only on `[propext, Classical.choice, Quot.sound]`.
- Keep `lean4/KernelVerification.lean`, `simulations/verify_lean4_kernel.py`, and `lean4/MANIFEST.md` synchronised whenever theorem declarations change.

<!-- APAF Bioinformatics | GEMINI.md | Approved | 2026-12-07 -->

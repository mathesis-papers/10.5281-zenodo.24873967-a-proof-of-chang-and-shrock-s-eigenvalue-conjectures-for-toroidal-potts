# A proof of Chang and Shrock's eigenvalue conjectures for toroidal Potts strips

**Authors:** Haobo Ma, Wenlin Zhang

We prove Chang and Shrock's conjectures (arXiv:cond-mat/0506274v1, p. 32, § V.C, after (5.18) and (5.20)) that the degree-(L−1) Tutte block has eigenvalue x for every toroidal square-lattice width L≥2 and eigenvalue x² for every even toroidal honeycomb width. An alternating sum of labelled singleton states gives both eigenvectors. A signed sum over adjacent marked pairs also extends the square-lattice eigenvalue y from widths 3 and 4 to every width L≥3.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24873968](https://doi.org/10.5281/zenodo.24873968)
- Concept DOI: [https://doi.org/10.5281/zenodo.24873967](https://doi.org/10.5281/zenodo.24873967)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [changshrock2005square](https://mathesis-omega-research.apps.chrono-ai.fun/papers/changshrock2005square?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A proof of Chang and Shrock's eigenvalue conjectures for toroidal Potts strips. Mathesis, version 2. https://doi.org/10.5281/zenodo.24873968

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/StatisticalMechanics/Potts/ChangShrockToroidalSquare.lean#L61) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/StatisticalMechanics/Potts/ChangShrockToroidalSquare.lean#L61) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/StatisticalMechanics/Potts/ChangShrockToroidalSquare.lean#L61) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

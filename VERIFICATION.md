# Verification record for draft 0.1

## Scope

The operator results are written arguments awaiting independent review. The code has a narrower task. Check the formulas in Section 5 against the Lean definitions and the Python code before relying on the arithmetic.

## Run the checks

Use Python 3.12. On a POSIX system with Make, the first command needs only the Python standard library.

```sh
make basic
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make verify PYTHON=.venv/bin/python
```

The scripts may also be invoked individually with Python on Windows. The figure builder is optional. Expected outputs are in `verification/`. A missing dependency, a failed test or an inconclusive solver result raises an error.

| Check | Method and limit |
| --- | --- |
| `certificate.py` | Python fractions check both parameter ranges and all four support rows. The geometry check verifies the 81 links and 77 remaining plaquettes in the coarse cell. |
| `blocks.py` | Counts the 32 touching faces and all 125 possible four-edge trails after fixing the first directed link. |
| `identities.py` | SymPy checks three radial expressions, the cancellation at the interior zero, the comparison identity and the derivative used in the trial bound. |
| `chirality.py` | Applies quaternionic differential operators as polynomials. Also verifies the elementary variance identity used in Proposition 8. |
| `real_bounds.py` | Z3 checks 29 counterexample queries in exact real arithmetic. Each is unsatisfiable. This includes the small range, supporting lines and their substitutions. A single direct solver query was too slow, so the supplied script uses separate proof obligations. The large-parameter checks share the proof's rational supports. |
| `interference.py` | Checks five torus sizes, differentiates the shared and private link readings symbolically, checks the eight corner matrices and verifies the rational comparison. |
| `lean/Interference.lean` | Thirty general algebraic statements including a conditional comparison. See [the proof map](INTERFERENCE.md). |
| `lean/Coefficients.lean` | Lean verifies the four integer predicates encoding the rows of the support table. Each theorem uses only unfolding and `decide`. |

The Python environment used Python 3.12.16, SymPy 1.14.0 and Z3 5.5.0. An optional GitHub Actions template for these checks is included in `examples/checks.yml`. It is inactive and has not been tested on GitHub.

## Build the typeset paper

Run `make paper` on a TeX Live installation with pdfLaTeX, AMS, geometry, booktabs, graphicx, xcolor, fancyhdr, microtype and hyperref. The output goes to `build/main.pdf`. The vector graphic is included in the source folder. To regenerate it first, use `make figure PYTHON=.venv/bin/python` with ReportLab. An arXiv source upload for the reviewed version needs the TeX file and the figure together. The bibliography is embedded. A timestamp or different fonts may change the rebuilt PDF bytes.

## Lean verification

The toolchain is pinned by [lean-toolchain](lean/lean-toolchain). Native Lean 4.34.1 on Linux x86-64 compiled both modules with warnings treated as errors. They use Lean core without Mathlib. The historical WebAssembly log in `verification/lean-build.txt` describes the initial coefficient run only.

With Lean 4.34.1 or Elan on the path, run from the repository root.

```sh
make audit
make replay
```

The first command builds the modules, runs [Audit.lean](lean/Audit.lean) and checks the dependency reports against the names in [formalization.yaml](lean/formalization.yaml). The second repeats the audit and replays each module from a fresh kernel environment with the bundled `leanchecker`. The [native log](verification/lean-native.txt) records the compiler, all 34 declarations and the replay.

The original four certificate theorems have no axiom dependencies. The new algebraic theorems use only Lean’s standard `propext`, `Classical.choice` and `Quot.sound` in the report. The audit script checks the current single-line theorem declarations and rejects unexpected dependency output. The two proof modules introduce no additional axioms or admitted proofs.

The final theorem, `PlaquetteGap.Wilson.fromAnalyticEstimates`, assumes specific inequalities, a crossing property and an energy identity. Lean has not derived those inputs from the Wilson Hamiltonian. The repository makes no claim of a formalised mass gap.

## Audit trail

The rational rows are written in thousandths. The goal field is in tenths. The Lean source keeps positive and negative parts of the intercept on opposite sides to avoid truncated natural-number subtraction. The squared-slope comparison is valid because the slope coefficients are nonnegative. Check the arithmetic separately from the mathematical use of Cauchy–Schwarz.

When reviewing an archive, verify the listed files with `sha256sum -c SHA256SUMS` from the project root. This tests file consistency, not mathematical validity or author identity. Regenerate that manifest after edits.

# Verification record for draft 0.1

## Scope

The operator results are arguments on paper. They are neither peer reviewed nor formally checked from first principles. The code has a narrower task. Check the formulas in Section 5 against the Lean definitions and the Python code before relying on the arithmetic.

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
| `lean/Coefficients.lean` | Lean verifies the four integer predicates encoding the rows of the support table. Each theorem uses only unfolding and `decide`. |

The Python environment used Python 3.12.16, SymPy 1.14.0 and Z3 5.5.0. An optional GitHub Actions template for these checks is included in `examples/checks.yml`. It is inactive and has not been tested on GitHub.

## Build the typeset paper

Run `make paper` on a TeX Live installation with pdfLaTeX, AMS, geometry, booktabs, graphicx, xcolor, fancyhdr, microtype and hyperref. The output goes to `build/main.pdf`. The vector graphic is included in the source folder. To regenerate it first, use `make figure PYTHON=.venv/bin/python` with ReportLab. An arXiv source upload for the reviewed version needs the TeX file and the figure together. The bibliography is embedded. A timestamp or different fonts may change the rebuilt PDF bytes.

## Lean verification

The arithmetic file compiled using Lean 4.28.0-pre, WebAssembly build 38f3c0c45b8df6da2652faff6dcaa15afb5a6981 distributed in lean4-wasm 0.0.0. No Mathlib dependency or unproved declaration is introduced by the source. There are no uses of `sorry`, `axiom` or `native_decide` in the coefficient file.

The local WebAssembly build rejected the standard `#print axioms` command in module mode. A second attempt using Lean.collectAxioms met unresolved compiler-internal declarations in the same build and produced no dependable audit. The **native build and dependency audit are pending**. The included `lean-toolchain` selects a proposed stable 4.34.1 recheck, distinct from the WebAssembly compiler used for this draft. With native Lean managed by Elan, run the following from the root.

```sh
make audit
```

Check that the four declarations in `lean/formalization.yaml` are exactly those expected and review every reported axiom. Record a fresh log and compiler revision. Do not label the spectral statements as Lean-verified on the basis of these computations.

## Audit trail

The rational rows are written in thousandths. The goal field is in tenths. The Lean source keeps positive and negative parts of the intercept on opposite sides to avoid truncated natural-number subtraction. The squared-slope comparison is valid because the slope coefficients are nonnegative. Check the arithmetic separately from the mathematical use of Cauchy–Schwarz.

When reviewing an archive, verify the listed files with `sha256sum -c SHA256SUMS` from the project root. This tests file consistency, not mathematical validity or author identity. Regenerate that manifest after edits.

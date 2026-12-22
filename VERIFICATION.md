# Verification record

## Drafts 002–004

The arguments are written mathematical proofs proposed for review. The Python scripts below check finite instances and numerical consequences. No theorem in 002–004 has a Lean certificate. The existing Lean development is specific to 001.

From the project root with Python 3.12 and NumPy 2.3.5, run

```sh
make verify-resampling PYTHON=python3
make resampling-papers
sha256sum -c SHA256SUMS
```

To install the Python dependencies first, use the virtual environment commands in the 001 section below and pass `PYTHON=.venv/bin/python` to Make. The new checks only require NumPy and the Python standard library. Run with assertions enabled. The new PDF builds require pdfLaTeX with the packages used in 001 plus Charter, Helvetica, Latin Modern, mathtools and TikZ. They produce `build/002/main.pdf`, `build/003/main.pdf` and `build/004/main.pdf` in separate directories. All three contain their figures and references in the TeX source. Each build takes two passes. The committed PDFs are stored under `preprints/`. Timestamps and TeX versions can change PDF bytes.

The recorded checks used CPython 3.12.16 and NumPy 2.3.5 on Linux with `OPENBLAS_NUM_THREADS=1`. Each script can also be run directly. Reference outputs are in [verification/002](verification/002), [verification/003](verification/003) and [verification/004](verification/004). Last digits can vary across math libraries, especially with extended precision.

| Check | Scope |
| --- | --- |
| [Tree construction](checks/002/check_tree.py) | Maximal separated sets, short local paths, connected quotient and the connecting subtree length in 92 boxes in dimensions 1–4 |
| [Surface geometry](checks/002/check_surface.py) | The grid variant on 232 cube surfaces and the lifetime inequality for 500 finite mixtures of rates |
| [Spectral projection](checks/002/check_spectral.py) | A transitive two-point action with three edges and three interacting auxiliary variables. Full matrices test conditional cancellation, projection, angular bias and inverse evolution at five couplings |
| [Orientation](checks/003/check_orientation.py) | Two smooth trajectories with identical four-column Gram data. The five-column Gram recovers all relative determinant products. This tests the lift after supplying the Gram |
| [Finite sampling](checks/003/check_sampling.py) | Reference Brownian moments on 11 grids up to 1024 intervals. The script checks the finite values against stated tolerances. It does not test a positive Wilson coefficient |
| [Cube geometry](checks/003/check_geometry.py) | Translation counts, incidence degrees, collar counts and constants in the late bound |
| [Boundary balance](checks/003/check_balance.py) | A seven-spin ring at 16 choices of coupling and block size. Checks the signed pairing, spectral-subspace inequality and finite-size comparison |
| [Shell prediction](checks/003/check_transmission.py) | On the same type of ring, both projection bounds for the full boundary test space at 125 combinations of parameters |
| [Scalar products](checks/004/check_paths.py) | All 256 weights given by indicators on three bits, the conditional root norm with hidden inputs, explicit marking probabilities and noncommuting permutations |
| [Overlapping squares](checks/004/check_networks.py) | Four gauge orbits, 112 forests and complete invariant subspaces for two binary measures. The two-window probabilities are computed by summing over clock and mark events |
| [Magnitude parity](checks/004/check_parity.py) | All 2,035 proper marginals for 2–10 bits, the Haar median and the smooth trial construction for two different target laws under a synthetic three-loop tilt |
| [Auxiliary signs](checks/004/check_broadcast.py) | Exact quaternion moments, exact tree sums through depth three, the scalar sign identity, large-depth bounds and a one-link radial quadrature |

The finite spin spaces in the checks are not Wilson simulations. The cube and surface enumerations are independent of the spin examples. The scripts do not bound the supremum in the [open shell estimate](NEXT-ESTIMATE.md#scalar-predictions-from-shells).

## Draft 001

### Scope

The operator results are arguments on paper. They are neither peer reviewed nor formally checked from first principles. The code has a narrower task. Check the formulas in Section 5 against the Lean definitions and the Python code before relying on the arithmetic.

### Run the checks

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

### Build the typeset paper

Run `make paper` on a TeX Live installation with pdfLaTeX, AMS, geometry, booktabs, graphicx, xcolor, fancyhdr, microtype and hyperref. The output goes to `build/main.pdf`. The vector graphic is included in the source folder. To regenerate it first, use `make figure PYTHON=.venv/bin/python` with ReportLab. An arXiv source upload for the reviewed version needs the TeX file and the figure together. The bibliography is embedded. A timestamp or different fonts may change the rebuilt PDF bytes.

### Lean verification

The arithmetic file compiled using Lean 4.28.0-pre, WebAssembly build 38f3c0c45b8df6da2652faff6dcaa15afb5a6981 distributed in lean4-wasm 0.0.0. No Mathlib dependency or unproved declaration is introduced by the source. There are no uses of `sorry`, `axiom` or `native_decide` in the coefficient file.

The local WebAssembly build rejected the standard `#print axioms` command in module mode. A second attempt using Lean.collectAxioms met unresolved compiler-internal declarations in the same build and produced no dependable audit. The **native build and dependency audit are pending**. The included `lean-toolchain` selects a proposed stable 4.34.1 recheck, distinct from the WebAssembly compiler used for this draft. With native Lean managed by Elan, run the following from the root.

```sh
make audit
```

Check that the four declarations in `lean/formalization.yaml` are exactly those expected and review every reported axiom. Record a fresh log and compiler revision. Do not label the spectral statements as Lean-verified on the basis of these computations.

### Audit trail

The rational rows are written in thousandths. The goal field is in tenths. The Lean source keeps positive and negative parts of the intercept on opposite sides to avoid truncated natural-number subtraction. The squared-slope comparison is valid because the slope coefficients are nonnegative. Check the arithmetic separately from the mathematical use of Cauchy–Schwarz.

When reviewing an archive, verify the listed files with `sha256sum -c SHA256SUMS` from the project root. This tests file consistency, not mathematical validity or author identity. Regenerate that manifest after edits.

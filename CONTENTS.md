# Manuscript and claim map

## 004 · What does a scalar relationship cost?

[Paper](preprints/004/Scalar-Relationships.pdf) · [LaTeX](preprints/004/main.tex) · [Checks](checks/004) · [Outputs](verification/004)

| Location | Claim or construction | What to check |
| --- | --- | --- |
| §§1–2, Proposition 1 | Conditional change of any scalar under a block redraw | Keep the weighted marginal of the complement fixed. A bound on overlapping blocks needs the stated weights and block rates |
| §§3–5, Lemma 2 and Theorem 3 | Simultaneous scalar comparisons across any number of route products | The posterior mark probabilities, the conditional square-root norm and tensorisation over the groups |
| §§6–9, Theorem 5 and Proposition 7 | Which link sets can reveal a scalar, low-rate bounds and bias of a squared weight | Use two independent clock sequences for a multiplier. Count short paths and include every cycle |
| §10, Theorem 8 | Physical trial-state energy for a prescribed network | The direction of the conditional Haar comparison, the midpoint limit at fixed volume and the restriction on the measured states |
| §§11–13, Theorems 9–10 and Proposition 11 | Cost of a joint scalar law and matching energy order for uniform parity | Private links, Haar-balanced magnitude bits, simultaneous costs on disjoint links, centring and the supports of the smooth trial functions |
| §§14–16 | A matching lifetime at a chosen time and an auxiliary model with many weak observations | The initial test can depend on the time. Auxiliary tree signs and frames are outside the pure Wilson model |
| §§17–18 | Consequences for late boundary correlations | The time average uses the surviving squared norm. Single-time cancellation can fail for continuous traces |

## 002 · The cost of alignment under link resampling

[Paper](preprints/002/Transport-and-Resampling.pdf) · [LaTeX](preprints/002/main.tex) · [Checks](checks/002) · [Outputs](verification/002)

| Location | Claim or construction | What to check |
| --- | --- | --- |
| §1–2, Theorem 1 | Energy of a fixed discrepancy in the distribution of reports | Ball growth bounds, conditional Haar domination, independence of non-neighbours and the precise observer rules |
| §3–4, Lemma 2 and (3) | A group of links invisible to the endpoints removes angular bias unless the weight is sensitive there | A path edge occurs on exactly one root branch. Selection uses only the fixed tree and graph. The counting bound charges each active link only locally |
| §4–5 | A tree through separated centres attains the energy order | The general lower bound is over every allowed tree. The reverse example chooses one tree |
| §6, Theorem 3 | Matching orders in the exponent of a correlation fraction | An energy upper bound alone is insufficient for backwards evolution. Check spectral truncation, the margin in the bias and the time-dependent choice of initial test |
| §7–8 | Application to SU(2) and a gauge-invariant example | Only one physical time is used for transport. Each update redraws the entire link history. No uniformity as the coefficient diverges |

## 003 · Boundary correlations and scalar memory in the Wilson model

[Paper](preprints/003/Wilson-Boundary-Memory.pdf) · [LaTeX](preprints/003/main.tex) · [Checks](checks/003) · [Outputs](verification/003)

| Location | Claim or construction | What to check |
| --- | --- | --- |
| §2–3, Propositions 1–2 | Quadratic covariation recovers the perimeter. Four traces also recover relative orientation | Physical imaginary time, rank avoidance, the sign of the continuous lift and the reflection argument |
| §4 and §12 | Two rescaled errors for finite sampling | Limits concern the Brownian reference only. A finite computation tests independent moment formulas |
| §5, (4) | A local resampling rate uniform in the physical duration | Two-colour pin comparison, conditioning on endpoints and tensorisation over intervals |
| §6–9, Theorem 3 | Sufficient fixed-size criterion and a necessary late lower bound | The midpoint variance comparison, the sign of (8), the spatial weights and the order in which limits are taken |
| §10, Proposition 4 | Cross terms among local prediction errors are controlled in an integrated norm | Predict each boundary contribution separately. Only that term's interior dependence is moved to its own shell |
| §11 | A large late integral can coexist only with small mean angular discrepancy for admissible rules | Applies 002 to the squared weights of 003. An upper estimate on the scalar sum remains open |

These are proposed results for independent review. The checks cover specified examples and algebra. They do not establish a uniform assertion about the Wilson measure, a priority claim or the continuum gap.

## 001 · Mathematical physics · Lattice gauge theory

[Paper](preprints/001/SU2-Plaquette-Gaps.pdf) · [LaTeX](preprints/001/main.tex) · [Diagram](preprints/001/books.pdf)

| Location | Claim | Basis | Review status |
| --- | --- | --- | --- |
| §2 | The gauge reduction and the inversion symmetry on the book | Link Laplacians and diagonal conjugation | Written argument |
| Lemma 2 | Ground, first radial and angular lower estimates | Positive comparison functions and an interior zero | Differential identities checked symbolically |
| Lemma 3 | Envelope for the two gaps | Min–max, the singlet rule and a product trial function | Written argument, scalar inequalities checked separately |
| Theorem 1, §5 | Four strict lower bounds | Two ranges of the magnetic coefficient | Lean checks the large-range table coefficients only. Exact Python and Z3 cover scalar steps |
| §5 | Energy 15/2 for the triple product on the three-page electric graph | Quaternion action of right derivatives | Exact polynomial check |
| Lemma 4 | Gap at least 3/20 on the unrestricted four-page space | Ground-state transform and vertex charges | Written argument |
| Corollary 5 | Volume-independent gap at sufficiently small intercell perturbation | Yarotsky, Theorem 1, with an explicit cell decomposition | Geometry checked. Application of the external theorem needs review |
| Proposition 6, Lemma 7 | Sufficient block inequalities and the first inequality at all finite magnetic coefficients | Ground-state transform and comparison of positive semigroups | Written argument and local incidence counts |
| §7, eq. (7) | Optimal block variance coefficient 32 at zero magnetic coefficient | Gauge-invariant supports and enumeration | Exact finite count |
| Proposition 8 | A smooth family for which chosen pairs are independent but the gap closes | Two-branch density and a Rayleigh quotient | Written argument, posterior identity checked |
| §9 | Continuum limit | Unresolved | No claim |

## Questions for an independent reviewer of 001

1. Does the form-domain argument at the interior zero give the proposed radial second-eigenvalue estimate with the regular sphere boundary conditions?
2. Does restricting the comparison operator to simultaneous conjugation singlets justify all angular selection rules, including the parity of its two-factor singlets?
3. Can one find a normalisation or range mismatch in the use of Yarotsky's small perturbation theorem?
4. Is there a known sharper estimate on this exact book graph or an earlier proof of these inequalities?
5. What property of the homogeneous vacuum could rule out the hidden sign mechanism of Proposition 8 at a quantitative scale?

Please identify the first precise equation at issue and a reproducible objection. Suggestions about exposition and corrections to attribution are also useful.

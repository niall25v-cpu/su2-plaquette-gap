# Manuscript and claim map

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

## Wilson interference and the homogeneous lattice

[Proof map](INTERFERENCE.md) · [Lean source](lean/Interference.lean) · [Native dependency report](verification/lean-native.txt)

The new comparison applies to the scalar inputs of a separate argument. Its hypotheses about the vacuum have not been established in Lean. It does not change the scope of the first manuscript.

## Questions for an independent reviewer

1. Does the form-domain argument at the interior zero give the proposed radial second-eigenvalue estimate with the regular sphere boundary conditions?
2. Does restricting the comparison operator to simultaneous conjugation singlets justify all angular selection rules, including the parity of its two-factor singlets?
3. Can one find a normalisation or range mismatch in the use of Yarotsky's small perturbation theorem?
4. Is there a known sharper estimate on this exact book graph or an earlier proof of these inequalities?
5. What property of the homogeneous vacuum could rule out the hidden sign mechanism of Proposition 8 at a quantitative scale?

Please identify the first precise equation at issue and a reproducible objection. Suggestions about exposition and corrections to attribution are also useful.

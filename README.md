# Spectral bounds for SU(2) plaquettes sharing one link

**Research draft 0.1 · 20 December 2026 · open for mathematical review**

This AI-assisted manuscript proposes bounds for finite SU(2) lattice models. The continuum Yang–Mills mass gap remains unresolved here. The spectral argument has not been independently reviewed.

[Read the paper](preprints/001/SU2-Plaquette-Gaps.pdf) · [Claims and checks](CONTENTS.md) · [Build and verification](VERIFICATION.md) · [Further work](NEXT-ESTIMATE.md)

How much energy does a collective degree of freedom cost when measurements on individual loops and pairs of loops miss it? In SU(2), a triple of based loop holonomies has an orientation that can change sign while every single and pair trace stays fixed. This sign information is known from Watson's work. Our question is spectral.

The proposed argument treats three or four squares sharing one edge. With the electric coefficient set to one and link eigenvalues j(j+1), the dimensionless bounds in Theorem 1 are as follows.

| Squares | First physical excitation above the ground state | Lowest inversion-odd excitation above the ground state |
| --- | ---: | ---: |
| 3 | > 1.1 | > 6 |
| 4 | > 0.3 | > 5.5 |

In the proposed bounds, the magnetic coefficient can be any nonnegative number on the isolated graphs. Corollary 5 gives a separate application of Yarotsky's theorem to periodic cubes with a restricted pattern of interactions. All plaquettes outside the four selected per cell must have sufficiently small coefficient.

For the homogeneous model, Section 7 presents a conditional variance bound inside a finite block and counts the optimal overlap constant at zero magnetic coefficient. The missing step is control of extended fluctuations in the interacting vacuum. The [next estimate](NEXT-ESTIMATE.md) gives a sufficient inequality for overlapping regions and a test against hidden collective modes. Proposition 8 gives a counterexample for a different, possibly nonlocal potential. It explains why local bounds and independent pairs alone cannot settle the question.

### Verification status

The [native Lean audit](verification/lean-native.txt) covers 34 declarations. Four verify numerical certificates in Section 5. The [Wilson interference development](INTERFERENCE.md) adds 30 algebraic statements, including a conditional bound for a homogeneous lattice. The operator estimates and any inference about a physical spectral gap still require mathematical review. An independent priority check is pending.

With Lean 4.34.1 or Elan and Python 3.12 installed, run `make audit` for the dependency checks or `make replay` to include kernel replay. See [the new Lean source](lean/Interference.lean) for the exact hypotheses.

## Quick checks

Run from the repository root with Python 3.12. These two checks need only the standard library.

```sh
python3 checks/certificate.py
python3 checks/blocks.py
```

For the remaining checks and the manuscript build, see [VERIFICATION.md](VERIFICATION.md). A reader can follow the proof on paper, including the support inequalities and the 125-trail enumeration. No numerical fit, training data or unreported simulation enters the bounds.

## Research context

The question grew out of a discussion of cooperative oscillators and the persistence of collective relationships. That discussion suggested studying information visible only to three or more observables. The argument here starts from a specified quantum Hamiltonian, the Gauss constraint and the variational principle. It does not infer a quantum mass from a classical relaxation rate.

The directory structure borrows the separation of manuscript, checks and history from [OpenAI Math](https://github.com/openai/math). This is an independent, unsigned working draft. There is no affiliation with that project, Levent Alpöge, the Yang–Mills validation group or the Clay Mathematics Institute. An AI assistant developed the derivation and prepared the manuscript and code in response to the researcher's questions.

No additional software or manuscript licence has been specified.

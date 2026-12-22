# SU(2) plaquettes, transport and boundary correlations

**Four AI-assisted research drafts · 22 December 2026 · open for mathematical review**

This project asks what it costs for many local observations to retain a common signal. The first paper studies a quantum Hamiltonian on small graphs. Drafts 002–004 study conditional updates of link histories. The fourth also derives physical energy bounds for specified scalar measurements. **The physical gap of the homogeneous model at arbitrary coupling and the continuum Yang–Mills problem remain open here.**

| Draft | Main question | What the draft gives |
| --- | --- | --- |
| [001 · Spectral bounds](preprints/001/SU2-Plaquette-Gaps.pdf) | How low can the first excitation be on three or four squares sharing a link? | Explicit bounds on isolated graphs and a perturbative application to a restricted lattice |
| [002 · The cost of alignment](preprints/002/Transport-and-Resampling.pdf) | How much correlation can remain when transported directions are biased? | Matching orders for the energy and a prescribed-time exponent on graphs with polynomial ball growth |
| [003 · Boundary correlations and scalar memory](preprints/003/Wilson-Boundary-Memory.pdf) | What can a scalar trace remember after directions lose alignment? | An exact path identity, a sufficient finite-size criterion and a necessary late correlation bound |
| [004 · Scalar relationships](preprints/004/Scalar-Relationships.pdf) | Can one relation among loop magnitudes cost energy at every link? | A law for arbitrary scalar reports, matching physical energy bounds for a parity constraint and a test of what the surrounding data can predict |

[Claims and checks](CONTENTS.md) · [Build and verification](VERIFICATION.md) · [Open estimates](NEXT-ESTIMATE.md) · [History](history.md)

## One relation among many magnitudes

In [004, Sections 11–13](preprints/004/Scalar-Relationships.pdf), take $n$ edge-disjoint simple loops with $k$ links in total. Record whether the absolute half-trace of each loop lies above its Haar median. Require the bits to be uniform over all patterns of even parity. Any $n-1$ bits are independent and fair. Given them, the last is determined.

At fixed finite lattice coefficient $a$, the draft gives matching bounds for the infimum of the physical energy over normalised gauge-invariant states orthogonal to the vacuum with this measured law.

$$
c_a k \le \inf_{\psi}\langle\psi,(H-E_0)\psi\rangle \le C_a k .
$$

There is only one bit of entropy missing compared with independent fair bits. Each link can randomise a required magnitude bit, which explains the cost. The lower estimate uses conditional variance and the ground-state equation. A smooth construction realises any prescribed joint bit law. The draft also bounds changes in arbitrary scalar relationships under conditional redraws, and explains why a change in the predictors themselves can survive.

[Read the proof](preprints/004/main.tex) · [Check the parity construction](checks/004/check_parity.py) · [See the remaining issue](NEXT-ESTIMATE.md#what-the-scalar-bounds-exclude)

## Reading the earlier results

In **002**, transport the reports from $N$ vertices along a fixed tree. Each observer may inspect nearby tree edges within radius $b$ and all links off that tree. For graphs whose radius-$r$ balls contain order $r^h$ vertices, the proposed minimum resampling energy per squared norm for fixed angular bias has order

$$
\frac{N}{(1+b)^{h-1}} .
$$

This uses a uniform conditional Haar component, a bounded dependency degree and a compact transitive isometric action. The tree is fixed given the exterior. The radius must be sufficiently small relative to the graph diameter. On a cube surface the order is $L^2/(1+b)$. The lower estimate holds for every allowed tree. A matching construction chooses a suitable tree and uses a spectral projection to handle interactions. For the lifetime statement the initial test may depend on the time being tested.

In **003**, the continuous traces of two adjacent squares determine the trace on their combined perimeter by quadratic covariation. That quantity survives a redraw of the common link. This explains why an angular bound alone cannot control every scalar fluctuation. Sections 6–11 isolate a time integral of conditional predictions from shells. The missing upper bound is stated in [the first open estimate](NEXT-ESTIMATE.md#scalar-predictions-from-shells).

The written proofs in 002–004 await independent mathematical review and formal checking. The Lean files cover only the indicated arithmetic certificates in 001.

## 001 · Spectral bounds for SU(2) plaquettes sharing one link

**Research draft 0.1 · 20 December 2026**

How much energy does a collective degree of freedom cost when measurements on individual loops and pairs of loops miss it? In SU(2), a triple of based loop holonomies has an orientation that can change sign while every single and pair trace stays fixed. This sign information is known from Watson's work. Our question is spectral.

The proposed argument treats three or four squares sharing one edge. With the electric coefficient set to one and link eigenvalues j(j+1), the dimensionless bounds in Theorem 1 are as follows.

| Squares | First physical excitation above the ground state | Lowest inversion-odd excitation above the ground state |
| --- | ---: | ---: |
| 3 | > 1.1 | > 6 |
| 4 | > 0.3 | > 5.5 |

In the proposed bounds, the magnetic coefficient can be any nonnegative number on the isolated graphs. Corollary 5 gives a separate application of Yarotsky's theorem to periodic cubes with a restricted pattern of interactions. All plaquettes outside the four selected per cell must have sufficiently small coefficient.

For the homogeneous model, Section 7 presents a conditional variance bound inside a finite block and counts the optimal overlap constant at zero magnetic coefficient. The missing step is control of extended fluctuations in the interacting vacuum. The [next estimate](NEXT-ESTIMATE.md) gives a sufficient inequality for overlapping regions and a test against hidden collective modes. Proposition 8 gives a counterexample for a different, possibly nonlocal potential. It explains why local bounds and independent pairs alone cannot settle the question.

### Verification status for 001

Lean checks four numerical certificates in Section 5. The operator analysis is a written argument. The native Lean audit and an independent priority check are pending. Specific objections, corrections and references to prior work are welcome.

## Quick checks

Run from the repository root with Python 3.12. These two checks need only the standard library.

```sh
python3 checks/certificate.py
python3 checks/blocks.py
```

For 002–004, run `make verify-resampling` in an environment with NumPy. For dependencies, the remaining checks and PDF builds, see [VERIFICATION.md](VERIFICATION.md). A reader can follow the proof on paper, including the support inequalities and the 125-trail enumeration. No numerical fit, training data or unreported simulation enters the bounds.

## Research context

The question grew out of a discussion of cooperative oscillators and the persistence of collective relationships. That discussion suggested studying information visible only to three or more observables. The argument here starts from a specified quantum Hamiltonian, the Gauss constraint and the variational principle. It does not infer a quantum mass from a classical relaxation rate.

The directory structure borrows the separation of manuscript, checks and history from [OpenAI Math](https://github.com/openai/math). These are independent, unsigned working drafts. There is no affiliation with that project, Levent Alpöge, the Yang–Mills validation group or the Clay Mathematics Institute. An AI assistant developed the derivation and prepared the manuscripts and code in response to the researcher's questions.

No additional software or manuscript licence has been specified.

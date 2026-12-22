# Open estimates for the interacting vacuum

## Scalar predictions from shells

[Draft 003, Sections 6–11](preprints/003/Wilson-Boundary-Memory.pdf) gives a way to test persistent scalar correlations in the homogeneous Wilson model. It uses conditional expectations of **whole histories**. The older overlapping-block approach below uses the **one-time ground-state law**.

Take a cube with interior links $S$ and outside neighbours $\partial S$. Freeze more distant links. Write $P_J$ for conditional expectation given the complement of $J$, $Q_J=I-P_J$ and $B_S=\sum_{j\in S}Q_j$. For a boundary test $h$, define

$$
A=\sum_{\ell\in\partial S}\lVert Q_\ell h\rVert^2,\qquad
g_\ell=Q_S Q_\ell h,\qquad G=\sum_{\ell\in\partial S}g_\ell.
$$

Let $D_\ell(r)$ be the interior links within $r$ steps of $\ell$ in the graph of links sharing squares. The sum $T_r=\sum_\ell P_{D_\ell(r)}g_\ell$ retains the boundary and the respective predictors from distance $r+1$. The shells vary with the term. The relevant norm is

$$
\mathcal N_s(W)^2=\int_s^\infty \langle W,e^{-u B_S}W\rangle\,du.
$$

Fix the magnetic coefficient $a$ and take $s_L=L^{4/5}/128$ and $r(L)=\lfloor(\log\log L)^{1/4}\rfloor$ for sufficiently large $L$. The draft derives the following necessary consequence of a vanishing physical lattice gap.

$$
\liminf_{L\to\infty}\frac1L\sup_{A>0}
\frac{\mathcal N_{s_L}(T_{r(L)})^2}{A}\ge\frac1{32e}.
$$

The supremum includes all finite durations, all allowed box sizes, all frozen distant data and all boundary tests. The order of quantifiers matters. An upper bound strictly below the displayed constant along any diverging subsequence would suffice to exclude gap closure at that coefficient. No such upper bound at general coupling is claimed.

**An independent finite-size alternative** is to establish at a single $L$ that $\sup_{A>0}\mathcal N_0(G)^2/A < L(L-1)/(6L-4)$. Both approaches need an estimate on the entire sum. Bounding each term separately and discarding the signs of the cross terms may lose powers of the surface area. A variance bound alone can miss the contribution of very low rates.

**A test of proposed proofs.** The perimeter observable in Proposition 1 of 003 is unchanged by resampling the common link. Any claim that every nonconstant function of two overlapping trace histories pays a positive cost at that link fails this example. [Draft 002](preprints/002/Transport-and-Resampling.pdf) controls an angular bias in a prescribed frame. It does not remove this scalar example.

## What the scalar bounds exclude

[Draft 004, Sections 17–18](preprints/004/Scalar-Relationships.pdf) puts a restriction on any sequence reaching the threshold above. Write $Y_u=e^{-uB_S/2} W$, $K(u)=\|Y_u\|^2$ and $I(s)=\mathcal N_s(W)^2$ for $W=G$ or $T_r$. Average over $u\ge s$ with density $K(u)/I(s)$. If $I(s)\ge cLA>0$ and $s=s_L$, the mean normalised resampling energy is

$$
\frac{K(s)}{I(s)}\le\frac{3\log L}{s}+\frac{6}{cL^2}.
$$

For a group of route products with at least $m$ privately selected links each, the selected links being conditionally independent as a whole, the mean squared total variation change under their joint conditional redraw is at most $24/(\varepsilon^2 m)$ times that bound. Here $\varepsilon$ is the two-sided Haar comparison constant of 004. The observer may read all other histories. For a single time there are also bounds relative to the original ensemble on networks of sufficiently large girth.

An important remaining term for a test $f$ and a redraw $P_J$ is the change in $P_J f$ under the squared weight. The sign example in Sections 15–16 shows that a large number of weak observations can share a predictor in an auxiliary model. A proof for the homogeneous Wilson Hamiltonian needs an estimate on the actual signed shell sum over whole histories. The one-time parity result and the small change under redraw do not give such an estimate.

## Overlapping blocks at one physical time

**Exploratory addendum to Section 7.** This is a sufficient criterion and a concrete way to attack the outstanding estimate. No bound on the required angles in the interacting Yang–Mills vacuum is claimed. The method adapts classical overlapping-block arguments, for example the bisection method discussed in [Toninelli's notes on kinetically constrained models](https://www.ceremade.dauphine.fr/~toninelli/KCM_springer_brief.pdf) and the broader [block factorisation literature](https://doi.org/10.1007/s00220-021-04237-1).

### Rephrase the problem

Fix a finite lattice and its true ground-state probability law. On the gauge-invariant subspace of its square-integrable functions, let

$$
P_D f = \mathbb E[f\mid U_{D^c}],\qquad V_D(f)=\|(I-P_D)f\|_2^2.
$$

Here D is a set of links. Gauge transformations preserve the law and act separately on each link coordinate, so these conditional projections preserve gauge invariance. The goal is a lower bound on the sum of the single-block variances relative to the global variance.

### A two-region estimate

Write a region as a union of two possibly overlapping regions, $D=A\cup B$. Define

$$
\rho(A,B)=\|(P_A-P_D)(P_B-P_D)\|_{\rm op}.
$$

This measures how similar two residual predictions can be after each side has lost access to its part of the region and their common exterior information has been removed. A value near one allows the two sides to reconstruct almost the same fluctuation. Because the norm is taken over all physical observables, this includes functions involving many loops at once.

For every physical function,

$$
(1-\rho)V_D(f)\le V_A(f)+V_B(f).
$$

**Proof.** Put $g=(I-P_D)f$, $R=P_A-P_D$, $S=P_B-P_D$. The two differences are orthogonal projections because $P_D$ is a subprojection of each larger projection. If $u,v$ belong to the ranges of $R,S$, respectively, then $|\langle u,v\rangle|\le\rho\|u\|\|v\|$. Thus the map $(u,v)\mapsto u+v$ has squared norm at most $1+\rho$. Composing with its adjoint yields $R+S\le(1+\rho)I$. Subtract the two projected squared norms from $2\|g\|^2$.

### A scale-by-scale target

At each level j of a finite recursive cover, choose a distribution of pairs A, B for each parent D. Suppose that

- every pair covers D and has $\rho(A,B)\le r_j<1$,
- each link of D belongs to both children with probability at most $s_j$,
- the last level consists of individual links.

Apply the two-region estimate recursively and average over the covers. A given link's expected multiplicity grows by at most $1+s_j$ at a split. Inducting from the leaves gives

$$
\operatorname{Var}(f)
\le
\prod_j \frac{1+s_j}{1-r_j}
\sum_l V_{\{l\}}(f)
\le
\prod_j \frac{1+s_j}{1-r_j}
\sum_l V_{B_l}(f).
$$

The last step follows from $l\in B_l$. Hence a sufficient condition at fixed magnetic coefficient is a bound independent of volume on

$$
\sum_j \left[\log(1+s_j)-\log(1-r_j)\right].
$$

Combined with Lemma 7, this would give a volume-independent gap in the chosen lattice units. A physical continuum statement would still need control as the coupling changes, a suitable energy conversion and a rigorous limiting argument.

### How to try to falsify it first

1. For product Haar measure, the conditional projections commute and $P_AP_B=P_D$. A disjoint partition gives a bound of 1 for the block coefficient. The exact singlet count in Section 7 gives 32. This comparison shows how much the recursion can lose.
2. In Proposition 8 choose D to be the whole lattice and partition the selected triples into two halves of comparable size, keeping each triple intact. Each half can predict the common sign with mean squared error at most $A_*^{\lfloor N/2\rfloor}$. The two centred posterior means then have normalised correlation tending to one by Cauchy–Schwarz. The angle estimate correctly detects a global problem that pair traces miss.
3. For the homogeneous Wilson model the outstanding step is to bound this correlation for overlapping slabs under the true vacuum law. Begin with a buffer region whose width grows with slab size. A large correlation found on even a small collection of loop products disproves a proposed small upper bound. A small value in that collection cannot certify the operator norm. Any proof needs control of the omitted functions.

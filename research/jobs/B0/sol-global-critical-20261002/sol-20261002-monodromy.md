# Full cusp lattice and global monodromy

2 October 2026. Worker evidence for B0_NEW_GLOBAL_INPUT; controller alone
integrates and promotes. Frozen base:
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; supplied worktree patch SHA256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.

The reader is the controller testing whether the full vanishing-cycle lattice
forces degree one. The exact local lattice survives, but its extension to an
invariant sublattice for every global monodromy is unsupported. No marked
infinity-conductor allocation or new B0 producer is obtained.

## Actual source and exact lattice claim

Let `F=(P,Q):C^2 -> C^2` be one polynomial Keller map with
`J(P,Q)=kappa != 0` and field degree `mu`. Translate a target point in a
finite-etale open to zero, so `F^-1(0)` consists of exactly `mu` retained
points. Fix `beta != 0`, coprime integers `1<r<s`, and put

    U=Q^r-beta^r P^s,       M=(r-1)(s-1).

Because `dP,dQ` are a basis at every affine point,

    dU=r Q^(r-1)dQ-beta^r s P^(s-1)dP

vanishes precisely where `P=Q=0`. At each such point, the analytic coordinates
`P,Q` identify the germ with the irreducible cusp `q^r-beta^r p^s`. Its Milnor
surface has one boundary component, genus `M/2`, and integral first homology
of rank `M`. The one boundary component uses coprimality; it is essential to
the following integral assertion.

Let `B_U` be the entire finite bifurcation set of `U`, including every
bifurcation at infinity. Choose a sufficiently small nonzero regular value
`t` near zero and disjoint Milnor balls around the `mu` affine critical
points. Write `G=U^-1(t)` and `H=H_1(G,Z)`. Inclusion of the local Milnor
surfaces supplies an orthogonal integral summand

    L = direct_sum_(a in F^-1(0)) L_a,       rank L=mu M,
    H = L direct_sum K,                    K=L^perp.

Here orthogonality is for the oriented intersection form on the affine
surface. That form may have a radical on `H`; no nondegeneracy is assumed
for the whole affine fiber.

Proof of injection and splitting: the intersection form on each `L_a` is
unimodular, because its surface has one boundary component. Inclusion into
`G` preserves intersection numbers, and cycles in distinct Milnor balls
have intersection zero. If a sum of local classes becomes zero in `H`,
pairing with the bases of each `L_a` makes every coefficient zero. For any
`h in H`, unimodularity gives a unique integral `l in L` having the same
pairings with all of `L`. Then `h-l in L^perp`, proving the integral direct
sum. In particular, if `g(G)` denotes the sum of the genera of the smooth
compactifications of all connected components of `G`,

    2 g(G) >= mu M.

This formulation does not need a separate generic-connectedness theorem.
It includes every affine and infinity puncture of `G`.

## The monodromy around zero

Let `T_0` be monodromy around a small positive loop about zero containing no
other member of `B_U`. Along this loop, a global fibration trivialization can
be chosen to respect the disjoint local Milnor fibrations: their horizontal
fields extend over the complement along the regular loop. Thus the induced
action on each embedded `L_a` is its usual cusp monodromy. This is a choice
of compatible geometric representative; it does not assert a preferred
global framing or invariance under other loops.

Since `T_0` preserves intersections and `L`, it also preserves `K`. Over
`C`, its characteristic polynomial therefore has the exact factor

    det(z I-T_0 | H) = Delta_rs(z)^mu det(z I-T_0 | K),

    Delta_rs(z) = ((z^(rs)-1)(z-1))/((z^r-1)(z^s-1)).

The quotient is a polynomial of degree `M`, and `Delta_rs(1)=1`. An infinity
bifurcation at zero remains in the action on the complementary summand.
The proof never assumes that the complement of the Milnor balls has trivial
monodromy around zero.

For every other `b in B_U`, retain its operator `T_b`. With based loops and
an order fixed by the usual sphere relation,

    T_0 T_b1 ... T_bk T_infinity = I.

Consequently the cusp factor for `T_0` cannot be substituted for the full
characteristic polynomial of `T_infinity`. In general `T_b` need not
preserve this transported local summand `L`.

## First unsupported bridge and a scoped control

The first unsupported bridge is either of these equivalent intended repairs:

1. Every monodromy at an infinity bifurcation acts trivially on the local
   cusp classes transported from zero, or preserves enough of their joint
   decomposition to prohibit compensation.
2. The polynomial source supplies a genus/rank upper bound below the
   `mu M` local contribution, with the other bifurcations accounted for.

The constant-Jacobian calculation constructs neither assertion. A
nonproper map may have affine-smooth atypical fibers, so the absence of
additional affine critical points does not remove the `T_b` factors.
An upper bound from the polynomial degree increases with the degrees of
`P,Q`; it does not supply a uniform degree-one conclusion here.

An exact linear-algebra control tests the purely spectral bridge. For the
`(r,s)=(2,3)` cusp, put

    A = [[1,1],[0,1]],     B = [[1,0],[-1,1]],
    C = A B = [[0,1],[-1,1]].

All preserve the unimodular rank-two alternating form. The matrix `C` has
characteristic polynomial `z^2-z+1`, exactly the trefoil cusp polynomial.
For any integer `n>=2`, take direct sums of `n` copies and set

    T_0=C^direct_sum_n,
    T_1=(B^-1)^direct_sum_n,
    T_2=(A^-1)^direct_sum_n,
    T_infinity=I.

Then `T_0 T_1 T_2 T_infinity=I`; `T_1,T_2` are unipotent. Thus integral
symplecticity, quasi-unipotence, a full local cusp block, and the global
product relation permit the entire local spectrum to be compensated by
other factors. This controls only that algebraic inference. It does not
construct a polynomial fibration or a Keller source, and it does not supply
the geometric infinity operators needed by the original problem.

The surviving suffix is exact: if a source theorem proves `K=0` and removes
all other bifurcation operators, then `T_infinity=T_0^-1` and the cusp
polynomial appears with exponent `mu` in its spectrum. Even this suffix
requires a further source-derived spectrum or rank restriction to force
`mu=1`. Neither finiteness of `F` nor tameness of `U` is available as an
input.

## Source map and relation to B0

The retained morphism on each generic source fiber is

    F|G : G -> D_t={q^r-beta^r p^s=t}.

It is etale on its entire affine source. Extending it to the smooth
projective compactifications gives maps whose total degree is `mu`; every
ramification point lies in the omitted source boundary. Boundary points
over finite points of `D_t` and points over its infinity must both remain.
The local lattice does not specify where any of that ramification lies.
It therefore does not repair the marked conductor-allocation gap in
`research/coord-20260926/proof-paths/b0-path.md`, section C. Local cusp
genus and a total ramification balance are already within that baseline.

## Primary-source record

Local search: `rg --files literature` and author/topic searches found no
Siersma-Tibar paper. Under this worker's restriction to its assigned durable
packet, the primary PDF was read in scratch storage; the controller owns
any addition to `literature/`.

Dirk Siersma and Mihai Tibar, *Singularities at Infinity and their Vanishing
Cycles, II. Monodromy*, published version, Publ. RIMS 36 (2000), 659-679,
DOI 10.2977/PRIMS/1195139641. Revision date in the paper: 24 December 1999.
[Primary publisher PDF](https://ems.press/content/serial-article-files/40763).
Scratch: `/tmp/jc2-st2000-monodromy.pdf`; SHA256:
`47df2f6a156c8c7c8f5ce5a715e40c6621a141d3b4254037084bfe0b74bc4cc5`.

Read depth: introduction, pp.659-661; section 4, pp.667-671, especially
Theorem 4.2, Proposition 4.3, Proposition 4.5 and Remarks 4.6(a);
Theorem 5.2 and its proof, pp.672-673. Theorem 4.2's sphere-count statement
requires isolated W-singularities at all fibers; this packet does not
silently import that count. Remarks 4.6(a) explains why its relative
homology splitting need not split relative monodromy. Theorem 5.2 retains
relative factors at infinity for an arbitrary polynomial. These primary
results support retaining those factors; they provide no Keller-source
adapter that forces them to vanish. The local integral splitting above is
proved directly and does not depend on importing the relative splitting.

Verdict: exact scoped lattice lemma and precise source-global block. No
degree-one claim, no source counterexample, no new marked B0 inequality.

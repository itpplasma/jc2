# Independent composition audit: complex-to-real trigonal deformation

## Verdict

**VERDICT: PASS (at the stated composition scope, conditional on the frozen
C244--245/C31/C126/C201/C3P interfaces).** I found no unsupported
load-bearing bridge in §4 when C244 §§1--3 are used as their marked
topological argument. In particular, §4 does not construct, and does not
need, a holomorphic Keller map over the real member.

Frozen candidate:

    /home/ert/proj/jc2-scratch.WuqWEE/codex-complex-trigonal-real-deformation.md
    SHA-256 36167982f0e95ce1c919928a2a5fc79970edba465252871853dbf0ffa45ae3a1

The §§1--3 prerequisite review was consumed at:

    /home/ert/proj/jc2-scratch.WuqWEE/luna-review-complex-trigonal-deformation.md
    SHA-256 10c562936f7f4398c167b833f79177e106a656f15a486f2adcaf4740e78b8ef5

## Reviewed scope and imports

I audited only the composition in §4, while checking its exact interface to
the already reviewed deformation. The read-only inputs were C/244
(`14a7f31002af45c8984655d15d608c81e321aab8459ba7abec0b2500152113b7`) and
its C/245 review
(`0ca1b04e4caf323e4d662b304a5c0718fc910aee3de43bad5996aad6facf27c9`),
with C/31, C/126, C/201/C/202 and the reviewed C3P source at the hashes
recorded by C/245. The Euler suffix is not reproved here; it is consumed
only at those actual-source scopes.

## No first bad bridge: the correct marked-cover transport

Let (D_o) be the normalized original complete divisor and let

    F : X = C^2_source -> C^2_target \ D_o

denote the original Keller cover over the complement, with monodromy

    rho_o : pi_1(C^2 \ D_o) -> Sym(Omega).

The §3 isotopy is an orientation-preserving homeomorphism of pairs, including
the infinity line,

    h : (C^2,D_o) -> (C^2,D_R).

Restricting h to complements and pulling back the *topological* cover gives
the marked cover over (C^2\setminus D_R) with

    rho_R = rho_o o (h_*)^{-1}.

This has the same sheet set and degree. The construction need not be, and is
not claimed to be, a polynomial or holomorphic map from the source to the
real target. Positive normal meridians, endpoint labels, local subgroup
inclusions and peripheral tubes are carried by the relative marked isotopy,
so the original retained subsets and their C3P peripheral invariance give
the corresponding marked data for this pulled-back cover.

C244 §§1--3 use precisely this data: its real vertical corridor supplies
the endpoint groups and the common retained (B)-test, while its supported
node detours and normal-torus argument use only the marked complement action
and C3P invariance. Pulling the resulting paths back by (h^{-1}) produces
subgroups (K_0,K_1) in the original complement group, with

    <K_0,K_1> = G,
    R = the same original retained subset,
    n_i = |Fix(rho_o(K_i) intersect R)|.

Thus the argument never treats the pulled-back cover as an actual real
Keller source. This is the necessary variance distinction, and §4 states it
explicitly in its “equivalently pull ... back by h^-1” sentence.

## Source Euler ledger remains on the original divisor

The phrase “local numbers ... unchanged” is valid only in the preceding
marked-action sense, not as a claim that source points over (D_R) exist.
The safe reading, which is the one used by the displayed conclusion, is:

* (d=|R|) and the fixed-set counts are transported by conjugating the
  monodromy action;
* the C31/C126 Euler calculation is evaluated on the original actual source
  and (D_o), which has the same singularity profile as (D_R);
* no Euler characteristic of a hypothetical real source is introduced.

For the original complete reduced irreducible curve, C31 gives

    1 = N*mu - (1+2N)*d + n0+n1 + N*(2d-mu),

where every ordinary node contributes (2d-mu). The terms cancel to

    1 = n0+n1-d.

Since C244 gives generation by (K_0,K_1), the transitive degree-(mu>1)
action has

    Fix(K_0) intersect Fix(K_1) = Fix(<K_0,K_1>) = Fix(G) = emptyset.

Both fixed sets lie in the one common (R), hence (n0+n1<=d), contradicting
the ledger. This is a valid source-side contradiction, not an isotopy claim
about (X).

## Quantifier and degree check

The real member has exactly the hypotheses needed by C244:

* (s>3) and (gcd(3,s)=1), so the polynomial parametrization is finite
  birational, irreducible and reduced, with one infinity branch;
* the fixed critical parameters (0,1) give the two distinct endpoint
  images, and the exact (A_{2a},A_{2b}) conditions plus the no-third-root
  inequalities give isolated genuinely unibranch endpoints;
* all remaining finite singularities are ordinary nodes, with
  (N=s-1-a-b). The affine delta total (s-1) follows from the fixed
  ((s-3,s)) infinity Puiseux pair, so this count applies equally to the
  original and real members;
* C244 does not require the interval ((0,1)) to be node-free. Its local
  torus/C3P transport handles every middle-sheet node, and non-real or
  outside-corridor nodes only add the usual complement relations.

The complex affine target changes in §1 are lawful polynomial automorphisms;
they preserve the actual source, generic degree, reduced complete divisor and
all C31 data before the non-holomorphic ambient isotopy is used.

## Minor wording repair (not a mathematical gap)

For integration, replace or annotate “local numbers of retained source
points ... are unchanged” with “the corresponding marked fixed-sheet counts
are transported; the actual source-point counts and Euler identity remain
those of the original source.” This prevents a reader from interpreting
(D_R) as having a deformed Keller source. The next sentence and the
pullback formulation already supply the required mathematical content.

## Conditional suffix and non-claims

The conclusion is unconditional **within the stated family** of complete
reduced divisors arising from finite-birational coprime ((3,s)) polynomial
parametrizations with exactly two finite unibranch (A_{2a},A_{2b}) points
and otherwise ordinary nodes, for an actual Keller source of degree
(mu>1). It is not a claim for nonreduced divisors, repeated critical
parameters, noncoprime infinity, additional nonordinary or reducible
components, or an arbitrary complex trigonal curve without the marked
deformation hypotheses. All source/Euler and C3P assumptions remain exactly
those of their frozen reviewed inputs.

## Reopening condition

Reopen only if C244 is intended to require a literal Keller realization over
the real curve rather than its explicitly used marked topological §§1--3
argument. Under that stronger reading the candidate would need to state the
abstract marked-cover lemma (or prove it directly); the existing §4
“pull back by (h^{-1})” sentence is the exact repair/interface.

No repository or authoritative research file was edited.

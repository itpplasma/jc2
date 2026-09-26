# Independent review of Theorem A (A1)-(A3), genus-drop-attack/proof.md

Reviewer: fresh Sonnet worker, no prior authorship of the target material,
did not read `review-sonnet/review.md` (sibling review of Theorems B-E)
until after forming my own verdict on Theorem A, to avoid anchoring.
Base revision: `300393d44bb9b256b919e84f2ef10f372adfeaf0` (matches the
proof's stated base; current HEAD `40603d4d` does not touch this file).
File reviewed: `research/coord-20260922/genus-drop-attack/proof.md`,
Section 2 (lines 94-149), plus the general setup in Section 1 that
Theorem A's statement silently depends on.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.**

The homological argument for (A1)-(A3) is correct and is a genuinely new,
self-contained route to conclusions that overlap with, and in the
missing-curve-structure part actually **strictly strengthen**,
`C_20260921_MISSING_BRANCH_SEPARATION`. It removes that node's central
unverified hypothesis (`H_1(boundary)=0`, assumed there) by proving the
analogous vanishing unconditionally from rationality of `X` alone. I
found one real, fixable scope gap (irreducibility/density of `C^2` in
`X` is used but not stated as a hypothesis) and one lemma that is
standard but unproved in the text, which I verified independently by
direct computation rather than by trusting the citation.

## Reconstruction, step by step

**Setup carried over from Section 1 (not restated in Theorem A itself).**
`Z = X\C^2` has pure dimension 1: an isolated point `q` of `Z` would let
the coordinates `x,y` extend across `q` by normality (S2/Hartogs,
codimension >= 2), and separatedness would then force `q` in `C^2`. This
step needs only that `X` is normal and `C^2` is open in `X`; it does not
need finiteness of any map to `A^2`, and it is fine as far as it goes.
It does *not*, however, rule out `X` having an entire extra 2-dimensional
component `Y'` disjoint from `C^2` (that is not an "isolated point").
See "Gap 1" below.

**(A1), part 1: `H^1(D;Q)=0` for `D = Y\C^2` on a resolution `Y` of a
compactification `Xbar`.** Since `C^2` is dense open in `X` (assumed,
see Gap 1) with function field `C(x,y)`, and `Xbar` is a compactification
of `X`, `Xbar` and its resolution `Y` are birational to `A^2`, hence
rational; smooth projective rational surfaces have `H^1(Y;Q)=0` (blow-ups
of `P^2`/Hirzebruch surfaces, `b_1=0`, classical). The excision
`H^n(Y,D) = H^n_c(C^2)` plus the pair LES gives
`H^1(D) = im(H^1(Y)->H^1(D))` (since `H^2_c(C^2)=0`, real dimension 4,
top degree 4), and `H^1(Y)=0` forces `H^1(D)=0`. I checked this exact
diagram chase by hand; it is correct and uses only `H^1(Y)=0` and
`H^2_c(C^2;Q)=0`, nothing else.

**(A1), part 2: `H^1(E_q;Q)=0` at a singular point `q` of `X`.**
`Sing(X) subset Z subset D` (`C^2` is smooth). The claim
"`H^2_c(D\E_q) -> H^2(D)` is injective because it sends fundamental
classes of the components outside `E_q` to independent classes" is
**stated without proof**. I did not accept it on the author's say-so; I
built an independent oracle (`independent_oracle.py` in this directory)
that computes cellular (co)homology of compact curve configurations
modeled as 2-spheres glued at finitely many points, in four incidence
patterns disjoint from anything the author used: a 3-fold bouquet at one
point, 3 spheres sharing the *same* 2 points ("banana"), a 4-sphere
linear chain, and a 5-sphere cycle (the only one with a topologically
forced relation, `b_1=1`). In every pattern, `rank H^2 = number of
spheres` exactly, confirming the sub-lemma the author needs
(independence of component fundamental classes in `H^2` of the ambient
configuration) is a robust, gluing-pattern-independent fact, not
something that only works in the transversality-free cases my first,
buggy version of the script accidentally tested. `python3
independent_oracle.py` -> `ALL OK`.

Given that, the diagram chase (`H^1(E_q)` maps to 0 in `H^2_c(D\E_q)`
because the latter injects into `H^2(D)`, so `H^1(E_q) = im(H^1(D)->
H^1(E_q)) = 0` since `H^1(D)=0`) is correct as written.

**(A1), part 3: QHS link.** Negative-definiteness of the intersection
form on the exceptional set of any resolution contracting to a normal
point is the classical Mumford/Grauert fact (true unconditionally, not
specific to this setting); it gives a rational isomorphism
`H_2(T)->H_2(T,L)`, hence (from the pair LES for `(T,L)`) an injection
`H_1(L;Q) -> H_1(E_q;Q)`. Since `H_1(E_q;Q)=0` (dual to `H^1(E_q;Q)=0`
via UCT over `Q`, just established), `H_1(L;Q)=0`: QHS link. I checked
this resolves correctly against the standard counterexample class (a
cone over a genus >=1 curve has negative-definite intersection form too,
but is *not* QHS): the argument does not contradict that case, because
there `H^1(E_q;Q)` is the genus contribution and is nonzero — exactly
what rationality of `X` (forced by containing `C^2`) rules out here. This
cross-check materially increased my confidence that the argument is not
secretly vacuous or circular.

**(A2): `H^1_c(Z;Q)=0`.** `X` is a `Q`-homology manifold by (A1), so
Poincare duality gives `H^1_c(X;Q) = H_3(X;Q)`. `X` affine (Stein) of
complex dimension 2 has the homotopy type of a CW complex of real
dimension <=2 (Andreotti-Frankel for the smooth case, Hamm 1983 / Artin
vanishing for the singular case — both correctly used, standard),
so `H_3(X;Q)=0`. The pair LES for `(X,Z)` with
`H^1_c(C^2)=H^2_c(C^2)=0` then forces `H^1_c(Z;Q) = H^1_c(X;Q) = 0`.
Correct, and it does not need finiteness of any map either.

**(A3): unibranchness, disjointness, `A^1` normalization.** The
normalization sheaf sequence `0 -> Q_Z -> nu_*Q_Zt -> skyscraper -> 0`
gives, since `Z` and `Zt` are affine curves (closed in affine `X`, resp.
finite over an affine curve) and hence have no compact components,
`H^0_c(Zt)=0`; exactness at the skyscraper term then makes
`(+)_z Q^{r_z-1} -> H^1_c(Z)` injective, and `H^1_c(Z;Q)=0` from (A2)
forces every `r_z=1`: analytically unibranch everywhere, including at
points where two *different* components would otherwise meet (disjoint
components follow immediately). The same sequence then gives
`H^1_c(Zt;Q)=0`; with `Zt` now a disjoint union of smooth affine curves,
the standard Euler-characteristic computation
`chi_c = 1 - h^1_c = 2-2g-k` for a genus-`g`, `k`-punctured smooth curve
forces `h^1_c=0 <=> (g,k)=(0,1)`, i.e. each component is `A^1`. I
reproduced this arithmetic by hand (not in the text) and it is exactly
right. `nu` bijective + finite + a morphism of varieties is then a
homeomorphism, giving `chi(Z)=s` and `chi(X)=1+s`. All correct.

## Gaps found

**Gap 1 (real, but narrow — affects the stated generality, not the
actual application).** Theorem A's hypothesis "`X` a normal affine
surface containing `C^2` as an open subset" is used throughout as though
`C^2` is *dense* in `X` (needed for `Xbar` to be birational to `A^2`,
hence rational, hence `H^1(Y;Q)=0`). If instead `X = C^2 unsqcup Y'` for
any other normal affine surface `Y'` (a normal affine surface, being a
disjoint union of normal irreducible pieces, is allowed to be
disconnected), then `X` satisfies the literal hypothesis as stated, but
`Z = X\C^2 = Y'` is 2-dimensional, not "a disjoint union of curves" at
all — Theorem A's proof, and even the setup lemma in Section 1 that `Z`
has pure dimension 1, silently assume `C^2` is dense (equivalently `X`
irreducible). This is a real hole in the Summary's claim (lines 33-35)
that the result "holds unconditionally for every open embedding of `C^2`
into a normal affine surface" — it needs "irreducible" or "with `C^2`
dense" added. It does **not** threaten the actual downstream use
(Theorems B-E, and the genus-drop program): there, `X` is the finite
normalizer of `C[u,v]` in `C(x,y)`, i.e. `Spec` of the integral closure
of a domain in a single field, which is automatically a domain, hence
`X` is automatically irreducible. I recommend the author add
"irreducible" (or "with `C^2` dense") to Theorem A's stated hypotheses
before it is cited elsewhere as fully unconditional.

**Gap 2 (a documentation gap, not a mathematical one).** The
"independent classes" sub-lemma used inside (A1) is asserted, not
proved, and is exactly the kind of statement that most often hides an
error in resolution-graph arguments (I initially built a flawed test of
it that passed only because it accidentally collapsed to a
homotopy-equivalent easier case — see the two case comments in
`independent_oracle.py`). Having now verified it directly in several
genuinely distinct incidence patterns including one with nontrivial
`H^1` (the 5-cycle), I am confident the lemma is correct as used, but the
proof text should either cite a specific standard reference (e.g.
Mumford 1961's topology-of-normal-surface-singularity computations, or
Neumann's plumbing calculus) or spell out the one-line reason (the
top-dimensional strata of a compact curve configuration always generate
`H^2` freely, with only `H^1` seeing the incidence graph's cycle rank).

## Relation to `C_20260921_MISSING_BRANCH_SEPARATION`

That node's reviewed statement is explicitly conditional: "Under the
actual finite-normalization and full-SNC rational-homology-sphere
**boundary hypotheses**" (`H_1` of a *different* object — the plumbing
boundary at infinity of a resolution of a general finite map's source,
in `research/frontier-parallel-20260921/T123/higher-singularities/01-*`
— is *assumed*, not proved, in that packet). Theorem A's `Z` is a
different object (the finite missing curve `X\C^2`, not a boundary at
infinity), and Theorem A proves the analogous unibranch/disjoint
conclusion about *that* object with **no boundary-homology hypothesis at
all** — it derives the vanishing it needs from rationality of `X`
(forced by containing `C^2`) plus classical Andreotti-Frankel/Hamm
vanishing. So Theorem A's (A3) is not already recorded in that node
under the same unconditional scope; it is new, and — modulo Gap 1 — a
genuine strengthening: it eliminates the need for T123's central
unverified `H_1(boundary)=0` postulate for this particular conclusion,
and (A1)/(A2) additionally establish that `X` itself is a `Q`-homology
manifold, which T123 does not claim.

## What I did not re-derive

I did not independently re-verify that a normal projective compactification
`Xbar` of an affine `X`, and a resolution `Y -> Xbar` isomorphic over the
already-smooth locus, always exist (Nagata compactification + normalization
+ Hironaka resolution in char 0 — standard, cited implicitly, not
re-derived here). I also relied on the classical statements
(Andreotti-Frankel/Hamm 1983, Mumford 1961 negative-definiteness,
Zariski-Nagata purity used later in Theorem B) without re-proving them;
these are load-bearing but genuinely standard, unlike the "independent
classes" step, which is why I singled the latter out for an independent
computational check.

## Reproduction

    cd research/coord-20260922/genus-drop-attack/review-theoremA-sonnet
    python3 independent_oracle.py

Expected final line: `ALL OK` (sympy exact-rank cellular homology of four
curve-configuration incidence patterns, all confirming `rank H^2 =
#components`).

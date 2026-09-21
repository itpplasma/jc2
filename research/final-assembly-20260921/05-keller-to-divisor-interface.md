# Keller-to-divisor interface: from `mu>1` to a complete reduced nonproper divisor with A1-normalized components of one common coprime type

Author: Fable/Claude (lane 5), 21 September 2026. Status: AUTHOR-PROOF;
fresh independent review required before any consumer relies on it at
reviewed level. Closes gap G0 of `01-coverage-tree.md` / `03-conditional-
assembly.md` at author level, and records the resolution of gap G2 (section 6).
JC2 remains OPEN; nothing here excludes any divisor.

## 0. Contract

    CLAIM: Let F=(P,Q):A2->A2 be polynomial with J(P,Q)=kappa in C*, and
           mu=[C(x,y):C(P,Q)]>1. Then the Jelonek nonproper set A_F is a
           nonempty reduced affine plane curve D, and every irreducible
           component C_i of D has normalization A1, with a finite BIRATIONAL
           polynomial parametrization t->(p_i(t),q_i(t)) of coordinate degrees
           (m'_i d, m'_i e) in Chau's frame, where (d,e) is one coprime pair
           common to all components, and D has one point at infinity.
    SOURCE: original ring C[x,y], target C[u,v]=C[P,Q]-image coordinates;
           Chau's frame is a linear SOURCE change only; A_F is unchanged by it.
    INPUTS: established: inverse function theorem; covering theory of the
           simply connected C^2; Krull/Luroth; generic fibre cardinality = mu.
           QUOTED-CHECKED literature: JEL93-T15 (Jelonek 1993, Theorem 15),
           CHAU04-T1 (Chau 2004, Theorem 1) and its Corollary 2, both read at
           theorem level in the local PDFs on 21 September 2026 (section 7).
           open: none inside this packet; the theorem-level correctness of the
           two imported results is trusted as published.
    DELTA: the repository had no node recording the passage
           "Keller, mu>1 => complete reduced nonproper divisor with
           A1-normalized components"; R19_NONPROPER_PRIMARY is OPEN and
           concerns a different (RNS-invariant) goal. This packet supplies
           the passage as one explicit statement with the frame bookkeeping,
           and records the stronger common-type consequence.
    FIRST GAP: none claimed; the imported theorems' proofs are not
           reconstructed here (they are classical, published, primary-read).
    CONTROLS: F=(x, y+x^2) (automorphism): A_F empty, consistent with Lemma 1.
           F=(x, xy) (not Keller): A_F={u=0}; Lemma 1 does not apply, showing
           the Keller hypothesis is used only through etaleness.
    OUTPUT: this file; proposed node FA_20260921_KELLER_TO_DIVISOR in
           04-integration-proposal.yaml; consumer: step S1--S2 of 03 and
           interface I0--I1 of 01.
    CHECK: fresh review of Lemmas 1 and 4 (elementary) and of the exact
           reading of the two imported theorems (section 7).

## 1. Definitions

`A_F` is Jelonek's set of points at which `F` is not proper: `y in A_F` iff
there is no neighbourhood `U` of `y` with `F^{-1}(cl U)` compact (Jelonek 1993,
Introduction). `A_F` is closed. `F` is proper (as a map of topological spaces)
iff `A_F` is empty: if `A_F` is empty, cover a compact `K` by finitely many
closed neighbourhoods with compact preimages. Write `mu` for the degree of
the field extension `C(x,y)/C(P,Q)`; for a dominant map of `C^2` the generic
fibre has exactly `mu` points (characteristic zero, separable extension).

## 2. Lemma 1 (nonempty nonproper set)

**Lemma 1.** If `F` is a Keller map with `mu>1`, then `A_F` is nonempty.

Proof. Suppose `A_F` is empty, so `F` is proper. Since `J(P,Q)` is a nonzero
constant, `F` is a local biholomorphism at every point (inverse function
theorem). A proper local homeomorphism between locally compact Hausdorff
spaces is a covering map: fibres are compact and discrete, hence finite; for
`y` with fibre `{x_1,...,x_k}` choose disjoint neighbourhoods `V_j` mapped
homeomorphically onto neighbourhoods of `y`; properness gives a neighbourhood
`U` of `y` with `F^{-1}(U)` inside the union of the `V_j` (otherwise a sequence
outside the union with images tending to `y` would have an accumulation point
in the fibre, contradiction), and shrinking `U` makes it evenly covered. `C^2`
is connected and simply connected, so the covering is trivial: `F` is a
homeomorphism, in particular injective, so the generic fibre has one point
and `mu=1`. Contradiction. QED.

This is a direct proof and does not use CHAU07-EQ; it is consistent with it.

## 3. Lemma 2 (curve, rational components; what Jelonek does NOT give)

**Lemma 2.** `A_F` is a (reduced) affine plane curve of degree at most
`(deg P deg Q - mu)/min(deg P,deg Q)`, and every irreducible component is a
rational curve.

Proof. JEL93-T15 (read at theorem level, section 7): for a dominant polynomial
map `f:C^n->C^n` the nonproper set is empty or a uniruled hypersurface of the
stated degree bound. For `n=2` a hypersurface is a curve. Jelonek's
definition of uniruled (his section 2): there is a variety `W` of dimension
`n-1` and a dominant rational map `W x P^1 --> X`; for a curve, `W` is a
point, so each component is dominated by `P^1`, i.e. rational. QED.

**Remark (why Lemma 2 is not enough).** Jelonek's uniruledness is by
`P^1`, not by `C`. A rational affine plane curve may have several places at
infinity (for example `uv=1`), and then its normalization is not `A1`. Every
reviewed exclusion in the repository assumes `A1`-normalized components. That
assumption therefore requires the Jacobian-specific input of section 4, not
Theorem 15 alone. (Jelonek's later `C`-uniruledness papers are not in the
registry and are not used.)

## 4. Lemma 3 (Chau's frame and polynomial parametrization)

**Frame.** Let `sigma` be a linear automorphism of the source `C^2_(x,y)`.
Then `F o sigma` is again Keller, and `A_(F o sigma) = A_F` because `sigma`
is a homeomorphism of the source and properness at a target point is
unchanged. For generic linear `sigma`, `deg(P o sigma)=deg_y(P o sigma)` and
`deg(Q o sigma)=deg_y(Q o sigma)` (the top-degree forms of `P` and `Q` do
not vanish at a generic direction). Put `K=gcd(deg P,deg Q)`,
`deg P=Kd`, `deg Q=Ke`, `gcd(d,e)=1`. Degrees are unchanged by `sigma`.
Chau 2004 records this frame invariance explicitly ("Since `A_f` does not
depend on the coordinate `(x,y)`", section 2, and the invariance of `d`, `e`,
`B^d/A^e`, `R_0` under right automorphisms, p. 204).

**Lemma 3 (CHAU04-T1, read at theorem level).** In that frame, with
`P=Ay^(Kd)+...`, `Q=By^(Ke)+...`, `A,B != 0`: if `A_F` is nonempty, every
irreducible component of `A_F` can be parametrized by a polynomial map

    xi -> (A xi^(m d) + lower order terms, B xi^(m e) + lower order terms)

for some positive integer `m` (Chau's (2)), and (Corollary 2) `A_F` is a curve
with one point at infinity whose branches at infinity have Newton--Puiseux
series `u = c v^(d/e) + ...` with `c^d = B^d/A^e`.

Consequences recorded for the coverage tree: (i) every component is the
image of a polynomial map `A1->A2`; (ii) the leading coefficients `A,B` are
nonzero, so the coordinate degrees of Chau's parametrization are exactly
`(md, me)`; (iii) the coprime type `(d,e)` is the SAME for all components
and equals the degree ratio of `(P,Q)` (in the sense `deg P:deg Q = d:e`);
(iv) all components pass through one common point at infinity with the
common slope class `c^d=B^d/A^e`. Item (iii)--(iv) is stronger than the
per-component types `(r_i,s_i)` used in `01`; the tree remains valid with
`r_i=d`, `s_i=e` for all `i` (after the single coordinate swap making
`d<=e`, applied to all components at once).

## 5. Lemma 4 (A1-normalization and the birational parametrization)

**Lemma 4.** Let `phi:A1->C` be a nonconstant polynomial map onto an
irreducible affine plane curve `C`. Then the normalization of `C` is `A1`,
and `phi` factors as `phi = psi o h` with `h:A1->A1` a polynomial of degree
`k>=1` and `psi=(p,q):A1->C` a finite birational polynomial parametrization.
If the coordinate degrees of `phi` are `(md,me)` with `gcd(d,e)=1`, then
`k | m` and the coordinate degrees of `psi` are `(m'd, m'e)` with `m'=m/k`.

Proof. Let `nu:C^~->C` be the normalization; `A1` is normal, so `phi` lifts
to a finite surjective morphism `phi^~:A1->C^~`. By Luroth, `C(C^~)` is a
subfield of `C(xi)`, so `C^~` is rational; its smooth completion is `P^1`.
Extend `phi^~` to `P^1->P^1`; it maps `A1` into `C^~`, so the complement of
`C^~` in its completion is contained in the image of the single point
`infinity`, hence is one point (`C^~` is affine, so the complement is
nonempty). Thus `C^~ ~= A1`. Write `phi^~=h` with `h` a polynomial of degree
`k`, and `psi=nu` in the coordinate `t` of `C^~=A1`; `psi` is birational onto
`C` (a normalization is birational), finite (affine normalization), and its
coordinates `p,q` are regular on `A1`, hence polynomials. Degrees:
`m d = k deg p`, `m e = k deg q`; since `gcd(d,e)=1`, `k` divides `m`. QED.

Combining Lemmas 1--4: **every component `C_i` of the complete reduced
nonproper divisor `D=A_F` of a Keller map with `mu>1` has normalization
`A1`, a finite birational polynomial parametrization of degrees
`(m'_i d, m'_i e)` in Chau's frame, and all components share the coprime
type `(d,e)` and one point at infinity.** This is exactly the hypothesis
package used by C/201--202 (`C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`) and
by every reviewed exclusion cited in `01`; `01` interface I1 and `03` step S2
may now cite this packet (author level) instead of the bare registry lines.

## 6. Gap G2 resolved by citation

The standalone reviewed consumer "abelian complement of the complete
nonproper set => automorphism" exists in the graph:
`UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`, status
INDEPENDENT-PASS-WITH-SCOPE, review
`research/unblock-round-20260920/02-luna-review-abelian-complement.md`.
Statement (quoted from the record): "If the fundamental group of the
complement of the complete nonproper set of a plane Keller map is abelian,
the map is a polynomial automorphism." Boundary: complement-group hypothesis
only; applies case by case. This is the id the cyclic-complement leaves of
`01` (I.1.c, I.1.d-nonrigid, I.2.b) and steps 3.2--3.3 of `03` should cite;
`C_20260920_NORI_COPRIME_NODAL_EXCLUSION` is one application of it. G2 was a
citation gap, not a missing theorem. G1 remains as stated in `03`.

## 7. Literature read receipt

Both PDFs were read on 21 September 2026 through `helpy_pdf` text mode
(`literature/jelonek-1993-nonproper.pdf` pages 1--8;
`literature/chau-2004.pdf` pages 1--3). Quoted: Jelonek Theorem 15 and his
definition of uniruled (section 2, `W x P^1(C) --> X`); Chau Theorem 1 with
hypotheses `J(P,Q)=const!=0`, `deg P=deg_y P=Kd`, `deg Q=deg_y Q=Ke`,
`gcd(d,e)=1`, `A,B!=0`, conclusion (2), Corollary 2, and the section-2
sentence on coordinate independence of `A_f`. No other literature was read.
Novelty: none claimed; Lemma 1 and Lemma 4 are standard arguments recorded
for dependency closure.

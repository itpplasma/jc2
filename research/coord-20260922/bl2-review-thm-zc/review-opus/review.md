# Opus fresh review of Theorem ZC (docs/zero-correction-cyclic-germs.md)

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE. There is no bad bridge in s.1-s.5, and the first checkpoint (s.2-s.3) passes. Fresh reviewer: neither the author of ZC nor the bl2 reviewer. |
| Frozen input | base HEAD 0e45682c; ZC committed in 34205cb7, sha256 3b8452189a68...8da, unchanged at HEAD. I also read the bl2 review.md, proof.md and zc_oracle.py/log. |
| Scope | Any boundary point z of the full normalization X of an ORIGINAL Keller map A^2->A^2 over C with b=ell-e*k=0. Then X is smooth at z, E and C are smooth, k=1, ell=e, and the germ is (u,w)->(u^e,w). The result is local: no inverse and no transversality between branches. |
| Imports | Orevkov jc86 Lemma 2.1 is QUOTED-CHECKED by me on the primary text (statement p.2; proof p.4 needs only polynomial f1,f2 and Lemma 2.2; I did not re-audit Lemma 2.2). Separation: registry row 201 (Thm A, IPWS), and it also follows from L2.1(a),(c). Also standard facts: miracle flatness, Stein factorization/ZMT, Mumford plumbing, Durfee, Milnor fibration, Grauert-Remmert. (B5) is re-derived in s.3 and not imported. |
| Load-bearing plane/mate steps | (P) l.38-50: endpoint chain, so pi_1(X_z-E)=Z. (M) l.68: pi_z is unramified off E (the mate makes U etale; separation leaves E as the only boundary curve). (D2) l.80: a singular plane branch has a non-virtually-cyclic knot group. |
| Controls | s.6 germ fails (P); the new mate-less germ (u^2,w^2) fails (M) with b=0 and k=2; an interior-curvette plumbing fails (P); the 3D control fails (D2). None over-proves. |
| Oracle | GAP (low-index subgroups, coset enumeration) and Singular (local orderings, primdecGTZ). This is a different code path from bl2's sympy. Both runs take under 2 s. |
| Consumer | bb6 R2 l.157: "D' has only smooth branches (b'=0, ZC)" is a correct application, because f'=1 means every branch of D' is selected. |
| Gaps | None blocking. Editorial: l.68 should cite separation (as bl2 says). The registry needs a ZC row and an Orevkov L2.1 row. |
| Novelty | Not certified. ZC extends Orevkov's Lemma 5.2 (hypothesis mu_x=mu_l, i.e. ell=e) to ell=e*k. I checked that statement on p.8. |

## 1. Reconstruction (independent of both prior texts)
**s.2.** Orevkov L2.1 (p.2) is stated for any locally invertible polynomial f, before any degree restriction. Each connected
component K of L_FC is a chain l_1..l_k, K meets L_inf only at p, p lies on l_k, l_k is non-constant, and l_i (i<k) is
constant. I checked (c) myself: if l_k were constant, then p in f^{-1}(infinity) would force the value to be infinite, which is impossible.
X~_Y:=f^{-1}(C^2) is proper over C^2. Its Stein factorization is finite, normal and birational with field C(x,y), so it is X.
The chain l_1..l_{k-1} is connected and constant, so it maps to one point z0. By ZMT the fibres are connected, so the fibre over z0
is exactly l_1..l_{k-1}, and l_k-p -> E is bijective. Near z0, E is resolved by an SNC chain whose strict transform l_k meets
only the END component l_{k-1}, transversally. The Mumford relations a_{i-1}a_{i+1}=a_i^{b_i} (a_0=1, a_{r+1}=meridian of E)
express every generator through a_1. The r x (r+1) relation matrix has a unit maximal minor (drop column 1: triangular with 1s),
so H1=Z and the group is Z. Equivalently, the end curvette's knot is a Heegaard core of the lens-space link, and its complement is a solid torus.
**s.3.** pi is finite flat (normal surface, CM, over a regular base), so the summand pi_z has degree ell. Over a generic c in C near v:
the E-germ gives k points (psi has local degree k, nu is bijective), each of length e. No other Z-curve enters X_z (separation). All other points lie
in U and have length 1. This gives (ZC2)=(B5). If b=0, any other curve of pi_z^{-1}(C) (pure dimension 1, being a Cartier pullback)
would dominate C and contribute to b. Hence (ZC3), and pi_z restricted to X_z-E -> B-C is finite and etale (X_z-E lies in U) of degree ell.
It is connected because X_z is normal, hence locally irreducible. This is VALID. Points over other branches of D at v lie in U, and the author handles them correctly (l.70).
**s.4.** Z=pi_1(X_z-E) has index ell in pi_1(B-C). The identification of X_z-E with (link-knot)x(0,1] uses the cone structure
of B-C lifted through the finite cover and uniqueness of links (Durfee), which l.52 cites as standard. I accept this. If C is singular,
then F_{2g} (2g=mu>=2) is normal with quotient Z; Z meets F_{2g} in a finite-index cyclic subgroup, contradicting Schreier. So C is smooth. This is VALID.
**s.5.** pi_1(B-C)=Z, so the unique connected degree-ell cover is u->u^ell. Normal finite extension is unique (Grauert-Remmert), so
X_z={(u,w)}, E={u=0} maps isomorphically to C, the transverse index is ell, and ell=e and k=1. The converse is immediate. This is VALID.
Byproduct check (not in ZC, not needed): with separation and the mate, pi_z is branched only over C. So a smooth C also forces
b=0 by the same s.5 argument. Thus b=0 is equivalent to C being smooth, which is consistent with the corollary at l.32 (a singular branch has b>=1).

## 2. Controls: each fails exactly at a plane or mate premise
- **Mate lacking** (new): pi(u,w)=(u^2,w^2) with E={u=0}. Singular gives ell=4. The fibre over (0,4) in C is two points of E,
  each of length 2, so e=2, k=2 and b=0. X, E and C are smooth, yet k=2, which contradicts the conclusion. The only failing step is l.68: pi is also
  ramified along {w=0}. In an actual Keller map that curve would lie in U (etale by the mate) or be a second boundary curve
  through z (excluded by separation). So the Jacobian mate is load-bearing exactly at l.68. This is sharper than bl2's A_{n-1} control.
- **Plane lacking**: the s.6 germ X0={w^2=r^3-s^2} gives ell(0)=2, one point of length 2 over (4,8) in C0, so e=2, k=1 and b=0.
  Its singular locus is {0} (Singular). GAP gives the index-2 trefoil subgroup with abelian invariants [0,3], which is not Z, so it fails (P) at l.44.
  U=X0-E0 is an etale double cover of A^2-C0, not A^2, so Orevkov L2.1 has no input.
- **Endpoint essential**: a curvette on the MIDDLE component of the chains [2,2,2], [2,3,2] and [3,2,3] gives abelian invariants [0,2], [0,2] and [0,3]
  (GAP), so the group is not cyclic. For 6 random end-curvette chains, GAP gives abelian invariants [0], and coset enumeration gives Index(G,<a_1>)=1, so G=Z.
- **Knot step**: for T(2,3) (index<=6), T(2,5) (<=5) and T(3,4) (<=4), every subgroup with H1=Z has more than 5 subgroups of index<=5,
  so none is infinite cyclic. The unknot group allows the cyclic covers. This matches l.80.
- **3D control** (docs/control-normalization.md): the boundary there is a surface. For n>=3, the local complement of an isolated
  hypersurface singularity has pi_1=Z (Milnor), so (D2) has no analogue, and the chain/knot step at l.44 is also dimension 2. ZC is local and
  proves no invertibility, so the control is not made invertible. I did not check bl2's claim that the triple-root stratum has b>0; it is not load-bearing.
- **Smooth model** (u^3,w): ell=3, and the fibre over (0,5) is one point of length 3, so b=0, consistent with ZC.

## 3. Dependency closure and the prior review
All non-standard inputs are reviewed or primary-checked: L2.1 (QC here and by bl2), separation (Thm A, IPWS), and
the nu bijection (Thm A). (B5) and flatness are re-derived above. Lemma 2.2's induction is imported unaudited, but it is a published 1986 lemma.
I agree with bl2's verdict, scope, and its editorial l.68 citation note. The bl2 oracle types some fold/sep values (e, k)
by hand rather than computing them. This is not load-bearing, because my oracle computes the controls independently. Bibliographic data (volume and year) were not verified.

## 4. Files (only this directory)
review.md; zc_gap_oracle.g (sha256 f67ac406...) and zc_gap_oracle.log; zc_sing_oracle.sing (137b35df...) and
zc_sing_oracle.log. Commands: `timeout 120 gap -q zc_gap_oracle.g`, `timeout 120 Singular -q zc_sing_oracle.sing`. Nothing was staged.

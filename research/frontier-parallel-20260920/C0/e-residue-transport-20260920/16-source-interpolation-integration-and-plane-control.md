# E continuation: source interpolation, polynomial multipliers, and the remaining bounded gap

20 September 2026. **Integration proposal; packets 14--15 remain AUTHOR-PROOF pending fresh Luna review.**
Authoring route: GPT-6 Astra Pro. No CAS, full repository gate, Lean run or independent review is claimed for these new packets. This note stays inside the original C0 write scope and does not edit shared dashboards.

Initial live main: `5f492a96c46eba7f53748b54c772381fedd54b7f`. Pre-write main: `f2a499c36fba9eb6b9bbd6fdf5025c2c8e138aa6`, freshly resolved and unchanged after the preceding comparison.

## 1. Actual remote delivery

| Packet | Commit | Remotely returned file blob |
| --- | --- | --- |
| 14-all-fibre-polynomial-differential-interpolation.md | f0d66072fb9e25cec5b60aee3960bdd3e1b0e200 | 1df09728706315eb4da84610fa9b1be16413bd26 |
| 15-single-multiplier-cohomology-and-commutator-defect.md | f13d65e5e75a17a6dd80e940058ed78e83abc9b1 | 2b1ddc9f8c162dbd81a680bb8cbe1c1a22ec845f |

Each file was created through the GitHub contents API directly on main and fetched by its returned commit for a remote content-prefix/blob readback. This is not a claim that a local checkout, byte-for-byte local comparison, local git push, repository gate or mathematical checker ran.

Live comparisons incorporated the successive heads a69a4520835239d35c057c83c70493df3d6ef717, 6764184ea45f967da10c0642bcb9bf19b614125d, cb5e752504a8a2a6bf7bdc4a1fa451d6d8856541, 57cf3c86e325104c0a1deb1d0a435e90f69dfcaf, e6585c6d5726b6c824b464e49c10aaeb2ab9055d and f2a499c36fba9eb6b9bbd6fdf5025c2c8e138aa6. They changed strategy/graph/literature integration, added a nonproper-set pilot, and introduced the concurrent finite-order memo and its review. They did not change the source proofs used in the new packets. No reset, force update or shared-file replacement occurred.

## 2. Exact mathematical gain

Assume P is a polynomial submersion on the whole S=C[x,y], all closed P-fibres are irreducible, and D=-P_y partial_x+P_x partial_y. Let M be a finite free C[P]-module in S, saturated with respect to nonzero base polynomials. For a fixed basis f_i put N=deg(P)*max_i deg(f_i).

Packet 14 proves, on EVERY source point and EVERY finite P-fibre,

    arbitrary C[P]-linear A:M->S
       => A(f)=sum_(j=0)^N b_j D^j(f) on M, b_j in S.

There is no newly introduced base multiplier. Saturation keeps the specialized basis independent; Bezout bounds every zero along a fibre by N; maximal-minor patching supplies polynomial coefficient operators. The order bound is sharp for the coefficient-extraction map on C[x]*{1,y,...,y^d} with P=x. Both hypotheses have exact failure controls: a nonsaturated module on the identity Keller map, and a saturated module on the reducible-fibre submersion P=x+x^2 y.

Packet 15 uses the complete polynomial integration-by-parts identity to prove a stronger cohomological source statement. Put H_pol=S/D(S), an additive C[P]-module. Then

    S -> Hom_(C[P])(M,H_pol), b |-> (f |-> [bf])

is ONTO. Given any polynomial representatives g_i, one polynomial b and polynomial z_i satisfy

    b f_i-g_i=D z_i for ALL i.

For a fibre-primitive u this gives S=uS+D(S). Thus a fixed source polynomial can reach every desired relative class by literal polynomial multiplication and a polynomial exact correction. This is not only a value-algebra or generic-field statement.

The formal adjoint supplies both construction and exact obstruction:

    H(f)-H^*(1)f = D B_H(f),
    ker(nu_M)={K^*(1):K annihilates M}.

Changing the interpolating operator to become left-divisible by D is possible exactly when all its prescribed output classes are already zero in H_pol. Higher operator order cannot eliminate a nonzero relative class.

## 3. Apply the new access theorem to the NONFLAT E quotient

The reviewed maximal module Mstar is not being reconstructed as the principal new result. Rather, choose a fibre-primitive nonzero u in it and an arbitrary g in the FULL M_F. Packet 15 constructs b,z in the original S with

    b u=g+D_q z.

This includes g with Lambda(g)!=0. The source access step is now proved, not assumed. To test whether it enlarges bounded transport, use the fixed connection

    h D0u=v+D_q a,
    v in Mstar, a in M_A.

The complete product rule then gives

    h D0g=C+D_q R,
    C=h(D0b)u+bv-(D_qb)a,
    R=ba-hD0z.

All functions remain actual source polynomials. Nevertheless the cohomology class of C has the exact moment

    ell_q([C dq])=-h Lambda(g).

For a nonzero right side the complete bounded-representative theorem says that this class has NO representative in Fcal*dq. The value is independent of the interpolation and multiplier choices. Thus multiplication reaches the nonflat class but does not transport it inside the bounded domain.

No independent vanishing identity for this moment is proved. No terminal E/C0 node is closed. This is the first remaining source gap, not a request to reproduce ordinary source exactness or unrestricted differential-operator realizability.

## 4. A whole-plane control, not another localization

A classical Briancon-type polynomial provides a nonvacuous P-only test of the new source theorem. Define actual polynomials

    s=xy+1, p=xs+1, u=s^2+y,
    P_B=p^2 u-(5/3)p s-(1/3)s.                                (4.1)

The explicitly stated Theorem 1.7 in Dimca--Sticlaru, arXiv:2406.19795v4 (29 July 2024), reports that P_B has no affine critical points, every closed fibre is irreducible, and its generic fibre P_B=1 has first Betti number four. Those P-only facts are imported at that stated scope, not independently computed here. The formula is their equation (1.5), originating in the work of Artal Bartolo, Cassou-Nogues and Luengo Velasco.

Here is the application proved from that input. The leading monomial of P_B in a graded monomial order is x^6 y^4, with coefficient one and degree ten. Consequently

    M=C[P_B]*1 + C[P_B]*x + C[P_B]*y

is saturated: 1,x,y belong to the leading-monomial C[P_B]-basis of S used in packet 03/14, so M is a direct summand. Packet 14 therefore realizes every assignment on this M by a polynomial operator of order at most TEN along D_B=-P_B,y partial_x+P_B,x partial_y. Packet 15 supplies one polynomial multiplier for ANY three relative cohomology classes.

But H_pol/(P_B-1)H_pol is the de Rham H1 of that smooth affine fibre, hence has dimension four. Thus H_pol is not zero. The interpolation and multiplier conclusions hold on an actual polynomial plane with all fibres smooth and irreducible while relative cohomology remains nonzero.

This is a control of the P-only implication, not a high-genus Keller example. No mate is supplied. The displayed pair (P_B,x) is explicitly not Keller: J(P_B,x)=-P_B,y is nonconstant, already visible from the leading term. One must not add an unproved polynomial slice or commuting transverse Hamiltonian to this example.

The control identifies the extra input that a terminal argument would have to use: the whole Keller pair, beyond merely a smooth irreducible-fibre polynomial P and finite-order source realization. No conclusion about arbitrary possible mates of P_B is needed for this control.

## 5. Concurrent memo and review: preserve the distinct scopes

The concurrently added `14-astra-finite-order-source-realization.md` was read at blob 5aa5cbb29024967bb42543b5e8971b31d709db1a. Its separate scoped review, `14-astra-finite-order-source-realization-luna-review.md`, blob eaee55f0fae16207130567dd122d4258b35fa686, was also read.

That memo gives generic-fibre interpolation followed by an additional base multiplier for an arbitrary finite module. Our all-fibre packet 14 proves a stronger conclusion with extra hypotheses: saturation plus irreducibility/smoothness of EVERY closed fibre remove that extra multiplier. The nonsaturated control proves that this difference is real. The concurrent review is not a fresh review of this strengthened statement and does not certify packet 15's adjoint/density application.

No scalar root-budget or boundary-controlled commutator assertion from that memo is used as a premise of packets 14--15. Its commutator warning is respected by our exact product calculation. Both artifacts are retained; no historical attribution or independence claim is inferred merely because they were developed concurrently.

The packet-11 source text was reread at blob d22a4cced1de18a0c0d958b0343d4b2be878935b. Its existing paragraph already contains Dq(Delta*b*f) on the one-form term and Delta*b*Dq(a) on the function term of the chain homotopy. The review's product-rule warning is valid as a requirement, but these correct existing bytes did not need another author replacement.

## 6. Proposed graph/ledger integration, not an executed promotion

Two author-level source adapters may be recorded:

1. ALL_FIBRE_DIFFERENTIAL_INTERPOLATION: saturated finite source maps admit a polynomial D_q-operator extension of order <=deg(P)*max deg(f_i), with no extra base denominator.
2. SINGLE_MULTIPLIER_RELATIVE_DENSITY: one original polynomial multiplier realizes any finite tuple of relative classes; its exact interpolation-annihilator quotient is H_pol^r.

The first application gap removed is finite-module map to ambient polynomial differential operator. The second is algebraic source access to a prescribed nonflat class. Neither removes the bounded primitive/filtered moment parent. The evaluated multiplication mechanism fails exactly at -h Lambda(g).

Do not reassign as open: generic operator extension on these saturated modules, simultaneous polynomial multiplier access, or left-divisibility repair by changing an interpolator with nonzero prescribed cohomology. Do not infer: a derivation, a first-order geometric lift, an S-module structure on H_pol, or boundedness of the multiplier and its Green primitive.

## 7. Primary references and read-depth record

For packet 14:

* Hilmar--Smyth, Euclid meets Bezout: Intersecting algebraic plane curves with the Euclidean algorithm, arXiv:0907.0361v1, 2 July 2009, Theorem 1 and local intersection discussion. Primary HTML inspected: https://arxiv.org/html/0907.0361 . Applied with no common projective component and with the fibre smooth at the point. Packet 14 also provides its own Koszul Hilbert-series check of the length bound.
* Stacks Project, Theorem 10.34.1, tag 00FV, Hilbert Nullstellensatz. Primary statement inspected: https://stacks.math.columbia.edu/tag/00FV . Applied only to maximal minors over the original complex affine plane.

For the P-only control in Section 4:

* Alexandru Dimca and Gabriel Sticlaru, Plus-one generated curves, Briancon-type polynomials and eigenscheme ideals, arXiv:2406.19795v4, 29 July 2024, equation (1.5) and Theorem 1.7. Primary HTML inspected: https://arxiv.org/html/2406.19795v4 . Its source for these examples is Artal Bartolo--Cassou-Nogues--Luengo Velasco, On polynomials whose fibers are irreducible with no critical points, Math. Ann. 299 (1994), 477--490, DOI 10.1007/BF01459795. The original 1994 proof was not independently reread in this continuation; no such read or theorem reproof is claimed.

These bibliographic entries are supplied for authorized integration. Novelty of the new precise interpolation/adjoint formulations is unresolved. No historical-priority conclusion follows from this search.

## 8. Finite independent-review obligations and execution limits

A fresh Luna should reconstruct the all-fibre specialization from saturation and the Bezout contact bound, then the rectangular-matrix adjugate certificate. It should separately check the sharp coefficient-extraction example and both hypothesis-failure controls. For packet 15, reconstruct the telescoping identity and the adjoint kernel proof, keep left and right ideals distinct, and verify the full product rule and moment sign in (7.4). The P-only imported control is not to be assigned a Keller coframe it does not possess.

An exact small replay can use the identity/shear automorphisms, M spanned by 1,Q,...,Q^d, the coefficient extractor sum_j (-Q)^j D_q^j/j!, and formal operator coefficients for orders one through four. Mutation checks should drop a factorial, omit a Green product term, remove saturation, or replace all-fibre irreducibility by generic irreducibility. No such replay was executed in this continuation.

No full checkout was used and no repository gate, Lean execution, CAS certificate or independent review of packets 14--15 is claimed. The remote commits and readbacks in Section 1 are the actual execution evidence. Mathematical evidence offered is the written proof at its stated scope. The full E and unrestricted JC2 targets remain OPEN.
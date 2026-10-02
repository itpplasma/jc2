# Complete boundary ideal, finite joint defect, and exact missing-sheet cycle

2 October 2026. Exact whole-source producer/no-go; no inverse promotion. Fresh independent reconstruction preceded reading the peer candidate.

## Frozen source and input provenance

Observed HEAD: `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full `git diff --binary HEAD` SHA-256, including staged changes:
`2815982e471646bc43203eb25e3388fd9f2172dc4179770eec655b1c64b0c852`.
Canonical candidate freeze includes the root-admitted job state. The original
producer [boundary-object](../../source-global-sol-20261002/euler-family/continuation-boundary-object.md) is preserved, frozen at
`368d297ade5dd8a2510bc8027e5fcd5623434bfb41edcc35d84251e19adf483a`.
Other input hashes frozen before writing:

* joint-valuation: `14eda68f686ce2826aed3586c59b8959c9f71f4ea97d33e3471c91fcb363be69`;
* noncommensurate: `f0da47e8d7d55c80c0f2e5c35e94d23abbdc67dc1ad02a0fe2028ab3e2d4492d`;
* mathematical-contract: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

Read proof_context status/dispatch and, after root admission, job
`B0/whole-source-completion-sol-20261002/complete-boundary-ideal`.
Read lead synthesis, controller B0 routing, and the mathematical contract.
This is the admitted unrestricted whole-source obligation.

For EVERY actual P,Q in S=C[x,y] with J(P,Q)=kappa!=0, let R=C[P,Q],
L=C(x,y), A be the finite R-normalization in L, X=Spec S open in
Y=Spec A, and Z=Y\X. Both actual dual translations DP,DQ preserve S
and restrict to partial_P,partial_Q on R. No preservation of A is assumed.
A is contained in S and S=A[x,y]. All derivatives below act in L.

## 1. The finite construction is real and complete

Take the actual finite fractional A-module

    M=A+Ax+Ay,
    D=(A:M)=Ann_A(M/A), I=rad(D).

D is nonzero by clearing the two actual denominators x,y in Frac(A).
Since M is finite, localization gives

    D_p=A_p iff x,y belong to A_p iff p belongs to X.

The last equivalence is exact: x,y in A_p induce S=A[x,y]→A_p;
the resulting point of Spec S maps to p through the actual open immersion.
The converse follows from equality of local rings on that open source.
Therefore

    V(D)=V(I)=Supp(M/A)=Z.                            (FULL)

This is a conductor/denominator ideal of a FINITE actual module, not
of the nonfinite ring extension. The radical I is the intrinsic boundary
ideal, independent of which finite source generators are used to find it.
If Z is nonempty, I is nonzero and proper; if empty, I=A and A=S.

## 2. Boundary purity: two independently checked proofs

Directly, X is the simultaneous regularity locus of x,y on normal Y.
A normal local ring is the intersection of its height-one valuation
rings. Thus a rational function is regular at a point exactly when it
has no pole along a height-one prime through that point. The nonregularity
loci of x,y are their finite closed pole-divisor supports. Consequently
Z is a finite union of complete divisors, with no additional isolated
codimension-two component. Each missing divisor has a pole of x or y.

The independent Hartogs audit gives the same conclusion: a hypothetical
codimension-two component not contained in boundary divisors has prime
p_Z with p_D not contained in p_Z. A product of elements in p_D\p_Z
removes all divisors but retains that component. Normal Hartogs then
identifies coordinate rings of the two remaining affine opens, a contradiction.

## 3. A canonical FINITE defect retains every omitted prime

Define N inside L and its torsion quotient by

    N=I+A DP(I)+A DQ(I), T=N/I.                       (DEF)

Finiteness does NOT require derivatives of A to lie in A. Since A is
finite over noetherian R, I has finite R-module generators f_1,...,f_k.
Leibniz and DP(R),DQ(R) subset R prove exactly

    N=I+sum_j A DP(f_j)+sum_j A DQ(f_j).

Thus N is a finite fractional A-module contained in the actual S, and
T is a finite torsion A-module independent of the chosen R-generators.
It vanishes precisely when the two actual derivatives preserve I.
Off Z, I_p=A_p and the source derivatives are regular, so T_p=0.
There is NO induced differential action on T: its denominator I has
not been proved stable, and generally is not stable.

At ANY missing height-one q, let v be its normalized valuation and let

    alpha_q=max(0,-v(x),-v(y))>0.

DVR arithmetic gives M_q=u^(-alpha_q)A_q, D_q=u^(alpha_q)A_q and
I_q=u A_q. Let e_q be the actual normal ramification index over its
contracted target divisor. At least one of the target translations
partial_P,partial_Q is transverse to that divisor. In the same tame
completed DVR after unramified coefficient extension, h=u^(e_q) and

    delta(u)=delta(h)/(e_q*u^(e_q-1)), v(delta(u))=1-e_q.

The tame coordinate formula explicitly gives delta(A_q) subset
u^(1-e_q)A_q; this bounds derivatives of DVR units without assuming
delta preserves A_q. Thus for every global f in I, v(delta(f))>=1-e_q.
Some global R-generator has v(f_j)=1; for the transverse delta its leading derivative has
valuation EXACTLY 1-e_q, with no cancellation from the unit or tangent
terms. Consequently

    N_q=u^(1-e_q)A_q,
    T_q=u^(1-e_q)A_q/u A_q,
    length_(A_q)(T_q)=e_q.                            (LEN)

All component/residue markings remain actual; completion/unramified
extension leaves this DVR length unchanged. In particular an omitted
UNRAMIFIED prime has length one, not zero. Combining off-boundary
vanishing, (LEN), and purity proves

    Supp_A(T)=Z EXACTLY.                              (SUPP)

For a target height-one prime p, finite pushforward gives the exact cycle

    length_(R_p)(T_p)=sum_(missing q over p) e_q*f_q,

where f_q is the actual residue degree. Nonmissing primes contribute zero.
Thus the defect records COMPLETE missing-sheet degree, including unramified
cycles, rather than just different coefficients e_q-1. No upper budget follows.
This is a finite complete-boundary defect, not automatic vanishing.

## 4. The proposed stability repairs fail explicitly

Contracting omitted-prime ideals gives

    J=I∩R=intersection_q(q∩R).

For nonempty Z this is nonzero proper and cannot be stable under both
partial_P and partial_Q: differentiation of a least-total-degree nonzero
element would eventually give a nonzero constant. Contraction also merges
retained and omitted primes over the same target divisor; it does not
preserve their individual sheet markings.

D itself is not stable. A global element of D with valuation alpha_q
has transverse derivative of valuation alpha_q-e_q. Nor do powers
repair it. For M_n=sum_(i+j<=n) A*x^i*y^j, the actual finite denominator
ideal (A:M_n) has order n*alpha_q at q, and a transverse derivative
lowers that positive order by e_q. Radical, product, intersection, and
higher-order vanishing do not suppress this defect.

The whole-extension conductor is ZERO whenever Z is nonempty:

    (A:S)={a in A:aS subset A}=0.

Indeed fix a missing q and a source coordinate s=x or y with v(s)<0.
For any nonzero a, v(a*s^n)<0 for sufficiently large n, while s^n is
in S. This is why replacing M by S destroys the nonzero finite object.
It does not prove S finite over R and must not be called a finite
birational conductor in the actual nonintegral extension.

Even shrinking to the simultaneous iterated-derivative core of I gives
zero if Z is nonempty. For nonzero f in I choose a missing q and its
transverse delta. Put k=v(f)>0. As long as k-j*e_q>0, the leading normal
term gives v(delta^j f)=k-j*e_q. At j=ceil(k/e_q) the valuation is <=0,
so that derivative has left I. The factors k-j*e_q before this step
are nonzero in characteristic zero. Thus no nonzero element survives
all derivative tests; an infinite shrinkage does not construct a stable
nonzero boundary ideal.

## 5. Finite-lattice repair also assumes the missing extension

If a nonzero finite fractional A-module F in L were stable under delta,
Leibniz would give delta(A)*F subset F. Its scalar endomorphism ring
(F:F) equals A: the determinant trick makes those scalars integral over
A, and normality returns them to A. Hence stability forces delta(A)
subset A, after which localization genuinely preserves A_q. At a RAMIFIED q,
a transverse delta has uniformizer order 1-e_q<0, so no such stable F can exist for both target translations.

For e_q=1 a regular local lattice A_q is possible, but every proper
boundary power u^k A_q leaks to order k-1. Thus a ramification-only
lattice or different ideal misses precisely the unramified missing-cycle
case that (LEN) detects. A finite integral invariant lattice is not a
repair that can be assumed here.

## Outcome and first unsupported producer

Established for the unrestricted actual source: nonzero finite denominator
ideal; intrinsic complete-boundary radical; finite torsion defect with
EXACT complete support and generic length e_q; explicit failure of whole
conductor, finite higher conductors, contractions, and derivative-core
repairs. No source-subclass search or completeness retry was used.

What remains absent is a source-produced reason for this actual defect
T to vanish, or an independent contradiction to its compulsory local
leakage. Its support theorem does not provide that reason. Polynomiality
of the derivatives on X cannot be transferred to omitted primes of Y.
No merely conditional “stable ideal implies unit” argument is counted
as the new producer; the actual candidate's stability failure is exhibited
at every missing divisor, including all unramified cycles.

# Actual cap character bounds arbitrary inverse-line polar loss

21 September 2026. AUTHOR-PROOF; fresh independent review PENDING.
Continuation of the polar-tail packet published at
9edaecca1ebd81f2e84ca39807488a2fba70a0d4. Research dependencies were checked
unchanged through d84692a8b71251903c9ca1803ce21a079797151f.

## EXACT TARGET

Remove the explicit germ-normal-form hypothesis from the previous cap-index
cutoff. For an ARBITRARY actual cyclic-quotient finite germ, of any Puiseux
type, bound its quotient order and normal ramification by its ACTUAL
inverse-line polar loss and the SAME-prime transported cap equation.
Consume this in the fixed-(p,q) tail/degree-termination problem.

The result is H <= A*kappa+1 and e <= L*(kappa+1)-1. It holds without
analytic monomiality, without a bound on Puiseux depth, and even without
normalized tangential degree one in the LOCAL theorem. The global consumer
retains the degree-one missing-normalization hypothesis of its source
interfaces. A bounded-loss hypothesis remains necessary; it is not proved
for all global sources.

## FIRST UNSUPPORTED BRIDGE AND INPUT SCOPE

The cyclic quotient must be the actual local pair on the same finite
normalization, and H must be the determinant used in the actual cap equation.
Those endpoint/collar/source producers remain separately owned AUTHOR inputs.
This paper does not infer them from an abstract lens-space or sphere filling.
Once they are supplied, no extra normal-form membership premise is needed.

The unrestricted T123 contradiction is still OPEN. This paper proves a
uniform cutoff for the entire bounded-actual-polar-loss class, not an
exclusion of every bounded record. The first unbounded residual after this
cutoff has actual kappa tending to infinity, not merely complicated target
Puiseux data with kappa fixed.

## 1. Precise finite-germ contract

Let pi:(Y,M;y)->(C^2,B;0) be a finite normal germ. Its local pair has the
actual smooth-axis uniformization

    rho:(C^2,{s=0};0)->(Y,M;y),
    (s,t)->(zeta*s,zeta^q*t),   zeta^H=1,
    H>=2,  gcd(q,H)=1.                                     (1)

Thus rho has degree H and is unramified away from zero. Assume the composite
F=pi rho has critical divisor precisely (e-1){s=0}, e>=2. In particular

    J_F=s^(e-1) U(s,t),   U(0,0)!=0.                        (2)

Let n be the local surface degree of pi; let f0>=1 be the degree of M onto
the normalization of its reduced image B; and let m be the multiplicity of
B. All these are map/branch invariants, not coordinate-polynomial degrees.
There may be other target branches at the same value, provided this local
germ is unramified over them and (2) remains its entire critical divisor.

For a generic linear target coordinate ell, put h=ell composed with F and

    nu=dim_C C[[s,t]]/(h_s,h_t),
    kappa=(nu+H-1)/H.                                     (3)

Finally suppose positive integers A,L are supplied by the same actual cap:

    e*A=H*L-1.                                             (4)

A is the actual meridian/regular-fibre intersection, not a quotient order.
In the global application L=p+q and H is the finite-tail determinant.
Neither (1) nor (4) is manufactured by this theorem.

## 2. Genericity, polar integrality, and the ramification character

Choose ell transverse to B. Its order along B's normalization is m, so
h restricted to the upstairs critical axis has order H*f0*m. Away from
that axis F is a local isomorphism, hence h=0 is smooth there. On the axis,
its differential can vanish only at the origin after shrinking the germ.
No repeated component of h=0 is possible, since its generic point would be
off the axis and would have dh=0. Thus h is reduced with isolated gradient
singularity (a smooth h would give nu=0).

The exact local polar identity, derived in the preceding
all-templates-fa51a86f-astra/multi-puiseux-control.md, section 4, is

    I(h,J_F)=nu+I(h,g)-1

for any second target coordinate g completing ell. Finite flatness of the
composite F over the SMOOTH target gives I(h,g)=H*n. Equation (2) gives
I(h,J_F)=(e-1)*H*f0*m. Consequently

    H*n=(e-1)*H*f0*m-nu+1,
    nu=1 mod H,
    nu=H*(kappa-1)+1,  kappa in Z_{>=1}.                  (5)

For clarity, the elementary polar calculation behind the quoted identity
sums orders on the normalization branches of h: differentiating h=0 gives
I(h,J(h,g))=I(h,h_t)+I(h,g)-I(h,s). On the polar h_t=0, with its divisor
multiplicities retained, differentiating h gives
I(h,h_t)=I(h_s,h_t)+I(s,h_t)=nu+I(s,h)-1. Generic source coordinates make
these intersections finite. This proves the displayed identity and does
not assume a reduced polar. Thus (5) is not a freely chosen integrality
condition. It uses the actual finite map. It also shows h cannot be smooth
when H>=2.

Both coordinates of F, and hence h itself (not just its zero set), are
invariant under (1). Differentiating the invariance gives

    J_F(zeta*s,zeta^q*t)=zeta^(-1-q) J_F(s,t).

Compare the nonzero s^(e-1)t^0 coefficient in (2). Then

    e+q=0 mod H.                                          (6)

Together with (4), this gives q*A=1 mod H, so gcd(A,H)=1. Replacing the
group generator by its A-th power changes the action to

    (s,t)->(zeta^A*s,zeta*t).                              (7)

Every nonconstant monomial s^i t^j in h therefore has positive integral
weight A*i+j divisible by H, hence at least H. This is where the ACTUAL
cap sign and character enter. An invariant divisor defined only up to a
nontrivial character would not have this property.

We also record e>=H+1, without importing a classification. A term contributing
to the nonzero coefficient s^(e-1)t^0 in J_F must pair two coordinate
monomials with t-exponents adding to one. They have the forms s^r and
s^j*t, with r>0 and r+j=e. Invariance under (1) forces H|r and j+q=0 mod H.
Thus r>=H and j>=1. At least one such contributing pair exists because
the Jacobian coefficient is nonzero; hence e>=H+1. Substituting in (4)
forces A<=L-1. In particular the character calculation is compatible with
the existing endpoint bound H<e.

## 3. Weighted polar bound, including the length multiplier

We need only the following elementary local inequality. If h is invariant
under (7), h(0)=0, and its gradient ideal has finite colength nu, then,
when H>A,

    A*nu >= (H-A)*(H-1).                                 (8)

Indeed h_s has (A,1)-weighted order at least H-A and h_t at least H-1.
Make the finite flat substitution s=x^A, t=y. The ring C[[x,y]] is free
of rank A over C[[s,t]], with basis 1,x,...,x^(A-1). Consequently

    dim_C C[[x,y]]/(h_s(x^A,y),h_t(x^A,y))=A*nu.          (9)

The ordinary total orders of the TWO PULLED-BACK PARTIALS in (9) are at
least H-A and H-1. They are not the derivatives of h(x^A,y); differentiating
the substitution would introduce an unwanted ramification factor.

For germs f,g with finite intersection, the elementary local Bezout bound
I(f,g)>=ord(f)*ord(g) applies. One direct proof factors f into irreducible
branches with their multiplicities. On each primitive parametrization,
both coordinate orders are at least the branch multiplicity, so the order
of g is at least ord(g) times that multiplicity. Summing, including repeated
factors, proves the bound. Apply it to (9) to prove (8). All orders are
positive in H>A; no unit/zero-gradient exception was suppressed.

## 4. Universal local coercivity and the bounded-loss cutoff

**Theorem CP.** Under the exact contract (1)--(4), for every Puiseux type,

    H <= A*kappa+1,                                      (10)
    e <= L*kappa+(L-1)/A <= L*(kappa+1)-1,               (11)
    H <= (L-1)*kappa+1.                                  (12)

Proof. If H<=A, (10) follows from kappa>=1. Otherwise substitute (5) into
(8); direct subtraction gives

    A*nu-(H-A)*(H-1)=H*(A*kappa+1-H).

Nonnegativity proves (10). Equation (4) then gives

    e*A=H*L-1 <= L*(A*kappa+1)-1,

which proves (11). Equation (12) follows from A<=L-1. QED.

Equivalently, an actual tail requires

    kappa >= ceil((H-1)/A) >= ceil((H-1)/(L-1)).          (13)

This is not a lower bound in terms of target Puiseux complexity alone.
The same-prime cap marking is essential. The previous local loss-one
examples have A=H-1 when their scalar cap relation is imposed, so they
saturate (10) and do not refute it.

## 5. Every nodal inverse line, not just the constructed node family

For H>=2, (5) says kappa=1 if and only if nu=1. The latter is equivalent
to a nondegenerate quadratic part of h: gradient-ideal colength one means
its linear terms generate the maximal ideal, by Nakayama; conversely an
invertible Hessian gives that length. Thus h=0 is an ordinary node.

In the original coordinates (1), when H>2 an invariant quadratic form has
no s^2 term. For its Hessian to be nondegenerate it must have a nonzero st
coefficient, which forces 1+q=0 mod H. For H=2, q is odd and the same
congruence holds automatically. Equation (6) therefore gives H|(e-1).
Combined with (4), this also gives H|(A+1). Write

    e=H*k+1,  A=H*u-1,  L=k*A+u,   k,u>=1.              (14)

The positive k follows from e>=H+1. Equations (14) are necessary scalar
relations, not a classification of finite maps or global sources. In
particular EVERY actual nodal inverse-line tail obeys

    H<=A+1<=L,     e<=2L-1.                              (15)

No change to an explicit polynomial normal form is used. This removes the
membership hypothesis of the preceding explicit loss-one cap cutoff and
improves its ramification bound from L^2-1 to 2L-1.

## 6. Whole-source consumer for arbitrary bounded polar loss

Retain the exact actual irreducible coprime whole-Seifert source/cap
category of actual-gluing/02--07, with its original finite-map degree mu,
normalization degrees p<q, L=p+q, and missing normalized degrees one.
There are c>=1 missing primes. Every nonempty finite tail has the actual
quotient pair (1) and actual equation (4); empty tails have H=1 and hence
e*A=L-1. The actual genus-zero source filling supplies

    c<=C=floor((L+2)/2),
    mu*L/(p*q)=sum_j e_j-c+2-t+sum_i 1/B_i,  B_i>=2.    (16)

These are explicitly supplied author-level source interfaces, not proved
here from abstract Seifert pieces. No independent review is manufactured.

**Theorem BT.** For every fixed integer K>=1, assume only that each
nonempty finite tail's ACTUAL quotient-point inverse line satisfies
kappa_j<=K. Then all such sources satisfy

    H_j <= (L-1)*K+1,
    e_j <= E=L*(K+1)-1,
    mu <= (p*q/L)*[ C*(L*(K+1)-2)+2 ].                  (17)

Empty tails satisfy e<=L-1, hence the same E bound. Since
-t+sum 1/B_i<=0, (16) gives
mu*L/(pq)<=c*(E-1)+2<=C*(E-1)+2, proving (17).

Thus the entire infinite unbounded-tail/degree residual is eliminated at
fixed (p,q,K), for arbitrary actual Puiseux branches and arbitrary analytic
finite germs, not merely the binomial family in proof.md. Continuous moduli
and bounded records are not thereby excluded. In the nodal case K=1,
(17) becomes mu <= (pq/L)*[2C(L-1)+2].

The precise remaining unbounded class, at fixed p,q, must have actual
quotient-point polar loss tending to infinity. A uniform source-global
bound on those losses, or an incompatibility with the full retained/source
Euler and gluing data in that growing-loss class, is still required. There
is no assertion that every actual source has bounded loss independent of
its degree, no bound on p,q, and no general reducible/multi-piece-infinity
extension.

## 7. Controls, dependency status, and review request

The original actual finite loss-one quotient family in proof.md, with
A=H-1, saturates (10). Invariant function controls s^H+t^H with A=1
saturate (8) and (10), but are not asserted to be inverse lines of a
Keller finite normalization. A noninvariant node st with A=1,H>2 violates
the purported bound if one drops function invariance; the full source
hypotheses do not admit that mutant. A plus-sign cap equation reverses the
character transport and is not covered. Nonfaithful actions are excluded
explicitly, not counted as smaller quotient orders.

The companion checker verifies these exact controls and the algebraic
transfers. Finite rows are regressions, not proof of universality. Neither
it nor the present author supplies independent mathematical review.

The proof of (10) is self-contained after the actual cyclic pair, finite
germ, and cap equation are given. The polar identity is the already supplied
classical intersection calculation, not a new literature claim. No new
external classification theorem is imported by CP or BT. Novelty remains
UNRESOLVED. Fresh review must check actual source applicability separately
from the local inequality, especially generator normalization, the rank-A
flat length in (9), and the signs of (4).

Universal C_20260921_T123_GLUING_RESIDUAL and all four unrestricted inverse
identities remain OPEN. Integration changes belong to the coordinator;
this author supplies only the scoped candidate and its source contracts.

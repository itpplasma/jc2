# R8 CI: a rank-ten free central cover with every other coefficient retained

**Hypotheses and scope.** Characteristic zero, the exact R5 corrected
normalized GGV rows, even d=2s>=4, BOTH leading roots, and EVERY free
coefficient stratum. Set u=q_s and B=K[q_i:1<=i<=d-2, i!=s], so the
FULL parameter ring is R=B[u,c]. No coordinate is set to zero in the
conclusion. **AUTHOR PROOF**, unreviewed, of the actual two-row regular
sequence and free algebra below. The full d-1 row assertion CI_d,
arbitrary low-support exclusion and B16 remain **OPEN**.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Preceding checkpoint: 53c45f4e7ae41142b646ad40c796d32a1946bd3a.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: full CI_d, all d>=4, both roots and all strata.
    ESTABLISHED: R5 Sections 1-3,8; previous half-degree section theorem,
      including both scalar-unit proofs and the d=4 mu1 jet correction.
    FIRST GAP: the remaining d-3 actual rows must remove non-origin
      support over the explicitly retained base B.
    FALSIFIER: failure of an S-pair identity, a non-scalar inverse, or
      a coefficient term that does not decrease selected-variable weight.
    FORBIDDEN INFERENCES: freeness over B is finite colength over K;
      a monic relation u^7+lower terms says u is nilpotent over B;
      section equations are substituted for the actual rows.
    CHECK: check_r8_ci_central_cover.py, original-square oracle,
      actual full-parameter identities at d=4,6,8, <58 seconds.

## 1. Statement and exact monic polynomials

Write F=R_(4s), G=R_(5s). These are two ACTUAL rows in the requested
prefix, since 4s<=5s<=6s-2 for s>=2. Keep all their B-dependent terms.
On the B-origin section write their coefficients as

    F_0=f0*c^2+f1*u^2*c+f2*u^4,
    G_0=g0*u*c^2+g1*u^3*c+g2*u^5.

The preceding `r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md`,
Theorem 1 and Sections 2-3, proves at BOTH roots for EVERY s>=2 that

    rho=g0/f0, delta=g1-rho*f1, epsilon=g2-rho*f2,
    kappa=epsilon/delta, ell=f1/f0-2*kappa,
    beta=kappa^2-(f1/f0)*kappa+f2/f0                         (1)

are defined and f0,delta,beta are units in the complete root algebra.
These scalar theorems, including the special s=2 source correction,
are cited rather than reproved. Every free parameter remains arbitrary.

Make the invertible polynomial change z=c+kappa*u^2, leaving B and u
fixed. In B[u,z], put

    p=F(u,z-kappa*u^2)/f0,
    h=(G-rho*u*F)(u,z-kappa*u^2)/delta,
    p0=z^2+ell*u^2*z+beta*u^4, h0=u^3*z,
    k=(u^3*p-(z+ell*u^2)*h)/beta.                         (2)

The subscript 0 means evaluation of B's positive-weight variables at
zero; p,h,k themselves are the full parameter polynomials.

**Theorem 1 (actual central free cover).** Under the relative monomial
order on B[u,z] comparing weight wt_sel(u)=1, wt_sel(z)=2 first, then
lexicographically with z>u, the three polynomials p,h,k are a MONIC
Groebner basis of the ideal (F,G), transported by the stated coordinate
change. Its initial ideal is exactly

    (z^2, u^3*z, u^7).                                    (3)

Consequently F,G are a regular sequence in R, and R/(F,G) is FREE over
B with the ten basis elements

    1,u,u^2,u^3,u^4,u^5,u^6,z,u*z,u^2*z.                   (4)

This holds over the entire polynomial base, including its zero and
discriminant strata, not only over Frac(B). The pair is generally
nonconsecutive in the requested prefix, and is not the full CI_d.

## 2. Proof by three exact S-pair identities

Give B selected weight zero. Every term in F-F_0 has selected weight
strictly below 4: its full natural weight is 4s, whereas its positive
B-weight has been omitted. Likewise G-G_0 has selected weight below 5.
The change c=z-kappa*u^2 preserves selected weight. Thus

    deg_sel(p-p0)<4, deg_sel(h-h0)<5,
    k=u^7+terms of selected weight <7.                    (5)

There is no assumption that a B-coefficient is nonzero or invertible.
The three leading monomials are therefore exactly z^2,u^3*z,u^7,
with leading coefficient one.

For the first pair, directly from the DEFINITION of k,

    u^3*p-z*h=ell*u^2*h+beta*k.                           (6)

The products on the right have leading monomials below u^3*z^2:
u^5*z and u^7 have the same selected weight but strictly smaller
z-exponent. This is a standard representation of this S-polynomial.
The leading monomials of p and k are coprime, so their S-polynomial
has the usual product representation. Explicitly, if p=z^2+p_tail
and k=u^7+k_tail, then

    u^7*p-z^2*k=p_tail*k-k_tail*p.                        (7)

Each product is strictly below u^7*z^2 in the stated order. Finally
write p_-=p-p0 and h_-=h-h0. A second exact consequence of (2) is

    beta*(u^4*h-z*k)=-p_-*h+p*h_-.                        (8)

Both right-hand products have selected weight strictly less than 9,
the weight of the lcm u^7*z of the two leading monomials. Equations
(6)-(8) prove the monic Buchberger criterion over B: all inverses are
units of the coefficient field and none is a B-polynomial. Hence the
three monic polynomials form a Groebner basis. They generate (p,h)
because k is the displayed polynomial combination (2). Division is
terminating and confluent, giving exactly the free B-basis (4).

For regularity, R/(F,G) is finite free and nonzero over B, so it has
dimension dim B and the two-row ideal has height two. In the polynomial
UFD R this means F and G have no common nonunit factor. F is nonzero;
if F divides G*a, coprimality forces F to divide a. Thus G is a
nonzerodivisor modulo F, as required. Apply separately in each field
factor when the leading algebra splits. This finishes the proof.

This is not a rational Groebner search: the three polynomials and every
S-pair standard representation are given in closed form, uniformly in d.

## 3. Consequences and what has NOT been proved

Every fiber over Spec B of this two-row quotient has scheme length ten.
Its graded B-origin fiber has top natural weight 6s and Hilbert series

    1+t^s+2t^(2s)+2t^(3s)+2t^(4s)+t^(5s)+t^(6s).

The graded Hilbert series over K is this numerator divided by
prod_(1<=i<=d-2,i!=s)(1-t^i). This is the actual two-row quotient's
series, with no full CI_d assumption.

The remaining d-3 prefix rows act by exact polynomial ten-by-ten
multiplication matrices on (4). Their concatenation presents R/J_d
as a finite B-module. Monic division by (2) supplies the entries with
no additional commutator closure or unspecified relation module.
This follows by taking all products of each remaining row with (4).
It is not a statement that their columns already span every nonzero
base fiber. That assertion remains the terminal gap.

In particular k=0 is a MONIC INTEGRAL relation for u over B with other
selected terms, not the identity u^7=0. Only at the B-origin do the
lower terms in (5) vanish and yield the earlier section's nilpotence.
The new cover and the earlier high-band free cover have different
bases; being finite over two such bases does not imply finiteness over
their intersection. The curve K[x,z]/(z^2-x^2), finite free over both
K[x] and K[z], is an explicit counterexample to that shortcut.

The inherited full d=4 CI quotient still has length 90 and socle
weight 20. Here the actual two-row quotient is R/(R8,R10), of positive
dimension one and relative rank ten over K[q1]; R9 is not discarded
from the full target, only postponed as its remaining equation.

## 4. Checks, controls and first gap

`python3 check_r8_ci_central_cover.py`: 26 PASS, 0 FAIL, 26.133 seconds,
58-second cap. The original corrected square is multiplied separately
from the descending solver. At d=4,6,8 ALL coefficients remain symbolic;
d=5 checks the odd-degree construction only. At d=10,12,14,16,18,24,
q1,q2,q_s,q_(d-2),c remain symbolic, the other coordinates zero for
those regressions only. Both roots, including the d=12 split algebra,
are checked. All leading terms, scalar normalizations and identities
(6)-(8) are computed from actual rows. The uniform proof is the support
and standard-representation argument above, not finite extrapolation.
All three stated predictions matched. No new failed identity occurred.

The d=3 exceptional family remains, outside the even-degree scope.
Abhyankar, triangular automorphism and Jacobian-zero brackets are checked.
No new leading-perfect-power, descent or coverage step is introduced.
The completion, finite-row, (32,48) and extreme-row controls retain their
upstream dictionary exclusions; none is newly claimed to map into these
two rows. Both roots and every free zero stratum survive the scalar-only
normalizations. The B-origin is used to compute LEADING FORMS, never
substituted for the actual equations in the conclusion.

First gap: the d-3 remaining prefix rows on the free algebra (4) must
eliminate every non-origin base point. No theorem doing so uniformly,
and no full CI_d or B16 closure, is asserted. Independent review and
the repository-wide gate remain with the controller.

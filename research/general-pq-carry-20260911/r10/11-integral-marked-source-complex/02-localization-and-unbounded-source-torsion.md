# Localization comparison and a nonzero integral source class

2026-09-15. Decision: INVENT NEW PATH after ordinary exactness fails.
Status: AUTHOR PROOF; independent review pending. The universal corner
nonvanishing theorem is not asserted. The explicit family in section 4
is a calibration, not a claim that its members satisfy the H6 corner marks.

## 1. Four layers are needed, not an illicit scalar extension

Freeze a complex polynomial P, let B=C[x,y], R=C[P], K=C(P), and
D=J(P,-). Put B_K=B tensor_R K. The embedding B->B_K is injective.
D is R-linear because D(P)=0.

Let W be the literal finite C-space of homogeneous allowed primitive
variations after a chosen marked affine lift, and let F be a finite C-space
of coefficients containing DW and the desired source. W need NOT be an
R-module. The legitimate comparison is

    E_lit=F/DW
       -> E_pol=RF/D(RW)
       -> E_K=KF/D(KW)
       -> E_dR=B_K/D(B_K).                                         (1)

All RW, RF, KW, KF are literal IMAGE submodules inside B or B_K, not free
modules whose previously related generators have become independent.
The first arrow deliberately allows new polynomial-in-P coefficients and
can already enlarge the support. Only the second arrow is localization:

    E_K = K tensor_R E_pol.                                        (2)

Its kernel is the R-torsion of E_pol. The first kernel is

    ker(E_lit->E_pol)=(F intersect D(RW))/DW.                        (3)

The combined first two kernels are

    ker(E_lit->E_K)=(F intersect D(KW))/DW.                         (4)

Equations (3)--(4) follow immediately by testing whether a representative
in F is a derivative from the stated, and not a larger, primitive space.
They separate support enlargement from the later addition of denominators.

The last kernel in (1) has the exact primitive description

    {q in B_K : Dq in KF}/(KW+ker(D:B_K->B_K))
        --D--> E_K,                                               (5)

with image ker(E_K->E_dR) and injective displayed map. The proof is the
first isomorphism theorem: Dq represents zero in E_K exactly when
D(q-w)=0 for some w in KW. This is the algebraic version of the marked
primitive-to-unmarked exact sequence, with the coefficient lattice visible.

When the generic fibre is smooth and P_x,P_y generate the unit ideal
there, its relative differential module is B_K*eta, with

    eta=-dx/P_y=dy/P_x,     dq=Dq*eta.

Thus E_dR really is the ordinary first de Rham quotient of that affine
curve. Without the smooth trivialization, retain the algebraic quotient
notation and do not infer a de Rham identification. The affine shift of
01, equation (5), must be carried through every arrow of (1).

## 2. Ambient integral localization sequence

The infinite ambient complex K_B=[B --D--> B] IS an R-complex. Define
E_B=B/DB. Localization is exact, so there is a natural sequence

    0 -> Gamma_S(E_B) -> E_B -> E_dR -> E_dR/im(E_B) -> 0,           (6)

where S=R\{0} and

    Gamma_S(E_B)
      = (B intersect D(B_K))/DB
      = {f in B : s*f in DB for some s in S}/DB.                    (7)

For the equality of the two numerators, write q=g/s in B_K. Then
Dq=Dg/s because Ds=0. Conversely s*f=Dg gives f=D(g/s).
This is an exact polynomial-descent kernel, not a conjectural geometric
obstruction. No assertion that E_B is finite over R is made.

A connecting-class formulation is also explicit. The short exact sequence
of complexes K_B -> K_B tensor_R K -> K_Q, where

    K_Q=[B_K/B --D--> B_K/B],

gives the six-term sequence

    0 -> ker D_B -> ker D_BK -> ker D_Q
      -> E_B -> E_dR -> coker D_Q -> 0.                             (8)

The connecting map sends the coset of a rational primitive q with Dq in B
to [Dq] in E_B. Quotienting by cosets of genuinely constant primitives
makes its image exactly (7). This proves, rather than merely names, the
localization-comparison obstruction class.

## 3. Minimal exact falsifier

For P=x^2*y,

    D(xy)=P,      D(1/x)=1,      1/x=xy/P.

Every Dq with q in B is divisible by x, so [1]!=0 in E_B. It is killed
by P and maps to zero after K-localization. This directly refutes a
rational-primitive => polynomial-primitive inference.

The next theorem strengthens the control to SMOOTH polynomial maps and
arbitrarily high exact torsion order.

## 4. Smooth unbounded source-torsion theorem

For every integer b>=1 put

    Z=1+x^b*y,       P_b=x*Z=x+x^(b+1)*y,
    D_b=J(P_b,-),    R_b=C[P_b].

### Theorem 2

The following statements hold for every b>=1.

(a) P_b is smooth as a morphism to A1 (its two partial derivatives generate
    the unit ideal).
(b) Its generic fibre algebra is K[x,x^-1], K=C(P_b), and
    the source form eta=-dx/x^(b+1) is exact there.
(c) In the INTEGRAL quotient E_b=B/D_b B,

    Ann_(R_b)([1])=(P_b^b),
    R_b*[1] is isomorphic to R_b/(P_b^b).                            (9)

In particular [1]!=0 but it dies on the generic fibre. There is no polynomial
Q with J(P_b,Q)=1. The required denominator exponent is exactly b.

### Proof of (a)

Write c=b+1. Then P_x=1+c*x^b*y and P_y=x^(b+1), and

    (1-c*x^b*y)*P_x+c^2*x^(b-1)*y^2*P_y=1.                         (10)

This is an explicit polynomial Bezout identity, including b=1.

### Proof of (b)

On the generic fibre, x is a unit since P_b=xZ is a unit. Conversely

    y=(P_b-x)/x^(b+1),   1/x=Z/P_b.

These formulas identify B_K with K[x,x^-1]. Holding P_b constant,
D_b=-x^(b+1)*d/dx, and therefore

    D_b(1/(b*x^b))=1,
    eta=d(1/(b*x^b)).                                             (11)

The generic fibre is G_m, with two boundary points on P1. Thus ordinary
exactness and a two-endpoint compactification still do not decide integral
plane-polynomial descent.

### Sufficiency in (c)

D_b Z=x^b Z, hence

    D_b(Z^b/b)=x^b Z^b=P_b^b.                                    (12)

Multiplication by any R_b polynomial commutes with D_b, so (P_b^b) is
contained in the annihilator.

### Necessity in (c)

Suppose D_b Q=a(P_b) for Q in B and a in C[p]. In K(x), integrating the
explicit operator in (11) gives

    Q=a(P_b)/(b*x^b)+c(P_b),   c in C(p).                          (13)

Indeed the difference has zero x-derivative, whose rational-function
constants in characteristic zero are exactly K.

The rational function c has no finite pole. If it had a pole at p=A!=0,
use the irreducible divisor P_b-A=0; x is a unit at its generic point,
so the first summand in (13) is regular there and cannot cancel the pole.
Irreducibility follows because x^(b+1)*y+x-A is primitive and linear in y,
with gcd(x^(b+1),x-A)=1. At A=0 use instead the irreducible divisor Z=0,
where x is again a unit. (Z is primitive and linear in y, and its quotient
ring is C[x,x^-1].) The same regularity contradiction applies. Thus c is
polynomial in p.

Subtracting that polynomial from Q leaves a(P_b)/(b*x^b) in B. Along x=0,
Z is a unit and P_b has order one. The x-order of a(P_b) is therefore
ord_(p=0) a. Polynomiality forces this order at least b, that is p^b|a.
This proves the reverse inclusion in (9). QED.

## 5. Consequences and precise limits

The class in (9) is a concrete nonzero INTEGRAL source class proportional
to kappa: [kappa]=kappa*[1]. It forbids a polynomial mate for this entire
smooth family, while the generic fibre has the explicit abstract primitive
kappa/(b*x^b). This is a successful replacement of ordinary cohomology on
an infinite calibration family, not just a framework definition.

It also proves that no bound on localization-torsion exponent can follow
from smoothness, two generic infinity endpoints and ordinary source
exactness ALONE. Any all-corner bound or nonvanishing theorem must use
additional literal H6 support/face marks.

This is NOT a Keller counterexample: the theorem says these P_b have NO
Keller mate. It proves no assertion that every hypothetical nontrivial
H6 corner has the vertical-divisor configuration used in the necessity
proof. Establishing such a source-descent obstruction on the actual
corner family remains a separate mathematical obligation.

## 6. Predictions for independent exact checks

For b=1,...,6, verify (10), D_b(Z^b/b)=P_b^b and (11) by direct derivative
expansion. An independent source-monomial operator should produce the
same D_b on finite polynomial inputs. Test b=1 directly on the finite
rectangle system with kappa=1, while retaining its full last Jacobian row.
Finite tests verify implementations only; the all-b proof is (10)--(13).

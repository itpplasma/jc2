# Factorwise pole clearing is rigid after an admissible generic target translation

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note repairs the deliberately open factorwise case left in note 12.  The
repair uses a target translation chosen simultaneously

1. in the actual Keller image, so the translated weighted Euler field has a
   source zero; and
2. outside the finite irreducibility exceptions for both translated
   components.

The terminal positive face is unchanged by such a constant translation.  At
a zero, formal inverse coordinates prove a strong constant-cofactor rigidity:
every **polynomial source eigenfunction** is already a weighted-homogeneous
polynomial in the translated target coordinates.  This converts arbitrary
factorwise pole clearing back to the irreducible target binomial and restores
the full weight lower bound without any claim about individual source-factor
Darboux cofactors.

The result is a sharp no-go for polynomial eigenmultipliers.  It still does
not prove that the algebraic terminal eigenfunction itself globalizes.

## 1. Choose the generic translation with a source zero

Let

    Phi=(P,Q):A^2 -> A^2

be a polynomial Keller map.  It is dominant and etale, hence its image is a
nonempty Zariski-open subset `U` of the target.  The closed-polynomial input
used by Sol gives finite exceptional sets `E_P,E_Q subset C` such that

    P-alpha, Q-beta

are irreducible whenever `alpha notin E_P`, `beta notin E_Q`.

The union

    (E_P x A^1) union (A^1 x E_Q)

is a proper closed subset of the target.  Therefore the open set U contains a
point `(alpha,beta)` outside it.  Fix a source point `xi` with

    P(xi)=alpha, Q(xi)=beta

and set

    P0=P-alpha,    Q0=Q-beta.                           (1)

Then

    P0(xi)=Q0(xi)=0,
    J(P0,Q0)=kappa,

and P0,Q0 are irreducible.  A constant target translation changes only radial
row zero; all strictly positive terminal maximum-radial faces, hence the
terminal h,k,D,H,R data, are unchanged.

Define

    V0=m P0 partial_P+n Q0 partial_Q.                   (2)

This is the same translated field used in the Sol closed-invariant argument,
now with the additional legitimate choice that its zero fibre is nonempty.

## 2. Self-contained polynomial constant-cofactor rigidity

### Theorem R12-EM1

If `0!=A in C[x,y]` and

    V0(A)=lambda*A                                      (3)

for a constant `lambda in C`, then

    lambda in {i*m+j*n : i,j>=0},                      (4)

and

    A=sum_(im+jn=lambda) c_(i,j) P0^i Q0^j.            (5)

In particular `lambda` is a nonnegative integer and `A in C[P0,Q0]`.

**Proof.**  At the source zero xi, the formal inverse theorem identifies the
completed local ring with

    C[[P0,Q0]].                                         (6)

In these coordinates V0 is exactly

    m P0 partial_(P0)+n Q0 partial_(Q0).                (7)

Write the completed expansion

    A=sum c_(i,j) P0^i Q0^j.

Equation (3) gives coefficientwise

    (im+jn-lambda)c_(i,j)=0.                            (8)

Because m,n are positive, a nonzero coefficient exists only if lambda is a
nonnegative weight in (4), and there are only finitely many pairs of that
weight.  Thus the completion of A equals the finite polynomial (5).  The map
from the regular local domain to its completion is injective, so equality in
the completion is equality in `C[x,y]`. QED.

This proof is the constant-cofactor part of the independently reconstructed
R12-16 theorem, but is included here so the present argument does not depend
on an unintegrated review label.

## 3. The translated target binomial is irreducible and unramified generically

Put

    f(p,q)=q^m-Lambda*p^n,
    Delta0=f(P0,Q0).                                    (9)

Since `gcd(m,n)=1` and `Lambda!=0`, f is irreducible in `C[p,q]`.  The exact
Keller identity gives

    J(P0,Delta0)=m*Q0^(m-1)*kappa.                     (10)

At the generic point of the target curve f=0 both p and q are nonzero.  Hence
at the generic point of every source component `D_i` of Delta0=0, Q0 is a
unit and (10) is nonzero.  Therefore the pullback has ramification index one:

    ord_(D_i)(f(P0,Q0))=1.                              (11)

Equivalently `zeta-Lambda=Delta0/P0^n` is a uniformizer at every generic
source component.  This is the same unramified generic-component fact used by
the angular residue bridge and requires no properness.

## 4. Any polynomial eigenmultiplier has uniform target-binomial multiplicity

Let A be a polynomial eigenfunction (3).  By Theorem R12-EM1 write

    A=F(P0,Q0),                                         (12)

where F is weighted homogeneous of weight lambda for target weights m,n.
Let

    s=ord_f(F)                                          (13)

in the UFD `C[p,q]`.  Because the source map is etale at the generic points
of every D_i, (11) gives

    ord_(D_i)(A)=s                                      (14)

for **every** component D_i of Delta0.

Thus the component multiplicities are automatically equal.  No statement
about the individual Darboux cofactors of the source factors is needed.

If A clears the terminal branch pole of Yhat on every component, note 12's
valuation computation forces

    s>=s0:=ceil(E*c/rho),
    rho=(m+n)E-1.                                       (15)

Hence in the target UFD

    F=f^s*G                                             (16)

with `G in C[p,q]`.  Since F and f are weighted homogeneous, G is weighted
homogeneous of weight

    lambda-s*mn.                                        (17)

A nonzero target polynomial cannot have negative weighted degree, so

    lambda>=s*mn>=s0*mn.                               (18)

This is the missing factorwise lower bound.

## 5. The corrected terminal eigenvalue is positive

As proved in note 12,

    s0*rho>=E*c,
    mnE>rho,

hence

    s0*mn>c.                                            (19)

Combining (18)-(19) gives

    lambda>c.                                           (20)

Therefore

    V0(A*Yhat)=(lambda-c)(A*Yhat)                       (21)

has strictly positive eigenvalue.

### Theorem R12-EM2 (all polynomial eigenmultipliers)

Under the admissible generic target translation of section 1, no nonzero
polynomial source eigenfunction A can simultaneously

1. clear the unavoidable mixed-fibre poles of Yhat above every component of
   `Q0^m-Lambda P0^n=0`, and
2. leave `A*Yhat` with negative Euler eigenvalue.

Indeed every such A is a weighted target polynomial, contains the full target
binomial to multiplicity at least s0, and has weight at least `s0*mn>c`.

This strictly strengthens the full-Delta-power no-go of note 12 while avoiding
its rejected constant-factor-cofactor shortcut.

## 6. What the theorem does and does not eliminate

The theorem eliminates every **polynomial eigenmultiplier** repair.  It also
shows why source factorization of the binomial divisor cannot lower the Euler
cost once the actual constant-cofactor condition is retained.

It does not exclude:

- a rational invariant multiplier such as a power of
  `(zeta-Lambda)=Delta0/P0^n`, which preserves eigenvalue but introduces
  target denominators;
- a non-eigen polynomial multiplier, which destroys the homogeneous Euler
  equation and therefore cannot feed the negative-eigenfunction theorem
  directly;
- direct rational descent of Yhat or of its logarithmic scalar;
- a stable integral lattice which kills the auxiliary different before any
  multiplier is introduced;
- the literal marked source-nilpotence certificate of this branch.

Thus the only viable eigenfunction route is genuine descent/ramification
elimination, not denominator clearing.

## 7. Relation to Sol's generic translation

Sol's invariant-field proof asks only that alpha,beta avoid finite
irreducibility exceptional sets.  Section 1 shows these can simultaneously be
chosen from the nonempty open Keller image.  Hence one may impose both

    L^(V0)=C(Q0^m/P0^n)

and the nonempty zero required by Theorem R12-EM1 on the SAME translated pair,
without changing the terminal positive face.  Any lower/global marked system
must of course be transported under that target translation; no claim that
literal zero-coefficient marks are individually unchanged is made.

## Status

**AUTHOR PROOF / review pending.**  The factorwise multiplier loophole is
closed at the exact translated terminal scope.  Universal H10 remains open at
the step forcing rational/integral descent itself.

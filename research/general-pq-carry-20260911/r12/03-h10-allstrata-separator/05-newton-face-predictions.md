# Predictions before the Newton-face/transgression checker

Date: 2026-09-16.
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.
Base packet before this checkpoint: `94aa5d48b472c3583eec3d1c2b9092848bed28fc`.

These are predictions fixed before executing the new checker. They are not a
claim that H10_ALL_STRATA is closed.

## 1. Exact primitive-face sector operator

Give `x,y` the primitive H6 weight

    wt(x)=rho,   wt(y)=-h,   z=x^h*y^rho,

with `rho>h>=1`, `gcd(rho,h)=1`.  For

    F0=x^r*y^s*p(z),
    G0=x^i*y^j*f(z),
    W0=rho*r-h*s,
    v=rho*i-h*j,

direct differentiation should give

    J(F0,G0)=x^(r+i-1)*y^(s+j-1)*L_(i,j)(f),

    L_(i,j)(f)
      =W0*z*p*f' + (r*j-s*i)*p*f - v*z*p'*f.          (P1)

This must hold coefficientwise over an arbitrary commutative Q-algebra; no
root, fraction field, or reducedness is involved.

If `deg p=d` and its leading coefficient `u` is a unit, then on `f=z^k`
the coefficient of `z^(k+d)` should be

    u*sigma_k,
    sigma_k=W0*k+(r*j-s*i)-v*d.                         (P2)

Writing the top exponent of the face as

    Rtop=r+h*d,   Stop=s+rho*d,

this scalar should equal the determinant expression

    sigma_k=Rtop*(j+rho*k)-Stop*(i+h*k).                (P3)

Thus the only possible leading-pivot resonance is exactly a monomial on the
ray of the top face. Since `W0>0`, at most one integer `k>=0` can resonate.
This is the Newton-face analogue of the composition/common-power kernel; it
is not a mysterious coefficient-rank drop.

For any fixed sector with no resonant nonnegative integer, descending
polynomial division by the unit leading pivots `u*sigma_k` should split the
high-degree part of `L_(i,j)`.  If a resonance occurs, it must be retained as
a genuine homogeneous mode rather than divided out.

## 2. Representative covariance

The same monomial may be represented after absorbing a power of `z`.  The
checker should verify

    L_(i,j)(z^ell*f)
      =z^ell*L_(i+h*ell,j+rho*ell)(f),                 (P4)

for every nonnegative `ell`.  Hence the resonance criterion in (P3) is
independent of the chosen sector representative.

## 3. Stable-order shortcut must fail by type, not by computation

The complete raw U1 coefficient module has a fixed finite source rectangle.
It is a finite module over its literal coefficient ring, but it is NOT a
`C(P)[Q]`-order in `C(x,y)`: closure under multiplication by the base element
`Q` would force `1,Q,Q^2,...` all to lie in the same bounded rectangle, while
`deg_x(Q^k)=k*deg_x Q` (and likewise at the marked upper corner) grows
strictly.  Therefore R12-01's integral stable-order theorem cannot be applied
to the raw U1 module merely by relabelling it as a lattice.              (P5)

A genuine use of that theorem still requires construction of a new finite
full-rank `C(P)[Q]`-subalgebra/order stable under `partial_Q`.  Producing such
an order is itself a load-bearing integrality theorem and is not supplied by
the bounded raw coefficient presentation.

## 4. Expected transgression interpretation

Because the H6 face has positive weight while the constant Jacobian source
has weight zero, the principal-face Jacobian can leave a source class on the
associated graded even though the COMPLETE operator has an actual sourced
mate.  Lower-weight rows can therefore kill that class by a later filtered
transgression.  This is the precise phenomenon that a first-page adjoint or
unsaturated Rees image misses.                                            (P6)

R12-15's terminal-contact identity supplies a candidate exact transgression
coordinate.  With

    c=(m+n)E-1,
    Hbar=h(z)/(h0*z^(mE)),
    Kbar=k(z)/(k0*z^(nE)),

its author-proof formula is

    m*D*h0*k0*c*A_c(n/m;Hbar)=-C,

and for the radial source `C=-H*kappa` this is a literal unit multiple of
`kappa`.  The checker in this branch will not assume this proves exclusion.
The next mathematical test is whether the full inverse-source/endpoint marks
annihilate this first transgression in the homogeneous forcing algebra. If
they do, R12-SYM plus the norm-gluing theorem closes H10 all-strata; if they
do not, the surviving coefficient is an explicit falsifier and the next
filtered differential must be computed.                                  (P7)

## Persistence

FOLLOW THROUGH.  The aim of this checkpoint is to remove two invalid
shortcuts (uncontrolled face division and raw-module-as-order) and put the
remaining H10 obstruction into an exact filtered coefficient calculation.

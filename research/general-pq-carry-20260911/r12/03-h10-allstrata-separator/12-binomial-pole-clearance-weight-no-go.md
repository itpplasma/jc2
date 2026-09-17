# Powers of the full binomial divisor cannot preserve the negative Euler weight

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note tests a quantitative repair of the terminal algebraic eigenfunction.
R12-04 proves that the finite algebraization has genuine affine ramification
above every irreducible component of

    Delta=Q^m-Lambda P^n=0,

while Sol proves that a nonzero eigenfunction integral over `C[P,Q]` cannot
have negative weighted-Euler eigenvalue.  A natural repair is therefore to
multiply by enough powers of the **full weighted-binomial divisor** Delta to
clear its unavoidable pole.  This note proves that this natural repair cannot
work: the first such power already changes the corrected Euler eigenvalue from
negative to strictly positive.

The statement is deliberately about powers of the full Delta.  An earlier
version overclaimed the same lower bound for every possible eigenmultiplier
supported on the individual irreducible components.  From
`V(Delta)=mn*Delta` one knows that the factors are Darboux polynomials, but
their individual cofactors need not be constants.  No such stronger claim is
used here.

This is a no-go theorem for denominator clearing, not H10 closure.

## 1. Terminal valuation of the eigenfunction at the mixed binomial fibre

Use the R12-04 notation

    c=H/D=H0/D0,
    rho=(m+n)E-1,
    psi=k^m/h^n,
    R0=h^a k^b,              a*m+b*n=1,
    Yhat^D0=R0(Z)^H0/r^H0,   r=P^a Q^b.                (1)

The exact Wronskian gives at the distinguished mixed-fibre point `Z=infinity`

    ord_infinity(psi-Lambda)=rho,                       (2)

and because

    deg R0=a*mE+b*nE=E,                                 (3)

one has

    ord_infinity R0=-E.                                 (4)

Let `D_i` be any irreducible component of the reduced divisor `Delta=0` in
the original source plane.  R12-04 proves that the finite algebraic cover has
a branch over the generic point of every such `D_i` corresponding to this
same `Z=infinity` point.  The Keller identity also proves that `P,Q` are units
at the generic point of `D_i`, hence `r` is a unit there.

Normalize the base divisorial valuation on that algebraic branch by

    v_i(Delta)=1.                                       (5)

Since `psi-Lambda=Delta/P^n` and P is a unit, (2) says that one unit of base
divisorial order corresponds to `rho` units of the infinity parameter.
Equations (1),(3),(4) therefore give the rational valuation

    v_i(Yhat)=-E*H0/(rho*D0)=-E*c/rho.                  (6)

This computation is independent of the cyclic quotient degree used to
algebraize the angular constant: passing through an intermediate quotient
rescales numerator and denominator of the valuation by the same ramification
index.

## 2. The first full-binomial power which clears these generic poles

For a power `Delta^s`, equation (6) gives on every such branch

    v_i(Delta^s*Yhat)=s-E*c/rho.                        (7)

Thus all generic binomial poles are removed once

    s>=s0:=ceil(E*c/rho).                               (8)

This is only a generic-divisor statement.  It does not claim that
`Delta^s0*Yhat` is already integral at every other codimension-one place of
the normalization.  If extra poles occur, still larger clearing powers or
additional factors are required, which only makes the weight problem below
worse for this particular full-Delta strategy.

The important advantage of Delta is that it is itself an exact V-eigenpolynomial:

    V(Delta)=mn*Delta.                                  (9)

Hence

    V(Delta^s*Yhat)=(s*mn-c)*(Delta^s*Yhat).           (10)

No factorwise Darboux statement is needed.

## 3. The corrected weight is necessarily positive

By definition of the ceiling,

    s0*rho >= E*c.                                      (11)

For coprime `1<m<n` and `E>=1`,

    mnE-rho
      =E*(mn-m-n)+1
      >0.                                               (12)

Indeed `mn-m-n=(m-1)(n-1)-1>=1` for the smallest coprime pair `(2,3)`, and
increases thereafter.  Multiplying (11) by `mn/rho` and using (12) yields

    s0*mn >= E*c*mn/rho > c.                            (13)

Consequently

    s0*mn-c>0.                                          (14)

### Theorem R12-PC (full-binomial pole-clearance no-go)

Let `s` be any nonnegative integer for which the full-binomial multiplier
`Delta^s` clears the generic mixed-fibre poles (6) of `Yhat`.  Then

    s*mn-c>0.

In particular `Delta^s*Yhat`, even if it is integral over `C[P,Q]` after all
other places are checked, is a **positive**-weight Euler eigenfunction.  Sol's
no-integral-negative-eigenfunction theorem cannot be activated by clearing
the auxiliary pole with powers of the full weighted-binomial divisor.

This is exactly the denominator-clearance method suggested by the norm-level
pole support in Sol/R12-04.  It is ruled out without any factorization of
Delta.

## 4. What is NOT proved

The theorem does **not** exclude a subtler polynomial V-eigenmultiplier built
from individual irreducible factors of Delta with nonconstant Darboux
cofactors which combine to a constant.  The identity

    V(Delta)=mn*Delta

only forces every irreducible factor to be Darboux; it does not by itself
force each cofactor to be constant.  A universal lower bound for such an
arbitrary eigenmultiplier would need additional Darboux/cofactor rigidity and
is not asserted here.

Likewise the invariant rational ratio

    zeta-Lambda=Delta/P^n                              (15)

has V-weight zero.  Its powers can remove the local pole without changing the
eigenvalue, but introduce target denominators and therefore do not yield an
element integral over `C[P,Q]`.  Localizing the target ring at P destroys the
nonnegative-weight argument behind Sol's integrality theorem.

## 5. Consequence for the remaining strategy

The affine binomial ramification cannot be disposed of by the canonical full-
Delta denominator.  A successful terminal proof still has to do one of the
following:

1. eliminate the auxiliary binomial pole/ramification by proving the
   straightening eigenfunction or logarithmic scalar lies in the original
   field;
2. construct a finite full-frame integral lattice stable under the source
   derivations, forcing the auxiliary different to vanish;
3. prove the literal marked source-nilpotence certificate in the complete H10
   forcing algebra;
4. establish a genuinely stronger Darboux-factor rigidity theorem that
   controls all possible factorwise eigenmultipliers, not just Delta^s.

The exact pole computation (6) and weight inequality (13) are useful
falsifiers for future proposed full-binomial clearance arguments.

## 6. Verification

Predictions were committed before the arithmetic run.  The exact checker
`check_binomial_pole_clearance.py` tests coprime `2<=m<n<=13`, `1<=E<=8`
and rational `c=H/D` for `1<=H<=30`, `1<=D<=12`.  It reports

    363216 PASS, 0 FAIL.

The checker verifies the universal integer inequality for the full-Delta
strategy.  It does not test or claim the deliberately unproved factorwise
cofactor rigidity.

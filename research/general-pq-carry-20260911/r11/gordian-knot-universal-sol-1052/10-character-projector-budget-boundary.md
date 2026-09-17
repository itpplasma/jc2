# Character-projector pole budgets do not bound the complete H10 adjoint

2026-09-16. **NEGATIVE CONTROL / scope theorem.**

Decision: **PIVOT** from the direct pole-budget comparison of note 09. The
sharp selector theorems remain useful for any proof that explicitly inserts a
curve-level selector, but they are not lower bounds for every legitimate H10
adjoint.

## 1. Exact bottom-cover cost

Use the R9-05 bottom root cover notation

    a=rho-h>0,
    d=h*m*V,
    b=h*n*V,
    g=gcd(a,d),
    p=a/g, N=d/g, gcd(p,N)=1,
    Z^N=H(t), H(0) != 0.

The differential whose chosen bottom character must be retained has worst pole
order

    M=b+d+a+1=h*(m+n)*V+a+1.                            (1)

At the N unramified points over t=0 its branch values have faithful character
`r -> zeta^(p r)`. Therefore any connected-component character multiplier
satisfying constant M-jets is subject to R10-09/03's divisor lower bounds. In
particular, on a component containing the whole N-orbit,

    pole_degree(E) >= M*gcd(p,N)=M.                     (2)

On the rational model with one allowed pole, the exact minimum for the
corresponding faithful character is

    N*(M-1)+p_bar,                                      (3)

where `1<=p_bar<N` is the character representative. A one-sheet selector has
the separate R10-05 lower bound `M(N-1)`.

These are genuine all-order lower bounds for THOSE projector constructions.

## 2. Why the ambient raw-adjoint bound cannot be compared to (2)-(3)

R10-09/01 represents a complete raw adjoint by the finite coefficient density

    Omega=sum ell_(r,s) u^(-r-1)t^(-s-1)

on `P1_u x P1_t`. Its ambient t-infinity pole bound is

    max(0,h*(m+n)*V-rho+2).                             (4)

The tempting inequality compares (1), which is larger than (4) by

    M-[h*(m+n)*V-rho+2]
      =2*rho-h-1                                        (5)

when the maximum in (4) is positive, and concludes that a character adjoint
cannot fit. This comparison is INVALID: (2)-(3) measure the divisor of an
extra rational multiplier on the NORMALIZED ROOT COVER `Z^N=H(t)`, whereas
(4) measures a two-variable coefficient-extraction density before adjoining
that cover. Pulling `Omega` to the cover introduces the cover differential,
ramification and the algebraic fractional-power factor; its divisor is not
bounded by (4). R10-09/01 explicitly records this distinction.

Thus (5) is a useful warning, not a contradiction.

## 3. Stronger falsifier: H10 has a root-free finite cochain

The complete theory supplies an actual representation that does not select a
sheet at all. R10-09/01 defines

    W_q=t^-a U^q

by the formal binomial expansion over the coefficient ring and the bottom
cochain

    beta_F(H)=Res_u Res_t u^-1 W_q H du dt.

R10-09/04 proves that in source-plane indexing this cochain needs exactly

    D+E=(m+n)V                                           (6)

finite coefficient slots and is defined over every coefficient C-algebra,
including nilpotent strata. Its source coefficient is one. Its failure to be
a full adjoint is the explicit finite covector `c_F`; no algebraic root cover
or sheet projector is part of its definition.

Consequently the statement

    "every character-sensitive H10 test must pay the selector pole budget"

is false for the complete coefficient problem. The selector budget constrains
one GLOBALIZATION mechanism, not the finite adjoint module itself.

For an arithmetic calibration take h=1,m=2,n=3,V=1,rho=2. Then

    a=1,d=2,b=3,N=2,p=1,M=7.

A rational two-sheet character projector with one allowed pole costs exactly
`2*(7-1)+1=13`, while the root-free bottom cochain uses only `(m+n)V=5`
coefficient slots. These numbers refer to different divisor models, so their
mismatch cannot be promoted to nonexistence; it explicitly falsifies any
identification of the two budgets.

## 4. What survives

The character projector becomes relevant only after a theorem showing that a
particular COMPLETE adjoint or source class must globalize to a meromorphic
curve object with a specified divisor allowance. No such theorem currently
identifies the finite raw adjoint with that smaller curve-level divisor.

The highest-value remaining paths are therefore:

1. construct an actual finite derivation-stable order/lattice from the literal
   marked system and use R12-01 against R12-04's transverse branch; or
2. attack the exact reduced affine system / final `I_1` equality-order marks
   directly, without inserting an artificial selector.

No H9/H10/JC2 promotion follows from the selector budget alone.

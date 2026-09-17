# R12-13: exact quadratic-form Euclidean drop on the actual m0=0 fibre

**Status: AUTHOR PROOF of a uniform structural theorem; not yet an emptiness theorem.**

This note continues the exact actual-source system of `01-resultant-hermite-reduction.md`.  No new source values are introduced.

Fix `d>=5`, `n=2d-1`, one retained `theta` with `theta^2=d/3`,

    r = 1+2 theta,
    a = lambda/b,
    c = 1/(4b),
    beta = 1/(16 b lambda).

The leading-root identities are

    c/a = r,
    beta/a = r^2.

They follow directly from `lambda=1/[4(2 theta+1)]`.

## 1. Same-degree norm form

From the exact differential-factor system of note 01 put

    t = y s^2,
    B = y V.

Then all three polynomials `U,t,B` have degree `n` and

    U(0)=1,   t(0)=B(0)=0,
    lc(U)=a,  lc(t)=c=r a,  lc(B)=beta=r^2 a.

The two source equations become exactly

    U B = t^2+t-y,                                      (N0)
    3 B = 2 y U' - U + 1 + 6 t.                       (D0)

Indeed `yD=t^2+t-y` for `D=ys^4+s^2-1`.

Thus `(U,2t+1,B)` is a polynomial binary quadratic form of discriminant

    (2t+1)^2 - 4 U B = 1+4y.                           (Q0)

The fixed source also retains

    t = y s^2.                                         (S0)

No root splitting or squarefreeness occurs in (N0)-(S0).

## 2. First Euclidean transform and the two-degree drop

Define

    W = t-r U,
    Q = B - 2 r t + r^2 U - r.                        (T1)

Because `lc(t)=r lc(U)`,

    deg W <= n-1.

A direct expansion using only (N0) gives

    U Q = W^2+W-y.                                    (N1)

Proof:

    UQ
      = UB -2rUt+r^2U^2-rU
      = t^2+t-y -2rUt+r^2U^2-rU
      = (t-rU)^2 +(t-rU)-y.

Since `deg(W^2+W-y)<=2n-2` while `deg U=n`, (N1) forces

    deg Q <= n-2.                                     (DROP)

This second degree cancellation is not an assumption and does not use a finite computation.

The differential row gives an intrinsic formula for the dropped factor.  Substituting (D0) and `t=W+rU` into (T1), and using

    -1+6r-3r^2 = -2n,

which is equivalent to `theta^2=d/3`, yields

    Q = (2/3) [ y U' - n U - 6 theta W - (1+3 theta) ].   (D1)

Equivalently,

    2 U [ y U' - n U - 6 theta W - (1+3 theta) ]
       = 3 (W^2+W-y).                                  (P1)

The fixed square mark becomes simply

    W + r U = y s^2.                                   (S1)

Consequently every actual `m0=0` source solution produces a triple

    deg(U,W,Q) <= (n,n-1,n-2)

satisfying the norm equation (N1), the differential identity (D1), and the literal square identity (S1).

## 3. General norm-preserving Euclidean step

The preceding cancellation is the first instance of an exact polynomial continued-fraction identity.

Let `A,C,M,q,R` be polynomials over any commutative ring, with

    A C = M^2+M-y,
    M = q C + R.

Define

    A_new = A - q^2 C - 2 q R - q.                    (E1)

Then identically

    C A_new = R^2+R-y.                                (E2)

This is obtained by substituting `M=qC+R` into the first equation and cancelling the common `C` terms.  No division is used.  Therefore every subsequent monic Euclidean division of the middle entry produces another quadratic form with the same discriminant `1+4y`.

For the actual source the first quotient is the *fixed scalar* `q=r=1+2theta`; (E1) is exactly (T1).  This is stronger than an arbitrary continued-fraction reformulation because the source/leading branch prescribes the first quotient and the differential row prescribes the first dropped factor by (D1).

## 4. Coprimality retained without genericity

The source system has `gcd(U,s)=1` from the audited R10 cover theorem.  Since `t=ys^2` and `U(0)=1`,

    gcd(U,t)=1.

As `W=t-rU`, this implies

    gcd(U,W)=1.                                       (C1)

No statement about `gcd(U,Q)` is made; common `U-Q` roots are retained.  On the quadratic cover `z^2=1+4y`, (N1) is

    (2W+1-z)(2W+1+z)=4UQ,                             (C2)

so the previous repeated/ramified strata are represented without cancellation.

## 5. What this does and does not prove

The new theorem converts the last literal ideal into a degree-descending quadratic-form problem.  It also identifies a possible induction surface: after the fixed first quotient, ordinary Euclidean reduction preserves the discriminant exactly.

It is **not** yet a proof of emptiness.  The next quotient in the Euclidean chain is generally affine in `y` and depends on the free source coefficients; an induction must show that (D1) and the special square mark (S1) propagate enough rigidity to the terminal reduced form.  Merely observing termination of the Euclidean algorithm would be tautological.

The immediate next target is therefore:

> prove that every complete Euclidean chain satisfying (D1),(S1) has a terminal reduced form incompatible with `U(0)=1`, `U'(0)=-3` and the fixed branch `r=1+2theta`.

If this propagation fails, (N1)-(D1) remain a useful exact compression of the Hermite ideal and the failure must be recorded rather than promoted to B16 closure.

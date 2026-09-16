# R9-05: symbolic closure of the collapsed (m,n)=(3,4) source collision

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This replaces the old `msolve`-only emptiness evidence for the collapsed `(3,4)` residual system by an exact hand elimination. Together with note 13 it closes the collapsed `m=3` residual system for every coprime `n>3`.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Exact residual equations after the universal initial pivots

Use T9's collapsed `m=3,n=4` system.  Notes 11 and the elementary parity pivot justify the initial reductions exactly as in the fixed transcript:

    q0=q1=q2=p0=p1=r0=0,                                  (1)

and the integration constants are removed by their unit `v^0` equations.  Retain

    r=r1,

and the remaining parameters `alpha,H,z,c0,z0,c1,c2,e0,kappa`.

The two most negative live coefficients are, after clearing nonzero rational denominators,

    E1 := 243*kappa + 40*z^5 + 300*r*z^3 + 540*r^2*z =0,  (2)

from row 1 at `v^-5`, and

    E2 := 243*kappa*z + 40*z^6 + 360*r*z^4
          +972*r^2*z^2+648*r^3 =0,                       (3)

from row 2 at `v^-6`.

These are the exact two equations recorded by T9; unlike the `n>=5` homogeneous pair, they already contain the source.

Subtract `z*E1` from `E2`:

    E2-z E1
      =12*r*(54*r^2+36*r*z^2+5*z^4).                     (4)

We split the two exact algebraic branches of (4).  No generic division by `r` is made.

## 2. Branch A: r=0

Equation (2) becomes

    243*kappa+40*z^5=0.                                   (5)

Since `kappa!=0`,

    z!=0.                                                  (6)

The row-1 coefficient at `v^-4`, after (1) and `r=0`, is a nonzero scalar multiple of

    z^3*(-H*z+z0)=0.                                      (7)

Hence

    z0=H*z.                                                (8)

The row-2 coefficient at `v^-5` is, after `r=0`,

    -243*H*kappa-100*H*z^5+100*z^4*z0=0.                 (9)

Using (8), the last two terms cancel identically, so

    H*kappa=0.                                            (10)

Thus

    H=0, z0=0.                                            (11)

Now the row-1 coefficient at `v^-2` reduces to

    -z^2*(3*c1+4*e0)=0,                                   (12)

so

    3*c1+4*e0=0.                                          (13)

The row-2 coefficient at `v^-3` reduces to

    -2*z^3*(3*c1+4*e0)+27*kappa=0.                       (14)

By (13), (14) gives

    kappa=0,                                               (15)

contradiction.

Thus Branch A is empty on the Keller locus.

## 3. Branch B: r!=0 and the quadratic factor vanishes

Assume

    54*r^2+36*r*z^2+5*z^4=0.                              (16)

If `z=0`, (16) gives `r=0`, contrary to the branch. Hence

    z!=0.                                                  (17)

Put

    y=r/z^2,
    h0=H/z,
    s0=z0/z^2.                                             (18)

Then

    54*y^2+36*y+5=0.                                      (19)

The row-1 `v^-4` coefficient, divided by the nonzero factor `z^5`, is

    -h0*(27*y^2+27*y+5)+s0*(18*y+5)=0.                   (20)

Modulo (19), this is exactly

    (18*y+5)*(-h0+2*s0)/2=0.                              (21)

The two polynomials in (19) and `18y+5` have no common root (substitution `y=-5/18` gives a nonzero value), so

    h0=2*s0.                                               (22)

Next use (2) to eliminate `kappa` from the row-2 `v^-5` coefficient.  Reducing the result modulo (19) gives exactly

    -h0+(18*y+5)*s0=0.                                    (23)

Insert (22):

    3*(6*y+1)*s0=0.                                       (24)

Again (19) has no common root with `6y+1`; at `y=-1/6` its value is nonzero. Therefore

    s0=0,
    h0=0,                                                  (25)

hence

    H=0,
    z0=0.                                                  (26)

With (26), the row-1 coefficient at `v^-2` factors **exactly** as

    (3*r+z^2)*(4*r-3*c1-4*e0)=0                          (27)

up to a nonzero rational scalar.  The first factor cannot vanish on (16): `3r+z^2=0` would give `y=-1/3`, but (19) then equals `-1`.  Consequently

    4*r-3*c1-4*e0=0.                                     (28)

Finally the row-2 coefficient at `v^-3`, using only (26), is

    z*(9*r+2*z^2)*(4*r-3*c1-4*e0)+27*kappa=0.            (29)

Equation (28) kills the whole tail factor in (29), leaving

    kappa=0,                                               (30)

again a contradiction.

Thus Branch B is also empty.

## 4. Theorem

**Theorem 1 (collapsed (3,4) emptiness).** The exact collapsed `m=3,n=4` residual system has no solution with `kappa!=0`.

The proof uses only coefficient equations already present in the exact T9 system and elementary factorization.  It does not use the old rational or finite-field `msolve` result.

## 5. Corollary: collapsed m=3 is now uniform in n

Note 13 proves emptiness for every `n>=5` with `gcd(3,n)=1`.  The theorem above supplies the sole smaller admissible value `n=4`. Therefore:

**Corollary 2.** Under the collapsed `m=3` hypotheses, the residual system is empty for every integer

    n>3, gcd(3,n)=1, kappa!=0.                             (31)

This closes the entire `m=3` post-collapse endgame, not merely a finite list of degree ratios.

## 6. Persistence decision

**PIVOT UPWARD TO GENERAL m.**  The `m=3` cascade is finished.  The next mission step is not another `n` computation; it is to identify the structural replacement for the cusp relation

    D1=-3*phi^2, D0=2*phi^3

at general `m`, and prove that the deepest-tail equations eliminate the principal Tschirnhausen polar part before the universal source primitive is reached.  The moment formulation of H3/Theorem B and the finite-free norm machinery of R9-06 are the two candidate routes.  No further fixed-`n` work is needed here.

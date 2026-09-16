# R9-05: complete the collapsed m=3 pole cascade for every coprime n >= 5

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** Combined with T9's proved initial reductions and notes 11--12, this proves emptiness of the collapsed `m=3` residual system for every `n>=5` with `gcd(3,n)=1` and `kappa!=0`. The exceptional `n=4` source-collision is not included.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Inputs already established

Work in the collapsed `m=3` family with `M=-v^3` and the two exact Laurent moment rows of T9.  The initial T9 pole comparison, with note 11 supplying the formerly finite-checked coefficient nonvanishing, gives

    q0=q1=q2=p0=p1=0.                                     (1)

At that stage

    D1=-r0 v^-3-(r1+z^2/3)v^-2+(zH-z0)v^-1+(z alpha+c0), (2)

and T9's parity split gives `r0=0`.  For completeness, this last step is universal: choose tail 1 when `n` is odd and tail 2 when `n` is even.  Its deepest pure `D1` term has exponent

    p=(n+1)/2  (n odd),
    p=(n+2)/2  (n even),                                  (3)

with coefficient a nonzero scalar times

    binom(n/3,p) r0^p.                                    (4)

Because `3` does not divide `n`, `n/3` is nonintegral, so (4) is nonzero.  The corresponding pole lies below the right-hand source at the step where T9 uses it, hence `r0=0`.  This recovers the parity statement of the exact transcripts without a finite `n` check.

The two integration constants are then removed by their unit-coefficient `v^0` equations, exactly as in T9; they play no role in negative pole orders.

Note 12 proves that the next two binary tail equations have no common point with `z!=0`, so their resultant gives

    z=0,
    r1=0.                                                  (5)

No sampled resultant is used.

## 2. The remaining Tschirnhausen poles

Substitute (5) into the exact formulas.  Equation (2) becomes

    D1=-z0 v^-1+c0.                                       (6)

Direct substitution in the exact `D0` formula gives

    D0=H z0 v^-1+(alpha z0+e0).                           (7)

Thus every negative pole remaining in the tail is produced by a factor of `z0`; both `D1` and `D0` have pole order at most one.

The right side of row 1 is

    a1-kappa/(15) v^-5,                                   (8)

before the already harmless constant elimination.  The right side of row 2 has no pole below `v^-5`: after (1),(5), `F2=3v^6 N`, so the exact T9 formula

    a2+(kappa/3)[v^-1+alpha v^-2/2
       -(1/3) sum_j f_j v^(j-11)/(j-11)]                 (9)

has `j>=6` in the last sum.

Hence **neither row has a prescribed pole of order greater than five** after (5).

## 3. Large n forces z0=0 by one unique deepest term

For a pure mode `F^(n/3)`, tail `l` is

    t_l=[U^(n+l)] (1+D1 U^2+D0 U^3)^(n/3).               (10)

Because both negative parts in (6)--(7) have pole order one, a term with `p` factors has pole order at most `p`.  For a fixed total `U` degree, the maximum number of factors is obtained by using `D1 U^2` only whenever that degree is even.

Choose

    l=1 if n is odd,
    l=2 if n is even.                                     (11)

Then `K=n+l` is even and

    p=K/2.                                                 (12)

The **unique** contribution to pole `v^-p` at `U^K` uses exactly `p` copies of the polar part `-z0 v^-1 U^2` of `D1`; any `D0 U^3` increases the U-degree per factor and therefore uses fewer than `p` factors.  Thus its coefficient is

    binom(n/3,p)(-z0)^p.                                  (13)

Again `n/3` is nonintegral, so the generalized binomial coefficient is nonzero.

If `n` is odd and `n>=11`, then `p=(n+1)/2>=6`.  If `n` is even and `n>=10`, then `p=(n+2)/2>=6`.  In either case (13) produces a pole strictly below every source pole in (8)--(9), and no lower target mode can match it because its total tail index is smaller and hence its maximal factor count is smaller. Therefore

    z0=0                                                   (14)

for every admissible `n>=10`.

With (14), both `D1,D0` are regular at `v=0`.  Every tail is regular.  Row 1 still contains the nonzero pole `-kappa v^-5/15`, giving

    kappa=0,                                               (15)

contrary to the Keller hypothesis.

## 4. The remaining n=5,7,8 cases need no z0 pivot

For row 1 the relevant total U-degree is `n+1`.  From (6)--(7), its maximum possible pole order is

    floor((n+1)/2).                                       (16)

For

    n=5,7,8

these values are respectively `3,4,4`, all strictly smaller than `5`.  Therefore **no tail term whatsoever** can contribute to the `v^-5` coefficient of row 1, regardless of `z0,H,c0,e0` or any lower-mode constants.  Equation (8) immediately gives

    -kappa/15=0,                                          (17)

again impossible.

This explains why the fixed T9 transcripts for these `n` reached the source contradiction without needing the extra `z0` pivot observed for `n=10,11`.

## 5. Theorem

**Theorem 1 (collapsed m=3, all n>=5).** Assume the exact collapsed `m=3` residual system of T9, `n>3`, `gcd(3,n)=1`, and `kappa!=0`.  For every `n>=5` the system is empty.

**Proof.** T9 plus note 11 gives (1) and the universal `r0` pivot; note 12 gives (5).  If `n=5,7,8`, section 4 gives the contradiction.  Every other admissible `n>=5` satisfies `n>=10`; section 3 gives `z0=0` and then the same source contradiction. QED.

No Groebner basis, finite interpolation, or sampled `n` enters the proof.

## 6. Boundary: n=4

At `n=4`, the source pole `v^-5` arrives at the same order as the live binary tail terms before the homogeneous resultant pivot.  The exact T9 transcript therefore contains `kappa` in the `(z,r1)` pair, and note 12 cannot simply delete it.  The full fixed `(3,4)` collapsed system is known computationally empty, but this theorem intentionally does not consume that finite computation as a universal proof.

The next target is a symbolic elimination of the `n=4` source-collision equations.  Once that is supplied, the collapsed `m=3` branch is completely closed for every coprime `n>3`.

## 7. Persistence decision

**FOLLOW THROUGH.**  Attack the `n=4` live pair plus the remaining nine equations directly.  The useful structure is that the pair depends on `r1,z,kappa` through two weighted-homogeneous equations with `wt(r1)=2`, `wt(z)=1`, `wt(kappa)=5`; saturation by `kappa` turns it into a finite projective case split.  A hand resultant/substitution proof should replace the existing `msolve` certificate.

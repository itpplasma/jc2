# R9-05: universal m=3 binary resultant pivot for every coprime n

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This closes the sampled-resultant gap in the T9 `m=3` pole cascade. It does not yet prove the complete post-resultant cascade for every `n`.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. The stage reached by the proved T9 pivots

Use the collapsed `m=3` family after the already proved leading pivots

    q0=q1=q2=p0=p1=r0=0.

The Tschirnhausen coefficients then have leading polar parts

    D1=-(r1+z^2/3) v^-2 + O(v^-1),
    D0=-z(9r1+2z^2)/27 * v^-3 + O(v^-2).                (1)

Set

    A=r1+z^2/3,
    B=z(9r1+2z^2)/27.                                    (2)

For the pure top mode `F^(n/3)`, the leading coefficient of tail `t_l` is

    [X^(n+l)] (1-A X^2-B X^3)^(n/3),                    (3)

at pole order `n+l`.  Lower target modes have strictly smaller pole order at this stage, so the two live leading equations in rows `l=1,2` are, up to nonzero rational factors, the two binary forms

    P_(n+1)(z,r1)=[X^(n+1)] Q(X)^(n/3),
    P_(n+2)(z,r1)=[X^(n+2)] Q(X)^(n/3),                  (4)

with

    Q(X)=1-A X^2-B X^3.                                  (5)

Here `n>3`, `gcd(3,n)=1` in the JC2 branch.

## 2. A general two-zero theorem for a depressed cubic

We prove a statement independent of the special formulas (2).

**Lemma 1.** Let

    Q(X)=1+q2 X^2+q3 X^3                                 (6)

over a characteristic-zero field, with `(q2,q3)!=(0,0)`.  Let

    Y(X)=Q(X)^(n/3)=sum_(k>=0) y_k X^k,                  (7)

where `n` is a positive integer not divisible by `3`.  Then `y_(n+1)` and `y_(n+2)` cannot both vanish.

**Proof.** Logarithmic differentiation gives

    Q Y'=(n/3) Q' Y.

Comparing the coefficient of `X^(k-1)` yields, for every `k>=1`,

    k y_k
      +q2*(k-2-2n/3)y_(k-2)
      +q3*(k-3-n)y_(k-3)=0,                              (8)

with negative-index coefficients interpreted as zero.

Assume `y_(n+1)=y_(n+2)=0`.  At `k=n+3`, the `q3` coefficient in (8) is exactly zero, while the other lower coefficient is `y_(n+1)`, so

    y_(n+3)=0.                                            (9)

At `k=n+4`, both lower terms are multiples of `y_(n+2)` and `y_(n+1)`, hence

    y_(n+4)=0.                                            (10)

For every subsequent `k`, (8) expresses `y_k` through `y_(k-2),y_(k-3)`.  Induction gives

    y_k=0 for every k>=n+1.                               (11)

Thus the formal binomial series `Y` is a polynomial of degree at most `n`.  Cubing (7) in the formal power-series ring gives the polynomial identity

    Y^3=Q^n.                                              (12)

Unique factorization and `gcd(3,n)=1` imply every prime multiplicity in `Q` is divisible by `3`; hence

    Q=R^3                                                 (13)

for a polynomial `R` (the constant scalar is a cube because `Q(0)=1`). Since `deg Q<=3`, `deg R<=1`; write `R=1+cX`.  But the coefficient of `X` in `Q` is zero, so `3c=0`, hence `c=0` and `Q=1`.  This contradicts `(q2,q3)!=(0,0)`. QED.

This proof uses neither numerical `n` nor a resultant calculation.

## 3. Apply the lemma to the T9 binary pair

For `z!=0`, put

    y=r1/z^2,
    U=z X.                                                (14)

Then (5) becomes

    Q(X)=Q_y(U),
    Q_y(U)=1-(y+1/3)U^2-(y/3+2/27)U^3.                  (15)

The two coefficients in (4) are therefore

    P_(n+l)(z,r1)=z^(n+l) C_(n+l)(y),                    (16)

where

    C_k(y)=[U^k]Q_y(U)^(n/3).                             (17)

The quadratic and cubic coefficients of `Q_y` cannot vanish simultaneously:

    y+1/3=0,
    y/3+2/27=0                                           (18)

would require both `y=-1/3` and `y=-2/9`.  Lemma 1 therefore gives

    gcd(C_(n+1),C_(n+2))=1                               (19)

on geometric points: they have no common zero over the algebraic closure.

Equivalently, for every `z!=0`, the two binary forms (4) have no common `r1` zero.

## 4. The resultant is necessarily a pure z-power

Both `P_(n+1),P_(n+2)` are weighted homogeneous for

    wt(z)=1, wt(r1)=2,                                    (20)

of respective weights `n+1,n+2`.  Their resultant with respect to `r1` is therefore a homogeneous polynomial in `z` alone.  Section 3 shows it is nonzero and has no zero for `z!=0`.  Consequently

    Res_(r1)(P_(n+1),P_(n+2))=c_n z^N,                  (21)

for some integer `N>0` and scalar `c_n!=0`.

Thus the T9 two-equation resultant rule is valid for **every** `n` with `gcd(3,n)=1`, not just `n=5,7,8,10,11`.

On the common zero locus of the two tail equations,

    z=0.                                                  (22)

Substituting `z=0` into either nonzero binary form leaves a nonzero scalar multiple of a power of `r1` (otherwise `Q_y` with the formal limit would make both forms identically zero, contradicting Lemma 1); hence the next radical pivot gives

    r1=0.                                                 (23)

If a particular parity makes one of the two specializations vanish identically, use the other; their no-common-zero statement guarantees that they cannot both do so.

## 5. Relation to the previously sampled resultants

T9 recorded pure-power resultants for `n=5,7,8,10,11`.  Equation (21) explains those samples structurally.  No interpolation from them is used.

The exceptional `n=4` transcript was different because the `kappa` source already appears at the same pole orders as the binary tail equations, so its live pair is not exactly the homogeneous pair (4).  Lemma 1 remains true at `n=4`, but does not remove the source terms from that collision.  The full `n=4` collapsed system is separately known empty by its fixed exact computation; a universal symbolic treatment of that source-collision is still preferable and remains a next target.

## 6. Persistence decision

**FOLLOW THROUGH.** The two nontrivial universal gaps explicitly named by T9 are now reduced to one: after the all-`n` tied-tail nonvanishing (note 11) and the all-`n` binary resultant pivot above, derive the remaining post-resultant pole cascade symbolically and show that all tail contributions at `v^-5` vanish, leaving `kappa/15=0`.  Treat `n=4` separately at the symbolic source-collision step rather than by an `msolve` result.

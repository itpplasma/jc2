# R9-05: universal first tied tail at general m

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This is the general-`m` replacement for the finite tied-tail coefficient check used by T9 at `m=3`.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. The universal Tschirnhausen principal polynomial

Let a monic degree-`m` polynomial be obtained from an original polynomial whose `s^(m-1)` term has been killed by the standard shift.  If the shift parameter `phi` supplies the strictly deepest pole and the lower original coefficients are less singular at that valuation, the tied principal depressed polynomial is

    P_m(s;phi)
      =(s-phi)^(m-1)*(s+(m-1)phi).                       (1)

Indeed the top two untranslated terms are

    (s-phi)^m + m*phi*(s-phi)^(m-1),                     (2)

which factor as (1).  For `m=3`, (1) is

    s^3-3 phi^2 s+2 phi^3,

exactly the cusp used in T9.

Write

    P_m=s^m Q_m(phi/s),                                   (3)

where

    Q_m(X)=(1-X)^(m-1)*(1+(m-1)X).                       (4)

The coefficient of `X` vanishes, as required by the depressed normalization.

## 2. First tail coefficient

For `1<m<n`, `gcd(m,n)=1`, put

    Q_m(X)^(n/m)=sum_(k>=0) g_k X^k.                     (5)

The pure top mode `F^(n/m)` has first negative tail proportional to

    phi^(n+1) g_(n+1).                                    (6)

**Theorem 1.** For every coprime `1<m<n`,

    g_(n+1)
      = -[n(m-1)/(n+1)] * m^(n-1)
        * binom(n/m-1,n-1),                               (7)

and in particular

    g_(n+1) != 0.                                         (8)

### Proof

Use

    X=Z/(1+Z),  Z=X/(1-X),  Z=X(1+Z).                    (9)

Then

    1-X=1/(1+Z),
    1+(m-1)X=(1+mZ)/(1+Z),

so

    Phi(Z):=Q_m(X(Z))^(n/m)
      =(1+mZ)^(n/m)*(1+Z)^(-n).                          (10)

Lagrange inversion for `Z=X(1+Z)` gives, for `k>=1`,

    g_k=(1/k)[Z^(k-1)] Phi'(Z)(1+Z)^k.                   (11)

Logarithmic differentiation yields

    Phi'/Phi
      = n/(1+mZ)-n/(1+Z)
      = -n(m-1)Z/[(1+mZ)(1+Z)].                          (12)

Therefore

    g_k
      = -[n(m-1)/k]
        [Z^(k-2)](1+mZ)^(n/m-1)(1+Z)^(k-n-1).            (13)

At `k=n+1`, the last factor is one, and (7) follows.

Since `gcd(m,n)=1` and `m>1`, `n/m` is not an integer.  Hence `n/m-1` is not one of the integers `0,...,n-2`, so the generalized binomial coefficient in (7) is nonzero. QED.

## 3. Deepest-pole consequence

Suppose `phi` has a pole of positive order `P` at a coefficient place.  Then the pure top mode contributes to tail `t_1` a nonzero term of pole order

    (n+1)P.                                                (14)

Every lower high-mode `F^(k/m)`, `k<n`, contributes at most `(k+1)P<(n+1)P`.  Thus the leading pole (14) cannot be cancelled by any lower homogeneous mode.

This is an exact valuation statement, not a generic-coefficient claim.

## 4. Immediate homogeneous-moment exclusion

In the H3 collapsed polynomial setting, the moment with index

    j=m-1                                                   (15)

pairs triangularly with `t_1`, and in fact its leading tail term is `-m t_1`.  If the Jacobian target has `s`-degree at most `b-2`, then H3 Theorem A gives

    I_(m-1)'=0                                             (16)

whenever

    m-1 >= b.                                              (17)

Hence `I_(m-1)` is a rational constant and has no negative pole.  Under (17), any strictly dominant Tschirnhausen translation pole `phi` is impossible by (14).

For the `d=4`/`b=3` family this excludes the translation-dominated principal regime for every

    m>=4                                                   (18)

in one step.  The exceptional `m=3` case is precisely where `j=m-1=2=b-1` is sourced; notes 11--14 supply its full cascade.  The `m=2` case belongs to the separate audited low-degree residual proof.

This does **not** assert that every positive pole of the lower depressed coefficients is translation-dominated.  Once the translation pole is removed, another Newton face involving lower coefficients can become leading; that is the next general-`m` obstruction.

## 5. Stronger m-term truncation lemma

The same algebra gives a useful fallback independent of formula (7).
Let `Q(X)=1+q_2X^2+...+q_mX^m` be nonconstant and

    Q^(n/m)=sum y_k X^k,
    gcd(m,n)=1.                                           (19)

If

    y_(n+1)=...=y_(n+m-1)=0,                              (20)

then all `y_k=0` for `k>n`.

Indeed `QY'=(n/m)Q'Y` gives

    k y_k + sum_(j=2)^m q_j*(k-j-nj/m)y_(k-j)=0.          (21)

At `k=n+m`, the only possible surviving lower coefficient `y_n` occurs in the `j=m` term, whose scalar is zero.  Thus `y_(n+m)=0`; induction then kills every later coefficient.  Hence `Y` is polynomial and `Y^m=Q^n`.  UFD plus coprimality forces `Q` to be an `m`th power.  If `deg Q<=m` and its linear coefficient is zero, this is possible only for `Q=1`, contradiction.

Therefore a nontrivial depressed principal polynomial always has at least one nonzero first `m-1` tail coefficient.  This is the multi-row version to use when the first tail is not the decisive filtered row.

## 6. Persistence decision

**FOLLOW THROUGH.**  General `m` is now split into: (A) the translation-dominated face, excluded immediately whenever `m-1>=b`; (B) lower-coefficient Newton faces after the translation pole has been removed.  For (B), apply the truncation lemma to the principal depressed polynomial and the full set of homogeneous moment rows; the remaining task is to prove that the available zero-source rows cover enough of the first `m-1` tails, or to combine the sourced rows by the exact H3 primitive to obtain the missing conditions.

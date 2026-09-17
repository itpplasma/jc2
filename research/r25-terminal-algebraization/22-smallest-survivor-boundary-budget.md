# R25 smallest-survivor boundary and infinity budgets

18 September 2026. **AUTHOR-PROOF / finite consequence of note 21.** Terminal verdict: **OPEN**.

This note consumes the new source-degree theorem at the smallest surviving RNS point

```text
(u,v,e)=(4,5,5),
delta=6,
deg P=18,
deg Q=27.
```

The purpose is not another broad topology search.  It turns the interval

```text
10 <= mu <= 17
```

into a finite boundary/infinity budget, and completely identifies the affine-boundary shape for `mu=15,16,17`.

## 1. Exact residual source-degree budget

Note 21 gives the generic-line decomposition

```text
27
 = 6
 + C_other
 + A_inf,                                                (1.1)
```

where

- `6` is the selected nodal cubic contribution `a_0 f_0 deg D_0=2*1*3`;
- `C_other` is the sum `a_j f_j deg D_i` over every other affine boundary divisor;
- `A_inf=sum a_Z f_Z` over divisors dominating the generic target line at infinity.

The source-infinity discrepancy theorem gives

```text
A_inf >= mu+c_inf >= mu+1,                              (1.2)
```

where

```text
c_inf=sum_(Z->L_inf) f_Z                                (1.3)
```

is the number of generic infinity inertia cycles counted with residue multiplicity.

Therefore

```text
C_other <= 20-mu.                                       (1.4)
```

Every other affine boundary divisor maps to a nonproper component whose projective degree is a positive multiple of three by the imported Chau `(2,3)` degree ratio.  Also `a_j,f_j>=1`.  Hence each such divisor costs at least three units in `C_other`.

At least one is present because the selected nodal cubic cannot be the whole branch locus.  This recovers

```text
mu<=17.                                                  (1.5)
```

and gives the exact count bound

```text
number of other affine boundary divisors
 <= floor((20-mu)/3).                                   (1.6)
```

Thus:

```text
mu   residual cap  maximum other affine boundary divisors
10       10                         3
11        9                         3
12        8                         2
13        7                         2
14        6                         2
15        5                         1
16        4                         1
17        3                         1.                   (1.7)
```

No local correction or monodromy assumption enters this table.

## 2. The top three sheet degrees have exactly two affine boundary divisors

For `mu>=15`, (1.7) and the forced existence of a non-selected branch component imply that there is **exactly one** affine boundary divisor besides the selected `E_0`.

Call it `E_1 -> D_1`.  Write Chau's normalization multiplier of `D_1` as `m_1`, so

```text
deg D_1=3m_1.
```

Its source-degree contribution is

```text
3 a_1 f_1 m_1 <=5.                                     (2.1)
```

Since all factors are positive integers, necessarily

```text
a_1=f_1=m_1=1,                                         (2.2)
```

and the contribution is exactly three.  Consequently

```text
D_1 is multiplier-one of projective degree three,
there are exactly two affine boundary divisors E_0,E_1,
A_inf=18.                                               (2.3)
```

Thus the multiplier-one geometry which was formerly an optional six-sheet stress test becomes **forced** at the top three sheet degrees of the first live `(u,v)=(4,5)` sector.

Let `e_1>=2` be the ramification index of `E_1`.  The global boundary identity

```text
mu=1+M+B,
M=5+e_1
```

now reduces to

```text
e_1+B=mu-6.                                             (2.4)
```

Here `B>=0` is the total correction length.

## 3. Generic infinity has at most three cycles

Because `A_inf=18`, note 21 gives

```text
18 >= mu+c_inf.                                         (3.1)
```

Hence

```text
mu=15: 1<=c_inf<=3,
mu=16: 1<=c_inf<=2,
mu=17: c_inf=1.                                         (3.2)
```

Moreover, if `c_inf=18-mu`, equality holds in the summed discrepancy bound.  Since every summand satisfies `a_Z>=e_Z+1`, equality of sums forces equality termwise:

```text
a_Z=e_Z+1
```

for every divisor over the generic target line at infinity.  In particular this holds automatically for

```text
(mu,c_inf)=(15,3),(16,2),(17,1).                        (3.3)
```

The generic line-at-infinity inertia permutation has `mu` letters and exactly `c_inf` cycles, so its sign is

```text
sign(lambda)=(-1)^(mu-c_inf).                           (3.4)
```

## 4. Projective sign relation ties infinity to the correction parity

For `mu>=15` there are exactly two affine branch components, both cubics.  The selected generic inertia is one 5-cycle and is therefore even.  The non-selected generic inertia is one `e_1`-cycle (because `f_1=1`), with sign `(-1)^(e_1-1)`.

The projective degree relation for the two degree-three curves and the line at infinity is

```text
3[m_0]+3[m_1]+[m_inf]=0.                                (4.1)
```

Applying the sign character and using (3.4) gives

```text
mu-c_inf == e_1-1  (mod 2).                             (4.2)
```

Together with `mu=6+e_1+B`, this is equivalent to the compact parity law

```text
boxed: B+c_inf is odd.                                  (4.3)
```

This is a same-map compatibility condition linking affine correction length to the generic source-infinity cycle count.

## 5. The extremal mu=17 packet is completely rigid at infinity

For `mu=17`, (3.2) gives

```text
c_inf=1.                                                (5.1)
```

Since `sum e_Z f_Z=17` and `sum f_Z=1`, there is exactly one divisor over generic target infinity, with

```text
f_inf=1,
e_inf=17.                                              (5.2)
```

Because `A_inf=18`, equality in the discrepancy theorem forces

```text
a_inf=18.                                               (5.3)
```

The Keller differential identity of note 21 then fixes its source discrepancy:

```text
k_inf-3a_inf=-2e_inf-1,
```

so

```text
k_inf=19.                                               (5.4)
```

Thus the full generic source-infinity packet is

```text
boxed: (e_inf,f_inf,a_inf,k_inf)=(17,1,18,19),          (5.5)
```

and

```text
lambda is a 17-cycle.                                   (5.6)
```

Equation (4.3) makes `B` even.  From `e_1+B=11` and `e_1>=2`,

```text
(e_1,B) in
{(3,8),(5,6),(7,4),(9,2),(11,0)}.                       (5.7)
```

Hence every affine generic branch inertia is even.  Since the affine cover is transitive of prime degree 17, its monodromy is primitive.  The selected inertia is a 5-cycle.  By the classical Jordan p-cycle theorem, a primitive degree-17 group containing a 5-cycle contains `A_17`; because all affine branch meridians are even, the image is contained in `A_17`.  Therefore

```text
G=A_17.                                                  (5.8)
```

This is consistent, not contradictory.  It replaces a vague degree-17 survivor by five explicit boundary-correction packets and one fixed infinity packet.

## 6. The mu=16 and mu=15 infinity alternatives

For `mu=16`:

```text
c_inf=1 or 2.
```

If `c_inf=2`, every infinity divisor has `a=e+1` by (3.3), and (4.3) forces `B` odd and `e_1` odd.  If `c_inf=1`, the unique infinity divisor has `f=1,e=16,a=18`, the inertia is a 16-cycle, and (4.3) forces `B` even and `e_1` even.

For `mu=15`:

```text
c_inf=1,2,3,
```

with termwise equality `a=e+1` in the `c_inf=3` case.  The only parity condition needed for every case is (4.3), together with

```text
e_1+B=9.                                                (6.1)
```

These are finite passports; no contradiction is claimed.

## 7. Revised tactical target

The new source-degree method should now be pushed in two directions, in this order:

1. **Hostile-review note 21.**  The load-bearing steps are the source discrepancy inequality `a>=e+1` and the exact generic-line intersection decomposition.
2. **Resolve `(u,v)=(4,5)` from the top down.**  Start with the rigid `mu=17` packets (5.5)--(5.8), then `mu=16,15`.  The same-map input still missing is whether the RNS/source resolution can realize the displayed `(a,k,e,f)` infinity divisors simultaneously with an affine multiplier-one `E_1` of `a_1=f_1=1` and one of the allowed `(e_1,B)` values.
3. Only if those packets survive should one return to full braid/Reidemeister--Schreier enumeration.  Their branch degrees, inertia cycle types and correction lengths are now fixed enough that such a computation is finite rather than generic.

Terminal verdict: **OPEN**.
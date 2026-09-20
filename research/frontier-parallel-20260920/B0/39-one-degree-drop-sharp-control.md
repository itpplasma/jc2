# B0 control: the universal one-degree drop is target-sharp

20 September 2026. **EXACT POLYNOMIAL CONTROL; not a Keller source.**
Base: `ef361d8f6af78295108758474274af844688d885`.

Packet 38 forces

    deg(q_alpha^r-beta^r p_alpha^s)<=m'_alpha r s-1

on every actual nonproper component.  This note shows that no larger universal
deficit follows from the common leading ratio, the normalized coordinate
degrees, and one-place polynomial-curve geometry alone.

## 1. Family

Fix coprime `1<=r<s`, an integer `m>=1`, and `beta,c,d in C*`.  Put

    p(t)=t^(m r),
    q(t)=beta t^(m s)+c t^(m s-1)+d t.                  (1)

If `m s-1=1`, combine the last two terms and assume `c+d!=0`.  Otherwise no
extra condition is needed.

The map `nu:A1_t->A2`, `t |-> (p(t),q(t))`, is finite onto its image because
`t` is integral over the image coordinate ring: it satisfies the monic
equation `T^(m r)-p=0`.

It is also generically injective.  Two generic points in one `p`-fibre have
the form `t` and `zeta t` with `zeta^(m r)=1`.  If their `q`-values agree,
comparison of the nonzero coefficient of the degree-one term gives
`zeta=1` (in the exceptional `m s-1=1` case use the combined nonzero linear
coefficient).  Thus `C(p,q)=C(t)`, and (1) is the proper normalization
parametrization of an irreducible polynomial curve.

Its projective closure has one place at infinity because its normalization is
`P1_t` and only `t=infinity` is omitted from the affine normalization.  The
coordinate degrees and leading coefficients are

    deg p=m r,       deg q=m s,
    lc(p)=1,         lc(q)=beta,

so it satisfies the Chau/RNS leading relation

    lc(q)^r=beta^r lc(p)^s.                              (2)

## 2. Exact contact degree

Set

    G(t)=q(t)^r-beta^r p(t)^s.

The terms of degree `m r s` cancel by (2).  The next term in `q^r` is

    r beta^(r-1)c t^(m r s-1),                           (3)

and there is no competing term from `beta^r p^s`.  Hence, when `m s-1>1`,

    deg G=m r s-1.                                       (4)

When `m s-1=1`, the same conclusion holds with `c` in (3) replaced by
`c+d`, which was assumed nonzero.

Thus the bound of packet 38 is attained exactly.

## 3. Multiple-component and recentering control

Choose distinct nonzero values of `c` (and, if desired, translate the target
curves by distinct constants).  This gives arbitrarily many normalized
one-place components with the same `(r,s,beta)` leading ratio, each attaining
the one-degree deficit.  Target translation does not change (2)--(4).

Consequently neither a same-slope collection of components nor generic target
recentering forces a second cancelled coefficient.

## 4. Scope

These curves satisfy the exact target data used in the proof of packet 38:
proper normalization by `A1`, one place at infinity, coordinate degrees
`(m r,m s)`, and the shared leading ratio.  They are not asserted to be the
nonproper set of a polynomial Keller map, and no `P,Q` source is supplied.

Therefore the control does not refute a stronger literal-RNS/Keller theorem.
It identifies its missing premise exactly:

> Any aggregate deficit beyond one per component must use the source-plane
> realization of all components by the same Keller pair (or an equivalent
> source infinity/discrepancy relation), not Chau's target parametrizations
> and their common leading coefficient alone.


# The norm at target infinity in a generic common source frame

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: DISCOVER; result: genuine narrowing.
Frozen starting HEAD: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The assigned scalar calculation is dominated by the reviewed norm-divisor
result and its target-infinity continuation. The new implication here uses
the actual normalization over the projective target, the polynomial source,
and the nonzero constant Jacobian. It constrains its infinity valuations,
rather than proposing another compatible affine divisor ledger.

## Claim and exact scope

Keep one actual source
`R=C[P,Q] subset S=C[x0,y0]`, `J(P,Q)=kappa != 0`,
`K=Frac(R)`, `L=Frac(S)`, `mu=[L:K]`, its finite affine normalization
`Y=Spec(A)`, and the complete actual missing primes `M_i`.
Put `d=max(deg(P),deg(Q))`, using total source degree in a linear frame.
Assume `d>1`; a source with a missing prime automatically satisfies this.

There is a nonempty Zariski-open choice of a common linear source coordinate
`x=a*x0+b*y0`, completed to a determinant-one linear frame `(x,y)`, such that
the following assertions hold simultaneously. Write
`q_i=-v_(M_i)(x)>0`, `Gamma_i=pi(M_i)`, and let `f_i` be its actual residue
degree. Let `Gamma_0` be the image of the retained source line `x=0`.

Normalize the fixed target compactification `P2_[1:P:Q]` in **L**, obtaining
a finite normal surface `Ybar`. Its restriction to the affine target is
exactly `Y`. Let `W_j` be **all** primes above the target line `Linf`, and set

```text
E_j = e(W_j/Linf),  F_j = [C(W_j):C(Linf)],  m_j = -v_(W_j)(x).
```

These are target-infinity data, distinct from the affine `q_i,e_i,f_i`.
Then

```text
m_j >= E_j+1                         for every j,
sum_j E_j F_j = mu,
deg(Gamma_0) = d,
d = sum_i q_i f_i deg(Gamma_i) + sum_j F_j m_j.             (1)
```

In particular,

```text
sum_i q_i f_i deg(Gamma_i) + mu + sum_j F_j <= d.          (2)
```

For the assigned `r=1` scope this gives the necessary condition

```text
q f deg(Gamma) + mu + 1 <= d.                            (3)
```

The norm therefore has an actual pole at target infinity:
`v_Linf Norm_(L/K)(x) = -sum_j F_j m_j <= -mu-sum_j F_j`.
This statement is existential/generic in the source linear frame; it is
not a bound for an arbitrary previously selected coordinate.

## Proof

**1. The enlarged common frame is lawful.** At every `M_i`, at least one
of `x0,y0` has a pole, by the reviewed simultaneous-frame argument. At every
`W_j`, both `P` and `Q` have valuation `-E_j`, since each has a simple pole
at the generic point of `Linf`. If both source generators were regular,
their polynomial expressions `P,Q` would be regular, a contradiction.
Thus at every valuation in this finite combined list the minimum of
`v(x0),v(y0)` is negative. As in the reviewed frame lemma, cancellation of
the minimal initial form excludes at most one projective slope per
valuation. Avoid their finite union for both rows of the frame; choose
distinct rows and scale the second to give determinant one.

Also exclude the finitely many directions on which the degree-`d`
homogeneous part of an output of degree `d` vanishes. Then its restriction
to `x=0` has degree `d`. The polynomial source and literal elements `P,Q`
have not changed: their expressions become `P(T^-1(x,y)),Q(T^-1(x,y))`.
Since `det(T)=1`, the source Jacobian remains `kappa`; total degrees remain
unchanged. The reviewed per-prime chart construction applies to this
common frame, with its possibly changed profiles. No chart field is used
in a norm, and no preservation of a preselected `q=1` profile is asserted.

**2. The target-infinity volume order.** At a generic point of `Linf`,
take `t=1/Q`, `u=P/Q`. Directly
`dP wedge dQ = t^-3 dt wedge du`. At `W_j`, the tame finite extension
has `v(t)=E_j`; the residue of `u` is separating in characteristic zero.
Locally writing `t=s^E_j * unit` shows that `dt wedge du` has order
`E_j-1`. Consequently the unchanged Keller identity gives

```text
v_(W_j)(dx wedge dy) = -3 E_j + (E_j-1) = -2 E_j-1.       (4)
```

This is the same generic-DVR different calculation used in the reviewed
affine volume result, now applied to the target infinity divisor.

**3. The source center makes the inequality strict.** The valuation `W_j`
has a center on the proper source compactification `P2_[1:x:y]`.
It lies at infinity because a source coordinate has a pole. If that center
were the generic point of the source infinity line, its normalized
valuation would be that line's usual degree valuation. Thus
`v(dx wedge dy)=-3`. Equation (4) would force `E_j=1`; moreover
`v(P)=v(Q)=-E_j` would force `deg(P)=deg(Q)=1`, contrary to `d>1`.
Hence the center is a closed point at source infinity.

Both coordinates in the chosen frame have pole order `m_j`. At that
closed point the residue of `y/x` is a constant `lambda in C`. Therefore
`v(y-lambda*x)>=-m_j+1`. On the smooth generic locus of `W_j`, rational
functions `a,b` satisfy

```text
v(da wedge db) >= v(a)+v(b)-1.
```

Indeed, writing `a=s^A a0`, `b=s^B b0` with regular units shows every
coefficient of their wedge has order at least `A+B-1`; the two possible
order-lowering normal derivatives cannot wedge together. Apply this to
`a=x`, `b=y-lambda*x`. It gives
`v(dx wedge dy)>=-2m_j`. Combining with (4),
`-2E_j-1>=-2m_j`, hence the integer inequality `m_j>=E_j+1`.
No expansion cutoff or chart endpoint is discarded.

**4. Push the complete divisor and count the retained degree.** The
reviewed retained-line argument gives residue degree one for `x=0`:
its restriction is a polynomial immersion, and the finite map to its
normalized image is an unramified map from `A1`, hence has degree one.
A generic target line then pulls back to a degree-`d` polynomial on
`x=0`; thus `deg(Gamma_0)=d`.

All prime divisors of `Ybar` are either over the affine target or among
the `W_j`, since `Ybar` is finite over the projective target. On the
affine part, the source coordinate has the reviewed complete divisor
`H-sum_i q_i M_i`. On the remaining primes it has the poles just proved.
The norm formula, with residue degrees rather than ramification indices,
therefore gives on the projective target

```text
div Norm(x) = [Gamma_0] - sum_i q_i f_i [Gamma_i]
                         - (sum_j F_j m_j)[Linf].        (5)
```

Projective principal divisors have degree zero, yielding (1), with any
coincident affine images aggregated. Finally the finite DVR rank identity
at `Linf` is `sum_j E_j F_j=mu`; apply step 3 to obtain (2) and (3).
Singular closed points do not change these generic divisor calculations.

## Hostile controls and limits

`reproduce.py` is a bounded exact oracle for three explicitly given maps
and the reviewed ledger; it does not test the universal theorem by a search.

- Positive sharp control: `P=X, Q=Y+X^2`, with `x=X+Y`. Here
  `Norm(x)=P+Q-P^2`, `d=2`, `mu=1`, and the unique infinity data are
  `E=F=1, m=2`. The bound `d>=mu+F` is equality. This is an automorphism
  with no missing prime, testing the infinity lemma, not an `r=1` source.
- Endpoint control: the identity map has `d=mu=m=E=F=1`; it violates the
  added `+F`. This verifies that `d>1` cannot be omitted.
- Nonconstant-J mutation: `P=X^2,Q=Y^2`, `x=X+Y`, has
  `J=4XY`, `mu=4`, `Norm(x)=(P-Q)^2`, and `E=2,F=2,m=1` at source
  infinity. It violates the Keller bound. The exact constant Jacobian
  in (4) is essential; this is not a Keller counterexample.
- The reviewed rank-six target-line ledger has `deg(Gamma_0)=1` and
  `sum q_i f_i deg(Gamma_i)=8`, so its norm has infinity order `+7`.
  It cannot describe the generic frame proved here. Its reviewed status
  as a formal scalar ledger remains valid; the packet did not construct
  an actual source or impose this enlarged generic-frame condition.

## First gap, surviving suffix, and next discriminator

No gap is claimed within the author-level implication (1)--(3); a fresh
review must particularly audit the center argument and the frame adapter.
The first remaining exclusion gap is that (3) need not fail for an actual
single-prime source: the current inputs supply no opposite bound on `d`
relative to `q f deg(Gamma)+mu`. Large total degree remains allowed.

The surviving conditional suffix is exact: any same-source profile for
which one proves `d<=q f deg(Gamma)+mu` is excluded by (3). The strongest
next discriminator is to reconstruct these four actual-source quantities
in a surviving profile and test that strict degree budget, keeping the
generic frame (or proving a lawful adapter from a selected frame).

This changes the next action from another norm/different arithmetic check
to an audit and then a source-degree/image-degree comparison. It neither
proves `r>=2` nor provides reciprocal integrality, a complete Keller array,
or W16. The all-prime form (2) transfers within `W16_SCOPE_ASSEMBLY` to
arbitrary admitted `q_i,e_i,beta_i`, without identifying source and cover
fields or entering the interior-cancellation package.

`freeze.json` records the exact input/result hashes and candidate patch.
The local norm/frame results and reviews are the load-bearing inputs.
As an external terminology check only, characteristic-zero DVR extensions
are tame in [Stacks, Definition 15.113.7](https://stacks.math.columbia.edu/tag/09E9);
the needed local form-order computation is proved explicitly in step 2.

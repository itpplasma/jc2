# Resonant profile on the other parallel source lines

**Disposition: conditional geometric narrowing.** For any actual same-pair
solution of the selected simple-root resonant profile, every source line
`s=c` with `c != a` also has a noninjective restriction. Thus no parallel
line supplies a second one-line-theorem consumer. The argument preserves the
fixed source coordinates and the original chart-membership hypotheses; it
does not prove the required off-line collision equations directly or eliminate
the full resonant array.

## Fixed hypotheses

Use the same actual source plane and chart as the reviewed simple-root packet:

```text
S=C[s,t], T=C[u,c0], u=1/s, c0=s+s^3*t,
I=S intersect T, P,Q in I,
J_(s,t)(P,Q)=kappa in C*.
```

Retain the selected profile, with the marked coordinate `s` unchanged:

```text
d=2m >= 6, h,k >= 2, gcd(h,k)=1,
in_t(P)=alpha*((s-a)^m*t^d)^h,
in_t(Q)=beta*((s-a)^m*t^d)^k,
alpha,beta != 0.
```

Here `in_t` denotes the leading term in `t`. Put `p=dh` and `q=dk`. In the
resonant fibre case, these are still the ambient `t`-degrees; the exceptional
line `s=a` has the reduced degrees `h(d-n), k(d-n)` established in the prior
packet.

## Every other parallel fibre has full, nondividing degrees

Fix any `c in C` with `c != a`. The leading coefficients in `t` of
`P(c,t)` and `Q(c,t)` are respectively
`alpha*(c-a)^(mh)` and `beta*(c-a)^(mk)`, both nonzero. Hence the restrictions
to the actual affine source line `L_c=V(s-c) subset Spec(S)`, parameterized
by the original coordinate `t`, have exact degrees

```text
deg_t P(c,t)=dh,   deg_t Q(c,t)=dk.
```

Neither degree divides the other: `dh | dk` would imply `h | k`, and `dk | dh`
would imply `k | h`, contrary to coprimality and `h,k >= 2`.

Suppose `t -> (P(c,t),Q(c,t))` were injective. Gwozdziewicz's one-line theorem
applies to the unchanged polynomial map on the actual source plane `S`: the
field is `C`, its Jacobian is the nonzero constant `kappa`, and `L_c` is an
actual affine source line. It would make `(P,Q)` a polynomial automorphism.
The restriction of an automorphism to `L_c` is a polynomial embedding of the
line. The Abhyankar--Moh embedding-line theorem then requires one of the two
positive coordinate degrees `dh,dk` to divide the other, a contradiction.
Therefore the restriction to every `L_c`, `c != a`, is noninjective.

Equivalently, for each such `c` the exact same-pair off-diagonal condition is
that there exist `t != t'` in `C` satisfying

```text
P(c,t)-P(c,t')=0,   Q(c,t)-Q(c,t')=0.
```

Or, after dividing the two differences by `t-t'`, the resulting two divided
polynomials have a common zero `(t,t')` off the diagonal. The degree argument
proves this condition must hold under the full actual-source hypotheses; it
does not locate the collision or derive it from a finite subset of the
`R/J/H` equations.

## Scope and next discriminator

This rules out injectivity on all lines parallel to the resonant root fibre,
not just the already-known line `s=a`. It uses the constant-Jacobian
one-line theorem only under a contradiction hypothesis of injectivity on an
actual line. It never treats a curve on the Kummer cover or a missing boundary
as a source line. The chart ring `I` and the same `P,Q` are retained; membership
does not change as `c` varies.

The result gives no explicit collision branch, no additional contradiction
from the full off-line `R_n/E_n/H_j` equations, and no source-side integrality
or W16 conclusion. A useful next test would have to extract the forced common
off-diagonal zero scheme for varying `c` from those full equations, or find a
different global obstruction; repeating a one-line injectivity argument on
this parallel pencil cannot advance the resonant branch.

## Evidence

- `research/jobs/W16/delta-one-survivor-lifts/simple-root/result.md` supplies
  the selected carrier, full leading forms, and actual-source hypotheses.
- `research/jobs/W16/delta-one-survivor-lifts/simple-root/injective-line-consumer-20260925/result.md`
  records the one-line theorem's exact hypotheses and consumer.
- `research/jobs/W16/delta-one-survivor-lifts/simple-root/resonant-line-nogo-20260925/result.md`
  records the same resonant degree divisibility argument on `s=a` and its
  literature checks: Gwozdziewicz, Theorem 1.1, and García Barroso--Ploski,
  Theorem 6.9 (`GBP12-ONE-PLACE-PENCIL-AND-EMBEDDING`).

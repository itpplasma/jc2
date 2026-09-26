# W16 strategy after the reviewed quartic-tail exclusion

25 September 2026. Advisory revision at base
`117ed60745402fe6964669866bd2287c9da192d9`, with exact worktree evidence
frozen separately. This supersedes the earlier strategy recommendations and
review-status statements in the parent directory. It changes no shared state.

**Next new theorem: classify every higher even beta tail in an already
admitted q=2,e=1 chart.** The quartic-tail calculation supplies an all-degree
source obstruction and a concrete route to this extension. Continue the
existing nonzero-c2 and resonant simple-root tasks. The pure q2 residual
already maps to the old B2 problem, and its first two high Jacobian rows
have a reviewed compatibility control; neither deserves a duplicate search.

## Reviewed mathematical changes

For the exact chart `beta=w^2+lambda*w^4`, `lambda!=0`, the reviewed theorem
is

```text
I = image(C[X,Y]) intersect C[u,c] = C[F,FY,FY^2],
F=Y^2-lambda^2*X-2lambda.
```

Restriction to the actual source parabola `F=0` maps every element of `I`
to a constant. Thus `P,Q in I` imply that their source Jacobian vanishes
on that curve. This excludes the entire exact chart profile in all source
degrees, conditional on its occurrence as an actual admitted chart. It
neither constructs such a chart nor asserts that any Keller source must
have it.

**Correction gate.** The result and review inaccurately say that `FY` and
`FY^2` vanish modulo the principal ideal `(F)I`. The correct map is
`I -> C[X,Y]/(F)`, with kernel `I intersect F*C[X,Y]=(F,FY,FY^2)`.
The geometric restriction/Jacobian argument is sound. The controller has
requested a separately frozen correction and review; integration remains
pending that correction. This memo uses the correct source restriction and
does not overwrite either original reviewed packet.

The pure-profile B2 adapter now also has **PASS WITH SCOPE**:

```text
beta=w^2: I=C[Y,Z,B],  Z=XY^2,  B=X^2Y^2-X,
Y^2 B=Z(Z-1),  (x,v,w)_B2=(Y,1-Z,B).
```

The exact Poisson identification preserves the proper source/cover field
inclusion. Named B2 exclusions transfer under their hypotheses. An arbitrary
mixed bracket-one pair remains open, so this identification is an adapter,
not an exclusion of the pure chart.

Write the first subleading source coefficients as
`P=alpha*rho^h*Y^p+A*Y^(p-1)+...` and
`Q=gamma*rho^k*Y^s+B1*Y^(s-1)+...`.
The reviewed residual packet adds the exact first-subleading equation
`d*Z1'+(rho'/rho)*Z1=0`, where
`Z1=k*A/(alpha*rho^h)-h*B1/(gamma*rho^k)` uses the same source arrays.
For `0<R<d`, it forces `Z1=0`; at `R=d`, a nonzero solution requires
`rho=c*(X-xi)^d`; for `R=0`, it only makes `Z1` constant. It also constructs
source polynomials satisfying **all** pure-q2 membership rows and the top
two Jacobian rows for every residual arithmetic profile. The remaining
Jacobian rows and `kappa!=0` are not satisfied by assertion. This is a
genuine narrowing and a precise limit on that mechanism, not a source pair.

The q2 degree-family exclusions remain reviewed only for the pure chart:
`R>d`, and `R=d` with odd `d`, subject to the stated source filters. The
selected one-bottom-zero [3,1] branch and the nonresonant simple-root branch
remain excluded by their reviewed actual-source line adapters. Their
nonzero-c2 and resonant complements remain author jobs.

## Next theorem-sized tests and their source gaps

### 1. Remove all higher tails from the q2,e1 residual

**Exact target.** For an already admitted q=2,e1 chart, first justify on
the same source pair the legal removal of odd beta exponents `>=3` and
normalization of its nonzero quadratic coefficient. The reviewed marked
action suggests the remaining form

```text
beta=w^2*a(w^2),  a(0)=1,  deg a=M-1.
```

For `M>=3`, with leading coefficient `lambda!=0`, test the exact claims

```text
H(X)=(a(X)^2-1)/X,  F=Y^2-H(X),
M=3:  I=C[F];       M>=4:  I=C.
```

Both conclusions rule out a nonzero source Jacobian. Together with the
corrected quartic result (`M=2`), they would force the pure B2 beta profile
for every already admitted q2,e1 chart after the lawful source re-expression.
This removes the arbitrary-beta-tail gap within that q,e class. It does
not establish that q2,e1 occurs, exclude the B2 residual, or cover other q,e.

**First decisive checkpoint.** Prove the full intersection, using
`C[X,Y]=C[X,F] direct_sum Y*C[X,F]` and the exact pullback

```text
F=u^2-2*u^4*a(u^-2)*c+u^6*c^2.
```

For `M>=3`, the proposed u-orders of `X,Y,F` are
`-2, 3-2M, 6-2M`. In the basis `X^r Y^epsilon F^j`, `epsilon=0,1`,
parity fixes epsilon at a given lowest order; distinct j have distinct
leading powers of c. Establishing no cancellation in every finite sum is
the first theorem. A chart-regular source polynomial outside the proposed
intersection falsifies it. This generalization is unreviewed.

**Closest controls and pivot.** At `M=2`, the reviewed intersection is the
larger contraction ring, not `C[F]`; at `M=1`, the B2 ring supplies mixed
functions and remains open. The leading coefficient must be nonzero, and
the degree regimes cannot be specialized across its vanishing. Preserve
literal source polynomials, chart membership and all other actual primes
under any source re-expression. Stop an extension if it uses a cover-only
coordinate change or assumes that the lowest-order coefficients cannot
cancel without proving their independence.

### 2. Finish the active nonzero-c2 support obstruction

**Exact target.** Exclude the full same-pair finite arrays in the selected
`[3,1],delta=1,c2!=0` profile, with all membership/Jacobian rows and
`deg_t(Q^h-P^k)=d(hk-h-k)+2`. This removes the remaining c2 stratum of this
selected profile, not the other W16 profiles or its actual-chart entrance.

**Closest control.** The author's d4,h2,k3 pair has complete membership,
the prescribed top coefficients and two bottom Jacobian rows, but its
first forbidden power coefficient is already
`[t^7](Q^2-P^3)=3*s^16*(21*s+2)`; its full power degree is 20, not 6.

**Checkpoint and pivot.** The `n=w+1` zero-support row has been derived.
Show it, or a later forced tail zero, incompatible with the same finite
arrays in the claimed family. Another prefix or another derivation of the
row does not remove this gap. Continue with the current author.

### 3. Finish the active resonant actual-line test

**Exact target.** In the resonant simple-root alternative, derive
injectivity of `t -> (P(a,t),Q(a,t))` from the complete restricted
power/Wronskian identity and same-pair equations, or derive another exact
contradiction. This removes the complement of the reviewed nonresonant
closure within the selected simple-root profile.

**Closest controls.** Line polynomials of the residual degrees
`h*N,k*N`, `N>=1`, can collide. A nonzero bottom Jacobian coefficient can
coexist with a nodal restriction. Neither is a full Keller pair, but both
refute the proposed weaker injectivity premises.

**Checkpoint and pivot.** Produce an exact condition excluding distinct
parameters with the same image from the entire restricted identity. If
only degrees or the constant coefficient row are used, the test has not
advanced. This is the current author's job, not a replacement line audit.

## Pure-q2 and visual limits

The [existing map](../q2-residual-map.png) and its
[grayscale version](../q2-residual-map-gray.png) retain their exact pure-beta
scope. The [updated interpretation](visual-report.md) adds the residual
control without recoloring any lattice point: top-two-row compatibility
does not turn a residual point into a Keller source. The quartic exclusion
concerns a different beta profile and must not be displayed as further
degree exclusions on that map.

A future pure-q2 continuation must use a new kappa-sensitive implication
beyond the top two rows and the already known B2 restrictions. Weighted
primitives, trace duality and ordinary norm/Fitting ledgers still supply no
new source producer. The fixed-carrier kappa criterion still needs an exact
certificate or counterexample, rather than another timeout or row-span
projection. Actual source coverage remains the criterion for relevance.

The earlier fixed-q2 freeze caveats remain: one scalar-control input was
absent from its base, and its queue hash was inconsistent. Its independent
review rederived the algebra without using the queue. These caveats are
retained as provenance, not silently repaired or used to enlarge scope.

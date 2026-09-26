# W16 strategy after the q2 family exclusion

25 September 2026. Non-authoritative assessment at
`117ed60745402fe6964669866bd2287c9da192d9`, plus the separately frozen results
and reviews below. No graph, queue, PLAN, or mathematical status is changed.

**The best new test is the higher-tail q2 source intersection.** Continue
the existing nonzero-`c2` and resonant simple-root work at their complete
source equations. The pure q2 degree theorem gives a real conditional
exclusion, but its residual intersection now appears to be the already
studied B2 problem. Do not create a second unrestricted B2 search under a
new chart name. Primitive/integrality work still needs a new source premise.

## Reviewed changes and remaining scope

The selected `[3,1]`, `delta=1` one-bottom-zero branch has an independent
**PASS WITH SCOPE** exclusion. The same source pair restricts to
`(0,beta*s+gamma)`, `beta!=0`, on the actual source line `t=0`.
Gwoździewicz's line theorem and literal chart membership give the
contradiction. This closes that stratum, without solving the remaining
nonzero-`c2` arrays or supplying the selected chart for an arbitrary source.

The simple-root line adapter also acquired a scoped independent pass during
this refresh. Its nonresonant alternative has actual source-line degrees
zero and one and is excluded. The resonant alternative remains open;
the line theorem has not been applied to it without an injectivity proof.

The fixed q2 exclusion and its reviewed family extension assume the exact
actual chart `X=w^2`, `c=w^3*Y+w^2`. Under the terminal source hypotheses,
every profile with `R>d`, or `R=d` and odd `d`, is excluded by all-row
membership. Here `R=deg rho`, `gcd(d,R)>=3`, and `2R<=3d`. This includes
every ratio pair `h,k` at `d=R=3`, not just `(2,3)`.

The source gap is explicit: scalar compatibility does not construct this
chart, and actual admission does not force its exact beta polynomial.
The reviewed beta packet places no upper bound on `deg beta`; higher
terms need not be removable. Other `(q,e)`, additional beta terms, `R<d`,
and the even diagonal are outside this exclusion. Residual arithmetic
profiles are not realized Keller sources.

The fixed-profile review records two freeze caveats. Its scalar-control
input was absent from base `107132bd`, although the workspace copy matched
the recorded hash. Its listed `docs/queue/w16.yaml` hash matched neither
that base nor the modified file; the reviewer used the base queue bytes.
The queue was not used in the algebra, which was independently rederived.
This refresh preserves those caveats and pins its own inputs directly;
it does not silently repair the earlier freeze or infer broader admission.

## Visual evidence and the bounded child

The existing proof, support, CAS, cluster, and grayscale-support PNGs were
actually opened. The [visual report](visual-report.md) distinguishes their
observations from mathematical conclusions. The real prior clue is the
absent generator variable `b0_0` together with the checked unit coefficient
in `gamma=2*b0_0+gamma0`: `F^m in I iff kappa^m in J`. Neither the support
pattern nor subsequent bounded searches decide kappa's nilpotence.
The CAS and cluster shapes provide no source exclusion.

The new [q2 residual map](q2-residual-map.png), its
[grayscale rendering](q2-residual-map-gray.png), [script](render_q2_residual.py),
and [exact table](q2-residual-table.csv) are retained. Both PNGs were visually
inspected. They show a genuine structural split: even-diagonal leading
weights use the entire root-multiplicity degree budget, whereas the leading
weight is nonpositive at `R<=d/2`. The latter says nothing about other
positive-weight parts. Gcd rays and the number of plotted cells supply no
source-coverage measure.

One bounded Luna child was announced and authorized. Its
[frozen adapter](q2-intersection-b2-bridge/result.md) proves at author level

```text
I = C[X,Y] intersect C[u,c] = C[Y,Z,B],
Z=XY^2,  B=X^2Y^2-X,  Y^2 B=Z(Z-1).
```

It preserves the proper source/cover field inclusion and supplies the
Poisson isomorphism to the old `a=1` B2 surface using
`(x,v,w)=(Y,1-Z,B)`. Fresh review is running; this is a scoped adapter,
not a promoted source exclusion. The old mixed-support restrictions and
exact-volume/affine-extension controls therefore identify the relevant
comparison, rather than a new unrestricted polynomial-pair problem.

## Next theorem-sized tests

### 1. Exclude the first unremovable even beta tail

**Exact claim to test, now assigned by the controller:** for every
`lambda!=0`, in the chart `beta=w^2+lambda*w^4`, the full source intersection
is

```text
I_lambda = C[F,FY,FY^2],  F=Y^2-lambda^2*X-2lambda.
```

If this holds, every intersection polynomial is constant on the actual
source parabola `F=0`. Hence any same-source pair in the intersection has
Jacobian divisible by `F`, excluding `kappa!=0` in every degree. Admission
of such a chart is a hypothesis, never a constructed source.

**Why distinct:** this tail passes the known `b_1=0`, interior-support and
stabilizer restrictions. Exponent 4 is outside the removable marked shear
exponents `3+2*Z_{>=0}`. The reviewed pure-profile theorem does not cover it.

**First decisive checkpoint:** write the same source ring in coordinates
`(Y,F)` and prove the exact membership criterion `Y^a F^j in I_lambda`
iff `a<=2j`, including the absence of cancellation in arbitrary sums.
The pullbacks are

```text
Y=u^-1*(-lambda-u^2+u^4*c),
F=u^2*(1-2lambda*c)-2u^4*c+u^6*c^2.
```

At a fixed lowest u-order, the proposed independence of the powers of
`1-2lambda*c` is the short theorem to check. A polynomial violating that
independence or lying outside the proposed ring falsifies the adapter.

**Closest control and pivot:** at `lambda=0` that leading coefficient is
constant, so the argument fails. The pure-chart B2 ring contains
`B=X^2Y^2-X`, whose restriction to `Y=0` is `-X`; it does not contract
that source line. Retain this control. Do not extend the tail theorem to
arbitrary beta until its exact source-coordinate and cancellation argument
has been proved there. This task remains unreviewed in this memo.

### 2. Continue the active nonzero-c2 arrays at full termination

**Exact claim:** in the selected `[3,1]`, `delta=1`, even-`d` profile with
`c2!=0`, prove that the same finite arrays cannot satisfy all membership
and Jacobian rows and
`deg_t(Q^h-P^k)=d(hk-h-k)+2` with `kappa!=0`.

**Closest control:** the existing author packet has complete source
membership and the required top coefficients at `d=4,h=2,k=3`, with the
first two bottom Jacobian rows, but its power difference has degree 20
instead of 6. Its updated packet locates the first forbidden coefficient
already at degree 7: `3*s^16*(21*s+2)`. It is not a full exact-J control
or a surviving source.

**Checkpoint and pivot:** the row `n=w+1` is now explicitly derived. Prove
that its forced zero, or another tail zero, is incompatible with the coupled
finite arrays in the claimed regime; writing down that row again is not the
test. Another compatible prefix does not answer it. This is the current
author's continuation, not a new worker.

### 3. Continue only the resonant simple-root source-fibre problem

**Exact claim:** use the full specialized power/Wronskian equations and
the remaining same-pair arrays to establish injectivity of the actual
line restriction `t -> (P(a,t),Q(a,t))`, or obtain another contradiction.
The residual line degrees are `h*N,k*N`, `N=d-n>=1`.

**Closest control:** polynomials of those degrees can collide at two
parameters; the nonzero bottom Jacobian row also permits nodal line
restrictions. Neither degrees nor that row establishes injectivity.
These are restricted controls, not full Keller pairs.

**Checkpoint and pivot:** reconstruct the entire restricted polynomial
identity and derive a condition excluding a collision `t1!=t2` from it.
If the argument uses only degrees or the constant Jacobian row, stop it;
those premises are already controlled. The reviewed nonresonant closure
does not justify repeating this argument without the new condition.

## Hold the remaining alternatives at their actual boundary

For the pure q2 even diagonal, put `C=B^m+Y+Y^2`, `m>=2`. The complete
membership pair `P=C^h,Q=C^k` has `d=R=2m`, the common terminal leading
form, mixed weight signs, and zero Jacobian. Such controls prevent
leading-weight rigidity or mixed support alone from serving as the missing
nonzero-J separator. A continuation must add a named kappa-sensitive
finite-support implication beyond the existing B2 exclusions.

Weighted primitives, trace duality, and ordinary norm/Fitting ledgers still
provide no such source implication. The existing kappa certificate problem
can reopen on a traceable characteristic-zero ideal identity or exact
nonzero-kappa point; another timeout or selected row span is insufficient.
No queue refill, probability estimate, or accepted-result count is used in
this assessment.

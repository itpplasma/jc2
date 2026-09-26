# W16 strategy update after the two coefficient controls

25 September 2026. Base `117ed60745402fe6964669866bd2287c9da192d9`, with
separately frozen worktree evidence. **This is a strategy update, not queue
replenishment.** It supersedes the earlier same-line-injectivity and
first-support-cut recommendations. No shared state or allocation is changed.

The next mathematical work concerns finite termination in the resonant and
nonzero-c2 arrays. The first off-line coupling test and the general even-beta
review both completed during this update: the former gives a compatible
prefix; the latter accepts a conditional source exclusion. These results
concern different source implications; none establishes that an arbitrary
source has the chart used by its consumer.

## Reviewed results and current candidates

| Packet | Exact status and consequence | Remaining scope |
| --- | --- | --- |
| Quartic beta intersection and restriction-kernel correction | Reviewed exact intersection `I=C[F,FY,FY^2]`; correction has PASS. Restriction to the actual source curve `F=0` is constant, excluding a nonzero constant Jacobian. | Exact `q=2,e=1,beta=w^2+lambda*w^4`, `lambda!=0`, conditional on actual chart admission. |
| General even-beta theorem | Newly reviewed PASS WITH SCOPE: marked normalization, the three exact intersection regimes below, and conditional source-Jacobian exclusion. | Actual chart admission and the pure-beta B2 residual remain open. |
| Pure-q2 family, B2 adapter and residual control | Independently reviewed with scope. The specified degree regions are excluded; the residual ring is B2; all membership rows and the top two Jacobian rows coexist throughout the arithmetic residual. | Arbitrary mixed bracket-one pairs, later Jacobian rows, and actual chart admission remain open. |
| Resonant simple-root line no-go | Both scoped claims independently accepted: the same root-fibre restriction cannot be injective in a hypothetical solution; a stronger line-level control survives. | The full off-line R/J/H system remains open. |
| Resonant first off-line coupling | Newly reviewed PASS WITH SCOPE: exact J0/J1, C0/C1 and first support relation; a literal-I control passes that prefix. | The displayed extension fails later at `t^33` and `s^2*t^0`; no full solution or uniform obstruction. |
| Nonzero-c2 first support cut | Independently accepted finite control passes through `n=w+1` and all membership rows. | Later power/Jacobian rows fail; no full pair or uniform exclusion follows. |

The corrected quartic restriction is the homomorphism
`I -> C[X,Y]/(F)` with image `C` and kernel
`I intersect F*C[X,Y]=(F,FY,FY^2)I`, rather than `(F)I`. The separate
correction review is now complete. The original frozen packet remains
unaltered.

## Reviewed even-beta reduction

The reviewed quartic result remains the basis for this direction. The newly
reviewed packet removes odd beta tails by the marked source action and
normalizes the nonzero quadratic coefficient, giving

```text
beta=w^2*a(w^2),  a(0)=1,  m=deg(a)>=1,
H(X)=(a(X)^2-1)/X,  F=Y^2-H(X),
m=1: I=C[F,FY,FY^2];  m=2: I=C[F];  m>=3: I=C.
```

**Source gap removed within its scope:** every non-removable higher even
tail in an already admitted q2,e1 chart is excluded in every source degree.
Only the pure-beta marked orbit remains within that q,e class. It does not
force q2,e1 admission or exclude that B2 residual.

**Differentiating information:** the review checks the marked polynomial
source change, Jacobian scaling, proper source/cover field inclusion and
unique basis `C[X,Y]=C[X,F] direct_sum Y*C[X,F]`. For `m>=2`, tied terms
have independent powers of c, and parity separates the odd part. The
`m=1` consequence uses restriction in the source ring, as the corrected
quartic result does. This is a full intersection calculation, so it is not
limited to a finite prefix of membership or Jacobian rows.

**Closest controls:** the pure orbit `m=0` has the larger B2 intersection
and is not excluded. Vanishing of the top tail coefficient changes the
degree regime, so no argument may specialize across it without rechecking
the intersection. The q2 residual control also prevents replacing the
complete calculation with leading membership and two Jacobian rows.

**Pivot condition:** this completes the bounded higher-even-beta test.
Further q2 work must supply an implication about arbitrary mixed bracket-one
pairs in the remaining pure-beta B2 ring, or a source producer for the
selected chart. Both are existing source gaps. The exact B2 adapter prevents
counting the same open consumer twice; no new assignment is made here.

## 1. Move the resonant target past the first off-line coupling

**Reviewed tactical change:** on the same actual source line `s=a`, the
resonant degrees are `h*N,k*N`, with coprime `h,k>=2` and `N>=1`.
Neither divides the other. An injective restriction would make the Keller
map an automorphism by the line theorem, while the embedding-line degree
theorem would require divisibility. Thus a hypothetical resonant solution
has a noninjective restriction on this line. The previous proposal to
consume this branch by proving same-line injectivity is withdrawn.

**The previously pending Luna test is now reviewed.** It couples the
transverse Jacobian derivative to the global power coefficients on the same
source arrays. Put `x=s-a`, `P=p+x*r+x^2*U+...`,
`Q=q+x*v+x^2*V+...`, and `W=Q^h-lambda*P^k=sum x^i*Wi`. Its exact
relations include

```text
J0: r*q' - p'*v = kappa,
J1: 2*U*q' - 2*p'*V + r*v' - r'*v = 0,
C0: r*W0' - p'*W1 = h*kappa*q^(h-1),
C1: 2*U*W0' + r*W1' - r'*W1 - 2*p'*W2
      = h*kappa*(h-1)*q^(h-2)*v.
```

The ODE also forces `[t^w]W1=0`; it does not supply every support equation.
These are exact same-pair identities, and C1 alone is not a new obstruction.

**Closest control:** at `d=6,h=2,k=3,N=2,w=8`, the strengthened control
has the same line collision, `deg(W0)=7`, `deg(W1)=5`, J0/J1, C0 and all
literal membership rows. Its extension satisfies the identities through
that prefix, then fails globally:

```text
[t^33](Q^2-P^3)=-193599756288*s^18/18420660721 != 0,
[s^2*t^0](J-1)=-70424856/6974881 != 0.
```

The `t^36,t^35,t^34` power coefficients and the entire normal orders
`s^0,s^1` of `J-1` vanish. Thus the first off-line coupling does not close
the branch. This supersedes the weaker original control's `t^28` and
`s*t^0` failures as the nearest control for future claims.

**Exact target and source gap:** exclude finite completion of the complete
R/J/H arrays in the selected resonant simple-root branch, retaining the
source degrees and leading coefficients. This would remove the resonant
stratum within its actual chart; it would not establish chart admission.

**First checkpoint and pivot:** couple the remaining normal derivatives
and forbidden global power coefficients with the finite coefficient bounds,
allowing every still-free coefficient. A valid obstruction must rule out
all such completions and survive the reviewed prefix. Showing that this
chosen extension fails at `t^33` or normal order two does not suffice. If the
next proposed relation follows formally from J and W or admits free repairs,
record that precise limit; another compatible prefix does not exclude a
source. The completed first-coupling test should not be assigned again.

## 2. Move the c2 target beyond the first zero-support row

The new `d=4,h=2,k=3,w=6` control has the required source leading forms,
all literal H rows for P,Q, and every ordinary power/Jacobian recurrence
through `n=7=w+1`. In particular,

```text
g_7=0,  J[t^0..t^6]=1,0,...,0.
```

It then fails at

```text
g_8=[t^8](Q^2-P^3)=2*V-3*s^2*rho^2 !=0,
J[t^7]!=0.
```

The degree mismatch `deg(V)=12` versus `deg(3*s^2*rho^2)=18` certifies
this control's failure. It does not prove that every allowed array fails
there. Membership of W is checked at its actual degree, not by pretending
that the required power support has already been obtained.

**Exact target and source gap:** prove that the complete later coupled
power/Jacobian tail cannot terminate with the prescribed finite arrays in
the selected `[3,1],delta=1,c2!=0` family. This would remove that remaining
stratum, not other profiles or its chart-admission obligation.

**Checkpoint and closest control:** any proposed uniform obstruction must
survive the new first-cut control and use information beyond its satisfied
rows. The next power and Jacobian failures must be considered together with
the remaining coefficient freedom and final support bounds. Neither the
first cut nor an isolated failure of this example is the desired theorem.
If later corrections remain possible, a new finite prefix is a control;
the required output remains a finite-termination obstruction or a precise
mechanism no-go. This is a tactical direction for existing work.

## Scope and visual continuity

The previously inspected pure-q2 degree map and its source/table remain
unchanged. Its lattice cannot represent the new q1 coefficient controls
or additional beta profiles, and its residual markers do not assert source
existence. No additional plot or degree scan is justified by these reviews.

The fixed-q2 freeze caveats remain recorded in the preceding strategy
packets. Ordinary primitive, trace-dual and norm/Fitting identities still
supply no missing source producer. This update creates no jobs, changes no
prior, launches no agents, and promotes no theorem.

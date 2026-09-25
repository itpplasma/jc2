# Vertical-fibre exact-J degree cut and residual prefix control

25 September 2026. This packet gives one exact-J obstruction for the branch
where the vanishing output has power exponent two and the other exponent is
three. It also records the smallest next coprime case in the `h=2` branch as
a finite-prefix control. The latter satisfies all literal membership rows and
the first three Jacobian and power rows, then fails at the next Taylor row. No full
nonzero-J power/Jacobian system is solved.

## Scope and frozen inputs

Work conditionally in the reviewed selected carrier
`I=C[t,st,s^2*t,s^3*t+s]`, with one unchanged pair `P,Q in I`,
`J_(s,t)(P,Q)=kappa!=0`, degrees `p=d*h`, `q=d*k`, and leading
coefficients `alpha*rho^h`, `beta*rho^k`. At a root `a` of `rho`, retain
the reviewed one-output-zero fibre theorem: exactly one output vanishes
identically; the other is `c*t+e`, `c!=0`, and the normal derivative of
the vanishing output is `kappa/c` with the orientation sign. No source
admission or chart transfer is used.

The all-order Taylor recurrence, finite termination bounds, and literal
membership equations are taken from the independently reviewed
`vertical-taylor-chain` packet. The exact reviewed inputs and hostile prefix
controls are hash-pinned in `freeze.json`.

## Exact-J degree obstruction

First suppose `P(a,t)=0`, put `x=s-a`, and write

```text
P=sum U_i(t)*x^i,  Q=sum V_i(t)*x^i,  U_0=0,  V_0=c*t+e.
```

Assume `h*m=2`, where `m=ord_a(rho)`. Then `h=2,m=1`. Let
`rho(a+x)=r_1*x+O(x^2)`, `r_1!=0`. The reviewed first recurrence rows give

```text
U_1=kappa/c,
U_2=-kappa*V_1'/(2*c^2).
```

The leading-form row `[t^p]U_2=alpha*r_1^2` therefore forces

```text
[t^(p+1)]V_1 = -2*c^2*alpha*r_1^2/(kappa*(p+1)) != 0.
```

Polynomial termination gives `deg_t(U_2)<=p`, so `deg_t(V_1)=p+1`.
Write its leading term as `A*t^(p+1)`. The next exact recurrence row is

```text
U_3=-kappa*V_2'/(3*c^2)
     +kappa*((V_1')^2-V_1*V_1''/2)/(3*c^3).
```

The quadratic term has nonzero coefficient
`kappa*A^2*(p+1)*(p+2)/(6*c^3)` at `t^(2p)`. Since `Q` is a polynomial
of `t`-degree `q`, `deg_t(V_2')<=q-1`. If `q<=2p`, this derivative cannot
cancel that term. But `P` has `t`-degree `p`, so termination requires
`deg_t(U_3)<=p`; contradiction.

For the other orientation, order the pair as `(Q,P)`, whose Jacobian is
`-kappa`. If `Q(a,t)=0`, `k*m=2`, and `p<=2q`, the identical argument
with the roles exchanged gives a contradiction. Thus, for the fixed profile
`(h,k)=(2,3)` with `m=1`, this argument excludes the `P`-zero branch:
`q=3d<=4d=2p`. For the fixed swapped profile `(h,k)=(3,2)` with `m=1`,
it excludes the `Q`-zero branch: `p=3d<=4d=2q`. These are profile-specific
orientation conclusions; this argument does not exclude both zero-output
orientations within either fixed profile. Each stated branch is excluded for
every residual `d>=3`.

This obstruction uses exact `J`, the leading coefficient, and polynomial
termination. Membership and power rows are not needed for these branches,
so imposing every such row cannot restore them. It does not cover other
exponents, multiplicities, or the opposite fibre orientation when the
vanishing output has exponent greater than two.

## Smallest residual prefix control

Take

```text
d=3, h=2, k=5, p=6, q=15,
rho=s^3-1, a=1, m=1, w=15, alpha=beta=c=kappa=1.
```

Here `G=gcd(d,deg(rho))=3`; with `L=h*k-h-k=3`, the residual parameter is
`epsilon=w-d*L-1=5`, and `d | m*(epsilon+1)` with
`m*(epsilon+1)=2d`. Thus the profile meets the reviewed multiplicity
arithmetic. Set `x=s-1` and define

```text
P=s-1
  +t^2*(-4+15*s-20*s^2+10*s^3-s^5)
  +t^6*(s^3-1)^2,

Q=t
  +(t^7/7)*(-36+90*s-54*s^2)
  +(1296/91)*(s-1)^2*t^13
  +t^15*(s^3-1)^5.
```

These are finite polynomials of the prescribed `t`-degrees and have the exact
leading coefficients `rho^2` and `rho^5`. Direct expansion gives

```text
P(1,t)=0,         Q(1,t)=t,
P_s(1,t)=1,        Q_s(1,t)=-(18/7)*t^7,
U_1=1, U_2=9*t^6, U_3=18*t^6,
V_0=t, V_1=-(18/7)*t^7,
V_2=(1296/91)*t^13-(54/7)*t^7.
```

The full literal membership check evaluates every reviewed `H_j` row:
seven rows for `P`, sixteen for `Q`, and twenty-nine for the actual
`W=Q^2-P^5` (whose degree is 28). All are polynomials in `u`.

The Jacobian Taylor rows at `x^0,x^1,x^2` are exactly `1,0,0`. The power
rows through `x^2` are

```text
W_0=t^2,
W_1=-(36/7)*t^8,
W_2=(22356/637)*t^14-(108/7)*t^8.
```

Each has `t`-degree at most the proposed cap `w=15`. The first later Taylor
row already fails that cap:

```text
deg_t(W_3)=20,       [x^3*t^20]W=-46656/637.
```

The same polynomial extension also fails the next Jacobian row:

```text
[x^3]J(P,Q)
 = (4*t^2/91)*(40824*t^16-18954*t^10+1365*t^4-455) != 0.
```

Globally `deg_t(Q^2-P^5)=28`, so this is not a solution of the required
power system with `w=15`. Swapping `P,Q` gives the corresponding
`Q`-zero prefix for `(h,k)=(5,2)` and Jacobian `-1`; membership and the
same first-row checks are preserved.

This is a finite-prefix falsifier only: it shows that leading multiplicity,
all literal membership rows, polynomial termination, and the first three
Jacobian/power rows do not force an obstruction in the next residual ratio.
It does not show that the full array survives.

## First missing implication and boundary

For the remaining profiles, the missing step is a same-array implication
from the higher exact-J rows, all power-support coefficients, polynomial
termination, and every literal membership row to either incompatibility or
a complete compatible array. The degree obstruction above settles only the
stated exponent-two branches. The exact prefix control fails at its next
row and is not evidence of full-system existence.

No chart admission, source-side integrality, W16 exclusion, or JC2 conclusion
is claimed. No proof graph, lane queue, plan, or shared status was changed.

## Amendment (25 September 2026)

The orientation conclusion above is narrowed to the fixed-profile statements:
`(h,k)=(2,3)` excludes the `P`-zero branch; the swapped `(3,2)` profile
excludes the `Q`-zero branch. This is a scope-only correction from independent
review; no equations, calculations, or example data changed.

## Verification

Run:

```text
python3 research/jobs/W16/vertical-fibre-exact-jacobian-20260925/verify_exact_prefix.py
```

The exact SymPy verifier expands the displayed polynomials, every literal
membership row, the Jacobian and power Taylor rows, the first failures, and
the swapped orientation. It is a reproducibility check for the stated
finite claims, not a full-system solver.

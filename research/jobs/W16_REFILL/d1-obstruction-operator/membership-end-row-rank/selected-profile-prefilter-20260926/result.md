# Source-degree prefilter repair for the selected delta-one profile

This is a W16_INTEGRALITY repair adapter for the frozen ten-row assembly
`W16_BRIDGES/delta-one-closure-bridges/selected-profile-exhaustion/result.md`.
The candidate result SHA-256 is
`ed4629c24cec5bc93caeb3e3cbfe85c435649d36555fb69193b5bf0c26df41e2`; its
original base is `da0d187541b33bd1bb76cbef7d55369e29ca22f3` and its
standalone worktree patch SHA-256 is
`d47127e0e089e01ad6a16131950429e1b5021d2961240c8228f64c0a27dfba54`.
The frozen W16_BRIDGES candidate is not modified here.

## Revised statement

Assume one unchanged actual source pair `P,Q in C[s,t]` with
`J_(s,t)(P,Q)=kappa in C*`, in the selected `q_chart=1,n=3,beta=s,
delta=1` carrier

```text
I=C[s,t] intersect C[u,chi],  u=1/s,  chi=s^3*t+s,
P,Q in I,
p=deg_t(P)=d*h, q=deg_t(Q)=d*k,
gcd(h,k)=1, h,k>=2,
lc_t(P)=alpha*r(s)^h, lc_t(Q)=beta*r(s)^k,
alpha,beta in C*, r in C[s] nonzero.
```

Under exactly this literal same-source q=1 frame and common-leading-form
profile, the independently reviewed `W16_MOSKOWICZ_SOURCE_DEGREE_FILTER`
excludes `d=1` and `d=2` for every ODE row. Therefore every remaining
hypothetical ten-row profile has `d>=3`, where the row receipts cited by the
frozen assembly are applied only at their stated scopes. With this prefilter
explicit, the row-by-row exclusion is conditional on the existing ODE and
row-review inputs. This remains a theorem only for the selected actual chart;
it proves no universal chart admission.

## Proof of the d=1,2 prefilter

Write `R=deg_s(r)` and `G=gcd(d,R)`, with `gcd(d,0)=d`, as in the audited
source-degree filter. For `R>0`, set the leading-coefficient data in
Moskowicz's notation to

```text
u=deg_s(lc_t(P))=h*R,       v=deg_s(lc_t(Q))=k*R,
A=gcd(p,u)=h*G,             C=gcd(q,v)=k*G.
```

For `d=1`, `G=gcd(1,R)=1`. For `d=2`, `G=gcd(2,R)` is either 1 or 2.
Thus in both cases `G in {1,2}` and

```text
u/A=v/C=R/G>0,   p/A=q/C=d/G,   gcd(A,C)=G in {1,2}.
```

These are the exact hypotheses of the audited Moskowicz Theorem 2.6
invocation: nonzero leading-coefficient degrees, both normalized degree
equalities, and `gcd(A,C) in {1,2}`. It makes `(P,Q)` an automorphism of
`C[s,t]`.

For `R=0`, `r` is a nonzero constant. Choose a prime `L` greater than the
`s`-degrees of every coefficient of `P` and `Q` as polynomials in `t`, and
precompose the source pair by the polynomial automorphism
`phi_L(s,t)=(s,t+s^L)`. The top terms have constant leading coefficients,
so

```text
deg(P o phi_L)=L*p=L*d*h,
deg(Q o phi_L)=L*q=L*d*k.
```

Indeed, every term from a lower `t`-coefficient has degree at most
`M+L*(p-1)<L*p` (or `M+L*(q-1)<L*q`), where `M<L` bounds all coefficient
`s`-degrees. Since `gcd(h,k)=1`, the gcd of the two total degrees is `L*d`:
it is a prime for `d=1` and twice a prime for `d=2`. The audited Moskowicz
Theorem 1.1 applies to the precomposed polynomial map, whose Jacobian remains
the same nonzero constant. Hence `(P,Q)` itself is an automorphism, because
`phi_L` is an automorphism. This source precomposition is only a theorem
invocation; it is not asserted to preserve the chart ring.

In either case automorphy contradicts the original actual chart membership:
it would give `s in C[P,Q] subset I subset C[u,chi]`, but `s=1/u` has a pole
at `u=0` and is not a polynomial in `C[u,chi]`. Therefore no selected-profile
pair has `d=1` or `d=2`.

## Exact hypotheses and boundary

The source-degree filter used here is the reviewed q=1 case: literal source
polynomials in one unchanged source frame; exact nonzero constant source
Jacobian; coprime terminal exponents `h,k`; common leading coefficients
`alpha*r^h,beta*r^k`; and actual admission to the q=1 chart so that
`C[P,Q] subset I` and the source coordinate with a chart-boundary pole is
not in `I`. The d=1,2 cases are covered by the `R>0` Theorem 2.6 argument
or the `R=0` source-shear/Theorem 1.1 argument above. No q>1 chart degree is
substituted for a source degree, and the source shear is not used to transfer
lower-row chart identities.

The underlying source-degree result and independent audit are
`research/jobs/W16/uniform-chart-exact-j/source-degree-terminal-adapter-20260925/result.md`
and `research/jobs/W16/moskowicz-w16-filter/review-independent-luna-low/review.md`.
The original candidate and its reviewed ten-row inputs remain conditional
on their own exact scopes. No queue, graph, theorem status, or shared rule is
changed by this repair packet.

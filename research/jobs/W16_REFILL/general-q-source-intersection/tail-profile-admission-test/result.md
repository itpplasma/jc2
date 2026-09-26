# All-prime tail admission test

Disposition: **SCOPED NO-GO / SOURCE IMPLICATION OPEN** (26 September 2026).
The reviewed full source-map predicates and exact-J beta residue do not
currently prove that any actual missing prime lies in an already excluded
tail class. This is a gap in the available implication, not a construction
of a Keller pair with a surviving profile.

## Quantifiers and data retained

Fix one hypothetical plane Keller pair `P,Q` with nonzero constant source
Jacobian and its complete finite nonempty set `I` of actual missing primes.
For each `i in I`, use the actual chart in the common source frame and retain
its own `(q_i,e_i,n_i,beta_i)`, where `n_i=q_i+e_i`. The exact map is

```text
x_i=w_i^q_i,  y=w_i^(-n_i)(c_i-beta_i(w_i)),
A_i=P(x_i,y), B_i=Q(x_i,y) in C[u_i,c_i],
Jac_(u_i,c_i)(A_i,B_i)=-q_i*kappa*u_i^(e_i-1).
```

For every `i`, actual chart admission plus the exact-J residue gives
`b_(i,e_i)=0`, a nonempty interior support
`S_i={k:1<=k<n_i, b_(i,k)!=0}`, and, with
`g_i=gcd(q_i,{n_i-k:b_(i,k)!=0})`,
`gcd(g_i,e_i)=1` and `g_i=1 or e_i>=g_i+1`. These are universal
necessary conditions on the complete actual set. They do not select `q_i`,
`e_i`, or a tail for any member of `I`.

The full source membership predicates are also retained: for each output
`F=P,Q` and every row `0<=ell<=deg_y(F)`, its source polynomial
`H_(i,ell,F)` satisfies `deg_w(H)<=n_i*deg_y(F)`. The source-degree
terminal adapter further gives one common terminal source profile
`p=d*h, s=d*k`, `gcd(h,k)=1`, `h,k>=2`, leading coefficients
`alpha*rho^h,gamma*rho^k`, `G=gcd(d,deg_x(rho))>=3`, and for every actual
prime `q_i*deg_x(rho)<=n_i*d`. No cover field is identified with the source
field, and no q=1 lower-row consumer is applied to `q_i>1`.

## What the all-prime constraints do and do not force

The implication needed by an excluded-tail argument would have to establish
from the same `P,Q` and all their exact rows that

```text
exists i in I: (q_i,e_i,beta_i) belongs to a reviewed excluded class.
```

The cited results establish no such implication. In particular, the only
all-even-tail exclusion applies after an actual `q=2,e=1` chart is known and
after its normalized beta has a nonzero non-removable even tail. The pure
orbit `beta=w^2` is explicitly outside that theorem. Nothing in the residue,
stabilizer, or top-row source-degree bound selects `q=2,e=1` or makes its
even tail nonzero. More generally, no result here proves that the remaining
exact rows of an actual source force a beta-tail predicate in any `q,e`
stratum.

For clarity, the necessary local restrictions have surviving profile
patterns even if the complete set consists of one actual chart: for
`q=2,e=1,n=3`, `beta=w^2` has `b_e=0`, nonempty interior support, and `g=1`;
it is not in the excluded nonzero-even-tail class. For every `q>1,e>1`,
`beta=w` has `b_e=0`, interior support, and
`g=gcd(q,e-1)`, which is coprime to `e` and obeys `e>=g+1` when `g>1`.
These are witnesses to compatibility with the *necessary profile tests*
only. They are not asserted to satisfy all full source rows, nor are they
Keller realizations. The terminal top-row bound likewise cannot convert
these patterns into realizations or eliminate them; it is only the stated
inequality for an actual profile.

When `|I|>1`, all profiles share the same source outputs and terminal source
degrees, but their `H_(i,ell,F)` rows have different `q_i,e_i,beta_i`.
The current reviewed source adapter supplies those individual predicates
and their common top-row bound; it gives neither a simultaneous lower-row
elimination nor a theorem forcing one member of `I` into a tail class.
Thus taking the complete set of primes is essential in a future proof, but
does not close this implication with the available results.

## Exact remaining bridge

Prove either (a) a simultaneous theorem from the common polynomials `P,Q`,
all rows `H_(i,ell,F)`, and their exact Jacobian identities that forces at
least one actual `i` into a previously excluded profile, or (b) a source
consumer valid for every surviving `(q_i,e_i,beta_i)` profile. The proof
must include singleton `I`, preserve the original source and cover fields,
and may not infer source realizability from a profile witness. At present
the missing statement is precisely the all-prime lower-row/source-map
implication above; the available local exclusions remain conditional.

Evidence read: `proof_context.py job` for this capsule; the reviewed q>1
beta-residue result, actual-chart coverage partition, q>1 full source/chart
intersection criterion, q>1 terminal source-degree adapter, and q=2,e=1
all-even-tail exclusion named in the dispatched context. No computations
or profile scans were used.

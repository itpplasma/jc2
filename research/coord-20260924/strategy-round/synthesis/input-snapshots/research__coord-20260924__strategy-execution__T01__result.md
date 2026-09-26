# R4 `mu=11, r=5`: rational four-mark equations

24 September 2026. **MODE: DISCOVER/FALSIFY.** This reaches the exact
generic-fibre and marked-node equation system. It neither excludes the
rational branch nor constructs an original-plane survivor.

## Terminal claim and scope

The target is the reviewed S12 original-plane carrier: the same degree-eleven
mate `v` over `u`, complete support `D union D'`, and exactly the two actual
missing primes `E(3,2)` and `E'(2,1)`. Their normalizations and complete
residue maps are retained: on `E`, after the reviewed rescaling,
`(u,v)=(w^4,w^6)`; on `E'`,
`(u,v)=(U(z),V(z))` with `U,V in C[z]`, `deg U=5`, and
`C(U,V)=C(z)`. The two actual curves are disjoint in the full normalizer.
The rational branch has four polar sections, five nodes counted with
multiplicity across finite fibres, and a four-mark cross-ratio `lambda` of
degree 0, 1, or 2. The task is to decide whether these same-mate and both
residue-map conditions exclude every such `lambda`.

The pinned S12 proof, dependency map, checker, output, and log match their
`freeze.json` hashes; all listed dependency hashes also match. S12's separate
review is `INDEPENDENT-PASS-WITH-SCOPE` for the fork, five-node count, and
cross-ratio bound. It explicitly does not exclude or realize this branch.
The T01 strategy card assigns the missing step to a source-complete mate
normal form, including balanced-node fibres and base infinity.

## Five-node ledger and exact cross-ratio alternatives

Let `Sigma` be the multiset of the five finite node occurrences. S12 identifies
them exactly: one is the point `w=0` of `E`, over base value `u=0`; the other
four are the points `z=xi_j` of `E'`, where `xi_1,...,xi_4` are the four
distinct simple roots of `U'(z)`, over `u=U(xi_j)`. Values `U(xi_j)` may
coincide with one another or with zero. Thus the support of `Sigma` has at
most five values. There are no other finite nodes.

On the relative four-marked conic model, a finite fibre is balanced exactly
when `lambda(u)` is one of `0,1,infinity`. Every such finite preimage is
simple and consumes a node occurrence. Hence

```text
{c in A1 : lambda(c) in {0,1,infinity}} is contained in supp(Sigma).
```

This retains the distinction between node occurrences and node fibres: if
several `xi_j` have the same `U` value, the fibre can have several nodes but
at most one node survives as the balanced node of the stable four-marked
conic. Nodes not surviving that contraction are one-mark tails. The point
`w=0` must likewise be recorded either as the balanced node at `u=0` or as a
contracted tail; S12 supplies no passport choice.

Write `d=deg(lambda)` as a map `P1_u -> P1`. If `e_infinity(a)` is the local
degree over a boundary value `a in {0,1,infinity}` at base infinity (zero
unless `lambda(infinity)=a`), the number of finite balanced-node fibres is

```text
3d - sum_a e_infinity(a).
```

For constant `lambda`, this is zero and all five node occurrences are tails.
For degree one it is three if `lambda(infinity)` is outside the boundary
triple, and two if it is in the triple. For degree two, six finite balanced
fibres would exceed the five nodes, so `lambda(infinity)` must be a boundary
value. After permuting the four marks (the induced S3 permutes
`0,1,infinity`) so that this value is `infinity`, exactly two cases remain:

| degree | behavior over base infinity | finite balanced fibres |
|---|---|---:|
| 2 | local degree 1; `lambda(u)=a u+b+c/(u-d0)`, `a c != 0` | 5 |
| 2 | local degree 2; `lambda(u)=a u^2+b u+c`, `a != 0` | 4 |

In the first row, the five finite boundary preimages must be five distinct
members of `supp(Sigma)`, so the five node occurrences lie in distinct fibres
and each is balanced. The points split as one simple finite pole and two
simple roots each of `lambda=0` and `lambda=1`. In the second row, the four
simple roots of `lambda=0` and `lambda=1` are four distinct balanced-node
fibres; the fifth node occurrence is not counted by the stable conic node.
For degree one with `lambda(infinity)` a boundary value, relabel it to
`infinity`; then `lambda=a u+b`, `a != 0`, and the two finite balanced fibres
are the simple roots of `lambda=0,1`. If `lambda(infinity)` is not a boundary
value, `lambda` is a general degree-one Mobius function and has three finite
balanced fibres. Degree zero is a constant outside the boundary triple.

These are exact `lambda` and node-budget alternatives, not a census of the
five labelled nodes. In particular the degree-two alternatives force
distinct critical values of `U` in the first row, but do not by themselves
contradict a degree-five polynomial `U`.

## Same-mate equations on the original generic fibre

Put `K=C(u)`. The four polar sections are `K`-rational. Fix an ordering and
normalize three of them to `t=0,1,infinity`; the fourth is `t=lambda(u)`.
Changing the ordering applies one of the six S3 transforms to `lambda` and
permutes the pole labels. Retain every ordered positive tuple
`(m1,m2,m3,m4)` with sum 11 (120 labelled compositions); no pole assignment
is identified without a source symmetry.

Set

```text
L(u,t) = t^m1 (t-1)^m2 (t-lambda(u))^m3.
```

The same mate on the generic `P1_K` has the unique form
`v=N(u,t)/L(u,t)`, where `N in K[t]`, `deg_t N=11`, and
`gcd(N,L)=1`. Let

```text
W = (partial_t N)L - N(partial_t L)
M = t^(m1-1)(t-1)^(m2-1)(t-lambda)^(m3-1).
```

The exact divisor of `dv` on this fibre forces

```text
W = c(u) M A(u,t)^2 B(u,t),                 c(u) in K^*,
```

where `A,B in K[t]` are monic irreducibles of degrees 4 and 5. They are
separable, `Res_t(A,B) != 0`, and `Res_t(AB,L) != 0`. They are the minimal
polynomials of the two omitted generic points, not auxiliary critical
points. There are no further critical points. This equation is degree-exact:
`deg_t(W)=21-m4`, `deg_t(M)=8-m4`, and
`deg_t(A^2 B)=13`; this is an independent divisor check against the thirteen
finite critical zeros and the four pole orders.

Both complete residue maps must be embeddings into this very same `K(t)`.
There are rational functions `alpha(w) in C(w)` and `beta(z) in C(z)` such
that

```text
A(w^4, alpha(w)) = 0,       N(w^4,alpha(w)) = w^6 L(w^4,alpha(w)),
B(U(z), beta(z)) = 0,       N(U(z),beta(z)) = V(z) L(U(z),beta(z)).
```

Here `alpha` generates `C(w)` over `C(w^4)`, and `beta` generates `C(z)` over
`C(U(z))`; `U,V` are polynomials, `deg U=5`, and `C(U,V)=C(z)`. The actual
disjointness requirement is that the closures of these two embeddings are
disjoint curves in the full normalizer over `A1_u`; generic resultant
nonvanishing alone does not express that special-fibre condition.

The equations also give useful differential checks for the same mate. Write
`Psi=partial_u(N/L)`, with `t` held fixed. Along either critical residue
curve, `partial_t v=0`, so in the corresponding function fields

```text
Psi(w^4,alpha(w)) = (3/2) w^2,
Psi(U(z),beta(z)) = V'(z)/U'(z).
```

The reviewed immersion of the `D'` normalization gives `V'(xi_j) != 0`,
while `U'` has a simple zero at each `xi_j`. Thus the second restriction has
an exact simple pole at each of the four `E'` node points. These poles are
not removable: they are the fold degenerations of the `u`-fibration. Treating
`Psi` as regular across them would discard four required nodes.

## First gap and cheapest falsifier

The equations above are necessary and source-qualified at the level of the
two residue fields, but they are still equations over `C(u)` plus polynomial
data `U,V`. The cross-ratio bound controls only `lambda`; it supplies no
degree bound on the rational coefficients of `N,A,B`, or on the pole orders
of `alpha,beta` in the generic coordinate. At balanced-node fibres the
normalized coordinate can degenerate; at one-mark-tail fibres its contraction
can identify a residue point with a polar mark. Base infinity also contributes
orders to every rational coefficient. S12 gives no valuation table for these
quantities. The original-plane condition still to encode is that the open
surface obtained by removing the two actual disjoint omissions and four polar
sections is the original `A2`, with `du wedge dv` nowhere zero there.

So the exact missing theorem is a source-coordinate adapter that translates
this affine-plane/open-complement condition into finite valuation or
intersection constraints on `(N,A,B,alpha,beta,U,V)` at all five node
occurrences, every finite mark collision, and base infinity. Without it, a
resultant run after imposing coefficient-degree caps would not cover the
source carrier. The cheapest decisive falsifier of a proposed all-crossratio
exclusion is one exact solution of these same-mate equations for a labelled
pole tuple and one of the degree-two node patterns, together with the two
disjoint A1 embeddings and an actual `A2` complement certificate. A
generic-fibre solution alone falsifies only a generic-fibre shortcut.

## Frontier packet

**ESTABLISHED.** S12's reviewed source coverage: the exact `(g,k)=(0,4)`
branch; five node occurrences with the stated `E`/`E'` locations; `U` degree
five and four simple critical points; the cross-ratio degree bound; both
actual residue maps and their disjointness. The equations above follow from
the same mate's divisor and the generic four-mark normalization.

**FIRST GAP.** No reviewed theorem bounds or computes the global valuations
of the normalized fibre coordinate and mate coefficients across balanced
nodes, contracted one-mark tails, and base infinity, while retaining both
residue embeddings and proving the open complement is `A2`.

**CHECK / ORACLE.** Divisor-degree check: the five omitted points contribute
`2*4+1*5=13` zeros of `dv`; the four poles contribute
`sum(m_i+1)=15`, so `deg div(dv)=-2`. Node check: `deg U'=4` with four simple
roots plus the one rank-zero `E` point gives exactly five occurrences.
Cross-ratio check: sum the degrees of the three boundary fibres on `P1_u`
and subtract the local degree at base infinity; every remaining simple
preimage must consume one distinct balanced-node fibre. These checks are
independent of a coefficient elimination. No CAS or bounded search was run.

**FORBIDDEN INFERENCES.** A branch-cycle factorization is not either residue
embedding or an original-plane source. The reviewed R4 generic mate is only a
nearby hostile control: its second omission normalizes to a three-punctured
line, not `A1`, and it has three poles. Do not transfer its formula, the r=4
passport exclusions, or generic-fibre solvability to `r=5`. Do not treat
generic resultant nonvanishing as global disjointness, discard tail nodes,
or ignore the base-infinity fibre. A dimension-free conclusion would also
need a separate plane-specific hypothesis against the reviewed
three-dimensional control.

**CONDITIONAL SUFFIX.** If a source adapter supplies the missing global
valuation/intersection constraints, the equations give a finite first
stratification of `lambda` and balanced-node placement; the five-node ledger
and both residue congruences remain available for elimination.

**NON-CLAIMS.** No constant, linear, or quadratic cross-ratio is excluded;
no source-compatible survivor is constructed; no coefficient-degree cutoff,
passport census, or JC2 conclusion is proved.

**NEXT DISTINCT ACTION.** Derive the missing original-source valuation table
for `alpha,beta,N,A,B` on the five nodal fibres and over base infinity, with
the actual disjoint `A1` curves and polar sections retained. Start with the
degree-two/local-degree-one-at-infinity stratum: it is the only stratum that
uses all five node occurrences as balanced fibres, so any valid global
constraint there gives the cheapest sharp falsifier.

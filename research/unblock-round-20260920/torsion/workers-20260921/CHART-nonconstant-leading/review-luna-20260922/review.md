# Independent audit: CHART-nonconstant-leading

Reviewer: Luna, 22 September 2026.  Review artifact only; no author,
authoritative-status, PLAN, proof-graph, or route-ledger file was edited.

## Freeze

The requested candidate is frozen at commit `77a39a21` (the packet is
unchanged at the current checkout).  The reviewed packet blobs are:

```text
01-target-and-bridge.md  617e673c918398998bb5af99e3a25771df4629f2
02-result.md             7e71a761e0c53f55ca29530455136023c31d02b8
README.md               66f0fe0deaae910c33f14d3e8b8ec4d12f22a589
cascade_nonconstant.py  3ed1b854fa5c504a9401dc8713ce379527a7b8e0
check_reduction.py      46eb090ba39307f8f1c097a53e5e615a3119164e
receipt.txt             3d44fad39326c639be5a68a941c247fe1b4b4cab
```

The constant-leading dependency was checked at its recorded blobs: the
repaired CUBIC-cascade Theorem 2 is reviewed PASS at its monic, depressed,
coprime scope, including its separate `d=1` paragraph.  The packet-03 legal
target-shear lemma and the RL source handoff are used only at their recorded
scopes.  No unreviewed chart-production or source-coverage assertion is used.

## Verdict

**REPAIR.**  The valuation/face reduction is mathematically sound at the
intended positive-degree coprime scope, and after the literal repairs below it
does give the claimed reduction to the reviewed constant-leading theorem.
The frozen text has one quantifier-level defect in the `d=1` edge case and two
scope/identification sentences that need tightening before it can be promoted
as written.  These are local repairs, not a counterexample to the reduction.

## Reviewed scope

I audited:

1. the top-Jacobian leading-coefficient factorization;
2. Theorem 2, Steps 1--4, including rational weights, Laurent/Puiseux
   coefficient rings, the Euler/UFD argument, and the `[V^0]` contradiction;
3. Theorem 3's reduction, depression, and integrality transfer;
4. Lemma R as an auxiliary resultant criterion;
5. the positive-degree descent used in Corollary 4.2 and the literal RL source
   entrance in Corollary 4.1.

## Reconstruction and evidence

### 1. Leading coefficients

The coefficient of `Z^(d+N-1)` is

```text
d*a_d*b_N' - N*a_d'*b_N.
```

Since it vanishes, `(b_N^d/a_d^N)'=0`.  Unique factorization in `C[u]`
and `gcd(d,N)=1` therefore give
`a_d=alpha*h^d`, `b_N=beta*h^N`, with `h` monic and nonzero constants
`alpha,beta`.  This step has the right direction and does not assume that
lower coefficients are powers of `h`.

### 2. Theorem 2, transport and lowest face

Over `K=C(u)`, setting `V=hZ`,

```text
At=sum (a_i/h^i)V^i,   Bt=sum (b_k/h^k)V^k
```

is legitimate.  The chain rule gives exactly

```text
J_(Z,u)(A,B) = h J_(V,u)(At,Bt).
```

At a root `u_0` of `h`, let `t=u-u_0`.  If a lower normalized coefficient
has a pole, choose the largest positive slope

```text
mu=max((-v(a_i/h^i))/(d-i), (-v(b_k/h^k))/(N-k)).
```

The terms of minimum weight for `wt(t)=1`, `wt(V)=-mu` have weights `-d*mu`
and `-N*mu`, respectively, contain the nonzero top terms, and have zero
`V^0` coefficients because `a_0,b_0` are polynomials.  Differentiation cannot
lower a non-initial term to the initial Jacobian weight; hence the component
of weight `-(d+N-1)mu-1` in `J(At,Bt)` is precisely
`J(At_low,Bt_low)`.  This is the associated-graded calculation needed in
Step 2.  A common Puiseux denominator gives a Laurent polynomial UFD, so no
analytic convergence or unproved formal-to-algebraic step is being used.

If this face Jacobian were zero, the Euler derivation

```text
E=t*d/dt - mu*V*d/dV
```

and the two eigenvalue equations imply
`(Bt_low)^d=c*(At_low)^N`.  Coprimality forces
`At_low=alpha*H^d`, `Bt_low=beta'*H^N`.  Since `deg_V At_low=d` and its top
coefficient is a constant, `H` is monic of `V`-degree one.  Weighted
homogeneity gives `H=V+gamma_0*t^(-mu)` (or `gamma=0` when that exponent is
not in the Laurent extension).  The zero `V^0` coefficient forces
`gamma=0`, making both faces pure powers of `V`, contrary to the definition
of `mu`.

Finally, `rho/h` has no `V` dependence.  Its component at the same weight
must therefore equal the `V^0` coefficient of the face Jacobian.  That
coefficient is zero because both face constant coefficients are zero, and
the `t` derivative of a zero constant coefficient is zero.  This contradicts
the nonzero face Jacobian.  Thus all normalized coefficients have no finite
poles; since their numerators are polynomials, they lie in `C[u]`, proving
`h^i|a_i` and `h^k|b_k`.

This is the load-bearing argument. I found no invalid valuation, Euler, UFD,
or `[V^0]` implication after making the edge convention below explicit.

### 3. Theorem 3 and the source handoff

The divisibility gives polynomial `At,Bt` with constant `V`-leading
coefficients and

```text
J_(V,u)(At,Bt)=rho/h in C[u]\{0}.
```

After scaling the two generators and applying the polynomial shift in `V`
that depresses the monic first component, the reviewed constant-leading
theorem applies.  The shift is performed only after the leading coefficient
has become constant; it is therefore a genuine automorphism of `C[V,u]` and
does not pretend that the original nonconstant-leading chart admits a
polynomial depression.

There is a harmless but necessary categorical clarification in the frozen
text: `C[A,B]` inside `C[Z,u]` and `C[At,Bt]` inside `C[V,u]` are not literally
the same subset.  The injective map

```text
phi:C[V,u] -> C[Z,u],  V |-> hZ,  u |-> u
```

identifies the latter with the former and fixes `u`.  Apply `phi` to the
monic integrality equation (or state this identification explicitly).  This
legally transfers integrality back to the original chart ring and uses no
source or coordinate replacement.

### 4. Lemma R

Under `J != 0`, `A,B` are algebraically independent.  The formal resultant's
zero set is the union of the image hypersurface and the vertical fibers where
the two formal leading coefficients vanish.  With the common leading factor
`h`, these vertical components are among `h(T)=0`; the irreducible image
equation `m` therefore occurs with positive multiplicity.  The kernel of
`C[X,Y,T] -> C[A,B,u]` is the height-one prime `(m)`, and the hypersurface is
finite over `C[X,Y]` exactly when its primitive equation is `T`-monic.  The
leading coefficient of the resultant is constant exactly when that of `m` is
constant, since the vertical factors are monic in `T`.

This auxiliary lemma is not needed for the valuation proof or the integrality
transfer; it is consistent with the claimed checker use.  It should not be
used as a substitute for the explicit monic equation supplied by the
constant-leading theorem.

### 5. Descent and RL

When `N=md`, the leading identity gives `b_N/a_d^m=lambda`, so
`B-lambda*A^m` is an actual polynomial target shear, has the same Jacobian and
the same generated target ring, and has strictly smaller positive `Z`-degree.
The symmetric operation is the same.  The positive-degree process terminates
by the sum of the degrees.  For the `(3,N)` and `(N,3)` claims, a zero-degree
component after a shear is either directly covered by the low-degree RL/CI
case or is impossible for `d>=2` with nonzero `Z`-free Jacobian, as stated in
the packet.  No approximate root or separately constructed chart polynomial
is introduced.

The RL composition is source-faithful at its reviewed entrance: it consumes
actual `A=P∘theta`, `B=Q∘theta` in `C[c,u]`, `J=rho(u) != 0`, and the monic
integrality of `u` over `C[A,B]`.  Normality of the original source image then
contradicts `u^q=1/x`.  The abstract `V`-shift is internal to the proof of
integrality and is not claimed to be a source automorphism.

## First bad bridge and exact repairs

### A. Literal `d=1`/`N=1` edge convention (first bad bridge)

In frozen `02-result.md` Step 2, `mu_A` and `mu_B` are written as maxima over
`i<d` and `k<N`.  When `d=1` or `N=1`, one of these index sets is empty; if
there is no pole in the other component as well, the displayed maximum is
undefined.  The theorem quantifies over all `d,N>=1`, so this is a real
quantifier-level gap in the text even though the argument itself has the
obvious extension.

**Exact repair:** define

```text
mu_A := max({0} union {(-v(alpha_i))/(d-i): 0<=i<d, alpha_i != 0}),
mu_B := max({0} union {(-v(beta_k))/(N-k): 0<=k<N, beta_k != 0}),
```

and take `mu=max(mu_A,mu_B)`.  Under the contradiction hypothesis some pole
exists, so `mu>0`; the `0` convention only supplies the empty/no-pole case.
Then `crit_A` and `crit_B` are unchanged for the positive `mu`, and the face
argument works verbatim.  If `d=N=1`, no lower coefficient can have a pole,
so the contradiction hypothesis is already impossible.  Alternatively the
`d=1` and `N=1` cases can be split off explicitly, but the max convention is
cleaner.

### B. Ring identification

Replace “the subring `C[A,B]` equals `C[At,Bt]`” by “the substitution
`phi(V)=hZ` identifies `C[At,Bt]` with `C[A,B]` and fixes `u`.”  This removes
the only literal ambient-ring ambiguity in Theorem 3.

### C. Zero c-degree wording in Corollary 4.1

Theorem 3 assumes `d,N>=1`, while the corollary phrases “coprime c-degrees
`(deg_y P,deg_y Q)`” without saying that both are positive.  Either add
“positive” to that sentence, or add the one-line split: if one degree is zero,
coprimality forces the other to be one, and the reviewed RL low-degree case
already excludes it; if both are zero, the Jacobian is zero.  The positive
degree statement is exactly what Theorem 3 proves.

These are repairs to the statement/packaging, not changes to the face proof.

## Independent behavioral check

I replayed the packet oracle from the frozen source:

```text
python3 -B research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/check_reduction.py
```

It returned all 20 exact C1--C12 checks PASS.  This is only a bounded oracle,
not proof of the universal theorem.  I also independently checked the
composition identity and the `d=1` arbitrary-leading-coefficient edge in a
clean-room SymPy invocation: for `h=u+1`,
`A=(hZ)` and `B=2(hZ)^3+5(hZ)+u^2+7`, the Jacobian is `2u h`, the lower
positive coefficient is divisible by `h`, and the reduced pair has the direct
relation `u^2+7=B-2V^3-5V`.  These checks validate the edge bookkeeping only;
they do not certify the all-degree argument.

## Conditional suffix that survives

After Repairs A--C, the following composition is valid at the stated scope:

```text
Theorem 2 (coprime positive d,N, arbitrary polynomial h)
 -> polynomial constant-leading pair via V=hZ
 -> reviewed CUBIC-cascade Theorem 2
 -> u integral over C[A,B]
 -> reviewed RL contradiction for an actual W16 polynomial chart.
```

The legal target-shear descent then supplies the stated `(3,N)` and `(N,3)`
positive-degree extensions, with the zero-degree boundary handled separately.

## Non-claims

This review does not promote the packet, and it does not establish:

- any nondividing `gcd(d,N)>=2` result, constant or nonconstant leading;
- multiple-prime, singular-normalizer, or chart-production coverage;
- universal Route A coverage or unrestricted JC2;
- novelty of the reduction theorem;
- exhaustive cascade branching or any finite-degree numerical extrapolation.

## Reopening condition

Apply the three literal repairs above, freeze the revised blob, and run a
focused follow-up on the changed wording.  The central face argument need not
be re-audited unless the repair changes the definitions of the faces or the
scope of the CUBIC/RL handoff.

VERDICT: REPAIR
REVIEWED SCOPE: Theorem 2, Theorem 3, Lemma R, Corollaries 4.1--4.2 at the
positive coprime chart scope
FIRST BAD BRIDGE: undefined empty-index maximum in Theorem 2 Step 2 for
`d=1` or `N=1`
EVIDENCE: exact source reconstruction plus 20-check replay
REPLACEMENT ARGUMENT: max-with-zero convention and the three scope repairs
CONDITIONAL SUFFIX THAT SURVIVES: all positive coprime degrees and the legal
`(3,N)/(N,3)` descent, after the repairs
UNNECESSARY DEPENDENCIES: cascade computations are not needed for Theorem 2;
Lemma R is auxiliary, not an input to integrality
NON-CLAIMS: gcd>=2, source coverage, and JC2
REOPENING CONDITION: revised exact packet and focused follow-up review

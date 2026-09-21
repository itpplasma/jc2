# Independent Luna audit: SI Stein-trace identity

22 September 2026.  This is an independent review of the committed
`SI-stein-trace` worker packet.  I used the `proof-audit` protocol: freeze the
candidate, audit the maps in dependency order, and separate a valid
conditional suffix from any universal conclusion.  I did not edit the author
packet, `PLAN.md`, the proof graph, the route ledger, or a status/registry
file.  The only new files are in this directory.

## Freeze and review boundary

The exact candidate is

```text
research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/
```

The live committed base is

```text
HEAD:       92613dd3348570447f754c31dd2de2d402e4a108
author commit for this packet: 7cbe7697a2f846be8e9d934e33bba0eaa5c969d3
packet diff (author commit..HEAD): empty
```

Thus this review audits the committed candidate at `HEAD`, not the older
author-time SHA printed in `README.md` and `02-result.md`.  The packet file
SHA-256 values at the freeze are:

| file | SHA-256 |
|---|---|
| `README.md` | `e63f48a99c1bc68c3ae137898e38552cc997245e1fd3d985416ab515a00a2c8e` |
| `01-target-and-bridge.md` | `1c4ab401c858648f92a7bb5b7bf252415a36e7acd8142d83a438e20d9ca81d58` |
| `02-result.md` | `5e0ef805b7ea07cddc612a59cbea2533c8483b88253f41a6c3cf0a67eda69fae` |
| `chart_trace_identity.py` | `b7fccfccba61c529305ad0bb34cec3dd25a0aae1b30556c058db11c98dc2a87f` |
| `linking_framing_check.py` | `3e3ea7dc3dacc03b742e3927ad41f9503fce852cdfb33a1cb138f29d853ce19a` |
| `receipt.txt` | `9a3bc67e3f482c765ed23fa7ec07e4a48463d7db03670b02aa6821aa9b606dd5` |

The shared checkout has unrelated pre-existing edits in `scripts/README.md`,
`scripts/gate.py`, and untracked artifacts in other research directories;
none is part of this review freeze.  The candidate directory itself had no
worktree patch.

I read the candidate and its scripts/receipt, the complete one-prime
`rank-zero-source-ee44446a-astra` proof and `review-stein-trace-20260921`,
the complete two-prime `multi-prime-stein-e7d79aad-astra` proof and
`review-luna-multi-20260921`, the R1 chart-normal-form result and its
`PASS-WITH-SCOPE` review, the C/immersed-source-extension canonical-class
source and review, the marked-collar/source-cap inputs, and the live
workflow/target/plan instructions.  Useful content hashes are:

```text
one-prime proof/review:       703b90756dd90dfa... / 74680e4f0f5ecb89...
two-prime proof/review:       a17c1a14af30b446... / eb7bed45b31be02c...
chart result/review:          20d9249730f41111... / c183897f10964d04...
canonical-class source/review d74d8cf2be6751ae... / 4425574b50598d59...
literature registry:          51bafbbf29cf2d22...
```

The abbreviated values above are labels only; the packet hashes in the table
are the exact candidate freeze.

## Verdict

**VERDICT: REPAIR.**

**Reviewed scope.**  The chart calculation is valid for an actual smooth
one-prime Keller normalization with the reviewed source/cap contract: the
literal `X = A^2`, one reduced missing smooth prime `M`, the marked normal
collar and cap, a standard source core `W_X = B^4`, and the residue-one
one-prime hypotheses used by the reviewed trace packet.  The local chart
identity itself only uses the BGV chart and the tame different, but the trace
and Floer application use the full source/cap contract.  The independent
two-prime packet remains valid only at its own exact two-smooth-prime,
ordinary-coprime, residue-one scope; this review does not extend it.

**First bad bridge.**  In `02-result.md` §2.2, the assertion that the
polydisc face is justified by “the leading term `|t|^{2q}` dominating” is
false for the reviewed chart class, because the chart review allows arbitrary
degree `beta`.  The reviewed `(q,N_c,beta)=(2,3,w+w^4)` witness already has
`deg(beta)>N_c-1` (although its largest `y` exponent is still below `q`);
an allowed term such as `b_10 w^10` gives `y` exponent `10-3=7>q=2`, so the
highest radial exponent comes from `y`, not `x`.  The face/link claim is
repairable, but the printed reason is not universal.  Independently, §2.6 misstates the
primary Plamenevskaya input: Theorem 1 of the cited paper is the Legendrian
bound `tb(L)+|r(L)| <= 2 tau(K)-1`, not a directly stated transverse theorem.
The transverse inequality requires the standard positive transverse
push-off/Legendrian approximation adapter.  These are repairs, not a
refutation of the identity.

## 1. Reconstruction of the chart identity

Use the reviewed BGV chart on the cyclic cover, with the same complex
orientation as the marked source collar:

```text
x = u^(-q),
y = u^(N_c) (c - beta(1/u)),
M~_0 = {u=0},
beta(w) = sum b_k w^k,
N_c = q+e.
```

Here `c` is the complex coordinate along the selected smooth boundary line,
`u` is the positive complex normal coordinate, `q=-v_M(x)>=1`, and `e` is
the tame normal ramification/index.  The separatedness condition is
`gcd(q,{k-N_c:b_k!=0})=1`.  It is important that `beta` is allowed arbitrary
degree modulo the chart's actual coordinate-change relation; the earlier
`d<=N_c-1` truncation is not valid for `q>=2`.

The direct differential calculation is

```text
dx wedge dy = -q u^(N_c-q-1) du wedge dc.
```

For an actual Keller pair, the tame different gives order `e-1` along `M`,
so `N_c-q-1=e-1`.  The canonical-class input at the reviewed scope is
`K_Y=(e-1)[M]`, hence `c_1(TY)=-(e-1)[M]`.

Set `t=1/u`, fix `c=c_0`, and use the positive normal-circle orientation
transported from the marked disk.  The punctured disk has exterior
parametrization

```text
x=t^q,
Y(t)=c_0 t^(-N_c) - sum b_k t^(k-N_c).
```

On a sufficiently large polydisc face `|x|=R`, the `q` values
`Y(zeta^i t)`, `zeta=exp(2 pi i/q)`, form a separated closed braid.  Write
`M_ij` for the winding/exponent of the difference of the `i`- and `j`-strand
coordinates and

```text
w(beta_M) = sum_(j=1)^(q-1) M_0j.
```

The two terms in the push-off linking calculation have distinct geometric
origins:

* For the diagonal pairs, pushing from `c_0` to a second point `c_1` on the
  same boundary line gives `(c_0-c_1)t^(-N_c)`.  With the complex orientation
  and the marked normal-circle convention, all `q` diagonal pairs contribute
  `-N_c`.
* For the off-diagonal pairs, the winding of
  `Y(zeta^i t)-Y(zeta^j t)` is the braid crossing contribution.  Summing the
  ordered pairs and dividing by `q` gives `w(beta_M)`.

The resulting integer handle framing is therefore

```text
n = Sigma^2 = lk(K_cap,K'_cap) = -N_c+w(beta_M)=w(beta_M)-q-e.    (T1)
```

The class `Sigma` is the capped Seifert surface: a Seifert surface for
`K_cap` in the literal source `B^4`, joined to the normal handle core.  The
full marked normal disk meets `M` once, while the source Seifert surface is
disjoint from `M`.  Orient `Sigma` so that `[M].Sigma=+1`; this is the
primitive core--cocore generator, not merely a lattice vector.  Consequently

```text
|<c_1(TY),Sigma>| = e-1.
```

For the standard contact orientation on the complex-oriented source sphere,
the closed `q`-braid has

```text
sl(beta_M)=w(beta_M)-q.
```

Combining this with (T1) gives the claimed chart identity:

```text
n + |<c_1(TY),Sigma>| = w-q-1 = sl(beta_M)-1.                    (T2)
```

The sign is load-bearing.  It is fixed by the marked-collar convention in
the reviewed one-prime trace (`lambda=d_0-bh_0` is the positive source
meridian) and by the packet's Hopf calibration, not by choosing the sign of a
determinant after the calculation.  If this is promoted, the author should
state explicitly that the `u`-circle is the same positive normal circle as
the `z`-circle in the marked handle model; the inversion `t=1/u` then explains
the negative diagonal winding.

## 2. Repairing the polydisc/round-sphere step

The chart review expressly permits high-degree `beta`, including the
`(2,3,w+w^4)` witness.  Thus `|t|^{2q}` cannot be the general radial leading
term.  Let

```text
h = max({q} union {k-N_c : b_k != 0}).
```

After deleting zero terms, `||(t^q,Y(t))||^2` has positive leading term of
order `|t|^{2h}` (with the usual interpretation that `h=q` when all `y`
exponents are smaller).  Hence, for sufficiently large `R`, the radial
derivative is positive uniformly on the compact angular parameter circle.
The polydisc face can then be moved through large regular radial levels to a
round sphere.  Injectivity of radial projection on the face is elementary:
all points have the same `|x|`; two points on the same positive radial ray
would therefore have the same `x`, and separatedness then forces the same
`y`.  The holomorphic normal disk gives the positive transverse orientation.

This supplies the missing replacement for the printed “`|t|^{2q}`
dominates” sentence.  It preserves the braid, the complex orientation, and
the linking number.  The numerical packet controls (including the high-degree
`w+w^4` control) are consistent with this replacement but are not a proof of
the radial isotopy.

## 3. Transverse Bennequin input: exact source and exact repair

The cited primary paper is Plamenevskaya, *Bounds for the Thurston--Bennequin
number from Floer homology*, Algebr. Geom. Topol. 4 (2004),
[published PDF](https://msp.org/agt/2004/4-1/agt-v4-n1-p20-s.pdf).  At its
Theorem 1 (published p. 399), the directly stated bound is for a Legendrian
knot:

```text
tb(L)+|r(L)| <= 2 tau(K)-1.
```

The packet's transverse inequality is a valid standard consequence, but not
the exact primary theorem/corollary as cited.  Add the following adapter as
an explicit lemma, with a source for transverse Legendrian approximation:

1. Every oriented transverse knot `T` in the standard contact `S^3` is the
   positive transverse push-off of an oriented Legendrian knot `L`.
2. Under the standard convention, `sl(T)=tb(L)-r(L)`.
3. Therefore `sl(T)<=tb(L)+|r(L)|<=2 tau(T)-1`.

This gives, for the actual chart braid,

```text
n+|<c_1,Sigma>| = sl(beta_M)-1 <= 2 tau(K_cap)-2 < 2 tau(K_cap).  (T3)
```

The MPV17 trace inequality itself is a separate, correctly registered
primary input: it applies to the actual smooth integer trace with the
nonzero Stein Spin-c map and inherited Chern class, not merely to an outgoing
boundary determinant.  Thus the transverse adapter repairs the import and
does not alter the slack or the conclusion at the reviewed source scope.

## 4. Theorem S: what the contradiction actually says

The reviewed coprime one-prime packet supplies, at its exact H1--H2 and
actual-cap scope,

```text
n=1-AB,
e=2AB-A-B-1,
K_cap=T(A,-B),
tau(K_cap)=-(A-1)(B-1)/2=-g.
```

The chart identity would force

```text
sl(beta_M)=n+e=AB-A-B=2g-1,
```

whereas the repaired transverse bound for the negative torus knot gives
`sl(beta_M)<=2 tau(T(A,-B))-1=-2g-1`.  Hence the reviewed coprime
contradiction is an **end-vs-chart mismatch**: the source-end transfer
arithmetic forces data that no actual chart braid on the marked source can
have.  It is not an example where MPV fails on an actual chart trace.  The
one-prime exclusion remains valid with its reviewed hypotheses; the new
identity is a consistency check explaining the contradiction.

The identity is also not a re-proof of the independently reviewed two-prime
packet.  At multiple primes it supplies, at most, a per-prime diagonal
relation `Q_jj+|c_j|=sl(beta_{M,j})-1`; the two-prime result uses its full
matrix/adjunction and simultaneous source interfaces.

## 5. Special infinity, JSJ nontransfer, and Bridge B

For nonprimitive end degrees `(m'r,m's)`, the packet's Puiseux calculation
gives an iterated torus/cable end.  In the two-pair case

```text
K_inf=C_(m',a_2)(T(r,s)),
a_2=m's(r-1)+beta_2,
```

with two JSJ pieces when the second characteristic exponent is genuinely
independent (`gcd(m',beta_2)=1`; in general composite `m'` can give further
Puiseux behavior).  The exterior is then a graph manifold, not a one-piece
Seifert torus-knot exterior.  There is no global central regular fibre to
which the reviewed one-prime retained-deck transfer relation can be applied.
Consequently the loss of the single transfer relation, Seifert filling
determinant, and central-fibre degree argument is a valid **nontransfer**
statement.  It is not a proof that the special-infinity source is impossible.

The exact remaining Bridge B is the source-to-end adapter:

```text
actual S^3_n(K_cap) -> S^3,
branched along K_inf (an iterated torus/cable knot),
one missing component of index e and d=mu-e unbranched sheets,
compute n+e = sl(beta_M), then compare with sl<=2 tau(K_cap)-1.
```

No special-infinity calculation in the packet supplies that integer or its
branched-cover monodromy.  Alternatively, the polynomial chart system
`Pi=F o theta` with `Pi(c,0)` of the prescribed `(m'r,m's)` type remains an
open algebraic consumer.  The two-piece JSJ observation therefore supports
Bridge B as the first open implication; it does not retire the entire
special-infinity source frontier.

## 6. Scope correction and exact residual

The packet's sentence “Theorem T covers ALL smooth sphere-like affine
surfaces `Y=A^2 u M`” is broader than the reviewed proof application.  A
safe promoted statement is:

> For an actual smooth one-prime Keller normalization satisfying the reviewed
> residue-one marked source/cap hypotheses, the chart trace identity (T2)
> holds, and the repaired transverse adapter makes the MPV Stein-trace
> inequality automatic with slack at least two.

The following remain outside this review and outside the claimed retirement:

- special/nonprimitive infinity and Bridge B;
- singular normalizations, reducible boundary support, and more than two
  missing primes;
- higher residue degree unless a new cap/primitive-pairing adapter is supplied;
- any claim based only on an outgoing boundary or a numerical surgery
  determinant;
- the universal JC2 target.

The valid negative result is therefore narrow but useful: **the producer
“MPV Stein-trace failure on the chart side” is retired at the reviewed smooth
one-prime source scope.** It does not prove a special-infinity exclusion and
does not justify a universal route retirement without the Bridge B residual.

## Audit decision

```text
VERDICT: REPAIR
REVIEWED SCOPE: actual smooth one-prime Keller normalization with the
                reviewed residue-one marked source/cap contract
FIRST BAD BRIDGE: the §2.2 radial-isotopy justification using |t|^(2q);
                  the separate §2.6 citation also needs the Legendrian-to-
                  transverse adapter
EVIDENCE: exact chart differentiation, primitive core/cocore pairing,
          diagonal/off-diagonal linking decomposition, source orientation
          check, reviewed one-prime trace, and primary citation check
REPLACEMENT ARGUMENT: use the highest radial exponent h and large-radius
                       radial isotopy; state transverse approximation and
                       sl=tb-r explicitly
CONDITIONAL SUFFIX THAT SURVIVES: (T1)--(T3), Theorem-S end/chart mismatch,
                                  and the Bridge-B residual
UNNECESSARY DEPENDENCIES: no special-infinity Seifert transfer is needed for
                          the local identity; numerical controls do not
                          replace the isotopy or source cap
NON-CLAIMS: no universal special-infinity exclusion and no universal
            retirement of all Stein-trace routes
REOPENING CONDITION: a reviewed source-to-branch-cover adapter computing
                     n+e at the multi-piece end, or a complete polynomial
                     chart consumer for Pi(c,0) of special-infinity type
```

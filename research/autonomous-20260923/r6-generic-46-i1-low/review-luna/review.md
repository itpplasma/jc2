# Independent Luna proof audit: generic-infinity (4,6), I=1, e=5

**VERDICT: PASS WITH SCOPE.** The frozen argument excludes the stated actual
plane Keller source cell. I find no unsupported bridge in the source entrance,
the generic marked cable identification, either cable-cover alternative, or
the one-boundary embedding obstruction. This does not exclude other generic
end types or unrestricted JC2.

## Frozen input

The review target is `research/autonomous-20260923/r6-generic-46-i1-low/proof.md`
at base commit `bc70f47eb81bd924429686c7fdc4c50a576f1903`. Its SHA-256 is
`510a80940dd62c2ac0c287295aa26b08e79f08b9f07348736540480343270388`; the
candidate patch SHA-256 is
`d7fa98ca432a33cc50ca98b4ab739fb0204b4c2c5839b18618faf0d5c887e975`. Both
match `freeze.json`. I did not change the proof or authoritative project
state.

## Reviewed scope

An actual plane Keller source whose complete irreducible nonproper divisor is
birationally parametrized with degrees `(4,6)`, has generic infinity,
intrinsic finite excess `I=1`, a finite multibranch point, and one missing
normal index `e=5`. The source entrance fixes `mu=10`, residue degree one,
and one omitted five-cycle. The claim is this single cell, conditional only
on the separately reviewed source identities and the marked-cap contract
listed in `freeze.json`.

## Source entrance and actual cable

The cited Luna-reviewed source extension gives

```text
c=e-J=sum f_j >= 1,   mu-1=e+I J-L,   n_y=mu-b_y e-Delta_y.
```

For `I=1`, `J<=e-1` implies `mu<=2e`. A finite multibranch point cannot have
three branches. The unique multiplicity-two branch cannot meet another
branch: nonnegative source count would force equality `mu=2e`, `J=e-1`,
`c=1`, `L=0`, while the same point has positive defect `e-1`. Thus the
multibranch point is a pair of smooth branches, whose zero defect forces
`mu=2e`, `c=1`, and `L=0`. Since `c=sum f_j`, this is one residue-one missing
prime of index `e`; it is not inferred from a fibre point count. These are
exactly the source hypotheses required by the marked-cap consumer.

At infinity, genericity is
`2 p4 q5 - 3 p3 q6 != 0`. In `u=q^(-1/6)`, this makes the first odd term of
`u^4 p` have exponent `j=1`, with nonzero coefficient. The literal corner
therefore has `m=2`, `(r,s)=(2,3)`, and the two-pair criterion
`gcd(m,j)=1`. In the CAP-SI moving-tube argument, among the six roots of the
same `Q` coordinate, four have distinct nonzero constant-term separation;
the remaining nontrivial root `-1` separates at the nonzero linear term
`a1 u`. Hence the actual branch tube is embedded at radius smaller than
that separation. The endpoint model has cable
`C_(2,11)(T(2,3))`, since `a=mrs-j=11`. This uses the literal actual end and
does not apply the special-infinity cusp cutoff.

The marked cap keeps the original source boundary: it fills all retained
tubes and the one missing cap in the same compactification, yielding the
actual `S3`; the cap meridian is `lambda`, distinct from the normal meridian
`m_M`. The reviewed Bridge B formulas give

```text
c_inf=2*1*2 + 1*(11-1)=14,
B=ma-c_inf=22-14=8,
N_*=5/gcd(5,8)=5,  A_*=8,
h_*=8 m_M-5 lambda.
```

The cap filling consequently adds a Seifert cone of order eight. The source
boundary and peripheral slopes are the actual ones; the proof does not
replace them by a cycle-count passport.

## Exhaustion of cable lifts and preservation of the S3 filling

For the cable lift containing the omitted five-cycle, Bridge B gives
`D_*=5(1+k_*)`, `d_*=5k_*`, and

```text
1-2g_b-t-sum(1-1/alpha_i)=(k_*-1)/2,
t>=1,  alpha_i=2.
```

The degree bound `d_*<=5` leaves exactly `k_*=0` or `1`.

If `k_*=0`, the equation becomes
`2g_b+(t-1)+v/2=1/2`, forcing `g_b=0,t=1,v=1`. Filling the missing
boundary by the actual `lambda` leaves one outer boundary torus and adds
cone order eight to the existing order-two cone. This whole filled cable
piece is embedded in the completed source `S3`. Its first homology has
2-torsion, contradicting the one-boundary embedding fact below.

If `k_*=1`, then `d_*=5` and the equation forces `g_b=0,t=1,v=0`. The
distinguished lift accounts for all ten source sheets (`D_*=10=mu`), so
there is one connected lift of the splice torus and one connected,
unbranched degree-ten cover `Q` of the trefoil exterior with one boundary
torus. It sits unchanged inside the actual source `S3`; filling occurs on
the other side. No other cable component or splice boundary is discarded.

For a connected compact orientable 3-manifold with one torus boundary
embedded in `S3`, the boundary separates the sphere into two connected
pieces. Mayer--Vietoris gives an isomorphism
`H1(T2)=Z^2 -> H1(W) direct-sum H1(W')`, so both summands are torsion-free
and their ranks sum to two. The fundamental class map
`H3(S3)->H2(T2)` is an isomorphism, so `H2(W)=0`; with `chi(W)=0`, this gives
`b1(W)=1`. Thus `H1(W;Z)=Z`.

The Seifert homology calculation used on each piece is sound: for one
boundary, eliminate its boundary generator, leaving relations
`alpha_i q_i+beta_i h=0` with `gcd(alpha_i,beta_i)=1`. If two orders share
prime `p`, reduction modulo `p` kills `h` and leaves both corresponding
`q_i` independent, giving extra mod-`p` first homology beyond the rational
rank and therefore p-torsion.

## Trefoil-cover obstruction

In any transitive degree-ten action of the trefoil group
`<x,y | x^2=y^3>`, the central fibre `h=x^2=y^3` has uniform cycle length
`k|10`. The orbifold base cover has degree `d=10/k`, one boundary, and
Euler characteristic `-d/6`.

For `k=2` or `10`, the fibre permutation has respectively five or one
even-length cycles. A square of a permutation contains an even number of
cycles of any given even length, so it cannot equal `rho(h)=rho(x)^2`.
For `k=5`, the equation
`12g+3a2+4a3=8` has only `(g,a2,a3)=(0,0,2)`, giving two order-three
cones and 3-torsion in `H1(Q)`. For `k=1`,
`12g+3a2+4a3=16` has only `(0,0,4)`, `(0,4,1)`, and `(1,0,1)`; these give
3-torsion, 2-torsion, or `b1=3`, respectively. Every case contradicts
`H1(Q)=Z` for a one-boundary submanifold of `S3`.

## First bad bridge

None within the frozen scope.

## Conditional suffix and non-claims

The source identities, the literal two-pair marked cap, and Bridge B are
used at their stated independently reviewed scopes. Sections 2--4 also give
a valid conditional topological exclusion if the source-to-cap adapter is
later narrowed. The polynomial `(2,9)` control shows that the cusp cutoff
from special infinity cannot be imported at generic infinity; it is not a
Keller source and does not contradict this result. The three-dimensional
normalization control has no plane-curve cable or source `S3` interface, so
the argument makes no dimension-free inversion inference.

This does not cover `e>=6`, other degree pairs, `I>=2`, reducible support,
multiple missing primes, singular normalization, or unrestricted JC2.

**REOPENING CONDITION:** a concrete defect in the actual-source marked-cap
adapter or a source with one of the excluded cable-cover alternatives and
`H1=Z` would reopen this cell.

# Paired source-infinity intersection bound

**AUTHOR-LEVEL — genuine narrowing; independent Astra xhigh review required.**
Worker 6.6, consumer `ROW8C_GEOM_CONSUMPTION`.
Frozen starting HEAD: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The new object is the original source-plane closure of each polynomial factor,
intersected with generic curves approaching the two actual marked divisors.
It gives a simultaneous inequality involving factor degree, both marked
incidence weights, signed factor valuations, and an effective infinity
remainder. It strengthens the two separate sum-zero valuation identities.
For the reviewed m=9 quartic profile it excludes
`deg(Q²−P(P+1)²) <= 45`; it does not exclude unbounded degrees or any entire
m=7/m=9 carrier. A polynomial control below attains degree 46 with the exact
quartic restrictions and the seven local branch types.

## 1. Same-source statement, uniform in the target profile

Keep the original source coordinates and literal charts
\[
 t=xy,\quad A=x^3y^2,\quad D_i=1+it+t^2w_i,\quad
 x=D_i/t^2,\quad y=t^3/D_i,\qquad i=0,1.
\]
These are the reviewed actual charts, not a replacement source. For any
nonzero source polynomial `f`, let `N=deg(f)` (ordinary total degree),
`v_i=ord_{M_i}(f)`, and let `W_i` be the total intersection of its strict
curve with the finite part of `M_i`. Count every analytic branch and its
multiplicity in `f`; thus
\[
 W_i=\sum_{\beta\text{ at finite }M_i}
       \operatorname{mult}_f(\beta)\operatorname{ord}_\beta(t).
\]
Equivalently, `W_i` is the degree in `w_i` of the nonzero initial coefficient
of `t^{-v_i} f(D_i/t²,t³/D_i)`. That coefficient is a polynomial: clearing
a common power of `D_i`, whose restriction at `t=0` is 1, proves this directly.
The `v_i` are signed; they are not the valuations `a_B=v_B(xy)`.

There exist explicitly defined nonnegative integers `E_0(f), E_1(f)` with
\[
\boxed{\begin{aligned}
 2N+v_0&=12W_0+11W_1+E_0(f),\\
 2N+v_1&=11W_0+12W_1+E_1(f).
\end{aligned}}\tag{1}
\]
Their definition includes every remaining branch of the source-plane curve
at `O=[1:0:0]`; none is discarded. This is not an assertion that other source
infinity points are absent. Those points do not meet the local test curve
at O and remain unrestricted by (1).

### Proof

For generic `c`, use the polynomial curve
\[
 C_{i,c}:\quad A-it-1-ct^2=0.
\]
Its germ at O is irreducible, with parametrization
\[
 V=1/x={t^2\over1+it+ct^2},\qquad
 U=y/x={t^5\over(1+it+ct^2)^2}.
\]
The leading exponents 2 and 5 are coprime. Its degree-five local equation is
\[
 U^2(1-cV)-iUV^3-V^5=0.
\]
Writing `f^h(1,U,V)=V^N f(1/V,U/V)`, substitution in the parametrization
shows that its local intersection with the full divisor of `f^h` is
`2N+v_i`; choose `c` away from the finitely many initial-coefficient roots
and from any common component.

For a branch β centered at a finite point of chart j, write
`m=ord_β(t)` and let `w_j` be its regular chart coordinate. On that branch,
\[
 A-it-1-ct^2=(j-i)t+(w_j-c)t^2.
\]
Also `ord_β(V)=2m`. Homogenization therefore gives intersection with the
local degree-five curve `C_{i,c}` equal to `12m` if `j=i`, and `11m` if
`j!=i`. In the first case take `c!=w_j(β)`; there are finitely many such
values. Symmetry and additivity of local intersection then give (1).
Precisely, `E_i(f)` is the sum of local intersections with `C_{i,c}` of all
branches of `f^h` at O whose centers are in neither finite marked chart,
with their multiplicities. These intersections are nonnegative and finite.
A common proper source resolution partitions all branches in this way.
This proves (1) for every degree, without a jet cutoff or a genus assumption.

## 2. Actual m=7 and m=9 consumption

Let `H_Γ` be a reduced equation of the same actual third target component,
`H=H_Γ(P,Q)`, and `D=deg H`. Preserve the actual Keller pair, all primes in
its finite normalizer, and both output equations. Since `Γ_3!=Γ_i`,
`v_i(H)=0`. The degree-one marked maps and the reviewed cross-intersection
identity give `W_i(H)=d_i`, the complete affine intersection degree of
`Γ_3` with `Γ_i`, including every normalization branch. Hence
\[
\boxed{2D\ge\max(12d_0+11d_1,\;11d_0+12d_1).}\tag{2}
\]
More precisely each difference is its corresponding `E_i(H)`, and
`E_1(H)-E_0(H)=d_0-d_1`. The theorem applies throughout the literal
m=7/m=9 distinct-image chart scope, including zero intersection degree.
It uses neither a residue-degree ceiling nor rationality of retained primes.

For the reviewed m=9 profile `H=G(P,Q)=Q²−P(P+1)²`, both `d_i=4`, so
\[
 D\ge46,\qquad E_0(H)=E_1(H)=2D-92.\tag{3}
\]
The double root contributes weight 2, not 1: each column has weight 4,
although there are three distinct roots in the first column and four in the
second. The six simple branches and the double-root cusp are all retained.
The point at source infinity is the original plane point O, not the smooth
normalizer chart; no chart delta invariant is used as a plane delta invariant.

For an irreducible retained factor `f_B` of H, retain all complementary
factors in `K_B=H/f_B`. Étaleness makes H squarefree. At a forced m=9 mark
b in chart i, the reviewed unique-branch lemma implies that the normalized
chart coefficient of `K_B` is a unit at b. Put `m_b=ord_b(t)` (1 or 2).
Since `v_i(K_B)=-v_i(f_B)`, (1) gives the additional exact bound
\[
\boxed{\operatorname{ord}_b K_B
 =m_b\bigl(2\deg f_B-12W_i(f_B)-11W_{1-i}(f_B)-E_i(f_B)\bigr).}\tag{4}
\]
In particular the right side with E omitted is an upper bound, not a lower
bound. A factor of degree below `(12W_i+11W_{1-i})/2` forces a cofactor
pole at every one of its marks in chart i. Negative factor valuations remain
allowed; no factorwise regularity assumption is introduced.

The reviewed cofactor identity `K_B dz=(z²+1)η_B`, with
`η_B=dx/(f_B)_y`, then gives `ord_b η_B=ord_b K_B+2` at every forced mark,
including the cusp. Equation (4) thus supplies actual polynomial-embedding
information to the marked part of that divisor. It does not bound its
remaining signed divisor, node fibers, other source infinity points, or the
full residual `T_iB`.

All missing primes and exceptional terms remain in their original full
normalizer ledgers. They are not additional irreducible factors in `C[x,y]`.
Equations (1)–(4) concern the complete source polynomial and its retained
factors; they do not replace the all-prime decomposition or identify an
arbitrary prime with a retained factor.

## 3. Exact oracles and sharp hostile controls

`timeout 120 python3 oracle.py` passes. An independent local-algebra oracle
computes quotient lengths 12 and 11 from the two pairs of homogeneous curve
equations; it rejects the deliberately mutated coefficient 10. The exact
multiplicity-two parametrization `t=z²,w=2+z³` gives contacts 24 and 22.
These calibrations support the proof; finite checks are not its universal step.

The published non-Keller polynomial pair from the reviewed signed-factor
packet has `H=−x²(A−1)R/16`, `deg H=102`, `deg R=95`. Exact re-expansion gives

| polynomial | degree | `(v_0,v_1)` | `(W_0,W_1)` | `(E_0,E_1)` |
|---|---:|---|---|---|
| x | 1 | (−2,−2) | (0,0) | (0,0) |
| A−1 | 5 | (2,1) | (1,0) | (0,0) |
| R | 95 | (2,3) | (3,4) | (112,112) |
| H | 102 | (0,0) | (4,4) | (112,112) |

Count x twice in H. The original control still has `J(P,Q)(0,0)=0` and
is not a Keller counterexample. Its negative valuations pass the new bound.

A sharper single-polynomial control attains (3). Put
\[
 C_0=A-1,\ C_1=A-t-1,\ L=\prod_{j=1}^6(x+j),
\]
\[
 H_*=-\frac72 L(C_0^2-xy^3)
 (C_0^2+\tfrac18t^4)
 (C_1^4+\tfrac{17}{8}t^4C_1^2+\tfrac87t^8).
\]
Its degree is 46 and both marked valuations are zero. Its restrictions are
exactly
\[
 -\tfrac7{16}w_0^2(8w_0^2+1),\qquad
 -\tfrac1{16}(56w_1^4+119w_1^2+64).
\]
On chart zero the first nonunit factor is
`t^4(w_0²−t³/D_0²)`, a single `(2,3)` cusp; the other six root germs are
simple and transverse. Thus the bound is sharp even with these seven local
branch types. This is only a source polynomial: no representation
`H_*=G(P,Q)` with the prescribed two outputs and exact J is supplied. It
cannot falsify a stronger theorem that uses those simultaneous hypotheses.

## 4. First gap, surviving suffix, and changed next action

The assigned scalar-ledger mechanism is dominated by the reviewed marked
cross-ledger and cross-factor ramification no-go: summing either again cannot
supply the missing upper bound. The new implication (1) instead couples both
columns through one original-plane polynomial and its remaining branches.
It excludes the degree-45-and-below m=9 subcase and gives the mixed cofactor
condition (4) for each actual same-factor block without determining the blocks.

**First gap:** exact global J has not supplied a further restriction on the
signed pair `v_0(f_B),v_1(f_B)`, the grouping, or the remaining branches E.
Neither D nor factor degrees have an available upper bound. A scalar degree
floor therefore does not close either m=7 or m=9.

**Surviving conditional suffix:** keep the reviewed full `δ_B d_i=3I_iB+T_iB`
ledgers, the all-prime degree formula, and the cofactor/adjunction divisor
identity with every node, conductor, exceptional and infinity term. For m=9
insert (4) only at the seven proved marks; no all-root triplicity elsewhere
or retained rationality follows.

**Strongest next discriminator:** use both complete P,Q arrays and exact J
on an actual factor block to constrain its two signed valuations/cofactor
orders. Test that proposed constraint against both rows of (1), not just
against their sum. Any resulting negative E is a contradiction. A strictly
stronger inequality derived only from polynomiality and these seven germs
must first survive H_*. This isolates precisely the joint-output/J input
absent from the sharp control, rather than requesting a global μ ceiling.

**Cross-profile transfer:** (1) and (2) transfer unchanged to every actual
third curve in the same m=7/m=9 literal charts, using its own complete d_i.
Only (3)–(4) use the quartic m=9 and unique-root-branch/cofactor adapters.
No d=0, historical-gate, arbitrary-chart, or unrestricted JC2 transfer.

Exact input/result hashes and the reproducible addition-patch digest are in
`freeze.json`. No shared state, scripts, tests, commits, or pushes were changed.

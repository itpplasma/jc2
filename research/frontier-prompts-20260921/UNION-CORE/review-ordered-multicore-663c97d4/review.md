# Independent audit: ordered tied-infinity multicore

Date: 2026-09-21.

## Frozen input and scope

I audited the packet at commit `8f3094a606c4183f4eb13fb7deb2a18b49722d64`
(proof SHA-256
`c6c3c24258c391cfa460f1393b72743303caa29f0403eb4227400f630b32e36c`).
The packet consists of `proof.md`, `integration.md`, and `checkpoint.md` in
`research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/`.

The logical source inputs were checked at their recorded hashes:

* C/287, `0cdd83ccdd375743d361b5ec4d14ff4182b9513d`, with current SHA-256
  `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f`;
* C/288, `db6f86eafde5aef79f1e3ad05f3a415339578f3e`, with current SHA-256
  `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7`;
* C/31, C/126, C/201, and C/202, whose current hashes are respectively
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`,
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`,
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`, and
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

I reviewed the ordered finite-path generation theorem, its use of the exact
source ledger, and the stated affine/shear transport. I did not treat the
packet as a producer for arbitrary complex centre data or arbitrary complete
reducible divisors. I read `AGENTS.md`, the proof-audit instructions, the
current PLAN/workflow, and the current proof-graph records for the above
dependencies and for the H_C frontier.

## Verdict

**VERDICT: PASS-WITH-SCOPE.**

No invalid load-bearing bridge was found in the stated ordered family or in
the composition with C/287--288. The result is a genuine source-faithful
subgroup-generation theorem for the displayed family, not merely a labelled
puncture or permutation assertion. Its source contradiction is valid when
the displayed divisor is the complete reduced nonproper divisor of an actual
polynomial Keller map and the C/31, C/126, and C/201--202 hypotheses are
retained.

The verdict is scoped: it leaves the universal H_C producer open. The common
polynomial parts at infinity are deliberately tied, and the proof does not
deform that contact or realify arbitrary complex centres.

## Reconstruction in dependency order

### 1. Normalization and the finite event set

For

\[
 u=a_i+t^r,\qquad v=t^k(t^r+(1+k/r)a_i),
\]

elimination gives

\[
 v^r=(u-a_i)^k(u+(k/r)a_i)^r.
\]

Since \(\gcd(r,k)=1\), \(t^r=u-a_i\) and
\(t^k=v/(u+(k/r)a_i)\) recover \(t\) in the function field. Thus the
normalization is \(\mathbb A^1_t\), including \(a_i=0\), where the local
binomial is \(v^r=u^{r+k}\). The selected point \((a_i,0)\) is one analytic
branch and lies on no other component: for distinct nonnegative centres,
the other factors do not vanish at \(u=a_i\). For \(a_i>0\), the other
intrinsic point is the ordinary \(r\)-fold point at
\(u=-(k/r)a_i<0\); it is not the selected point.

The infinity expansion is also correct. With matched roots,

\[
 v_{i,\zeta}=\zeta^k u^{1+k/r}
 \left(1-\frac{(k/r)(1+k/r)a_i^2}{2u^2}+O(u^{-3})\right).
\]

The linear term cancels, so different components have the same
nonnegative polynomial part. This confirms that the earlier distinct-
polynomial-parts contact transport is unavailable; the present proof does
not use it.

On the positive real axis, the root radius is

\[
 A_i(u)=|u-a_i|^{k/r}(u+(k/r)a_i).
\]

The two derivative calculations in the packet have the required signs:

\[
 \partial_a\log A=-\frac{(k/r)(1+k/r)a}{(u-a)(u+(k/r)a)},
\]

and, for \(a_i<u<a_j\),

\[
 \partial_u\log(A_i/A_j)=
 (k/r)(a_j-a_i)\left(
 \frac1{(u-a_i)(a_j-u)}+
 \frac1{(u+(k/r)a_i)(u+(k/r)a_j)}\right)>0.
\]

Therefore same-side centres never collide. If \(k\) is odd, the positive
and negative root rays are disjoint. If \(k\) is even, a pair on opposite
sides of \(u\) has exactly one crossing, and it gives \(r\) transverse
ordinary nodes. At a fixed \(u\), two distinct pair crossings have
different radii: injectivity on each side prevents a triple point. Thus
simultaneous crossings at the same base value have disjoint fibre disks.
The only remaining positive-axis critical values are the centres themselves.

This is a complete event list for the chosen path; no positivity argument is
being applied to arbitrary complex centres.

### 2. Node transport is label-faithful, not pure-braid bookkeeping

The combs at a regular positive fibre are actual embedded cut trees from
the section point \((u,0)\) to all punctures. Radial motion between events
gives a literal homotopy of the whole comb. At a positive node, the two
punctures lie in one small fibre disk with one common exterior stem.

Let \(a,b\) denote the two local meridians with that common stem. For one
half-twist convention the transported pair is

\[
 (a,b)\longmapsto (aba^{-1},a),
\]

and for the inverse convention it is

\[
 (a,b)\longmapsto (b,b^{-1}ab).
\]

The local complement of a transverse node has the relation \([a,b]=1\),
and this relation remains true after inclusion into the full complement.
Modulo that relation both displayed pairs become \((b,a)\). The endpoint
spatial positions are exchanged, so this is exactly the meridian pair after
matching the travelling component labels. In particular, if the old
meridian of a component was in the acquired subgroup, its labelled meridian
after the node is the transported same element; no conjugation by an
unacquired component is left.

The common-stem condition is essential. It is supplied by the comb tree:
the trunk to the node disk is shared, and the two branches split only
inside that disk. Other stems can be kept outside the disk. For several
simultaneous nodes, the fibre disks are disjoint and the supported moves
are independent. This is an actual full-complement relation, not an
identification of puncture labels.

### 3. Collapse transport and the ordered induction

At a centre \(a_i>0\), choose a ball \(U_i\) around \(z_i=(a_i,0)\),
disjoint from the other components, and an inner fibre disk \(\Delta\) that
contains the whole component-\(i\) cluster but no other puncture. During a
small upper bypass of \(a_i\), the outer punctures are unbranched and can be
trivialized relative to the boundary of \(\Delta\). The component-\(i\)
rotation, including its fractional \(k/r\) winding (or \((r+k)/r\) at
the zero centre), stays inside \(\Delta\).

For an outer puncture, compare the transported comb stem with the new comb
stem. Their exterior portions agree; the two inner portions differ by a
loop

\[
 w\in\pi_1(\Delta\setminus\{\text{component-}i\text{ punctures}\}).
\]

After transport by the same bypass connector, this loop is in the image
\(K_i\) of the full local group \(\pi_1(U_i\setminus D)\). The new outer
meridian is therefore \(w m w^{-1}\), where \(m\) is the transported old
meridian. The component-\(i\) meridians themselves lie in \(K_i\). Hence
adjoining \(K_i\) preserves membership of every previously acquired
meridian. This is a specific relative inner-disk construction; it does not
assert that arbitrary pure-braid corrections belong to \(K_i\).

If \(a_1=0\), start at a sufficiently small positive regular fibre already
inside \(U_1\) and acquire \(K_1\) there. Otherwise start below the first
centre with no acquired group. Follow one positive-axis path, bypassing
each listed event. The connector \(\tau_i\) is the prefix of this single
section path at the \(i\)-th collapse. There is no independent
rewhiskering. Induction on the ordered events then puts every final-fibre
comb meridian in \(H=\langle K_1,\ldots,K_h\rangle\).

### 4. Full complement generation

The reduced union equation is

\[
 \prod_i\bigl(v^r-f_i(u)\bigr),
\]

monic in \(v\). Over the complement of its finite discriminant set, the
projection is a punctured-line bundle. A continuous global section is
obtained pointwise by taking the positive real function

\[
 v_*(u)>1+\sum_j|c_j(u)|
\]

for the nonleading coefficients \(c_j(u)\) of the monic polynomial. The
root bound keeps this section off the divisor. Fibre loops and section lifts
generate the bundle complement. Once the exceptional fibres are restored,
each base loop contracts through the global section. Since loops can be
perturbed off the finitely many exceptional vertical fibres, the regular
fibre group surjects onto \(\pi_1(\mathbb C^2\setminus D)\). The final
fibre meridians therefore prove

\[
 \langle K_1,\ldots,K_h\rangle=\pi_1(\mathbb C^2\setminus D).
\]

The projection puncture count \(hr\) is used only as the rank of a generic
vertical fibre. It is never identified with the original Keller field
degree \(\mu\).

### 5. Actual-source composition

Under the hypothesis that this \(D\) is the complete reduced nonproper
divisor of an actual Keller map, C/201--202 supplies the finite
normalization, open affine source, no-isolated-omission, connected
complement cover, and full SNC source boundary required by C/31 and C/126.
C/287--288 then gives, for a finite set \(S\) containing all finite
singular points and the selected points,

\[
 e_i=\mu-d_i>0,\qquad
 \Delta_y=\mu-\sum_i b_{(i,y)}e_i-n_y\ge0,
\]

and

\[
 \sum_i e_i+\sum_{y\in S}\Delta_y=\mu-1.
\]

At \(z_i\), exactly one analytic branch from component \(i\) is present,
and no other component is present. If \(A_i\) is the actual source-point
sheet set transported by the same prefix connector \(\tau_i\) as \(K_i\),
then C/31 gives pointwise fixation by \(K_i\) and

\[
 |\Omega\setminus A_i|=e_i+\Delta_{z_i}.
\]

Each component is selected exactly once, so there is no repeated-component
charge:

\[
 \sum_i|\Omega\setminus A_i|
 =\sum_i e_i+\sum_i\Delta_{z_i}\le\mu-1.
\]

The union bound gives \(\bigcap_iA_i\ne\varnothing\). Every \(K_i\) fixes
that common sheet. Since the \(K_i\) generate the actual complement group,
the transitive degree-\(\mu\) source action fixes a sheet. This contradicts
\(\mu>1\). Nodes used only as relations contribute no selected source set
and no extra defect term.

## Required controls

### Pure-braid control

Deleting the node relation would leave, for example,
\(aba^{-1}\), which need not lie in a subgroup containing \(a\) but not
\(b\). The proof uses the actual node relation and the component-label
dictionary, so this failure mode is excluded. I also replayed the existing
independent free-group/permutation control in
`C/check_asynchronous_cluster_core_20260921.py`; it passes the positive and
negative Artin identities and the pure-braid mutation. This replay is only a
control, not a topological certificate for this packet.

### Wrong-frame / independent-rewhiskering control

The exact abstract control is useful here. In \(F_4\), let

\[
 \theta=S_2S_3^{-2}S_2^{-1}
\]

be the pure braid used in the existing control, and map

\[
 (x_1,x_2,x_3,x_4)\mapsto((12),(12),(23),(13))\in S_3.
\]

The two local cluster images (\(\langle x_1,x_2\rangle\) and
\(\theta\langle x_3,x_4\rangle\)) each have image a single \(C_2\), while
the full image is \(S_3\) and is transitive. Thus colour partitions,
ramification data, or independently chosen whiskers do not imply
generation. The ordered proof avoids this control precisely by using one
section path, common node stems, and correction words proved to lie in the
newly acquired \(K_i\).

### Multibranch control

The intrinsic ordinary \(r\)-fold point at
\((- (k/r)a_i,0)\) for \(a_i>0\) is genuinely multibranch. It is on the
negative axis and is never selected as a collapse point. It is retained in
the complete divisor and in the C/287 finite singularity ledger. The
selected point \((a_i,0)\), including the \(k>1\) and zero-centre cases,
is one analytic branch. The proof never replaces the intrinsic \(r\)-fold
local group by the selected unibranch group, nor does it count transverse
slice punctures as additional analytic branches.

### Double-counting control

The source budget selects one point per component and counts each \(e_i\)
once. All other singular points occur once in the finite \(\Delta\)-sum.
Positive-axis nodes are used only for the full-complement commutator
relations; they create no \(A_y\) and no extra source charge. Even
simultaneous nodes at one projection value have disjoint local fibre disks,
so there is no hidden second charge for one event.

## First bad bridge and exact repair

**FIRST BAD BRIDGE: none in the reviewed scope.**

**EXACT REPAIR: none required.** Before any promotion, an integrated copy
should keep three explicit presentation clauses already present implicitly in
the packet: (i) the endpoint component-label dictionary for both Artin
conventions, (ii) the shared exterior stem used to import the node relation,
and (iii) that the root-bound section is the continuous function
\(u\mapsto v_*(u)\), not one constant independent of \(u\). These are
clarifications of a valid argument, not replacements for a missing theorem.

## Conditional suffix that survives

The following exact implication survives and is independently reconstructed:

1. For every \(h\ge2\), coprime \(r>k\ge1\), and distinct nonnegative real
   centres, the displayed components have the stated finite event list.
2. The full local groups at \((a_i,0)\), based by prefixes of one ordered
   section path, jointly generate the affine complement group.
3. If the union is the complete reduced nonproper divisor of an actual
   Keller map of original degree \(\mu>1\), C/287--288's original-source
   ledger gives a common fixed sheet, contradicting transitivity.
4. The same conclusions transport through the common triangular affine and
   polynomial target automorphisms explicitly listed in section 7, with the
   inverse map and source transport understood.

## Dependency and scope boundary

The reviewed C/287--288 consumer is conditional on the actual finite
normalizer, complete reduced divisor, no isolated omissions, retained-label
transport, and C/126 branch-separation hypotheses. It does not reconstruct
an abstract Keller source. The ordered geometry supplies those local groups
only for its displayed family.

The packet does **not** prove any of the following:

* generation for arbitrary complex independent centres or arbitrary
  affine-intersecting nongraph unions;
* a realification or deformation of an arbitrary source divisor into this
  family;
* an arbitrary pure-braid correction theorem, marked-cover transport, or
  universal cycle/no-stalling theorem;
* a conclusion from the tied infinity contact alone, a projection monodromy
  fingerprint, or a normal-generation statement;
* a universal H_C closure, unrestricted JC2, or the four polynomial inverse
  identities.

Reopen the review if a consumer drops completeness, actual source labels,
the common connector frame, the unibranch selected-point condition, or the
monic finite-fibre hypothesis; or if it treats the packet as covering
arbitrary complex centre data.


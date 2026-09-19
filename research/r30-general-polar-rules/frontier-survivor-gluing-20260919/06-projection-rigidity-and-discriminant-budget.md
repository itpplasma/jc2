# Generic discriminant budget and same-value tangency compression

19 September 2026. AUTHOR-PROOF; independent Luna review required.
Preserve review 125 and its repaired finite-etale-over-complement hypothesis.
This adds a generic-line consumer using an explicit published theorem, and a
separate monodromy compression. Neither classifies all possible normalizers.
All CAS, ideal/discriminant implementation and gate execution belong to Luna;
none was run here. No historical novelty claim is made.

## 1. Explicit import: TWO rational components, not just one

Nguyen Van Chau, Plane Jacobian conjecture for rational polynomials,
arXiv:0804.3172v3 (23 May 2010), Theorem 2; published as 'Jacobian Pairs of
Two Rational Polynomials are Automorphisms', Vietnam J. Math.42(3) (2014),
401--406, DOI 10.1007/s10013-014-0088-9.

The primary HTML statement, proof in section 4, and scope discussion in
section 5 were read. The theorem states: a polynomial Keller pair with BOTH
components having rational generic fibers is an automorphism. Its definition
of rational means smooth generic complex fiber has genus zero, allowing
punctures. It does not require all special fibers irreducible.

Do not replace this by 'one rational component suffices', or by assuming
rationality survives an arbitrary target shear. The application below produces
two independent GENERIC LINEAR target coordinates and proves both are rational
when the discriminant bound fails.
https://arxiv.org/html/0804.3172
https://arxiv.org/abs/0804.3172
https://doi.org/10.1007/s10013-014-0088-9

## 2. Degree-uniform necessary discriminant inequality

Let F:X=A2->A2 be a hypothetical noninvertible polynomial Keller map. Let
X subset Y and pi:Y->A2 be its ACTUAL finite normalization of degree N.
Write D_j for the irreducible affine branch components, and let

    r_j = sum_(E_i over D_j) (e_i-1) f_i,
    Delta_pi = sum_j r_j D_j,
    R = deg Delta_pi.                                      (1)

Here e_i is the divisorial ramification index and f_i the residue-field
extension degree. Only genuinely ramified primes contribute. A nonproper
component with no ramification contributes zero. In characteristic zero this
is the discriminant divisor of the finite flat algebra, since the DVR
different exponent is e_i-1. It is not the discriminant of an arbitrary
nonmaximal monogenic order with additional index factors.

**Theorem A.**

    R >= N+1.                                             (2)

The statement holds in every polynomial target coordinate system, with R
recomputed there. It is a necessary condition, not proof that R is small.

### Proof with the actual source and generic line retained

Choose a sufficiently general affine target line L and set C=pi^-1(L).
The finite normal surface Y has only finitely many singular points; a general
L avoids their images. It also meets each D_j transversely at smooth generic
points, avoiding the finite exceptional points of the finite boundary maps.
The tame local form over those points and transversality make C smooth.
The restriction of a nonzero linear target coordinate to X is a polynomial
submersion, so its generic fiber is geometrically integral by the reviewed
constant-field bridge. This fiber is a dense open subset of C; a general
line has no additional component contained in Y minus X. Hence C is connected
and irreducible.

The finite map C->L=A1 has degree N and total finite ramification R. One
can derive the affine Riemann--Hurwitz equality by deleting its finite branch
values, applying the Euler characteristic formula for a finite unbranched
cover, and adding back each fiber with multiplicities. It is

    chi(C)=N-R=2-2g-n_infinity,                          (3)

where n_infinity>=1 is the number of points added in the smooth projective
completion. Removing the finitely many missing-normalizer points to get the
original X-fiber does not change g.

If R<=N, then chi(C)>=0, forcing g=0. This argument applies on a nonempty
open set of directions, not just to one selected line. Choose two linearly
independent target linear forms from that open set. Their pullbacks form a
Keller pair and BOTH have rational generic fibers. The imported two-rational-
component theorem makes that pair an automorphism, hence makes F an
automorphism, a contradiction. This proves (2).

Equivalently, every generic linear source pencil of a noninvertible Keller
map has g>=1, and its exact generic-line data obey

    R=N+2g+n_infinity-2.

This does not say that all exceptional target directions have positive genus.
Nor does it infer the conjecture from generic-line Riemann--Hurwitz alone.

## 3. Stronger all-degree screen for the already constructed Y_a

Use the reviewed 125 finite-map contract for Y_a: the only ramification divisor
is the smooth reduced boundary E=A1; E->D^nu is an isomorphism; generic branch
inertia is one transposition; and

    N=3+C_exc,  C_exc=sum_(p in E)(mu_p-2), N>=4.           (4)

Write its birational polynomial boundary parametrization as (A(s),B(s)) and
put d=max(deg A,deg B). A generic line meets D in d points counted with
multiplicity: its pullback to A1 is a polynomial of generic degree d and the
normalization is birational. Thus R=d in (1). Theorem A gives

    max(deg A,deg B)>=N+1=C_exc+4>=5.                     (5)

Review 125 already gives min(deg A,deg B)>=N-1 in every target coordinate
system. Combine them, but do not confuse max and min.

Consequences for reconstruction on Y_a:
- no pair whose TWO boundary coordinates both have degree at most four can
  satisfy the finite Keller-normalizer contract, regardless of how large its
  source-polynomial degree is;
- in particular two surface-generator polynomials both of coordinate-degree
  at most four are excluded;
- a first component of boundary degree three or four with a sufficiently
  higher-degree mate is NOT excluded by (5) alone. Use the previous source-
  affine and boundary-degree<=2 first-component screens separately.

No blanket prohibition on a cubic first component at arbitrary mate degree
is claimed. The higher mate may make d>=5.

The finite polynomial map (u,v)->(u,v^3+uv) has N=3 and branch discriminant
4U^3+27V^2 of degree3. Its etale open source after deleting ramification is
G_m x A1, not A2. It is therefore a precise scope control for the new bound;
it is not an exception to Theorem A and not a Keller counterexample.

## 4. A second, independent bound: compress tangencies at ONE value

Let a connected degree-N finite cover of A2 be etale outside an irreducible
curve D with normalization A1 and parametrization (A(s),B(s)). Assume generic
branch inertia is ONE transposition. Let d_A=deg A>0. For a chosen finite
projection value z, define

    T_z=sum_(p smooth on D, U(p)=z)(e_p-1),               (6)

summing only points where the projection D->A1_U has local ramification
index e_p>=2. Tangencies at singular points are NOT included.

**Theorem B.**

    N <= d_A-T_z+1.                                      (7)

### Proof of the simultaneous single-value compression

The projection is finite and its equation is monic of V-degree d_A, as in
review 125. A nearby generic vertical fiber supplies d_A meridian generators
of the full complement group. Near each smooth p over z, take a small
polydisc with no other D-branch. The local complement has fundamental group
Z. Its e_p nearby fiber puncture-meridians all map to the same positive
meridian when based along paths inside that polydisc. The clusters for the
different p over this ONE value z are disjoint, so their adapted fiber bases
can be chosen simultaneously. After one common transport to the global
fiber, these equalities eliminate e_p-1 generators per cluster.

There remain at most d_A-T_z generators, each a geometric meridian and hence
a transposition under the cover monodromy. They generate a transitive group,
whose transposition-edge graph needs at least N-1 edges. This proves (7).
Other singular clusters over z may impose further relations, but are not
needed and cannot enlarge the number of generators.

Do NOT sum T_z over DIFFERENT values in (7). Their adapted bases are linked
by nontrivial Hurwitz transports. Assuming all eliminations stay independent
is exactly an additional global theorem, not a consequence of the local proof.

## 5. Distribution of smooth critical values on Y_a

For a generic linear boundary coordinate A_lambda, let

    d=deg A_lambda=max(deg A,deg B),
    W=gcd(A'(s),B'(s)).

In the Y_a setup, deg W=C_exc. Here is the local justification. Away from
cusps the boundary parametrization is immersed, so W has order zero. At a
cusp choose the finite rank-one local map (u,v)->(u,g(u,v)) with smooth
reduced ramification E. If E is u=phi(v), ord phi=m>=2, then g_v is a unit
times (u-phi(v)). The local map degree is mu=m+1. On E the first coordinate
has order m, the second after its constant slope is removed has order m+1.
Thus the common derivative order is m-1=mu-2. The boundary parameter s is a
local uniformizer by the reviewed E->D^nu isomorphism. Sum over all points.
This proves deg W=C_exc without assuming an ordinary cusp everywhere.

Choose the generic linear direction to avoid enhanced derivative cancellation
at these finitely many points and tangencies at any other singular image
point. Then all zeros of A_lambda'/W are smooth projection critical points,
with total multiplicity

    T=d-1-C_exc.

Equations (4) and (7) imply, for every one of their values z,

    T_z <= d-N+1 = T-1.                                (8)

Therefore there must be at least TWO distinct smooth critical values. The
stronger discriminant bound (5) gives T>=3. At the smallest permitted degree
d=N+1, there are three units of smooth critical multiplicity, and no single
value can carry more than two. This is a concrete constraint on the complete
boundary polynomial, not merely its leading terms.

## 6. The transport-rank candidate: exact finite object, open lower bound

At a common generic fiber, let tau_1,...,tau_d be the actual transposition
images of its d meridians, and choose roots alpha_i=e_a-e_b in Z^N for those
transpositions. Put Q=[alpha_1 ... alpha_d]. Connectedness gives

    rank_Q Q=N-1,  dim ker_Q Q=d-N+1.                    (9)

A Hurwitz move (tau_i,tau_(i+1))->(tau_(i+1),tau_(i+1)tau_i tau_(i+1)) changes
roots by

    (alpha,beta)->(beta, alpha-<alpha,beta> beta).

It is a unimodular column change with block [[0,1],[1,-<alpha,beta>]];
orientation changes are signed columns. Record these changes, not just the
new cycle supports. A smooth e-point tangency supplies e-1 repeated-root
relations in its local basis. Transport them back via the recorded matrices
to columns r_j in Z^d. Then

    Q r_j=0,
    rank span{r_j} <= d-N+1.                            (10)

Given actual braid paths, (10) is an exact finite certificate target. The
potential unblocking theorem in this specific surface class would force more
than d-N+1 INDEPENDENT transported relations, using the global polynomial
source and its retained labels. There are T=d-N+2 smooth critical units, so
one would need to rule out a dependence among them. This is NOT proved here.
There may be a genuine geometric dependence. A branch-point tree in the
parameter covering A(s) does not by itself control the conjugators or imply
independence in (10).

A useful outcome is either a source-derived lower-rank bound or an explicit
relation among these r_j and an explanation of how that relation is realized
by the same source. The latter should feed the global filling/section-algebra
lane instead of being discarded. Do not claim transitivity fails merely
because raw, untransported local edges were counted.

## 7. Luna tasks

PD-1 IMPORT/REVIEW: check the precise two-rational-component theorem and the
actual generic-line/normalization adapter for (2). It is not a one-rational-
component assertion. Verify all ramification multiplicities in Delta_pi.
PD-2 REVIEW: check (7), simultaneous clusters at one value, and explicitly
reject summing independent-looking local reductions at different values.
PD-3 REVIEW: check gcd-derivative order C_exc and generic-direction exclusions
before applying (8).
PD-4 CAS: for supplied boundary parametrizations compute the exact common
derivative factor and critical VALUE grouping, plus existing degree/target-
shear screens. Use actual normalization/finite-map certificates; no broad
mate-degree search. A nonmaximal-order discriminant is not silently Delta_pi.
PD-5 CAS/TOPOLOGY: record actual braid transports and the unimodular matrices,
then exact rational/integer ranks and Qr=0 witnesses. Keep orientation signs.
PD-6 DISCOVER: explain the surviving rank dependence or force it impossible
from original-source data. This is the new producer, not (9)--(10) alone.

Primary geometric presentation background: Auroux--Donaldson--Katzarkov--
Yotov, Fundamental groups of complements of plane curves and symplectic
invariants, Topology 43 (2004), DOI10.1016/j.top.2004.01.006, section2,
states the smooth tangency equality of geometric meridians and the affine
van Kampen presentation. The publisher search excerpt was read; full-page
fetch was blocked. The higher-ramification local proof is supplied in section4.
Luna can reuse Sage's official zariski_vankampen interface, but a software
presentation still needs exact path, field and retained-label provenance.
https://doi.org/10.1016/j.top.2004.01.006
https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html

No new computation, independent review, forced transport rank, all-Y_a
exclusion or unrestricted JC2 proof is claimed. The solid inequalities and
the stated open rank mechanism must retain different statuses.

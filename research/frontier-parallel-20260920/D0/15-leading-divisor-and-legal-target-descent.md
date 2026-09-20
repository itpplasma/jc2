# D0-15: leading-divisor arithmetic gives a legal target descent

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: INDEPENDENT-REDERIVATION / NOVELTY-UNRESOLVED for the R_n adapter.
Leading-coefficient dependence and triangular cancellation are classical
mechanisms. No historical priority or unrestricted JC2 result is claimed.

Pre-write main: `86ccf0360e0fe4ba2fb28197d00a26806c2f79ef`.
Comparisons from `9539a1dd04f00502edefbff430c40e3f8311f8b9` through
`6fc18e4edd481a5ef61b878daf2972e51000f8d9` were inspected. The concurrent
D0 finite-normal and curved-nonfinite packets were read; neither is a premise
here. Distinct filenames preserve those packets. A further pre-revision read
`ca84cd0aa0225c1e4ce393f0b46733ab253516e3` changed only E-SPECIAL/10.
The original-plane strengthening in section 4b was added at that checkpoint.
Repository integration is performed in the present handoff; the exact remote
commit SHA is recorded in the integration note. No independent review is claimed.

## 0. Contract and exact scope

SOURCE:

    R_n=C[u,q,r]/(q^n-u-u^2 r), n>=2,
    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur.

After the actual field substitution r=(q^n-u)/u^2, this ring embeds into
C(u)[q]. For nonzero F of positive q-degree, write

    F=A(u)q^N+lower q powers, N>=1, A in C[u,u^(-1)] minus {0}.

Define an integer from the WHOLE leading divisor:

    d(F)=gcd(N, {ord_alpha A : alpha in P1(C)}).       (1)

Zero valuations may be omitted; if A is a nonzero constant, d(F)=N.
This is finite data, and the infinity valuation is redundant once all finite
ones are retained. Signs do not affect the positive gcd.

THEOREM LD. If d(F)=1, there is NO G in R_n with {F,G}=kappa in C*.
The mate support is unrestricted. The proof gives legal polynomial target
subtractions and a strictly decreasing NONNEGATIVE INTEGER. It is not a
formal coordinate flow, division in R_n, or a support-cap computation.

THEOREM R2-FULL. If n=2, M>=1, and F has full normal form

    F=sum_(j=0)^M sum_(i=0)^1 f_(j,i)(u) q^i r^j,

let e be the largest i with f_(M,i) nonzero. If

    f_(M,e)(0)!=0,

then F(phi_2)/2 has NO ARBITRARY ORIGINAL POLYNOMIAL MATE. For e=0 it
has no rational mate; for e=1 the original-plane descent in section 4b
supplies the polynomial-mate exclusion. No root-count, multiplicity,
coefficient-degree, lower-support, or mate-degree bound is imposed.

The surface conclusion of LD alone does not automatically exclude native
mates outside the decoder field. Section 4b supplies a SEPARATE original-
plane leading-divisor criterion and descent; it does not assume a regular
field trace. Rational-mate conclusions use their separate trace adapter.

## 1. The q-degree-zero endpoint is genuinely impossible

We first prove the needed endpoint rather than assuming it.

    R_n intersect C(u)=C[u].                          (2)

Indeed, on u!=0, R_n[u^(-1)]=C[u,u^(-1),q]. Thus a member of the left
side can have a finite u-pole only at zero. Along the actual irreducible
line L={u=q=0}, r is a free coordinate. In its DVR, the relation
q^n=u(1+ur), with 1+ur a unit, gives ord_L(u)=n>0. A pole at u=0 would
therefore violate regularity on X_n. This proves (2).

For H in C[u], its brackets with the ring generators are

    {H,u}=0, {H,q}=H' u^2, {H,r}=H' n q^(n-1).

All vanish along L because n>=2. By the derivation rule, {H,G} vanishes
there for EVERY G in R_n. Thus no member of C[u], including a constant,
can belong to a regular nonzero-constant-bracket pair.

Consequently BOTH coordinates of any hypothetical pair must have strictly
positive finite q-degree. This is the exact endpoint used in the descent.
It does not assert that a rational function of u has no rational mate.

## 2. Full leading-row dependence and the divisor restriction

Suppose F and G are a regular pair, with

    F=A q^N+..., G=B q^D+..., N,D>=1.

Their full bracket, calculated in the ACTUAL field, is

    {F,G}=u^2(F_u G_q-F_q G_u).

Its coefficient of q^(N+D-1) must vanish, since N+D-1>=1 whereas the
bracket is a constant. No other term can contribute at this q-degree.
Thus

    D A' B-N A B'=0,
    (B^N/A^D)'=0,
    B^N=c A^D for some c in C*.                       (3)

The derivative has constant field C inside C(u), so the last equality is
literal; no root extension or completion is used in it.

For every valuation v of C(u), (3) gives

    N v(B)=D v(A).

By Bezout applied to the finitely many integers in (1),

    N/d(F) divides D.                                (4)

For a simple sufficient test, any one valuation with gcd(N,v(A))=1
already makes d(F)=1. Conversely, (4) alone is not a contradiction when
d(F)>1, and no quotient of actual weights is being called a source change.

## 3. Legal finite descent when d(F)=1

Now suppose d(F)=1. Equation (4) makes D=kN for a positive integer k.
Then (3) says (B/A^k)^N=c. Since C is algebraically closed, the rational
function B/A^k is a nonzero scalar lambda. Therefore the operation

    (F,G) -> (F,G-lambda F^k)                         (5)

cancels the actual highest q-coefficient of G. This is a POLYNOMIAL target
automorphism of the two outputs, with polynomial inverse

    (U,V) -> (U,V+lambda U^k).

The two first-coordinate inverse identities are U=U; both second-coordinate
compositions are V-lambda U^k+lambda U^k=V. Its Jacobian is one, so (5)
preserves the full nonzero constant bracket and stays inside the original
ring R_n. No division by A, u, q or r is made in (5).

F remains fixed, hence d(F)=1 remains fixed. The new G has smaller q-degree.
It cannot be zero or have degree zero by section 1. Its positive degree
must again be a positive multiple of N by the SAME leading-row argument.
Thus repeated legal operations give a strictly decreasing sequence of
positive integers, an impossibility. This proves Theorem LD.

This proof does not require a universal Jung theorem or an automorphism
assumption. The divisibility needed at each step was established by the
actual leading divisor (1); that premise must not be dropped.

## 4. Explicit criterion in the full R_n normal form

For a nonconstant F of positive r-degree M let

    e=max{i : f_(M,i)!=0}, N=nM+e, a=f_(M,e),
    A=a(u) u^(-2M).

The highest q-degree is exactly N; no lower r-row reaches it. Formula (1)
becomes the finite integer calculation

    d(F)=gcd(N, ord_0(a)-2M,
                    {mult_alpha(a): alpha!=0, a(alpha)=0}).  (6)

This includes every root, not a selected generic subset. If a(0)!=0,
then d(F) divides gcd(N,2M). In particular,

    gcd(nM+e,2M)=1 and a(0)!=0
      => no regular mate.                             (7)

The e=1 cases with n even all satisfy this gcd condition. For n odd,
e=1 also works when M is even; (6), not a parity slogan, is the general
criterion. More generally nonzero roots of a can lower the gcd in (6)
even when the valuation at zero does not suffice.

For r-degree zero, q-degree one is excluded by LD because N=1 implies
d(F)=1. Degree zero is excluded by (2). Other degree-zero-in-r cases are
not claimed closed by that observation alone.

## 4b. An original-plane descent, with no descended-mate assumption

Let P=F(phi_n)/n, keeping the ORIGINAL coordinates x,y. Its y-degree is
exactly N, because q=x+x^(n+1)y is affine linear in y over C(x). Its
actual highest-y coefficient is the POLYNOMIAL

    L(x)=(1/n) x^((n+1)N) A(x^n).

For M=floor(N/n), e=N-nM, its zero order at x=0 is

    ord_0 L=n ord_0(a)+n(n-1)M+(n+1)e>0.              (7a)

This includes M=0, where e=N>0. Thus L is nonconstant, and P_y cannot be
a nonzero constant. A nonzero root alpha of a lifts to n nonzero roots
of a(x^n), each with the SAME multiplicity, since x->x^n is unramified
away from zero.

Consequently define the exact native gcd

    delta(F)=gcd(N, n(ord_0(a)-2M),
                    {mult_alpha(a): alpha!=0, a(alpha)=0}). (7b)

Adding (n+1)N to the second entry does not change this gcd, so (7b) is
precisely gcd(N, all multiplicities of roots of the actual polynomial L).

THEOREM NLD. If delta(F)=1, then P has no polynomial Q in C[x,y] with
J_xy(P,Q)=kappa in C*. Q is completely unrestricted and need not lie in
the decoder field.

Proof. If deg_y Q=0, Q belongs to C[x], and the full identity becomes
-P_y Q'(x)=kappa. Both factors must be polynomial units, impossible by
(7a). Hence deg_y Q=D>=1. Writing its leading coefficient as B(x), the
full coefficient of y^(N+D-1) gives

    D L' B-N L B'=0, B^N=c L^D.

Valuations at all actual x-roots and (7b) force N|D. Write D=kN and
B=lambda L^k, with lambda a nonzero scalar. Then

    Q -> Q-lambda P^k

is a literal polynomial target shear with the inverse and four identities
already written in section 3. It preserves the original full Jacobian and
strictly decreases deg_y Q. P remains fixed. Repetition cannot terminate at
degree zero by (7a), and cannot decrease positive integers forever. This
proves NLD on the ORIGINAL polynomial source, not by taking a trace.

When gcd(N,n)=1, (6) and (7b) give delta(F)=d(F). Therefore every surface
LD exclusion in this arithmetic sector also excludes arbitrary original
polynomial mates. When gcd(N,n)>1, use (7b) itself: copying d(F)=1 without
that additional calculation would be an invalid source adapter.

For q-degree zero, F is in C[u] by (2), and its native P is in C[x^n].
Its x-derivative vanishes along x=0 for n>=2, so it likewise has no arbitrary
native polynomial mate. This separate elementary endpoint covers that case.

## 5. Combine legal descent with the actual leading-root exactness test

The companion local file
`13-full-leading-coefficient-test-and-submersions.md` proves: a rational mate
forces exactness of

    du/zeta, zeta^N=u^(2N)A=a(u)u^(2N-2M).             (8)

The same derivation applies also when M=0: put chi^N=1/A and solve the
FULL F=t^(-N) as q=t^(-1)chi(1+O(t)); coefficient t^(N-1) of the same
rational mate gives (8). A polynomial primitive certificate is

    N R T'-R'T=N R, R=u^(2N)A.                        (9)

No new exactness-to-mate converse is inferred. The proof and controls in
that file remain AUTHOR-PROOF, not a review of the present descent.

If d(F)=N, every divisor multiplicity of A is divisible by N. Factoring
its Laurent polynomial explicitly gives

    A=c S(u)^N, S in C[u,u^(-1)], c in C*.

Write S=u^j B(u), B in C[u], B(0)!=0. Since A=a/u^(2M),

    N j>=-2M and 2M<=N,

so j>=-1. Therefore zeta is a scalar multiple of the POLYNOMIAL
u^(j+2)B(u), which has a root at zero. If B is nonconstant, zeta has at
least two distinct roots, and the reciprocal-polynomial lemma in the
companion file 12 rules out exactness. If B is constant and j=-1,
du/zeta has a nonzero simple residue at zero. Hence a rational mate, and
in particular a regular mate, can occur in this d(F)=N stratum only if

    A=c u^(N j), j>=0.                                (10)

For N prime, LD requires d(F)>1, hence d(F)=N. Thus a coordinate of a
hypothetical regular pair with prime q-degree has necessarily

    a(u)=c u^(2M+N j), j>=0.                          (11)

There are no other leading roots in this prime-degree sector. Conditions
(10)--(11) are necessary, not constructions and not exclusions of their
monomial survivors. The integer j is not a legal renormalization of q.

## 6. Complete regular-at-zero leading-coefficient exclusion on R_2

Take n=2 and M>=1. If e=1 and a(0)!=0, then

    N=2M+1, ord_0 A=-2M, gcd(N,ord_0 A)=1.

Here gcd(N,n)=1, so NLD excludes every ORIGINAL POLYNOMIAL mate, with
all coefficient degrees unrestricted. No polynomial trace assumption is used.
If e=0 and a(0)!=0, then N=2M and R in (9) has multiplicity exactly N
at zero. A polynomial T solving (9) must vanish simply at a root alpha
of R and satisfy

    T'(alpha)=N/(N-mult_alpha R).

Multiplicity N is impossible. Thus there is no RATIONAL mate in this
case, exactly the resonance established in the companion file 13.
The no-rational-mate conclusion for e=0 transfers to arbitrary native
rational mates by the explicit degree-n normalized-trace argument in the
companion file 12. Thus Theorem R2-FULL holds for arbitrary original
polynomial mates in both cases, with the stronger rational scope only for e=0.

In R_2, every r-degree-zero coordinate has q-degree at most one and is
already excluded by section 4. Consequently each coordinate of any
remaining R_2 bracket-one pair must have positive r-degree and its highest
q-coefficient in that top row MUST vanish at u=0. This also holds for
every nonzero constant linear combination of the two coordinates, because
such a combination can be completed to an invertible linear target change.
The order of that vanishing must additionally satisfy d(F)>1 from (6).

A further necessary condition holds for a pair whose BOTH coordinates
belong to R_2. If ord_0 a=1, formula (6) gives d(F)=1 in either case:
for e=0, gcd(2M,1-2M)=1; for e=1,
gcd(2M+1,1-2M)=gcd(2M+1,2)=1. Surface LD excludes both. Combining this
with the a(0)!=0 exclusion, the highest-q coefficient in the top r-row of
each component, and of every nonzero constant pencil combination, must
therefore be divisible by u^2. This addition was written after the live
pre-write read `b88f912899d862616bd492dee3956b947859a9d1`; the intervening
comparison contained only other-lane reviews and shared status additions.
For arbitrary native mates, the e=0, ord_0 a=1 case is NOT excluded merely
by this surface argument; its native gcd can be two. Preserve that boundary.

This removes D0/08's multiplicity guards throughout its a(0)!=0 R_2
sector for the ARBITRARY NATIVE POLYNOMIAL-mate question. It does not
promote the e=1 conclusion to rational mates. No analogous universal
all-a(0)!=0 claim is made for n>=3; use the exact criteria instead.

## 7. Tests, overlap and exact remaining gap

Rational hypothesis-drop control:

    F=q, G=1/u-1/q^n=r/(1+ur), {F,G}=1.

Here d(F)=1, but G is genuinely rational and has negative q-powers. Its
q-degree at infinity is zero, so the REGULAR endpoint (2) is inapplicable.
This must NOT be accepted as a counterexample to LD or as a Keller pair.

A monomial control for (10): F=q^N has A=1 and d(F)=N. Its rational mate
is G0/(N q^(N-1)), G0=r/(1+ur). The leading exactness test passes, as it
must. No regular mate is supplied by this control.

For the nonlinear family in our companion file 14,

    F=(1+lambda u^s q)r^m+mu q,
    N=nm+1, A=lambda u^(s-2m),
    d(F)=gcd(nm+1,s-2m).

Since gcd(n,nm+1)=1, NLD gives a simpler arbitrary-native-polynomial-mate
exclusion whenever this gcd is one; do not count that overlap twice. The critical-point theorem there also covers
every remaining gcd stratum, and its source critical point excludes
ARBITRARY native polynomial mates. For example s=2m has d(F)=N, passes
both the divisor and leading-root tests, and still has the exact critical
certificate from that file. That is the substantive complementary part.

The fixed decoder-field symmetry and the concurrent straight/curved normal
construction packets are preserved, but not used as assumptions here.
No theorem asserts that an arbitrary polynomial plane source factors through
R_n, or that every remaining leading coefficient has d(F)=1. When 1<d(F)<N,
(4) generally does not supply the divisibility N|D needed for (5). When
(10) holds, the rational control shows that the leading test is compatible.
Those are exact surviving cases, not a universal JC2 proof.

## 8. Finite fresh-Luna obligations and execution record

1. Derive (2) using the u-localization and the actual line L, and check that
   the degree-zero endpoint is excluded for every regular G.
2. Independently derive the full leading row (3), every valuation in (4),
   and the Bezout implication from gcd one. Keep N=1 and constant A.
3. Check the target subtractions and all four inverse identities. Verify
   that no coefficient becomes nonpolynomial and that q-degree really drops.
4. Reconstruct (6)--(7), with the signs of the pole at zero and all nonzero
   roots. Test both values e=0,1 on R_2 and prime N with d=N.
5. Review the leading-root adapter and reciprocal lemma independently before
   using (8)--(11). Test F=q^N and the resonant zero-root exception.
6. Reconstruct the direct native highest-y coefficient (7a), the ramified
   zero valuation and unramified nonzero-root multiplicities in (7b), and
   the native target descent. Compare d(F) and delta(F) when gcd(n,N)>1.
   Do not replace this direct adapter by an unproved regularity of traces.
7. Check overlap with prior legal endpoint subtractions and the monic
   theorem; no novelty or independent PASS follows merely from a new file.

Executed: written algebra, live GitHub comparisons/reads, and repository
integration through the authorized GitHub connector. NOT executed: mathematical
CAS, repository gate, Lean, or independent review. All new results remain
AUTHOR-PROOF.

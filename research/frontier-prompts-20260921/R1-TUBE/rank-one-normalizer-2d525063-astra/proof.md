# Rank-zero forcing on a smooth one-prime finite normalization

21 September 2026. Author: GPT-6 Astra Pro.
**INDEPENDENT PASS-WITH-SCOPE after exact repair.** Reviews:
`review-rank-zero-20260921/review.md` and `followup.md`. The theorem remains
scoped to (H1)--(H3); unrestricted R1 and the rank-zero residual are open.
Mathematical source pin: 2d525063323e0bcad4d0732659e823b4345528fa.
Dependencies rechecked through d25b395bdbdc527f497ae6887d6f7fd87a7c7d77.

## 0. Exact theorem, source, and change from the previous packets

Let F:X=A2_C -> T=A2_C be the ORIGINAL polynomial Keller map, with field
extension degree mu>1. Write R=C[P,Q] subset S=C[x,y], L=Frac(S), and let
A be the integral closure of R in L. Use the actual factorization

    X=Spec S --open immersion--> Y=Spec A --finite pi--> T=Spec R.

Assume the following, with no substitution of a formal or topological source.

(H1) The COMPLETE reduced nonproper divisor C is irreducible. Its finite
     birational polynomial normalization is t |-> (p(t),q(t)), with monic
     coprime degrees 2<=r<s. All finite analytic branches are retained.
(H2) Y is smooth, and Y minus X is exactly one reduced M isomorphic to A1,
     with no isolated omissions. The normalized map M->C has residue
     degree one. Its normal ramification index is e.
(H3) At EVERY finite point z of M, rank(d pi_z)=1.

**Theorem RZ. No such source exists.** Equivalently, under (H1)--(H2), an
actual noninvertible Keller source must have a rank-zero point of pi on M.

This does not assert (H2) for every R1 source or (H3) from (H2). In particular,
the rank is that of the extension pi at the OMITTED curve, not the everywhere
invertible differential of F on X. The theorem allows arbitrary finite
branch multiplicities, arbitrarily many bad points, arbitrary complex
coefficients, and arbitrary contacts between distinct analytic branches.
It needs neither canonical R1 rigidity nor I<=1. Thus it applies to a
well-defined subset of the assigned R1 class but does not finish that class.

The geometric input is the actual marked collar/disk-cap construction in
../slack-one-445e31a3-astra/03-marked-collar-repair.md, at its scoped review.
We replace its unique-fixed-sheet hypothesis by a direct retained-Euler
argument, and replace its consumer's mu=2e hypothesis by a new rank-one
branch-genus bound. Neither replacement is claimed independently reviewed.
The author of the cap and the retained-embedding worker retain their files.
This packet does not re-author or edit those proofs.

The exact source-index and retained-set interfaces of C/126, C/31 and
C/287--288 remain premises of their recorded actual-Keller applications.
Their reviewed statement is reconstructed in
../review-source-index-663c97d4/review.md. Nothing below assigns its Euler
characteristic to an abstract permutation record.

## 1. Original-source identities and triviality of the infinity fibre

Put d=mu-e. Since there is one residue-one missing prime, the actual positive
meridian sigma has one e-cycle and d retained fixed sheets. Thus

    J=ind(sigma)=e-1,  c=e-J=1.                            (1.1)

Completeness gives e>0. If e=1 then sigma is identity; a meridian normally
generates the complement of an irreducible plane curve, by filling a loop
with a transverse disk in A2. Its conjugates would have identity action,
contradicting the connected mu-sheet action. Hence e>=2. Normal generation
is used only to kill an identity image, not as subgroup generation.

For a finite singular point y let b_y be its number of analytic branches,
and n_y=#F^{-1}(y). The reviewed original-source formulas are

    Delta_y=mu-b_y e-n_y >=0,
    mu-1=e+sum_y Delta_y=e+I J-Lambda,
    I=sum_beta(m_beta-1),  Lambda=sum_beta L_beta>=0.       (1.2)

Here beta ranges over finite singular branch occurrences, m_beta is its
multiplicity, and smooth occurrences are counted with m_beta=1. The local
L_beta is c-t_beta+sum_z b_z, where t_beta is the number of missing local
points assigned to beta and b_z=m_beta*j_z-|O_z|+1. All terms use the actual
local orbits and retained tests. Repeated branches of one component remain
separate occurrences.

We record the elementary retained-deck argument rather than assume the
special mu=2e local fixed-sheet configuration. Let h_t be the positively
marked regular Seifert fibre in the actual (r,s) infinity exterior. Its
outer/link exterior E has a surjective inclusion-induced map
pi1(E)->G=pi1(A2 minus C), as in the reviewed cap argument. The regular
fibre is central in pi1(E), so z=rho(h_t) is central in the actual transitive
image.
The loop h_t can be taken on the normal tube at the smooth infinity end of
C, so it preserves the generic retained set R. This is a geometric input
about the SAME tube, not an assertion that every central permutation
preserves a selected subset.

Let o be the order of z. Every z-orbit on the sheet set has length o: if a
power fixes one sheet, centrality and transitivity make it fix all sheets.
Consequently o divides mu and d. In the actual tube/connector frame, the
generic retained set is R=Fix(rho(sigma)); for each branch connector beta the
transported set is R_beta=Fix(rho(sigma_beta)), and the local retained set is
F_y=intersection_beta R_beta. Centrality makes z preserve every R_beta and
F_y. By C/31's actual fibre formula, it therefore preserves each set counted
by n_y, so

    o divides mu, d, e, n_y, and Delta_y for every y.

Equation (1.2) then makes o divide 1. Thus rho(h_t)=1. All regular fibre
lifts go once around the fibre. This is a rederivation of retained-deck
rigidity, not a novelty claim or a proof that the whole image has trivial
center. In the node-plus-unibranch scope, the shorter argument is that o
divides d and every n_i, whereas sum_i n_i-(k-1)d=1 by C/284--285.

This replaces SP4 only at the entry where the cap proof uses it to kill the
fibre action. Its remaining compactification, marking, and disk arguments
use (H1)--(H2) and that fibre conclusion, not a unique fixed sheet.

## 2. Rank-one branch lemma with the full analytic germ

**Lemma 2.1.** At a point of the smooth M where pi has rank one, let beta be
its distinguished target branch, of multiplicity m. Then the local degree
of pi at that point, and the branch delta invariant, are

    ell=m(e-1)+1,
    delta_beta=m(m-1)(e-1)/2.                             (2.1)

In particular the actual local index surplus b_z is zero.

**Proof.** Choose a target linear coordinate U both transverse to the
branch tangent in the sense ord_beta(U)=m and with d(U composed with pi)
nonzero at z. Both requirements omit proper linear subspaces of the pencil,
so they can be imposed together. Use u=U composed with pi as a source
coordinate. Since M is smooth, a reparametrization of its local parameter,
extended to a transverse coordinate z, makes its equation u=z^m. Residue
degree one makes this parameter also a normalization parameter of beta.

Write the other target coordinate as Q(u,z), after translating the origin.
The original target volume has exactly divisor (e-1)M in this smooth germ:
there are no critical divisors in X and no other missing prime. Thus

    Q_z(u,z)=(u-z^m)^(e-1) A(u,z),  A(0,0)!=0.             (2.2)

The unit assertion follows from the divisor statement; it is not merely
a comparison of total vanishing orders. Subtract the analytic function
B(U)=Q(U,0) from the second target coordinate. This is a LOCAL analytic
change for a singularity calculation, not a polynomial change of the
original global source or its coordinate degrees.

On M, with u=t^m and z=t, integration at fixed u gives

    Q(t^m,t)-B(t^m)
      = t^[m(e-1)+1] integral_0^1 (1-v^m)^(e-1) A(t^m,tv) dv.  (2.3)

The leading coefficient is A(0,0) times a strictly positive real integral,
so it is nonzero. Put n=m(e-1)+1. The resulting full branch has coordinates
(t^m,t^n times a unit) with gcd(m,n)=1. No first-pair approximation has
replaced a possibly multi-pair germ: coprimality ends the characteristic
sequence here. A direct delta calculation, not relying on that terminology,
follows next.

In C[[t]], let R0=C[[t^m]]. The normalization has R0-basis
1,t,...,t^(m-1). The branch ring has R0-basis 1,V,...,V^(m-1), where
V=t^n times a unit. Indeed V is integral of degree m over Frac(R0), since
its leading exponent is coprime to m; its distinguished monic equation
makes these powers a basis of C[[t^m,V]]. In the inclusion matrix the lowest
term of column i has t-exponent i*n. Those terms occupy distinct rows
because i*n mod m is a permutation of 0,...,m-1. They give a nonzero
leading determinant of u-order

    [sum_(i=0)^(m-1) i*n - sum_(j=0)^(m-1) j]/m
      =(m-1)(n-1)/2.                                    (2.4)

Any different term uses a strictly higher total t-exponent; its determinant
contribution has higher u-order. The colength over the DVR R0 is therefore
(2.4), and its residue field is C, so this is delta_beta. This also proves
that the higher analytic coefficients in (2.3) cannot change the delta.
For m=1 the ring is already normal and the same formula gives zero.

On u=0, (2.2) says Q(0,z)-B(0) has exact order n. Therefore
ell=length C[[u,z]]/(u,Q-B)=n. This is the local finite-map degree.
The actual local-cover construction of C/126 identifies the invariant orbit
O_z containing the missing point with this connected punctured-ball cover;
hence |O_z|=ell. The single global missing e-cycle lies in O_z and there are
no other moved cycles there, so the restricted meridian index is j_z=e-1.
Therefore
b_z=m(e-1)-ell+1=0. QED.

At a multibranch target point C/126 assigns distinct missing points to
its distinct branches. Here this also follows from M->C^nu being a finite
degree-one map A1->A1, hence an isomorphism. Thus there is precisely one
missing point for each branch occurrence; t_beta=c=1. Lemma 2.1 makes
L_beta=0 for every occurrence. This does not assert that retained pullbacks
at contacts are irreducible or smooth.

## 3. The rank-one global genus bound

Summing the preceding exact local consequences gives

    Lambda=0,  d-1=I(e-1),
    sum_beta delta_beta=(e-1)/2 * sum_beta m_beta(m_beta-1)
                         >=(e-1)I=d-1.                  (3.1)

At a point with several reduced branches, the total delta is the sum of
their delta invariants plus the nonnegative pairwise intersection lengths.
For example this follows inductively from
0 -> O_(beta union gamma) -> O_beta plus O_gamma
  -> O/(f_beta,f_gamma) -> 0
and comparison with the two normalizations. Thus the COMPLETE finite delta
sum delta_fin is at least d-1, regardless of collisions and contact orders.

For the original coprime polynomial normalization, the projective image has
degree s and normalization P1. There is one point at infinity; in the chart
with second homogeneous coordinate nonzero its coordinate orders are s-r
and s, which are coprime. The same DVR determinant calculation gives
its delta as (s-r-1)(s-1)/2, including the smooth case s-r=1. The projective
arithmetic genus is (s-1)(s-2)/2. Normalization subtracts the sum of local
deltas, so

    delta_fin=(r-1)(s-1)/2.                              (3.2)

For clarity, the genus-degree input is Stacks Project 53.9, Lemma 53.9.3;
the normalization exact sequence gives the subtraction. The degree s uses
the finite-birational hypothesis: a generic projective line pulls back to
a degree-s divisor on P1. Multiple covers are not being assigned this genus.

Combining (3.1)--(3.2) yields the new source restriction

    mu=e+d <= e+1+(r-1)(s-1)/2.                          (3.3)

It is used below jointly with the actual end; by itself it is only a bound.
It was not obtained from conductor rigidity or from mu=2e.

## 4. Actual marked cap and degree-free filling calculation

Set L0=r+s. Under (H1)--(H2), the actual-source boundary/one-attachment and
branch-separation adapters of C/201--202 and C/126, and Section 1's trivial
fibre action, the scoped marked collar and disk-cap proof supplies the SAME
actual exterior cover,
d retained fillings along primitive meridians, and the one missing filling

    lambda=a*m_M-h,  e*a=L0-1,  a an integer >=1.          (4.1)

These actual fillings give the source-end S3. This is the geometric
producer from the frozen paper 03, not a choice made to satisfy a numerical
determinant. Its corner proof has k=e*b+L0-1, h=(k/e)h0-d0,
lambda=d0-b*h0; the explicit relative flow fixes that very torus. Replacing
SP4 by Section 1 leaves these coordinate identities and the disk unchanged.
All other source compactification hypotheses of paper 03 are retained.

We reproduce the relevant degree-free calculation from paper 02 and
T123/actual-gluing/07. Let A_1,...,A_t>=2 be the genuine inherited cone orders
of the covered Seifert exterior. Every A_i divides r or s and is less than
L0. A cycle of length ell over an r-cone has order r/ell, since fibre degree
is one. Order-one lifts still count in the underlying base, not as cones.

The non-fibre cap slopes extend this Seifert fibration. Since the filled
manifold is S3, its base genus is zero and

    t+1_(a>1)<=2.                                        (4.2)

Otherwise its fundamental group surjects onto a nontrivial surface or
triangle-orbifold group. With two genuine orders A,B one needs gcd(A,B)=1.
Transfer of the positively marked target relation [h_t]=rs[m] gives

    sum_(all boundary tori) [m_j] = mu/(rs)[h].

After imposing the actual caps, put E_fill=mu/(rs)-1/a. The integral
Seifert presentation has determinant

    a*product_i A_i*|E_fill|=1.                          (4.3)

If E_fill=0 the filled manifold has nonzero rational homology instead.
This is an integral-presentation calculation, not an inference of integral
homology from the displayed rational equation alone.

There are d+1 boundary tori. The orbifold covering Euler equation is

    2-(d+1)-t+sum_i 1/A_i=mu*(1/r+1/s-1).

Here d=mu-e, NOT e. With (4.1) it gives

    L0*E_fill=1-t+sum_i 1/A_i-1/a,
    L0=|a*product_i A_i*(1-t+sum_i 1/A_i-1/a)|.           (4.4)

Thus every step to this point is valid for arbitrary mu, without the old
consumer's equality mu=2e.

If a>1, (4.2) permits t=0 or 1. Equation (4.4) gives L0=a-1 in the first
case and L0=|a-A| in the second. Both are impossible, since a=(L0-1)/e<L0
and A<L0. Hence a=1. The cases t=0,1 would give L0=0 or L0=A-1<L0.
Only t=2 survives, with

    A,B>=2, gcd(A,B)=1,
    e=L0-1, L0=2AB-A-B,
    E_fill=-1/(AB), mu=rs*(AB-1)/(AB).                  (4.5)

In particular the negative sign is derived, not selected. We now enumerate
PLACEMENTS, not degrees: exactly two possibilities exhaust the two target
cone origins, with no bound on A or B.

## 5. Both possible cone placements contradict the source bound

After substituting e=L0-1, (3.3) requires

    2mu <= rs+L0+1.                                     (5.1)

### 5.1 One genuine lift over each target cone

Relabel so A divides r, B divides s; the order r<s is immaterial inside
this paragraph. Write r=A*u, s=B*v. The degree equation in (4.5) gives
B(v+1)=0 modulo A and A(u+1)=0 modulo B. Coprimality yields

    u=B*j-1, v=A*k-1, j,k>=1.

The sum r+s=2AB-A-B then forces j+k=2, hence j=k=1. Therefore

    {r,s}={A(B-1), B(A-1)},
    mu=(A-1)(B-1)(AB-1).                                (5.2)

Put T=2mu-rs-L0-1. Direct subtraction gives

    T=(AB-2)(A-1)(B-1)-(2AB-A-B)-1.                      (5.3)

Order A<=B. If A=2, coprimality gives odd B>=3, and
T=(2B-1)(B-3). It is positive except at B=3. If A>=3 then B>=4 and
(A-1)(B-1)>=6, so T>=4AB+A+B-13>0. Thus (5.1) fails except possibly for
{A,B}={2,3}. That exception has {r,s}={3,4}, e=6, mu=10 and d=4.
But (3.1) requires d-1=I(e-1), namely 3=5I, impossible for integer I.
This removes the exact numerical control without falsely declaring its
abstract filling impossible. No coordinate degree is identified with mu.

### 5.2 Both genuine lifts over the same target cone

Call that target cone R and the other S, so {R,S}={r,s}. Coprimality of
A,B gives R=AB*u. Positivity of
S=2AB-A-B-R forces u=1. Thus

    {r,s}={AB-A-B, AB},  S=AB-A-B>=2,+    mu=(AB-A-B)(AB-1).                                  (5.4)

Now T=2mu-rs-L0-1 equals

    T=(AB-2)(AB-A-B)-(2AB-A-B)-1.

If A=2, then odd B>=5 and T=2B^2-9B+5. Its value at 5 is 10 and its
successive difference is 4B-7>0. If A>=3, B>=4, write q=AB>=12 and
S=q-A-B>=5. Then T=(q-3)S-q-1>=4q-16>0. Every case contradicts (5.1).
Sections 5.1 and 5.2 exhaust the inherited-cone placements. This proves
Theorem RZ, with the recorded actual-cap dependency.

**Degree-free source corollary.** Sections 1 and 4 and the placement
classification themselves do not use (H3). Thus under (H1)--(H2) alone,
any hypothetical source must have coprime integers A,B>=2 with

    e=2AB-A-B-1,
    2e+3=(2A-1)(2B-1),                                  (5.5)

and its coordinate/field degrees must belong to (5.2) or (5.4). These are
necessary data, not a construction of a source or even a sufficient
permutation passport. In particular every e for which 2e+3 is prime is
excluded at (H1)--(H2) scope, even allowing rank-zero points. Equation (5.5)
also gives e>=6, since the smallest coprime pair A,B>=2 is 2,3. The
(3,4;mu=10,e=6) numerical case is retained in this corollary; its rejection
above used the additional rank-one source identity, not only its end data.
This corollary extracts the degree-free part of the credited cap calculus;
its applicability still needs the new Section 1 replacement of SP4.

## 6. An all-index rank-zero control, and the genuine residual

It is false that a smooth ambient surface and smooth sole ramification
curve imply the rank-one branch lemma. For every integer k>=2, the finite
polynomial map

    P=x^2+y^k,  Q=x^3+(3/2)*x*y^k                         (6.1)

has

    J(P,Q)=-(3k/2)y^(2k-1).

Its sole ramification curve M={y=0} is smooth, normal index e=2k, and the
normalized map to the branch cusp (t^2,t^3) has residue degree one. At the
origin d(P,Q)=0. The actual local degree there is 3k, whereas the rank-one
formula would give 4k-1. Its target branch delta is 1, whereas that formula
would give 2k-1. Its local index surplus is k-1>0, not zero.

Finiteness and degree are elementary: eliminate y to obtain
x^3-3P*x+2Q=0, then y^k=P-x^2. The first is monic cubic and the second
monic of degree k. They exhibit the source ring as the quotient with the
original x,y after eliminating P,Q, so it is free of rank 3k over C[P,Q]
with the successive monic bases. The origin fibre is supported only at the
origin, hence its local length is 3k. Off M the Jacobian is nonzero. The
reduced branch curve is exactly the cusp parametrized above.

This is a finite map, NOT a Keller map. On its whole polynomial source the
Jacobian vanishes along M; removing M leaves A1 times G_m, not A2. It does
not realize (H1)'s nonproper divisor or the source S3 cap. It is an exact
falsifier solely of removing (H3) from the LOCAL delta/surplus implication.
Its unbounded k prevents a bounded low-index test from hiding the issue.

The first unproved continuation is to control rank-zero points on the SAME
actual finite normalization, using global source data not satisfied by
(6.1). No such exclusion is supplied here. Multiple missing primes, residue
degree greater than one, singular Y and noncoprime infinity also remain
outside Theorem RZ. The exploration of several disk caps did not supply
that wider theorem and is not presented as a conditional completion.

## 7. Review, novelty, and completion boundary

The source-index identity and marked one-cap producer keep their separate
review scopes. The new rank-one germ/genus argument, SP4 replacement,
degree-free application, and final source composition need fresh review.
In particular review the actual maps in Sections 1--2, not only (5.3).
A wrong cap marking would invalidate the final application even if every
integer check passes. Finite checks supplement these paper proofs; they
cannot verify a collar or establish universal source coverage.

Credit the source-equality and slack-one authors for the existing source
and cap machinery, and T123/07 for the transfer/cone calculus. The retained-
embedding worker's actual-coordinate theorem is distinct and unused here.
The genus and elementary cyclic/normalization ingredients are classical;
novelty of this composition is UNRESOLVED. Nothing changes the canonical
R1 definition. The proof excludes a stated class, not unrestricted JC2,
and establishes none of the four unrestricted inverse identities.

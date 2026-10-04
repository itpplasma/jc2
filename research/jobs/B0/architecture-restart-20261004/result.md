# Fixed polynomial degree is a real constraint: coordinate-orbit barrier and quadratic deformation obstruction

2026-10-04. **AUTHOR DERIVATIONS; independent mathematical review NOT RUN.**
Read base: `6a43359de796a06f836c8c5915d499244a82b02d` in `itpplasma/jc2`.
Consumer: `B0_NEW_GLOBAL_INPUT`. These results do not prove JC2, its marked
conductor inequality, or a new exclusion of the unrestricted minimum-RNS domain.
The first result applies classical plane-automorphism structure. The second is
an explicit coefficient obstruction. The degree-gap endpoint is related to known
Sabatini/Neuberger shear criteria and is not claimed as a historical discovery.

## 0. Why these tests, rather than another boundary defect

The last three packets computed a linear lift, then its normalized restriction,
then its unsaturated extension. None produced the proposed marked sign. Merely
attaching another functor to that extension would repeat the same failure.

Two different questions are tested here. First, can a sequence of actual source
and target automorphisms evade a one-step degree obstruction by temporarily
increasing degrees? Second, does the old formal-Hamiltonian argument really rule
out obstructions when ALL coefficients must respect ONE polynomial degree cap?
The answers are respectively no at the literal rectangular scope below, and no:
there is an explicit quadratic degree-cap obstruction. These are separate claims,
not pieces glued into an imaginary Keller counterexample.

## 1. A whole-coordinate-orbit barrier, not just a failed shear

Let F=(P,Q) be any polynomial pair over C with

    supp(P) subset [0,ru] x [0,rv], coefficient of x^(ru)y^(rv) nonzero,
    supp(Q) subset [0,su] x [0,sv], coefficient of x^(su)y^(sv) nonzero,
    u,v >= 1, 1 < r < s, gcd(r,s)=1.

No Jacobian assumption is needed in this section. For a polynomial source
automorphism alpha=(a,b), write A=deg a, B=deg b and L=uA+vB. Then

    deg(P o alpha)=rL,       deg(Q o alpha)=sL.                 (1)

Proof: a monomial x^i y^j acquires degree iA+jB. Since A,B are strictly
positive, the northeast corner is the UNIQUE maximizer on its rectangle.
Its leading product is nonzero in the polynomial domain; no other monomial can
cancel it. Closed-edge lower terms are allowed. This is the geometric fact that
every supporting normal in the positive quadrant exposes the same corner.

The earlier RNS degree-filter packet proves a special source-shear instance of
(1). Equation (1) for arbitrary alpha uses the same elementary support argument;
it is not a new use of the Keller condition.

### Target normal-form lemma

If f,g have degrees p<q with neither degree dividing the other, then every
polynomial TARGET automorphism theta=(theta1,theta2) satisfies

    min(deg theta1(f,g), deg theta2(f,g)) >= p,
    max(deg theta1(f,g), deg theta2(f,g)) >= q,
    gcd(p,q) divides both resulting degrees.                  (2)

In particular their degree sum is at least p+q.

Proof uses Jung's generation theorem and strict alternating affine/triangular
normal form, as stated in Neumann--Wightwick, Theorem 1.2 and the paragraph after
it. It does NOT apply their single-polynomial degree-valley theorem to a pair
without an adapter. Read the factors in their order of application.

An initial invertible affine change sends the unequal degrees (p,q) to one of
(p,q),(q,p),(q,q). In the equal case at least one combination can recover p,
but only another affine operation is involved, and consecutive affine factors
are combined before the argument. A nonaffine triangular factor may be taken
as T_h:(f,g)->(f+h(g),g), deg h=k>=2. Its modified degree is k deg g unless
that equals deg f. For the initial unequal pair the equality would require
q=kp or p=kq, both excluded. For the initial equal pair it is impossible as
k>=2. Thus after the first nonlinear factor the first degree is strictly
larger than the second, both are multiples of gcd(p,q), their minimum is at
least p, and their maximum is at least q.

Every INTERNAL affine factor in strict normal form lies outside the triangular
affine subgroup. Its second component therefore has a nonzero coefficient of
the previous first component. The larger first degree becomes the degree of
the second component; the first component has degree at most that value. The
next T_h strictly raises the first degree to k times that larger value. Repeat.
A final affine factor on an unequal pair can keep the degrees, interchange
them, or make both equal to the larger one. It cannot lower either bound or
the common divisibility. This proves (2) for arbitrary finite words, including
words originally written with cancellations or temporary degree peaks.

Applying (2) to (1), for EVERY source alpha and target theta,

    maxdeg(theta o F o alpha) >= s(u deg a + v deg b),
    sumdeg(theta o F o alpha) >= (r+s)(u deg a + v deg b).       (3)

Since deg a,deg b>=1, no two-sided polynomial-coordinate change lowers the
original maximum or sum of output degrees. A nonaffine source change strictly
raises the lower bound when u,v>0. Noninverse behavior and generic field degree
are preserved by such changes, but there is no degree descent to invoke.

**Scope.** This rules out that specified coordinate-orbit descent for literal
closed rectangles, not all source-faithful reductions, all changes of invariants,
or a new pair not equivalent by automorphisms. It also does not prohibit a
useful degree INCREASE to enter an existing theorem. The repo's Moskowicz adapter
is an explicit example of the latter.

### An exact reachability check for one known gcd-degree criterion

Let Dcal={1,8} union {primes} union {twice primes}, the sufficient total-degree
gcd set recalled in Moskowicz, arXiv:1810.08202v2, Theorem 1.1. This set is
closed under positive divisors. Put g=gcd(u,v). Among the above two-sided
coordinate transforms, membership of the resulting degree gcd in Dcal is
possible if and only if

    g in {1,2}, OR [u=v=g AND (g is prime OR g=4)].             (4)

For necessity, (2) shows L divides the transformed degree gcd; hence L must
belong to Dcal. Write L=g(u0 A+v0 B), with u0,v0 coprime positive integers.
If g>=3, the parenthesis is >=2. The only possibilities are L=2g with g an
odd prime, or g=4,L=8. Both require u0=v0=A=B=1. For sufficiency in those
cases take alpha=theta=id. If g=1 or2, use alpha=(x,y+x^k) and Dirichlet to
choose u0+k v0 prime. Then the unchanged target degrees have gcd L in Dcal.
The g=1,2 implication and Dirichlet technique are already in the repo and
Moskowicz; this calculation only closes the whole-orbit reachability question
for that PARTICULAR criterion. It does not exhaust other inverse criteria.

## 2. Favorite executed candidate: the degree-bounded quadratic obstruction

Let S_d be polynomials in x,y of total degree at most d, d>=1. Fix the degree
budget once. Seek a two-jet of a coefficient-parameter deformation

    F_t=(x+t U+t^2 A, y+t V+t^2 B) modulo t^3,
    U,V,A,B in S_d,       Jac(F_t)=1 modulo t^3.               (5)

Expansion of the ACTUAL determinant, without normalizing a boundary carrier,
gives the complete conditions

    U_x+V_y=0,
    A_x+B_y = -J(U,V).                                      (6)

The divergence map S_d^2 -> S_(d-1) is onto: a monomial x^i y^j is the x
derivative of x^(i+1)y^j/(i+1). Therefore:

**Theorem (exact second-order degree budget).** For divergence-free U,V in S_d,
a second-order correction in the SAME S_d exists if and only if

    [J(U,V)] = 0 in S_(2d-2)/S_(d-1).                       (7)

For d=1 the condition is automatic. If J(U,V)!=0 has degree k, the minimum
possible maximum degree of a correction (A,B) is exactly k+1. Necessity is
the degree bound on divergence; sufficiency is A=-integral_x J(U,V), B=0.
If J(U,V)=0, the zero correction suffices.

This is a finite-dimensional QUADRATIC obstruction on the linear Hamiltonian
tangent space. It is neither the assertion that every infinitesimal direction
integrates within a degree budget nor an all-orders unobstructedness theorem.
The verifier independently solves the coefficient equations for A,B and checks
the augmented matrix rank, rather than using (7) as its only oracle.

### At an arbitrary fixed Keller base

For an actual F=(P,Q), choose component degree budgets p,q and put
V_F=S_p direct-sum S_q. Define the explicit linear map

    L_F(A,B)=J(A,Q)+J(P,B) : V_F -> S_(p+q-2).               (8)

For a tangent (U,V) in ker L_F, the second-order obstruction is exactly

    [J(U,V)] in coker L_F.                                 (9)

Thus extension to order two with these SAME component budgets exists iff (9)
vanishes. This follows directly by expanding Jac(P+tU+t^2A,Q+tV+t^2B).
Equation (8) is readily computable for a specified actual pair; finiteness
alone says nothing about its cokernel or the vanishing of (9). The executed
unbounded identity-base result (7) computes this map's image exactly there.
No claim that arbitrary hypothetical minimum sources have the same image is
made. In particular, translating a theorem at the identity to all Keller pairs
would assume the very inverse/source adapter that is missing.

### A sharp all-degree distinction from unrestricted formal flows

For any m>=2 take

    K=-x^m y,     U=-K_y=x^m,      V=K_x=-m x^(m-1)y.

Then div(U,V)=0 and J(U,V)=-m^2 x^(2m-2). By (7), it has no second-order lift
in degree budget d<2m-1, even though it is a valid first-order tangent for
any d>=m. At d=2m-1, A=m^2 x^(2m-1)/(2m-1), B=0 gives the desired two-jet.

An unrestricted formal Hamiltonian exponential exists. It is irrelevant to
the degree-cap statement, because its polynomial coefficient degrees grow.
For m=2 this is precisely the rational-flow mechanism already in the repo,
now with the additional source-degree requirement stated and tested. We do
not call the old flow new or reuse it as an all-hypotheses counterexample.

### Geometry of the high-degree tangent directions

Let m=max(deg U,deg V)>=2, assume m<=d, and let U_m,V_m be the degree-m parts.
Their divergence vanishes, so there is a homogeneous K of degree m+1 with
U_m=-K_y,V_m=K_x. If 2m-2>d-1, (7) forces

    J(U_m,V_m)=det Hess(K)=0.                              (10)

For a nonzero binary homogeneous form K of degree n>=2, Hess(K)=0 implies
K=c ell^n for one homogeneous linear form ell. Here is a direct complex proof.
Write K=x^n f(y/x). Computation gives

    det Hess K = (n-1)x^(2n-4)
                  [n f f''-(n-1)(f')^2].                  (11)

At a root of f of multiplicity e, the lowest coefficient in the brackets is
proportional to e(e-n). Every nonzero root multiplicity is therefore n.
Since deg f<=n, either f is constant or f=c(t-a)^n. Both give a linear power.
No real positive-definiteness assumption is used.

Consequently every liftable top tangent in this high-degree window is a shear
vector: for ell=ax+by,

    (U_m,V_m)=c n ell^m(-b,a),       ell(U_m,V_m)=0.          (12)

Geometrically its arrows are parallel to the lines ell=constant. The magnitude
varies across those lines, but it does not move the coordinate ell itself.
The corresponding single homogeneous shear integrates exactly by id+tH and
has inverse id-tH. This is a sufficient class, not a classification of all
lower-degree tangents or all formal degree-bounded arcs.

**Essential countercontrol to overgeneralization.** The genuine automorphism

    F_t=(x+t y^2, y+t(x+t y^2)^2)

has degree at most 4 for every t. Its tangent at t=0 is (y^2,x^2), which is
not a single shear direction. Here m=2,d=4, so the inequality 2m-2>d-1 fails.
The higher coefficients supply the required corrections. A rule excluding
all non-shear tangents, regardless of their position in the degree budget,
would incorrectly reject this exact whole-plane family.

## 3. A positive known-type endpoint: separated nonlinear degree bands

This section is a reconstruction of a shear mechanism, not a new general JC2
result. Sabatini's arXiv:0905.2927v1, Theorem 1 and Corollary 1(i), give related
real divergence-free and degree-gap statements. The complex proof below is
supplied separately; a real theorem is not silently transplanted to C.

Suppose F=id+H, H(0)=0, DH(0)=0, Jac F=1, and all nonzero terms of H have
degrees between m and d, where m>=2 and d<2m-1. The identity

    div H + J(H1,H2)=0

has terms of degree <=d-1 and >=2m-2, respectively, so both terms vanish
separately. We show that a polynomial H with div H=J(H1,H2)=0 is a shear,
up to its constant part (zero under our normalization).

If H is nonconstant, the closure C of its image is an irreducible affine curve,
since J(H1,H2)=0 in characteristic zero. A suitable affine source line maps
nonconstantly to C. Its projective normalization is rational, because the map
extends from P1 to a nonconstant map to that smooth projective curve (equivalently
use Riemann--Hurwitz). The finite normalization of C embeds into C[x,y]: its
functions are integral over C[H1,H2] and lie in C(x,y), so source normality
puts them in C[x,y]. It cannot have nonconstant units. An affine rational
smooth curve is P1 minus finitely many points; two or more punctures would
give a nonconstant unit. Its normalization is therefore A1. Write

    H1=f(h), H2=g(h),       h in C[x,y].

Divergence gives f'(h)h_x+g'(h)h_y=0. Treat z as a new variable. The polynomial
f'(z)h_x+g'(z)h_y vanishes upon substitution z=h, hence is divisible by h-z.
Over C(z)[x,y] its source degree is <=deg h-1, so it is zero. Since at least
one of f',g' is nonzero, this forces h_x,h_y to be constant-linearly dependent
(the ratio lies both in C(z) and C(x,y), whose intersection is C). Thus h is
a polynomial in ell=ax+by. It follows that H1=F0(ell),H2=G0(ell), and divergence
says a F0'+b G0'=0. The zero constant part gives a F0+b G0=0. Hence

    H=phi(ell)(-b,a),
    F^(-1)=id-H.                                            (13)

The identities ell(id±H)=ell verify BOTH inverse compositions directly.
This supplies an all-degree positive calibration for the deformation direction.
It does not produce the degree-gap premise for an arbitrary Keller pair.

## 4. Exact remaining question and next admissible task

The formal-to-polynomial gap should not be attacked by more finite parameter
jets without their degree budget. At higher parameter order j, one must solve

    div H_j = -sum_(a+b=j, a,b>=1) J(U_a,V_b),
    each H_j in the SAME S_d^2.                             (14)

A source-dependent degree cap turns (14) into genuine compatibility conditions.
The first admissible continuation is a theorem controlling these high-degree
quadratic terms and allowed homogeneous shear factorizations while keeping one
uniform degree budget. It must distinguish exact arcs from finitely many jets
and transport the whole original pair, not only its tangent. A proof that all
normalized degree-d Keller maps fall in a terminating shear reduction is NOT
available here. The scaling path F_t(z)=t^-1 F(tz) does not make that theorem
automatic: it is a bounded-degree path, not a factorization or an inverse.

The coordinate-orbit barrier in Section 1 also blocks a dishonest shortcut:
one cannot promise a degree-lowering automorphism for the literal RNS source
without overcoming its proved orbit bound. A different coefficient-space
argument would need a new construction, not a relabelled coordinate move.

No accepted proof gate is changed. No success probability is assigned. The
useful outputs are the complete scoped orbit barrier, a real degree-sensitive
second-order obstruction, and known-type positive calibration, with their exact
unproved all-order/global-source adapters exposed.

## Sources and read depth

- Neumann--Wightwick, *Algorithms for polynomials in two variables*,
  https://arxiv.org/html/math/9911104v1 , section 1, Theorems 1.2--1.3 and
  strict normal form; section 2 explains the rooted geometric information.
  A theorem for one polynomial is not used as an unproved pair theorem here.
- Moskowicz, *A variation on Magnus' theorem and its generalizations*,
  https://arxiv.org/html/1810.08202v2 , Theorem 1.1, 2.2, 2.6 and the
  source-shear proof. The gcd filter already occurs in the repo's
  `rns-degree-filter-20261002/result.md`; no novelty claim.
- Sabatini, *Real divergence-free Jacobian maps are shear maps*,
  https://arxiv.org/pdf/0905.2927 , v1, Theorem 1 and Corollary 1(i),
  printed pp.5--7. PDF parsed text read; page-image retrieval was attempted
  but failed in this session. Section 3 above has its own complex proof.
- Source and failure provenance are in `sources.json` and
  `docs/research-reset-20261004.md`. These are selective reads, not an
  exhaustive audit of all repository proofs or the entire literature.

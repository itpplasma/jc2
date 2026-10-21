# Unconditional realization and the first finite local obstruction

Read base: 51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3.
Author proofs and self-checks; independent review and promotion belong to the controller.

**VERIFIED verdict: LOCAL OBSTRUCTION FOUND at parameter type (2).**
For polynomial maps with an actual missing prime, mixed values (-M,a), and
v(J-kappa)>=1, necessarily **e>a-M**. Thus independently prescribing every
positive e is impossible when a>M. Section 2 below also removes the
coprimality condition unconditionally, with explicit polynomial realizations
for every M,a and every e>=max(1,a-M+2), residue degree one, and line image.
Section 5 records the exact computations and scope limits.

**VERIFIED BEFORE/AFTER:** the full hypothetical Keller counterexample class
is restricted by e>a-M at every affine mixed missing prime. In particular
the numerical profiles a>M and 1<=e<=a-M are removed. They are not removed
by the inequalities listed in PLAN.md section 2. This is a restriction on
profiles, not an assertion that a Keller source realizing one existed.
The remaining profiles and JC2 remain open. No novelty beyond the checked
repository comparison is claimed.

## 1. Frozen frontier and scope

**HYPOTHESIS tested:** every independently chosen positive normal index e,
unequal mixed values (-M,a), and finite Keller order can be polynomially
realized. The first missing implication in the previous packet was abstract
profile => actual polynomial source with an actual full-normalization prime.
Its section 4 starts with a hypothetical Keller source; it cannot supply
unconditional examples. Its section 5 supplies unconditional coprime examples
only at linked indices e=a+(n-1)M.

**VERIFIED loss audit:** v(J-kappa)>=1 retains a nonzero Jacobian residue,
hence the source-volume order, but forgets all higher nonzero defects. The
normal index cannot be separated from that volume order. We keep one literal
S=C[x,y], both complete polynomial outputs, and the full normalization of
their own target ring. No exact global Keller identity is asserted for the
constructed maps. K is a positive integer; a requested nonpositive depth is
covered by choosing depth 1. Multiplying Q by kappa transports J=1 to any
specified kappa in C*.

**VERIFIED nearest failures checked:** the supplied local-realization packet
in full; weighted-pole-descent sections 1--7; balanced-missing-prime-exclusion
sections 1--3; and mixed-cofactor-polynomial-cost scope and review. The latter's
M-a>=2e+1 concerns target-infinity W, not affine E, and is not transferred.
The configured idea search returned no match. No job ID was supplied with
this worker allocation; the explicit task is the selected question.

## 2. All mixed values, including gcd(M,a)>1

**VERIFIED theorem A.** Let M,a>=1 and

    e>=max(1,a-M+2).

For every K>=1 there are actual polynomial P_K,Q_K in C[x,y], with
nonconstant Jacobian, and a missing height-one prime of the full normalization
of C[P_K,Q_K] in C(x,y), such that

    v(x)=-M, v(y)=a, v(Q_K)=e, res(P_K)=z,
    boundary image Q_K=0, residue degree f=1,
    v(J(P_K,Q_K)-1)>=K.

There is no gcd restriction. The completed field is literally C(z)((t)),
with t and z rational functions in x,y. Here and below such a rational chart
is a calculation device; the final outputs are polynomials.

**VERIFIED construction and proof.** Put d=gcd(M,a), m=M/d, b=a/d.
Choose r>=0,s>=1 with bs-mr=1. Such a choice follows from Bezout, adding
(b,m) if needed. Set

    w=x^b y^m, T=x^r y^s, t=w-1,
    L>=max(ceil(r/b),ceil(s/m)),
    B=x^(bL-r)y^(mL-s), D=B t^d,
    z0=t^d/T=D/w^L,
    n=e-(a-M)-1>=1,
    z=(z0-1)/t^n.

The exponent determinant is -1, and the rational inverse chart is

    w=1+t, z0=1+t^n z, T=t^d/z0,
    x=t^(-M) z0^m (1+t)^s,
    y=t^a z0^(-b) (1+t)^(-r).                         (2.1)

Thus C(x,y)=C(t,z), not a proper subfield, and the t-adic valuation is
normalized with residue field exactly C(z). In particular t itself has
value 1 even when M,a have a common factor. Also w,D have residue 1;
D=w^L z0 and B=t^(-d)w^L z0. Crucially,

    t^(-1)=B t^(d-1)/D,
    z=(D-w^L) B^n t^(n(d-1))/(w^L D^n).              (2.2)

The numerator in the latter expression is a polynomial of value zero.
For any q>=1, replacing w^(-L) and D^(-n) by their degree-(q-1)
binomial expansions about w=1,D=1 produces a polynomial p_q in x,y with

    v(p_q-z)>=q, res(p_q)=z.                         (2.3)

This follows from v(w-1)=1 and v(D-1)>=1, with no analytic convergence
claim. These inversions use units of residue 1 only. Inverting t directly
as a source operation would be invalid; (2.2) supplies its polynomial
numerator and unit denominator.

Direct differentiation of the full inverse chart gives

    dx wedge dy=-t^(e-1) A(t,z) dt wedge dz,
    A=(1+t^n z)^(m-b-1)(1+t)^(s-r-1), A(0,z)=1.     (2.4)

Let A_N(t,Z) be its Taylor polynomial through t-degree N. Its coefficients
are polynomials in Z over Q, for all integer exponents above. Define

    q_N(t,Z)=integral_0^t u^(e-1) A_N(u,Z) du,
    Q=q_N(t,p_q), P=p_q (1+Q^c),
    q>=K, N>=K-1, c>=1 with ce>=K.                  (2.5)

Both complete outputs are polynomials in the SAME original x,y. Before
the last factor in P, the exact chain rule in (t,z) yields

    J(p_q,Q)=(partial_z p_q) A_N(t,p_q)/A(t,z).       (2.6)

Differentiation in z does not decrease t-order. Hence (2.3), the Taylor
remainder, and A(0,z)=1 give v(J(p_q,Q)-1)>=min(q,N+1)>=K.
Moreover v(Q)=e with leading coefficient 1/e. Finally

    J(P,Q)=(1+Q^c)J(p_q,Q).                         (2.7)

It still agrees with 1 to order K and is nonconstant: Q is nonconstant,
J(p_q,Q) is a nonzero polynomial, and degrees of nonzero polynomial products
add. This last step guarantees non-Keller status without assuming JC2.
It changes neither the residue of P nor v(Q).

**VERIFIED actual full-normalization prime.** Write R=C[P,Q], F=Frac R,
and A_R for its integral closure in C(x,y). The nonzero Jacobian gives
algebraic independence, so C(x,y)/F is finite. Since R lies in O_v, integral
closedness of O_v puts A_R inside O_v. Normalization is finite over R.
The contraction of m_v to R is exactly (Q), because res(P)=z is transcendental.
Its contraction p to A_R is height one (the residue extension over C[z] is
finite and has transcendence degree one). The DVR (A_R)_p is dominated by
O_v in the same fraction field, so they coincide: writing every element of
the field as a power of a uniformizer times a DVR unit proves this directly.
Consequently the residue field is C(z), the residue degree is 1, and the
target normal index is v(Q)=e, including e=1 when the range allows it.
Since v(x)<0, S is not contained in this DVR. Also A_R is contained in S:
an element integral over R is integral over S and S is integrally closed.
If a prime of S lay over p, localizing would include the DVR in S_q;
an element x of negative DVR value would force its uniformizer to be a
unit in S_q, a contradiction. Thus p is genuinely missing on the actual
full normalization of THIS pair. No earlier normalizer is reused. QED.

**VERIFIED finite observations on this constructed datum.** The compatible
formal pair is P_infinity=z and Q_infinity=integral t^(e-1)A(t,z)dt.
For fixed source derivative order r0 and observation depth H, choose
q,N+1,ce>=H+r0(a+n+1). Indeed (2.2) gives
v(t_x)=M, v(t_y)=-a, v(z_x)>=M-n-1,
v(z_y)>=-a-n-1. Each source differentiation loses at most a+n+1 orders.
Thus every prescribed D_(H,r0) of THIS formal pair is matched. This is not
realization of an arbitrary externally prescribed marked D_(H,r0).

## 3. Obstruction: the normal index cannot be independent

**VERIFIED theorem B.** Let P,Q in C[x,y] be dominant, E an actual affine
missing prime of their full normalization, and v its normalized valuation.
Suppose v(x)=-M<0<v(y)=a, and v(J(P,Q)-kappa)>=1 for kappa!=0.
If e is the normal index over the target image curve, then

    e>a-M.                                                       (3.1)

This uses only the Jacobian residue, actual polynomial membership of BOTH
outputs, and the actual finite normalization. It allows any residue degree,
any irreducible target image curve, and e=1. It does not use an exact global
constant Jacobian or a degree bound.

**VERIFIED proof, volume inequality.** At the generic smooth point of the
image curve choose a target uniformizer h and separating tangential function u.
Their pullbacks have v(h)=e and nonconstant residue u. Characteristic zero
makes the generic residue extension separable; consequently
v(dP wedge dQ)=e-1. Since v(J)=0, v(dx wedge dy)=e-1 as well.
In a completed generic DVR chart write

    x=t^(-M)(alpha+O(t)), y=t^a(beta+O(t)),

where alpha,beta are nonzero residue functions. Differentiating shows

    v(dx wedge dy)>=a-M-1,
    leading coefficient= -M alpha beta'-a alpha' beta.           (3.2)

Hence e>=a-M. If e<a-M the contradiction is immediate, independently
of any choice of polynomials.

**VERIFIED proof, equality exclusion using polynomial membership.** Suppose
e=a-M, which is only relevant when a>M. Put d=gcd(M,a), b=a/d,m=M/d.
The coefficient in (3.2) is nonzero precisely when
theta=alpha^b beta^m is nonconstant. It is then transcendental over C.
Every homogeneous polynomial for weights wt(x)=-M,wt(y)=a evaluates to
a nonzero monomial times a nonzero Laurent polynomial in theta; distinct
monomials of equal weight differ by powers of x^b y^m. There is therefore
NO cancellation at the lowest weight of any nonzero source polynomial.
All rational-function values would be multiples of d, forcing d=1 since
v is normalized on C(x,y).

Because P,Q have nonnegative v, every monomial in them has nonnegative
weight. In particular neither contains x or any positive pure power of x.
Their constant source-Jacobian coefficient is therefore zero. Since J has
nonnegative value, it too has no negative-weight monomials. Its weight-zero
monomials are exactly (x^a y^M)^j, j>=0. With zero constant coefficient,

    res(J) in theta C[theta],

which cannot equal a nonzero constant when theta is transcendental. This
contradicts res(J)=kappa, and proves the strict inequality. QED.

**VERIFIED second reconstruction of the equality step.** At this monomial
valuation P,Q belong to C+yC[x,y]. Write P=c+yA,Q=d0+yB. Then
J=y(A_x B-A B_x)+y^2 J(A,B), so every Jacobian monomial contains y.
A weight-zero polynomial monomial containing y has exponents (aj,Mj)
with j>=1. Therefore its residue is a positive power of theta. This gives
the same impossibility without relying on an unexamined leading-J formula.

## 4. First stop and the reviewed balanced exclusion

**VERIFIED first failed profile type:** (2), arbitrary positive index
independent of (-M,a). For example (-1,3,e=1) and (-1,3,e=2) cannot occur
for ANY polynomial map with v(J-kappa)>=1 at such an actual missing prime.
This is an unequal mixed profile. The listed affine bound
e<=M(deg G-3) permits it at large degree; W-dependent inequalities do not
apply to E. It is a finite local obstruction, not a failure of our ansatz.

**VERIFIED balanced calibration:** when a=M, (3.1) just says e>0 and adds
nothing. The existing exact control (5.3) has a=M=e=1 and arbitrarily high
finite Keller order, consistent with (3.1). The reviewed balanced exclusion
uses the exact SAME global constant-J identity and is not contradicted.
Theorem A also constructs balanced finite-order controls, but those are not
claimed to survive that reviewed EXACT-Keller exclusion.

**VERIFIED stop:** no all-profile claim for f>1, non-coordinate curves,
several primes, or target-infinity W is made. The obstruction has already
refuted R with its stated independent-index quantifier. Target polynomial
automorphisms with explicit polynomial inverses transport theorem A to their
coordinate-curve images and multiply J by their nonzero constant determinant;
this does not cover arbitrary irreducible curves.

**HYPOTHESIS / first unproved implication left:** which additional indices
e>a-M, especially gcd(M,a)>1 at e=a-M+1>0, and arbitrary prescribed marked
finite data admit polynomial realizations? This packet does not infer an
answer from the necessary inequality or from its constructed subclass.

## 5. Exact checks and the class of arguments refuted

**VERIFIED executable scope.** check.py uses exact SymPy arithmetic over Q.
It checks the rational inverse, full source wedge, polynomial construction,
unit inversion error, independent differentiation in the original x,y, final
Jacobian error, normal index, and residue map for

    (M,a,e,K)=(1,3,4,2),(2,4,4,2),(2,2,2,2),
              (4,2,1,2),(6,4,1,2),(3,6,5,3).

The index-one noncoprime cases show that no ramification assumption was
introduced. Sign-mutated outputs are rejected. Dropping the correction terms
in a sharp control is rejected at the requested higher order. The checker
also tests true polynomial automorphisms (x+y^m,y+(x+y^m)^k), their four
inverse identities, and the failure of their actual affine-boundary premise.
The universal inverse formulas are y=Q-P^k and x=P-(Q-P^k)^m.

**VERIFIED sharp positive-sum and balanced calibrations.** For every integer
a>=1, let U=1+x^a y and

    g=x U, H_N=-(y/a) sum_(j=0)^N U^j.

Direct geometric summation and differentiation give

    J(g,H_N)=1-((N+a+1)/a) U^(N+1).

In the rational chart x=1/t, y=(zt-1)t^a we have g=z, v(y)=a,
v(H_N)=a and v(U)=1. The same center/DVR argument gives its actual missing
prime, f=1, and e=a=a-M+1 for M=1. Thus (3.1) is sharp, including on unequal
positive-sum profiles, while a=1 is exactly the prior balanced control (5.3).
The checker verifies a=1 and a=3 through depth 4. This proof is a family,
not extrapolation from those two computations.

**VERIFIED negative actual-prime controls.** In the raw chart x=1/t,
y=zt^3, the pair (x^3 y,x^2 y) has P=z, normal index e=1, and J=x^4 y
of value -1. The pair (x^3 y,xy) has P=z, normal index e=2=a-M, and
Jacobian residue 2z. Both have actual missing full-normalization primes by
the center/DVR argument. They show separately why the volume step requires
v(J)=0 and why the equality step requires CONSTANT nonzero residue, rather
than mere invertibility in O_v. Neither meets v(J-kappa)>=1.
The exact monomial-bracket screen through exponents 7 calibrates the second
equality proof; the complete proof in section 3 has no cutoff.

**VERIFIED unconditional refutation scope.** Theorem A kills a universal
impossibility claim whose only inputs are one affine missing prime with
f=1, line image, mixed values (-M,a), an index in its stated range, and any
fixed depth of the displayed formal Keller data and finitely many source
derivatives, with no bound on degree. It does so with actual polynomial maps,
independently of existence of a hypothetical Keller map. The sharp family
adds M=1,e=a to that scope. These examples do not refute restrictions using
an exact global constant Jacobian, a degree bound, additional unprescribed
finite data, simultaneous places, or target infinity. Theorem B itself is a
finite local obstruction outside the realized range. Therefore a blanket ban
on finite-local-data arguments would be false.

**VERIFIED execution limits.** checks.json and check.log record 109 passing
exact checks; freeze.json records the script/input/artifact hashes and rerun command.
No unexpected computational failure occurred. The initial directory listing
reported the absent owned directory; mkdir created it before the first write.
All result labels are author-checked, not independent acceptance. No external
source, other model, subagent, cluster, Git mutation, or shared-file write was
used. Investigation stopped at the proved obstruction, as requested.

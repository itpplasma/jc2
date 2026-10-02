# Intrinsic degree obstruction to a field-preserving polynomial replacement

DISCOVER -> exact scoped no-go; no inverse or global parent promotion.
2 October 2026. Scratch only. Controller owns review and integration.

## Actual source and reviewed input

Retain ONE actual Keller pair in S=C[x,y], R=C[P,Q], K=Frac(R),
L=Frac(S), with J(P,Q)=kappa!=0 and the reviewed primitive r2s3g1
source. In particular p>q>=2, gcd(p,q)=1, D=p+q, M=x^p*y^q, and

    beta*a!=0,
    deg P=2D, P_top=M^2,
    deg Q=3D, Q_top=beta*M^3,
    U=Q^2-beta^2*P^3-2*beta*a*P,
    deg U=D+2, U_top=eta*M*xy, eta!=0.

The exact initial-ring and canonical-basis theorem in the reviewed
source-constraints-20261002/graded-field.md is the substantive input.
Every element of R has a unique finite expansion in

    P^i*Q^j*U^k, i,k>=0, j=0,1,

whose distinct monomials have distinct actual source leading monomials
beta^j*eta^k*M^(2i+3j+k)*(xy)^k. Thus their degrees do not cancel and

    deg(P^i*Q^j*U^k)=2D*i+3D*j+(D+2)*k.           (1)

Only that reviewed exact basis, not normality of a graded degeneration,
is used below. The target variables r,s in C[r,s] are distinct from
source x,y and from the reduced degree integers.

## 1. Polynomial source elements of K are exactly R

This statement holds for ANY polynomial plane Keller pair, independently
of the primitive degree hypotheses:

    S intersect K = R.                            (2)

Proof. Write a nonzero element of S intersect K as
a0(P,Q)/b0(P,Q), with a0,b0 in C[r,s] coprime. If b0 is constant,
the element is already in R. Otherwise choose an irreducible factor
g of b0. Algebraic independence of P,Q makes g(P,Q) nonconstant,
so it has an irreducible source factor h in S. Polynomiality of the
rational expression makes h divide a0(P,Q) as well.

The source curve h=0 is therefore mapped by (P,Q) into V(g,a0).
Since g and a0 are coprime plane polynomials, that target set is finite
(possibly empty). The image of an irreducible curve in a finite set is
one point (r0,s0). Hence h divides P-r0 and Q-s0. Writing both as
h times polynomials shows h divides J(P,Q), contradicting kappa!=0.
Thus b0 cannot be nonconstant. The zero element is already in R.

No finiteness, properness, or polynomial inverse is assumed here; the
source curve cannot be contracted because the actual Jacobian is a unit.

## 2. Exact minimum for all constant-J pairs lying in R

**Theorem.** Let F,G be ANY actual source polynomials in R with
J(F,G)=c in C*. They need not generate R or be obtained by a known
target automorphism. Then

    min(deg F,deg G)>=2D,
    max(deg F,deg G)>=3D,
    deg F+deg G>=5D.                              (3)

The bound is attained by P,Q. In particular this theorem does not invoke
JC2 for another target pair or use Jung's theorem.

Write F=f(P,Q), G=g(P,Q). The actual chain rule and algebraic independence
give

    J(F,G)=kappa*J_(r,s)(f,g)(P,Q),
    J_(r,s)(f,g)=c/kappa in C*.                   (4)

Both F,G are nonconstant. Suppose 0<deg F<2D. Since D>=5, (1) excludes
every monomial containing P or Q and every U^k with k>=2. Thus

    F=alpha*U+z, alpha!=0.

The corresponding target polynomial is

    f(r,s)=alpha*(s^2-beta^2*r^3-2*beta*a*r)+z.

It has a critical point: set s=0 and choose any root of
3*beta^2*r^2+2*beta*a=0. Its two first derivatives vanish there, so
J_(r,s)(f,g) vanishes there for every polynomial g, contrary to (4).
The same argument applies to G. Hence both source degrees are at least 2D.

Now suppose BOTH degrees are below 3D. Formula (1) excludes every basis
monomial with j=1, so F,G lie in C[P,U]. Write F=f1(P,U),G=g1(P,U).
Direct source differentiation gives

    J(P,U)=2*kappa*Q,
    J(F,G)=2*kappa*Q*J_(r,u)(f1,g1)(P,U).         (5)

The nonconstant polynomial Q cannot divide the nonzero scalar c in S.
This contradicts (5). At least one degree is therefore at least 3D,
proving (3). No component change or source-field transport occurred.

## 3. Consequence for the lower-degree triple mechanism

Combining (2),(3), every polynomial source Keller pair F,G satisfying

    deg F+deg G<5D

must have at least one component outside K. Equivalently, no strictly
lower-total-degree polynomial Keller replacement can preserve the actual
target field K or stay inside R, even without a target-automorphism claim.

The source approximate-root polynomials W,A,B,Z3,Z5 all have degree<=D
(W has degreeD and the rest have degree<D). Formula (1) shows every
nonconstant member of R has degree>=D+2. Thus all these nonconstant
lower polynomials lie outside K. Their smaller degrees and the Poisson
Bezout identity do not supply a field-preserving descent.

This is a scoped no-go, not the claim that a field-changing replacement
is impossible. A successful lower-degree construction must additionally
prove that its new field K'=C(F,G) retains noninverse behavior. Constant
Jacobian alone cannot do that: the original source pair x,y is a trivial
smaller constant-J pair and generates L. Neither K'=K nor preservation
of mu=[L:K] can be inferred from elementary operations on W,A,B.

## 4. No component retaining the primitive top W can participate

There is a further exact actual-source obstruction. Let T0 be ANY
polynomial with top c0*M, c0!=0; W is one such polynomial. Then T0
has no polynomial constant-nonzero-Jacobian mate in S.

Indeed suppose J(T0,T)=c!=0. T is nonconstant. Since D>=5,
D+deg T-2>0, so the leading Jacobian must vanish:

    J(M,T_top)=0.

Termwise on monomials,

    J(M,x^i*y^j)=(p*j-q*i)*x^(p+i-1)*y^(q+j-1).

Distinct inputs have distinct images, and gcd(p,q)=1 gives the
polynomial kernel C[M]. Thus T_top=c1*M^j, j>=1. Subtracting
(c1/c0^j)*T0^j from T leaves the Jacobian unchanged and strictly
decreases its degree. Repeating eventually gives a constant T or a
nonconstant T of degree below D. The former has zero Jacobian; the
latter cannot have a nonconstant leading form in C[M]. Contradiction.

Consequently any proposed pair using W, or a perturbation W+H of
ordinary degree H<D, is excluded even if it changes K. Lower-degree
elementary corrections to the W component cannot evade this obstruction.

## 5. Polynomial operations confined to any two low generators fail

Use additionally the reviewed odd-remainder and edge-strip conclusions:
every surviving endpoint has D>=7, t=deg A>4D/5, and, writing F=A_top,

    generator     degree          top, up to a nonzero scalar
    W             D               M
    A             t               F
    B             2t-D            F^2/M
    Z3            3t-2D           F^3/M^2
    Z5            5t-4D           F^5/M^4.

The kernel calculation above gives J(M,F)!=0, since 0<t<D. Their
leading exponent vectors in the rational monomials M,F are respectively

    (1,0), (0,1), (-1,2), (-2,3), (-4,5).

Every pair of distinct vectors has nonzero determinant. For any such
pair (i,j),(k,l), differentiation in the source rational field gives

    J(M^i*F^j,M^k*F^l)
      =(i*l-j*k)*M^(i+k-1)*F^(j+l-1)*J(M,F)!=0.

Thus every two distinct generators H1,H2 in the displayed list have
independent leading forms and

    deg J(H1,H2)=deg H1+deg H2-2>0.

For positivity, Z3 has degree 3t-2D>2D/5>=14/5, hence at least 3,
and Z5 has degree at least 1; all other displayed degrees are larger.
So every pair has degree sum>2. In particular every J(H1,H2) is a
nonunit of S, not just a potentially nonconstant expression.

For any f,g in C[H1,H2], the actual chain rule gives

    J(f,g)=J(H1,H2)*J_(u,v)(f0,g0)(H1,H2).

A nonunit polynomial cannot divide a nonzero scalar. Therefore NO
polynomial Keller replacement can have BOTH outputs in any such
two-generator subring. This includes arbitrary polynomial operations
on A,B, on B,Z3, on Z3,Z5, and all other displayed pairs; it does not
require their new field to equal K.

There is also no affine two-output coupling of all five generators.
Their degrees are strictly descending:

    D>t>2t-D>3t-2D>5t-4D.

For two affine combinations with nonzero Jacobian, constant target row
operations put their coefficient rows in echelon form. Their highest
generators are then distinct and have nonzero coefficients; all other
terms have strictly lower degree. The preceding independent-top-form
calculation makes their leading Jacobian nonzero of positive degree,
contradicting a constant Jacobian. These row operations preserve the
constant-nonzero-Jacobian property, so they cannot hide an exception.

This does not exclude NONLINEAR polynomial outputs involving three or
more generators, other source polynomials, or coefficients outside C.
Those operations must genuinely use the actual source relation and,
if total degree decreases, separately carry noninverse behavior across
the mandatory target-field change.

No general d/e/g endpoint, q=1 source, missing branch, protected host,
or stopped campaign is changed. The first required new premise is an
actual field-changing construction with rigorous noninverse transport
and components avoiding the primitive W top and the two-generator
subrings above. Within the five-generator ring, its two outputs must
collectively use at least three generators, and at least one output
must be nonlinear in those generators. No monomial involving three
generators is asserted to be necessary. A different contradiction for
the original complete source system remains possible.

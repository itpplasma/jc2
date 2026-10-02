# Joint rational-chart sector and independent source-admission review

Worker evidence only; no controller promotion. No compliant multiple-common-zero
counterexample is asserted. This concerns rational radial charts, a stricter
sector than arbitrary commuting polynomial divergence-one fields.

## Frozen evidence

Base `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; full tracked worktree patch
`git diff --binary HEAD` SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The mathematical inputs are the delegated hypotheses, tracked mathematical
contract, and the source-admission author artifact independently reviewed below.
That sole untracked author input has SHA256
`c7b326c728f22ebcd6b019fdc86ec1b6d7af8f395b546736fa8baa0b0fc3f23d`.
Exact checker `/tmp/jc2-joint-birational/check.py` SHA256
`f564dc85b5042c5eef8aa6f7e3423181f74020c2eb2f1919099d0ac0453cd78c`.
All equations and independent mathematical oracles are recorded here.

Let A,B be polynomial on the whole C^2, commute, have divergence one,
and be generically independent. Set D=det(A,B). Required common zeros are
finite and nonempty, with simultaneous derivatives diag(1,0),diag(0,1).
A rational radial chart means nonzero rational U,V with

    A(U)=U, B(U)=0, A(V)=0, B(V)=V.

For the birational construction obligation its inverse must also be rational.
All divisor statements below concern the complete affine plane, not a chart
obtained by removing inconvenient components.

## Exact rational-chart restrictions

Writing J=Jac(U,V), evaluation gives JD=UV. Lie derivatives of dU wedge dV
give A(J)=B(J)=0, because each source and target divergence is one.
Generic independence forces dJ=0. Hence J is a nonzero constant j and

    D=UV/j,    dlog(U) wedge dD=dx wedge dy.                 (1)

These identities require no node hypothesis and do not require birationality.
The determinant identities A(D)=B(D)=D imply

    A-B=(D_y,-D_x).

Here is a divisor restriction stronger than the single-field invariant-J
condition. Every zero/pole component F of U is invariant under both A and B:
at a generic smooth point write U=F^a u, a nonzero integer and u a unit;
A(U)/U=a A(F)/F+A(u)/u is regular, forcing F to divide A(F).
The same argument applies to B and to V.

There are no such components outside {D=0}. If F does not divide D,
the residue of (1) along F is a d(D|F)=0. Thus D restricts to a nonzero
constant on that irreducible curve. Since A is tangent to F, A(D)|F=0,
contradicting A(D)=D. Consequently all zeros and poles of both U,V are
supported on determinant components.

D is squarefree. At a generic smooth point of a component F^m of D,
write D=F^m g and dlog(U)=a dF/F+eta, with eta regular. Then

    dlog(U) wedge dD
      =F^(m-1)[a dF wedge dg+m g eta wedge dF]+F^m eta wedge dg.

For m>=2 this vanishes along F, contradicting (1). This is a valuation
argument for every component, including negative orders of U.

Since D is reduced, its affine singular locus is finite. Local flows of A,B
preserve {D=0} and its singular locus, and therefore fix each singular point.
Conversely a common zero gives D=0 and dD=0 from A-B=H_D.
Thus the complete common zero set is exactly Sing(D).

At a required common zero z, the lowest homogeneous part of D is a nonzero
multiple of XY, so D has two smooth transverse local branches f,g.
Choose f with normal joint weights (1,0), and g with weights (0,1).
The fields preserve both branches. Because all chart divisors are supported
on D, locally U=f^a g^b u, u an analytic unit. Evaluating logarithmic
character equations at z gives a=1,b=0: A(u)(z)=B(u)(z)=0 and the normal
cofactors are exactly the stated derivative weights. From UV=jD the orders
of V are (0,1). Hence U,V are regular at every required common zero and
have a nonvanishing local Jacobian there.

A self-node on one global irreducible determinant component is also impossible:
the rational order of U would be the same on both local branches, whereas
the character equations require orders (1,0). All nodes therefore join distinct
components; intersecting components receive opposite orders 1 and 0.

It follows that every polar determinant component of a rational chart must
be smooth and disjoint from every other determinant component. Otherwise an
intersection or self-singularity would be a common zero and the preceding
local order calculation would forbid the pole. Thus poles cannot be hidden
at the positive common nodes. If every determinant component meets a node,
all orders of U,V are nonnegative and U,V are polynomials; then the chart
is a polynomial Keller pair. This last admission does not infer an inverse
for an arbitrary dominant Keller map.

## Infinite isolated-hyperbola mechanism excluded

The natural isolated polar components xy=a, a nonzero, are disjoint from
the coordinate-axis node. None can be appended through a determinant

    D=f(t), t=xy, f(t)=t F(t),

with F nonconstant having nonzero roots. In fact A(D)=D gives

    A(t)=f(t)/f'(t).

Since A is polynomial, evaluation at y=1 proves f' divides f in C[t].
Write f=c product(t-a_i)^m_i with k distinct roots. The degree of
f'/gcd(f,f') is k-1, so f'|f implies k=1. Because f(0)=0, necessarily
f=c t^m. In the rational-chart sector D is squarefree, giving m=1.
Thus D=xy F(xy) supplies no additional determinant components whatsoever.
This excludes all degrees in this specified mechanism; it is not a finite
search and does not exclude general smooth isolated plane curves.

## Exact negative control: canonical poles with a bad common node

Take U=x/(1+x), V=(1+x)^2 y, with J=1 and rational inverse
x=U/(1-U), y=V(1-U)^2. The whole-plane polynomial pullbacks are

    A=x(1+x) partial_x-2xy partial_y,
    B=y partial_y,
    D=x(1+x)y.

They commute and both have divergence one. Individual affine zero sets are

    Z(A)={x=0} union {(-1,0)},    Z(B)={y=0}.

The complete common zero set is {(0,0),(-1,0)}. At the origin the required
pair derivatives hold. At (-1,0) they are diag(-1,2),diag(0,1), so the
ALL-common-node hypothesis fails. This is not an admissible counterexample.
Its pole component x=-1 meets y=0 at precisely the bad node.

For every r,s>0, the generic positive combination rA+sB has exactly these
two zeros, with eigenvalues (r,s) and (-r,s+2r), respectively. No individual
zero divisor or exceptional saddle has been deleted. For general joint
pairs one must separately retain additional zeros of rA+sB on smooth D:
at such a zero, E(D)=(r+s)D and div(E)=r+s force eigenvalues (r+s,0).
Thus common-node hypotheses alone do not transfer to an ALL-positive claim
about every zero of a positive combination.

The exact checker differentiates the chart, reconstructs both fields,
checks commutation/divergence/determinant/cofactor identities, solves the
complete common zero equations, and verifies both derivative pairs. It also
checks the nonpolynomial f/f' control for f=t(t-1), the positive D=xy case,
and a deliberately mutated determinant. The independent hand oracle is the
explicit inverse and the branch/derivative calculation above. All arithmetic
is over Q, variable order (x,y); only U,V and the displayed quotient use
denominators. There is no saturation that changes the affine support.

## Independent Sol review of polynomial source admission: PASS

Reviewed exact author artifact:
`sol-20261002-joint-source-admission.md`, SHA256
`c7b326c728f22ebcd6b019fdc86ec1b6d7af8f395b546736fa8baa0b0fc3f23d`.
The freeze is the base and tracked patch above, together with that exact
untracked input hash. Review performed by the distinct birational worker;
this is independent evidence, not controller promotion.

The claimed equivalence is correct with the explicit nonzero-P,Q condition:

1. Polynomial P,Q have joint characters (1,0),(0,1).
2. P,Q are a Keller pair and A=P D_P, B=Q D_Q for their translation lifts.

Independent reconstruction: the matrix evaluating dP,dQ on A,B is
`[[P,0],[0,Q]]`. Taking determinants gives J(P,Q)D=PQ; because P,Q are
nonzero polynomials and D is nonzero, J is nonzero. For A, the target action
on (P,Q) has divergence one, so Lie differentiation gives
A(J)=(1-div A)J=0, and likewise B(J)=0. Independence then implies dJ=0,
hence J=kappa is a nonzero constant. Solving the two 2-by-2 evaluation
systems uniquely yields

    D_P=(Q_y,-Q_x)/kappa, D_Q=(-P_y,P_x)/kappa,
    A=P D_P, B=Q D_Q.

Their bracket kills both P,Q, and invertibility of the Jacobian over the
rational function field forces that bracket zero. Their divergences vanish
by equality of mixed partials. Consequently the two scaled lifts have
divergence one. Conversely these exact lift formulas immediately give all
four character equations. No node, completeness, properness, or inverse
hypothesis enters this equivalence.

I also checked the author's reduction converse. With H_D=(D_y,-D_x),
`[A,H_D]=H_(A(D))-(div A)H_D=0`; thus B=A-H_D commutes with A and has
divergence one. Its determinant with A is A(D)=D. This part is exact too.

The independent nonlinear coefficient control is P=x+y^2,Q=y,kappa=1,
which gives A=(x+y^2,0), B=(-2y^2,y). Direct differentiation checks all
four characters, both divergences, the bracket, and JD=PQ. This control
illustrates the derivation; the equivalence itself follows universally
from the determinant and Lie identities, not from examples.

No counterexample to the criterion was found. A general dominant Keller
map is not inferred to be invertible. Obtaining polynomial joint characters
from weaker abstract joint-field or local-node data remains a separate
unproved admission row. The criterion exactly reconstructs the Keller
source once those characters exist.

## Remaining rational-chart block

The unresolved rational/birational construction must use a smooth isolated
determinant component supporting poles, disjoint from all common nodes.
No such component can be appended through D=xy F(xy). The argument does
not exclude a general isolated smooth affine curve or prove uniqueness of
common zeros for all rational charts, much less for all abstract joint
pairs. The source-admission criterion is independently verified, while
existence of its polynomial characters remains unproved from the abstract
hypotheses alone.

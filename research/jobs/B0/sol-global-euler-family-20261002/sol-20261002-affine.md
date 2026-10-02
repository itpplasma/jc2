# Full affine Lie lift: formal integrability and its first global gap

2 October 2026. Worker delta for B0_NEW_GLOBAL_INPUT.
Outcome: exact universal formal-action theorem, exact three-center source
detector, and a precise global-extension block. No marked sign or inverse
producer is claimed.

## Frozen inputs and scope

Campaign base and observed HEAD:
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Inherited campaign tracked-patch SHA-256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Observed tracked `git diff --binary` digest before writing this worker file:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty tracked patch). This file is a new worker artifact, not a promotion.

Read inputs: `docs/agent/mathematical-contract.md`,
`research/coord-20260926/proof-paths/b0-path.md`, and the reviewed
`weighted-euler-globalization-20261002/result.md` packet. The latter's
local-finiteness consumer stays conditional.

Quantifiers: every actual pair P,Q in S=C[x,y] with J(P,Q)=kappa!=0,
without RNS admission, genericity exclusions, degree cutoffs, or selected
boundary branches. Put R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K].
The formal-action theorem concerns the complete source ring S.
The separate detector additionally allows rational P,Q in C(x,y).

## 1. The full lift and all centers

Define

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

They are commuting polynomial derivations, satisfy
D_P(P)=D_Q(Q)=1, D_P(Q)=D_Q(P)=0, and form an S-basis of Der_C(S).
Their coefficient determinant is 1/kappa. The bracket vanishes because
it kills P,Q, and the Jacobian is a unit.

For every target polynomial vector field
V=f(p,q) partial_p+g(p,q) partial_q, its unique lift is

    V^~=f(P,Q)D_P+g(P,Q)D_Q.

The chain rule proves [V^~,W^~]=[V,W]^~. In particular this embeds the
six-dimensional affine Lie algebra, with translations D_P,D_Q and the
four fields P D_P, Q D_P, P D_Q, Q D_Q. Its divergence is the target
divergence pulled back; hence affine linear fields have constant
divergence equal to the trace of their target coefficient matrix.

For nonzero r,s and every center (a,b), set

    E_(a,b)=r(P-a)D_P+s(Q-b)D_Q.

Exact identities include

    E_(a,b)=E_(0,0)-r a D_P-s b D_Q,
    [E_(a,b),D_P]=-r D_P,
    [E_(a,b),D_Q]=-s D_Q,
    [E_(a,b),E_(c,d)]=r^2(c-a)D_P+s^2(d-b)D_Q.

These hold on the complete source, not just at the retained nodes.
They impose no finite bound on the iterates of x or y.

## 2. A universal algebraic formal affine action

Let A=I+U be a formal 2-by-2 matrix and b a formal target translation.
There are unique X,Y in S[[U_11,U_12,U_21,U_22,b_1,b_2]] satisfying

    (X,Y)=(x,y) modulo (U,b),
    (P(X,Y),Q(X,Y))=A(P(x,y),Q(x,y))+b.             (FA)

Proof: solve coefficient by coefficient in total parameter degree.
At every new degree the unknown correction is multiplied by the source
Jacobian matrix evaluated at (x,y). Its determinant is the unit kappa,
so the correction exists uniquely in S^2. This proves (FA) over S itself;
no denominators in source coordinates are introduced.

The formal substitutions are automorphisms: the inverse affine parameter
(A^-1,-A^-1 b) exists in the same parameter completion, and uniqueness
identifies the composite with (x,y). For two parameter sets, uniqueness
also proves

    alpha(g,alpha(h,(x,y)))=alpha(gh,(x,y)).

Differentiating at the identity gives exactly the preceding affine Lie
lift. Thus actual Keller sources have more than abstract brackets: a
unique formally integrated affine action with coefficients in S.

These coordinate series are algebraic over L(U,b). Indeed (FA) is the
generic-fiber base change of the generically finite source map. After
localization to its finite target open, that algebra has rank mu; the
chosen formal branch therefore has field degree at most mu. This is an
algebraic formal action, not a regular algebraic action on Aff_2 times X.

The first gap is extension across finite parameter divisors. Neither the
coefficient recursion nor its algebraicity gives coordinates in
S[U,b,det(I+U)^-1], or gives a complete translation/scaling flow.
Polynomiality of every infinitesimal generator does not bound the formal
series' parameter degree or prevent finite-parameter poles/branching.

## 3. Three-center polynomiality is an exact source detector

Assume now P,Q are rational with J(P,Q)=kappa!=0. For fixed nonzero r,s,
the following are equivalent:

1. E_(0,0), E_(1,0), E_(0,1) extend as polynomial vector fields on A2.
2. D_P,D_Q extend as polynomial vector fields on A2.
3. P,Q belong to C[x,y].

For 1=>2, subtract the three fields. For 2=>3, their coefficients give
all four partial derivatives of P,Q as polynomials. A rational function
whose two partial derivatives are polynomial is polynomial: integrate
its x derivative to a polynomial G; the difference lies in C(y), and
its y derivative is polynomial, so its rational one-variable remainder
has no poles and is polynomial. Finally 3=>1 follows from the formulas.

Consequently all-center extension rules out the named Laurent control
at precisely its missing affine row. On actual Keller sources it is
already equivalent input, not a newly produced completeness relation.

## 4. Same-source Laurent falsifier and exact failed row

Use the existing single Laurent source, n>=2,

    S_laur=C[x,y,1/x],
    P=1+x^-n, Q=-x^(n+1)y/n, J(P,Q)=1.

Its exact lifted translations are

    D_P=-(x^(n+1)/n)partial_x+((n+1)x^n/n)y partial_y,
    D_Q=-n x^(-n-1)partial_y.

All affine target fields and their formal action are regular on S_laur.
D_P even extends polynomially to A2. The centered E_(0,0) also extends
polynomially. But

    E_(a,b)=E_(0,0)-r a D_P+s b n x^(-n-1)partial_y

extends polynomially to A2 exactly when b=0. Its failed row is the same
source pole nu_(x=0)(P)=-n, equivalently the pole of D_Q there. No
unrelated control is spliced into this statement.

The formal P-translation already exhibits the global gap explicitly:

    x_t=x(1+t x^n)^(-1/n),
    y_t=y(1+t x^n)^((n+1)/n).

These are algebraic formal series with polynomial coefficients, satisfy
P(x_t,y_t)=P+t and Q(x_t,y_t)=Q, and obey the formal additive group law.
At t=-x^-n they have branching/poles. Their infinitesimal generator is
the polynomial Hamiltonian field D_P. Moreover

    D_P^j(x)=(-1/n)^j product_(k=0)^(j-1)(1+k n) x^(1+j n)

is nonzero for every j, with unbounded degrees. Thus even polynomial
Hamiltonian regularity and algebraic formal integration do not give a
complete algebraic translation action. This control is not a polynomial
Keller counterexample: D_Q and P fail the whole-plane extension test.

## 5. Surviving suffix and reopening condition

If the formal translation subgroup were shown to extend to a regular
Ga^2 action alpha on all X, the inverse suffix would be immediate.
Choose c in X and set

    g(z)=alpha(z-F(c),c), F=(P,Q).

Equivariance gives F composed with g=id. Thus g is a section of the
separated morphism F and is a closed immersion. Its image has dimension
two in the irreducible plane X, hence equals X. Therefore F and g are
mutual polynomial inverses, giving all four original-ring identities.

What is missing is a source theorem extending that formal action, not
the group law or the infinitesimal representation. Reopening requires
a new argument using separate full P,Q polynomiality to exclude every
finite-parameter pole/branch of this same action; bare local finiteness,
formal algebraicity, or the all-center detector is not that argument.

No B0 marked conductor allocation is obtained. The complete B_fin
support and the existing R_fin<=0 versus R_fin>0 consumer survive
unchanged; this delta neither rewrites their sign nor promotes them.

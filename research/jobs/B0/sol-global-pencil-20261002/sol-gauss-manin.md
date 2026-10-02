# Global pencil connection and its boundary obstruction

Worker evidence for B0_NEW_GLOBAL_INPUT; unreviewed, no promotion.
Reader: the controller and independent mathematical reviewer.
Result: exact all-parameter connection identities and a scoped no-go.
First gap: their affine flatness does not extend horizontal transport across
all omitted boundary points or across atypical infinity values.

## Frozen inputs

- Base: d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa.
- SHA256 of `git diff HEAD --binary` at initial freeze:
  fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825.
  This includes the pre-existing staged shared changes; none was edited here.
- `docs/agent/mathematical-contract.md` SHA256:
  9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5.
- Existing residue-cross result SHA256:
  79ab920943790b5e9f10919d9477f10abc73bf26e8bb6666e816d0bdcde487b4.
  Path: `research/jobs/B0/joint-factor-divisors/residue-cross/astra-ultra-wave-20260926/result.md`.
- No host, cluster, shared-state, commit, or push operation was performed.

## Source and quantifiers

Let P,Q belong to C[x,y] and J(P,Q)=kappa in C*, with
J(A,B)=A_x B_y-A_y B_x. Put Omega=dx wedge dy and alpha=x dy.
For EVERY (a,b) != (0,0), EVERY c in C, and ANY complementary row (u,v)
with Delta=av-bu != 0, set

    f=aP+bQ, g=uP+vQ, K=kappa Delta, C_(a,b,c)={f=c}.

Every affine fiber is nonempty and smooth: df has no zero because the
Jacobian matrix of (P,Q) is invertible, and nonconstant polynomials on C2
are surjective to C. Components and all their boundary points are retained.
No constant genus, connectedness, fixed compactification, or absence of
atypical infinity values is assumed.

The canonical differential is globally patched on each affine fiber as

    eta_f=dx/f_y=-dy/f_x=-dg/K.                           (1)

The charts f_y != 0 and f_x != 0 cover it. Thus eta_f is nowhere zero on
the affine fiber and has the polynomial fiber primitive -g/K.

## Coherence under every complementary matrix

The known polynomial primitive satisfies dG=P dQ-kappa alpha. Define

    G_M=Delta G+(au/2)P^2+bu PQ+(bv/2)Q^2.

Expansion, without a degree cutoff, gives

    f dg-K alpha=dG_M.                                  (2)
    alpha|_(f=c)=d[(cg-G_M)/K]|_(f=c).                   (3)

The primitive construction itself is established old input. Its explicit
matrix covariance is useful for preventing incompatible frame choices.
Under a new complementary row g'=r g+s f, with r != 0, K'=rK;
therefore eta_f is unchanged. The fiber primitives for alpha differ only
by a fiberwise constant. Every compactified fiber has zero residues for
eta_f and alpha; this says nothing yet about their zero/pole divisors.

## Flat affine lifts and relative differentiation

Define globally polynomial vector fields on the ACTUAL source

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

They satisfy D_P P=1, D_P Q=0, D_Q P=0, D_Q Q=1 and
[D_P,D_Q]=0. The commutator annihilates both P and Q, hence vanishes by
invertibility of their differential matrix. For each matrix M define

    V_f=(vD_P-uD_Q)/Delta,
    V_g=(-bD_P+aD_Q)/Delta.

Then V_f f=1, V_f g=0, V_g f=0, V_g g=1 and [V_f,V_g]=0.
These are infinitesimal lifts; their global flows are not asserted complete.

Keep u,v fixed on a parameter chart Delta != 0. On the total family
f=c, commuting horizontal lifts for parameter coordinates (c,a,b) are

    H_c=partial_c+V_f,
    H_a=partial_a-P V_f,
    H_b=partial_b-Q V_f.                                 (4)

Each fixes g. For example partial_a V_f=-(v/Delta)V_f and
V_f P=v/Delta; these terms cancel in [H_a,H_c]. The other brackets
vanish by the same calculation. Different complementary rows give
different horizontal lifts. Their difference is tangent to each fiber,
so its Lie derivative on a relative closed one-form is relatively exact;
they induce the same intrinsic Gauss-Manin connection on cohomology.

More generally, if M varies arbitrarily and the target coordinate c varies,
the source part of a lift that fixes g is

    W=(delta c-delta f)V_f-(delta g)V_g,                 (5)

where delta f and delta g differentiate the matrix coefficients at fixed
source coordinates. This describes each chosen frame, without selecting a
preferred pencil direction.

Whenever the family admits its Gauss-Manin local system on a parameter
open set, Lie differentiation induces its connection on relative classes.
Equations (4) give, modulo relatively exact forms,

    nabla_c eta_f=0,
    nabla_a eta_f=-(v/Delta) eta_f,
    nabla_b eta_f= (u/Delta) eta_f.                       (6)

All three classes are zero by (1). Formula (6) is an identity of
representatives in the frame fixing g, not a nonzero flat section.
Cartan's formula and d alpha=Omega=df wedge dg/K also give

    nabla_c[alpha]=[dg/K],
    nabla_a[alpha]=[-P dg/K],
    nabla_b[alpha]=[-Q dg/K].                            (7)

On f=c, P=(vc-bg)/Delta and Q=(-uc+ag)/Delta, so the last two forms
have explicit relative primitives

    (-vc g+b g^2/2)/(K Delta),
    ( uc g-a g^2/2)/(K Delta), respectively.             (8)

For (5), nabla_delta[alpha]=[(delta c-delta f)dg/K], again exact
because delta f is affine in g on the fiber. This adds no independent
period constraint beyond the same source-polynomial identities.
At atypical infinity values, (1)-(3) remain fiberwise identities; existence
of a local system across those values has not been deduced. A smooth
nonproper morphism need not be a topological fiber bundle.

## Boundary term in horizontal transport

To expose the missing implication, take an open parameter set admitting a
smooth compactified family; after a finite base change if needed, mark EACH
puncture. Near one section choose t=0, and write g=g(c,t). The lift fixing g
has compactified expression

    partial_c+v(c,t)partial_t, v=-g_c/g_t.                (9)

If a missing finite-target point has constant local index e and

    g=gamma(c)+A(c)t^e+O(t^(e+1)), A != 0,

then, when gamma' != 0,

    v=-gamma'/(eA) t^(1-e)+O(t^(2-e)).                  (10)

For e>1 the lift has a pole of order e-1. For e=1 its nonzero constant
term fails to preserve the omitted section. If gamma'=0, the leading
term can instead be regular; no blanket pole conclusion is made in that
case. At a pole of g of order n, with g=A(c)t^(-n)+..., its leading
term is v=(A'/(nA))t+... . Collisions or changes of index require the
exceptional parameter values to be retained separately.

Thus commuting affine lifts do not supply boundary-preserving transport.
Dropping (10), the omitted unramified sections, or exceptional parameters
would discard precisely the source-infinity data needed by the consumer.

## Genus-one control over the complete regular parameter family

The named control strengthens from one curve to EVERY regular parameter:

    F=x^5(1+x^3)y^2-1,
    q=-x(1+x^3)y/3,
    h=xy(5+2x^3)/3.

Direct differentiation gives

    J(F,q)=-(F+1),
    dh-alpha=dF/(3x^4y).                                (11)

For EVERY c != -1, C_c={F=c} is smooth and

    eta_F=dx/F_y=dq/(c+1), alpha|_C_c=dh|_C_c.           (12)

Thus canonical and area classes vanish identically throughout the entire
regular family. Set t=1/x and w=3q. The compact model is

    w^2=(c+1)(1+t^3).                                   (13)

It has genus one: the degree-two t map has four simple branch points.
The actual affine fiber omits six points: two at t=0, three at w=0,
and the unique point at t=infinity. All are included. The map q=w/3 has
index three at the two omitted t=0 points, index one at the three omitted
w=0 points, and index three at its pole at infinity. Its finite missing
ramification excess is four. Canonical exactness coexists with these
positive omitted-boundary terms.

A nonzero holomorphic compact differential is omega=dt/w. Locally in the
parameter c, differentiation at fixed t gives

    nabla_c[omega]=-[omega]/(2(c+1)).                    (14)

The compact H1 monodromy around c=-1 is -I: analytic continuation of
sqrt(c+1) changes sign, giving the elliptic involution w -> -w. Compact
H1 is a subquotient of the punctured-fiber cohomology, so this nontrivial
variation survives even while both classes in (12) vanish.
The excluded value c=-1 is the singular, nonreduced fiber
x^5(1+x^3)y^2=0. The denominator in (12) cannot be silently removed:
q/(F+1) is not a polynomial mate and (11) has nonconstant Jacobian.
This refutes generic-all-c exactness => rationality or trivial full
Gauss-Manin variation; it does not realize the all-direction Keller source.

## All-direction localized Keller control

A separate SAME-SOURCE control tests the flat pencil lift implication.
On U={x != 0} take

    P=x^2, Q=y/(2x), kappa=1, G=-xy/2.

It satisfies J(P,Q)=1 and the global primitive identity on U. Consequently
(1)-(10), including matrix covariance and commuting all-direction lifts,
hold for every nonzero pencil row and every nonempty fiber on this carrier.
For b != 0 the fiber is y=2x(c-a x^2)/b, hence C*. With any complement,

    g=(vc-Delta x^2)/b.

The omitted x=0 point has finite g=vc/b and index two; the other puncture
has g=infinity and index two. Generic affine transport does not preserve
the former when its target value moves. For b=0, c != 0 the fiber consists
of two affine lines; c=0 is empty. This exceptional value is kept.
P is polynomial but Q is not polynomial on the original A2. Therefore
this control isolates the polynomial-source and completeness obligations;
it does not contradict a claim using both genuine polynomial outputs.

## Outcome and surviving suffix

The first unsupported implication is: the exact classes (6)-(8) and
commuting polynomial affine lifts extend through all source-infinity points
and all exceptional parameters with no missing finite-target transport.
Formula (10) identifies the precise local failure of that extension.
No inverse, rationality, or complete-boundary inequality follows here.

The gain is an exact universal connection interface, an explicit boundary
transport term, and the full regular-c genus-one monodromy control. The
source-polynomial producer that removes this term remains open.
A suffix requiring complete, boundary-preserving horizontal lifts would
retain the existing covering/inverse route, but affine flatness alone does
not produce that hypothesis. Independent review is required before any
mathematical promotion.

Exact symbolic checks over Q verified (11), the area tangency identity,
(2) for arbitrary symbolic matrix coefficients on the polynomial control
P=x,Q=y+x^2,G=2x^3/3, and the localized primitive/Jacobian identities.
These checks corroborate the written derivations; they are not a universal
source-to-boundary theorem.

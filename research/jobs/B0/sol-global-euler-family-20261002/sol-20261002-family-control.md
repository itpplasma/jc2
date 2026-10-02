# Full-family recovery criterion and one projective-chart countercontrol

2 October 2026. Distinct worker obligation 6, B0_NEW_GLOBAL_INPUT.
Outcome: exact recovery equivalence and a full-affine-family countercontrol
for its divergence/determinant relaxation. No inverse or marked sign claim.

## Freeze and source quantifiers

Observed HEAD: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
SHA-256 of the full tracked `git diff --binary HEAD`, including staged
changes, before this file was written:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
The earlier affine note's empty `git diff --binary` digest referred only
to unstaged changes; it was not the full tracked campaign patch digest.

The recovery theorem allows arbitrary rational P,Q in C(x,y) with
J=J(P,Q)!=0, with no assumption that J is constant. They are algebraically
independent, so L=C(x,y) is finite algebraic over K=C(P,Q). Define the
unique rational dual derivations

    D_P=(Q_y partial_x-Q_x partial_y)/J,
    D_Q=(-P_y partial_x+P_x partial_y)/J,
    delta=det(D_P,D_Q)=1/J.

Fix any r,s in C* and three noncollinear target centers. Define all
E_(a,b)=r(P-a)D_P+s(Q-b)D_Q as before. The countercontrol below is one
single rational source on the Laurent open, with its own actual affine
group action. It does not synthesize independent controls.

## 1. Exact three-center recovery, with constant J no longer assumed

The following are equivalent:

1. At three noncollinear centers, E_(a,b) is a polynomial vector field
   on A2 and has constant divergence (the three constants need not be
   stipulated equal).
2. D_P,D_Q are polynomial vector fields and both have constant divergence.
3. P,Q are polynomials and J(P,Q) is a nonzero constant.

Consequently, condition 1 forces every E_(a,b) to have divergence r+s,
and forces the dual translation divergences to vanish. Condition 1 is
an exact detector for the Keller source, not a new integrability premise
on an already admitted actual Keller source.

Proof of 1=>2: differences of the three fields are constant linear
combinations of D_P,D_Q. Noncollinearity and r,s!=0 make two such
combinations invertible. Hence both translations are polynomial, and
their divergences are constants.

Proof that 2 forces those constants to be zero: the dual fields commute,
because their bracket kills P,Q. Since they form a basis over L,
their exterior product equals delta partial_x wedge partial_y.
Taking its Lie derivative along either dual field gives

    D_P(delta)=delta div(D_P),
    D_Q(delta)=delta div(D_Q).                         (DET)

Here delta is a nonzero polynomial, because both fields are polynomial.
Write div(D_P)=c in C. The extension L/K is finite separable. Its norm
N=N_(L/K)(delta) is a nonzero element of K, and differentiation of the
norm along the unique extension of partial_P gives

    partial_P(N)/N=[L:K] c.

Regard N as a rational function of P over C(Q). The logarithmic
derivative of a nonzero rational function has zero constant limit at
P=infinity; thus it cannot be a nonzero constant. Hence c=0. The same
argument in Q shows div(D_Q)=0. The norm calculation does not require
delta to be integral over R or the source map to be finite everywhere.

Equation (DET) now says both dual derivations kill delta. Since they
are a basis over L, partial_x(delta)=partial_y(delta)=0. Thus delta is
a nonzero constant and J=1/delta is a nonzero constant.

The coefficients of the polynomial dual fields now show that all four
partials of P,Q are polynomial. A rational function with polynomial
partials is polynomial: integrate its x partial to a polynomial, leaving
a rational function of y; its derivative is polynomial, so this remaining
one-variable function has no poles and is polynomial. This proves 3.

Finally 3=>1 is the Keller chain-rule computation, which gives div E=r+s
at every center. This completes the exact equivalence.

The constant-J version proved in the earlier note needs only polynomial
three-center fields, without a separately imposed divergence condition.
The present theorem identifies the missing determinant information even
when that source premise is initially absent.

## 2. A genuine relaxation carrying the full affine Lie algebra

On the one Laurent source S_laur=C[x,y,1/x], use

    P=1/x, Q=y/x, J(P,Q)=-x^-3.

It is an actual rational birational coordinate change, with inverse
x=1/P, y=Q/P. Its exact dual derivations are

    D_P=-x^2 partial_x-xy partial_y,
    D_Q=x partial_y.

Both extend polynomially to the entire plane, and they commute. Their
determinant and divergences are

    delta=-x^3,
    div(D_P)=-3x,
    div(D_Q)=0.

In fact the entire lifted affine Lie algebra extends polynomially:

    P D_P=-x partial_x-y partial_y,
    Q D_P=-xy partial_x-y^2 partial_y,
    P D_Q=partial_y,
    Q D_Q=y partial_y,

together with the two translations. All brackets are the actual target
affine brackets pulled back through this same rational coordinate change.
Every weighted centered field extends to A2:

    E_(a,b)=(-r x+r a x^2)partial_x
            +((s-r)y+r a xy-s b x)partial_y,
    div E_(a,b)=s-2r+3r a x.

Thus even every center, all six polynomial generators, commuting dual
fields, rational target coordinates, and an exact degree-one rational
group action do not force whole-plane polynomial P,Q if the determinant
or constant-divergence row is dropped.

For target g(p,q)=(A_11 p+A_12 q+b_1,
A_21 p+A_22 q+b_2), the genuine rational lifted group action is

    x'=x/(A_11+A_12 y+b_1 x),
    y'=(A_21+A_22 y+b_2 x)/(A_11+A_12 y+b_1 x).

These formulas obey the group law because they are the same birational
conjugation of the target action. They are regular formal series near
the group identity, with coefficients in C[x,y]. They are not regular
on Aff_2 times A2: their displayed denominator can vanish at finite
group parameters.

In particular, the p-translation is

    x_t=x/(1+t x), y_t=y/(1+t x).

For every source point with x!=0 it has a finite-time pole at t=-1/x.
The infinitesimal polynomial Hamiltonian criterion is not present here:
D_P has divergence -3x. Its polynomiality and full affine Lie brackets
alone nevertheless survive.

## 3. Exact dropped hypotheses and surviving suffix

The control fails whole-plane polynomiality at precisely x=0:
nu_(x=0)(P)=-1 and nu_(x=0)(Q)=-1 at the generic boundary point.
The dual basis degenerates there: delta=-x^3, instead of the required
nonzero constant. The center-family divergence fails exactly by
3r a x; three noncollinear centers necessarily include varying a,
so the recovery theorem excludes this control without choosing a center
after seeing its divisor.

For a!=0 the actual Laurent zero over (a,b) is (1/a,b/a), and its
linearization has the retained eigenvalues r,s. On the whole plane the
boundary origin is also a zero, with eigenvalues -r,s-r. For s=r the
boundary behavior is degenerate instead. Thus the control also drops
the whole-plane positive finite-node condition. It refutes the full
polynomial Lie-family relaxation, not the stronger conjunction retaining
unit determinant, constant divergence, and positive whole-plane nodes.

Compared with the named constant-J Laurent control
P=1+x^-n, Q=-x^(n+1)y/n, the new control keeps all six polynomial affine
generators but drops constant J. The named control keeps constant J but
fails polynomial D_Q and all centers with b!=0. These are two distinct
fully declared sources, not combined hypotheses of a synthetic source.
Both expose the same formal-to-global failure: finite-parameter poles.

No nonpolynomial rational-source countercontrol satisfying all recovery
hypotheses can exist: the theorem proves those hypotheses recover an
actual polynomial Keller pair. Obtaining a noninverse control satisfying
them would therefore be a JC2 counterexample, rather than another Laurent
or alternative-carrier test.

The remaining global question is whether the recovered actual Keller
source forces regular extension of its formal affine/translation action.
The theorem does not answer it. The previous note's global Ga^2-action
consumer still gives all four polynomial inverse identities, and the
B0 full-support marked sign consumer remains unchanged and open.

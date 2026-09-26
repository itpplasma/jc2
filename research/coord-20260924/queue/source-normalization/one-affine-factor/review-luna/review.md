# Independent Luna review: one affine factor at D0

**VERDICT: PASS WITH SCOPE**

## Frozen input

- Base commit: `3450a34d4f6a132eb9520a61b72d3ab3b33fd60b`
- Candidate: `result.md`
- Candidate SHA-256: `ac306cac8cce0ed42561b0f8872183b5eb4edb4abd3916cce271fbab21eb838d`
- Candidate patch SHA-256: `f842a77c6545584940013a17685a6a6013c370e3f5bfdaf0347833d98020563f`

I verified these hashes against `result.md`, `candidate.patch`, and the
recorded base revision. This review is limited to the frozen D0 claim.

## Reviewed scope

For the literal chart over C, with v(x)=-2 and v(y)=3, consider
beta_2 o alpha o beta_1 with beta_i=(a_i*x+p_i(y), b_i*y+c_i),
a_i,b_i nonzero, deg(p_i)>=2, and affine alpha=(A*x+B*y+u,
C*x+D*y+w), determinant nonzero and C nonzero. The claim is that its
output satisfies v(XY)=-2*deg(p_2)-2, so it cannot preserve the ordered
D0 mark v(XY)=1.

## Reconstruction

Write (x_1,y_1)=beta_1(x,y). Every nonzero term of p_1(y) has valuation
at least zero (a constant term has valuation zero), while a_1*x has
valuation -2. Thus v(x_1)=-2 and its leading term is
a_1*rho*t^(-2). Also v(y_1)=0 if c_1 is nonzero, and v(y_1)=3 if
c_1=0. In particular, translations and the nonlinear degree of p_1 do
not affect x_1's leading term.

The second affine coordinate is y_0=C*x_1+D*y_1+w. Since C is nonzero,
the unique term of valuation -2 is C*x_1. Hence v(y_0)=-2 with leading
term C*a_1*rho*t^(-2). The other two terms have nonnegative valuation.

For x_0=A*x_1+B*y_1+u, if A is nonzero then v(x_0)=-2, since its
other terms have nonnegative valuation. If A=0, the determinant condition
gives B*C nonzero, and
x_0=B*b_1*y+(B*c_1+u). Therefore v(x_0)=0 when B*c_1+u is nonzero,
and v(x_0)=3 when B*c_1+u=0. This also covers all possible cancellation
from the affine translation and proves the bound v(x_0)>=-2 used below.

Let d=deg(p_2)>=2, with leading coefficient ell_d nonzero. In
X=a_2*x_0+p_2(y_0), the degree-d term has valuation -2d and leading
term ell_d*(C*a_1*rho)^d*t^(-2d). Every lower-degree term of p_2(y_0)
has strictly larger valuation; a_2*x_0 has valuation at least -2,
also strictly larger than -2d. Thus v(X)=-2d without cancellation.
In Y=b_2*y_0+c_2, the term b_2*y_0 has valuation -2 and the constant
translation has valuation zero if nonzero, so v(Y)=-2. Multiplicativity
gives v(XY)=-2d-2<0, which differs from 1.

## Reducedness and dependency audit

For the Jung amalgam Aut(A^2_C)=Aff*_S E, take E to be the triangular
subgroup of maps (a*x+p(y), b*y+c), and S=Aff intersect E (the affine
triangular maps, equivalently deg(p)<=1). Each beta_i with deg(p_i)>=2
lies in E outside S. The affine alpha lies outside S because its
lower-left coefficient C is nonzero. Thus the displayed E-Aff-E word is
reduced. The affine determinant condition supplies invertibility; with
A=0 it also forces B nonzero, as used above.

The valuation calculation itself needs only that beta_1 has the stated
triangular form and that beta_2 has degree at least two. Nonlinearity of
beta_1 is needed for the displayed word's reducedness, not for the
valuation conclusion. Degree at least two for beta_2 is used essentially
to separate its leading term from the possible valuation -2 of a_2*x_0.
All translations and all permitted coefficient choices are covered.

## Audit fields

- First bad bridge: none in the reviewed claim.
- Conditional suffix: the exact valuations and the D0 exclusion hold as
  stated; the residue marks E/M are not tested.
- Nonclaims: this does not settle other reduced Jung words, the full
  marked stabilizer, source normalization, Keller-source applicability,
  or any JC2 conclusion.
- Reopening condition: a materially changed D0 statement or an extension
  to a different alternating word requires a new scoped audit.

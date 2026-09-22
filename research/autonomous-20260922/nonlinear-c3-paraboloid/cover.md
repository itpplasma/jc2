# Nonlinear paraboloid: exact first checkpoint

AUTHOR-PROOF / OPEN construction. Base HEAD:
`9f978f7a148acc15d3d644db056768df38f4ac76`.
Inputs: `docs/control-normalization.md` and the unchanged independent affine-slice
review in `../f-bracket-counterexample-max/review-astra/review.md`.
No claim of independent review or JC2 resolution.

Let a,b,c be the displayed polynomial three-dimensional map, h=1+xy,
K=2-3xy-x²z, and S={c-b²=0}. The target coordinate c-b² has nonvanishing
differential. Since J(a,b,c)=-2, S is smooth. All three recorded collision
points lie on S. Base change gives an étale map (a,b):S→A², with no claim
that S is a plane or that a plane cover exists.

## Irreducibility and the square-root cover

On x≠0, retain b as an independent coordinate and eliminate z. The exact
presentation is

    S[x^-1] = Spec C[x,x^-1,b,h]/(3b²h²+bx²-4xh-2x),
    y=(h-1)/x, z=(5-3h-b²/x)/x².

The h-discriminant is D=4x(4x-3b³x+6b²). In C(x,b), its x-adic
valuation is one, so D is not a square. This chart is irreducible. No surface
component lies in x=0: there F=c-b²=-y², whose zero locus is the line
x=y=0. Since S is smooth and pure dimension two, S is irreducible.

The element x is not a square in C(S). For a quadratic field K0(sqrt D),
a base-field element x can become square only if x or x/D is square in K0:
expand (u+v sqrt D)² and use 2uv=0. Here K0=C(x,b); x is nonsquare,
and D/x=4((4-3b³)x+6b²) is nonsquare since it is a nonconstant linear
polynomial in x over C(b), with a simple zero.

The normalization of S[r]/(r²-x) is the following connected finite étale
degree-two cover T of S:

    r²=x, rq=b, q²=K.

Both generators are integral. The two charts x≠0 and K≠0 cover S, since
K=2 at x=0. On x≠0, eliminate q=b/r; the cover r²=x is étale because
r is a unit. On K≠0, eliminate r=b/q; the cover q²=K is étale because
q is a unit. These presentations also show no extraneous components or
nilpotents; the cover is smooth and hence normal, and its generic field is
C(S)(sqrt x). Thus it is exactly the normalization. The raw r²=x cover
is not normal at x=y=r=0; normalization separates the two signs of q.

On r≠0 the complete equation and denominators are

    3q²h²+r³q-4h-2=0,
    x=r², b=rq, y=(h-1)/r², z=(5-3h-q²)/r⁴.

At r=0, the original equations give x=y=b=0, q²=2, with z arbitrary:
two disjoint affine lines. These boundary lines must not be discarded.
The chart equation alone with its displayed denominators is not a global
polynomial parametrization.

## Exact open producer

A dominant polynomial étale map A²→S (or T) has not been constructed.
The cover T is not a plane parametrization. No nonconstant unit or global
logarithmic-form obstruction has been established. A rational formula with
r in the denominator does not solve this task. The two-dimensional source
condition missing from the C3 control remains exactly the requested producer.

A successful étale plane parametrization would make the pullback of da∧db
nowhere zero, hence a nonzero constant multiple of the plane volume form.
Noninjectivity would still need an actual collision or a separately justified
field-degree certificate; the three points of S need not lie in its image.

Escalation: determine whether this explicit smooth connected cover T is
polynomially dominated by A², preferably by a regular logarithmic form
obstruction before any parametrization search. Do not infer nonexistence
from its nontrivial finite étale cover, and do not multiply degrees without
establishing dominance and the relevant function fields.

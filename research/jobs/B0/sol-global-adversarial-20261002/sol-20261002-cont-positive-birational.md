# Positive-node rational birational charts: exact restriction and pole control

Status: scoped lemma and exact control, not a counterexample to either global
conclusion, not an exclusion of all rational birational pullbacks, and not
controller-promoted. Independent Sol review is recorded by the parent; this
worker does not promote its own result.

## Frozen source and scope

Base commit: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Tracked worktree patch `git diff --binary HEAD` SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty at the calculation freeze).

Inputs: the user-delegated hypotheses, exact formulas below, and tracked
`docs/agent/mathematical-contract.md`. The only previously untracked file
read was `sol-20261002-family-control.md`, SHA256
`c4c4ac404aceccc3b5352bddbf63a2947169782cc911e40dc4a9faea5b0948c6`;
it was read solely to avoid duplication and supplies no mathematical premise.
Exact scratch checker: `/tmp/jc2-positive-birational/check.py`, SHA256
`99d3056e199cc1d8fa6714ceb492398e4d8e95d694c5e7244ea50550909fe617`.
Its full mathematical specification is reproduced below; no other untracked
mathematical input was used.

Let `E=A(x,y) partial_x+B(x,y) partial_y` be polynomial on the whole affine
plane, with divergence `c=r+s`. Every affine zero under consideration is
nondegenerate with eigenvalues `r,s`, where `1<r<s` are coprime integers.
A rational chart `(U,V)` is required to be generically independent; when
called birational its inverse is also rational. Semiconjugacy means

    E(U)=r U,    E(V)=s V.

The open chart is only used to derive rational identities. A polynomial
extension is checked on the whole plane, including its complete affine
zero set; it is not obtained by deleting exceptional loci.

## Lemma 1: regular invariant germs are constant

At any such zero `z`, an analytic invariant germ `f` satisfying `E(f)=0`
is constant. Subtract `f(z)` and let `f_d` be its first nonzero homogeneous
Taylor term. In linear coordinates the degree-d part of `E(f)=0` is

    (r X partial_X+s Y partial_Y) f_d=0.

Each monomial `X^i Y^j`, `i+j=d>0`, has strictly positive eigenvalue
`i r+j s`; hence every coefficient of `f_d` vanishes, a contradiction.
This uses only the positive spectrum, not an analytic linearization theorem.

Consequently, if `F=P/Q` is a nonconstant rational invariant written with
coprime polynomials `P,Q`, then at every positive zero `z`,

    P(z)=Q(z)=0.

Indeed `Q(z) != 0` would make `F` a regular analytic invariant; `P(z) != 0`
would make `1/F` one. Local constancy forces a rational function constant
on the plane. Thus a nonconstant invariant must have both its zero divisor
and pole divisor through every positive zero. A pure pole at the node is
insufficient: its reciprocal would be regular there.

## Lemma 2: the rational Jacobian has the same restriction

Put `J=U_x V_y-U_y V_x`, a nonzero rational function. The exact identity

    E(J)=(r+s-div E) J

follows by differentiating the two semiconjugacy equations, or from
`L_E(dU wedge dV)=(r+s)dU wedge dV` and
`dU wedge dV=J dx wedge dy`. Therefore `E(J)=0` in this task.

If `J` or `1/J` is regular at even one positive zero, Lemma 1 forces `J`
to be a nonzero constant rational function. Otherwise, writing `J=P/Q`
in lowest terms, every positive zero belongs to `{P=0} intersect {Q=0}`.
In particular, if `U,V` are regular at one node, their rational Jacobian
is constant and nonzero, and the chart is locally invertible at that node.
This is a local and rational identity conclusion. It does not prove that
a rational chart has no poles elsewhere or is a global automorphism.
Nor does a constant-J dominant polynomial map imply an inverse without
additional hypotheses; no such implication is used here.

## Exact control: exceptional poles need not create an affine saddle

Take `r=2,s=3` and the birational monomial chart over `Q`

    U=x^7/y^4,    V=x^9/y^5.

On `x y != 0` its exponent matrix has determinant one:

    M=[[7,-4],[9,-5]],    M^(-1)=[[-5,4],[-9,7]].

Thus the exact rational inverse is

    x=U^(-5) V^4,    y=U^(-9) V^7.

Pulling back `2 U partial_U+3 V partial_V` gives

    A=(2 U V_y-3 V U_y)/J=2 x,
    B=(3 V U_x-2 U V_x)/J=3 y,
    J=x^15/y^10=(x^3/y^2)^5.

All are rational identities, so the field extends polynomially to the
whole plane as `E=2x partial_x+3y partial_y`. Its divergence is exactly 5.
Its complete affine zero set is `{(0,0)}`; the derivative there is
`diag(2,3)`. The nonconstant rational first integral is `H=x^3/y^2`.
The entire complex-time flow is `(x exp(2t),y exp(3t))`.

Hence this exact control satisfies every stated hypothesis but satisfies
both proposed conclusions: one zero and completeness. It is not a desired
counterexample. It disproves only the auxiliary universal assertion that
poles or an indeterminate exceptional chart at a positive node must force
an additional affine saddle. The chart's origin is indeterminate, and both
zero and pole divisors of its nonconstant invariant Jacobian pass through
that origin, exactly as Lemma 2 requires.

The independent hand oracle is the exponent lattice: multiplication by
`(2,3)^T` gives `(2,3)^T`, determinant is one, and the displayed inverse
recovers `x,y`. The scratch symbolic checker independently differentiates
`U,V`, reconstructs the polynomial field by the inverse Jacobian formula,
checks its divergence, `E(J)=E(H)=0`, and rejects two deliberate mutations:
changing source eigenvalue 3 to 4, or replacing `U` by `x^8/y^4`.
This is exact arithmetic over `Q`; variables are `(x,y)`, and only the
rational chart uses denominators. No saturation or omitted-affine-locus
claim is involved. No bounded search is universalized.

More generally, any birational monomial chart with exponent matrix
`M in GL_2(Z)` pulls a radial field with weights `(alpha,beta)` back to
a diagonal field with weights `M^(-1)(alpha,beta)`. This follows by applying
`E` to logarithms on the torus, and holds as a rational identity. Such
charts alone cannot produce nonlinear escape or additional affine zeros
when the resulting weights are the required nonzero `(r,s)`.

## Remaining exact gap

A noncanonical rational chart with nonconstant Jacobian must make every
positive affine zero a simultaneous zero/pole base point of that invariant
Jacobian. The monomial control shows this is possible and harmless.
For a canonical chart, constant Jacobian leaves the separate obligation to
control its polar divisors away from the node. Neither lemma forces those
divisors to contain an affine zero. No proof supplied here excludes a
nonmonomial chart with multiple all-positive zeros or an incomplete
whole-plane extension. Those two global conclusions remain separate.

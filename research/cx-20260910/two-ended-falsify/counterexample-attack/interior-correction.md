# The proposed interior collapse omits a nonsingular family

REFUTED at its stated scope: Section 2 of
`research/counterexample-target-20260910/interior-collapse.md` at commit
`5bdc306` claims that avoiding a gradient zero on y=0 requires c10!=0.
This is the first invalid inference. The other gradient component can be
nonzero on that entire line.

An exact counterexample to that classification is

    P=x^2 y^4+y,
    P_x=2xy^4,       P_y=4x^2 y^3+1.

If P_x=0, then x=0 or y=0, and in either case P_y=1. The gradient
therefore vanishes nowhere. Its corner and both extreme rows are exactly
the prescribed ones, and every support point satisfies j-i<=2. Yet the
coefficient c10 of x is zero and the coefficient of y is nonzero. It is
not of the claimed form x^2 y^4+a x+b.

## An exact control in every displayed rectangle

More generally, for all A,B>=2,

    P=x^A y^B+y

has nowhere-vanishing gradient. Its first derivative is A x^(A-1)y^B;
on its zero set the second derivative B x^A y^(B-1)+1 equals one.
This has the required pure top row and right column. For a two-line
sector A=alpha*p, B=beta*p, the corner has j-i=(beta-alpha)p and
the only lower support point (0,1) satisfies the signed strip whenever
(beta-alpha)p>=1. Thus the necessary gradient condition is consistent
in every such sector with A,B>=2, including all eight listed (72,108)
sectors. The unresolved cubic-in-x example likewise has the explicit
solution P=x^3 y^6+y.

This refutes the suggestion that the displayed gradient-only systems
could become inconsistent merely by increasing these sector parameters.
It does not refute using a sharper classification of submersions together
with the full coupled Keller equations. Nor does it assert that these
controls satisfy those equations, the complete tail system, or both
proper-power endpoint conditions.

In fact none of these controls has any polynomial Keller mate: exchange
x and y and apply the independently reviewed diagonal theorem to
P=y+F(y^B x^A), with F(h)=h, a=B>=1 and b=A>=2. A coordinate exchange
only changes the sign of the Jacobian. These are exact controls showing
that a nowhere-vanishing gradient is insufficient, not JC2 counterexamples.

The earlier valid reasoning in the restricted c10!=0 branch is not used
or discarded here. A full classification must also treat c10=0 and keep
both gradient components on y=0.

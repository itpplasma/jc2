# All monomial source charts: polynomiality and target-repair obstruction

AUTHOR PROOF, independent review pending. This extends obstruction.md to
every substitution specified below, including charts whose exceptional line
maps to a point. It does not exclude arbitrary different constructions.

For the original rational pair on x!=0 write

    W=(y^2-1)/x,
    P_rat=W^2+y,
    Q_rat=W^3+(3/2)yW+(3/8)x,
    [P_rat,Q_rat]=-3/8.

Take integers r,s>=1 and epsilon in {1,-1}, and substitute

    x=X^r,              y=epsilon+X^s Y.

Then W=2epsilon X^(s-r)Y+X^(2s-r)Y^2.

**Polynomiality holds exactly when s>=r.** Sufficiency is immediate. If
s<r, the lowest X order in P_rat is 2(s-r), with coefficient 4Y^2; the
added term y has order zero, so this pole cannot cancel.

In every chart the transformed rational Jacobian is

    -3r/8 X^(r+s-1).                                      (1)

For s=r the exceptional image is the parametrized curve
U=4Y^2+epsilon, V=8epsilon Y^3+3Y. For s>r its image is the point
(epsilon,0). Thus the single-curve parity argument from the balanced chart
cannot simply be applied to the exceptional valuation of an unequal chart.

**Nevertheless no rational target modification repairs any of these
charts.** In particular, for every s>=r, no rational target pair R(U,V),
S(U,V) can compose with this chart to give polynomial components having a
nonzero constant Jacobian.

Proof. Put h=[R,S]_(U,V). If a repair existed, (1) and the chain rule would
give, for some C!=0 and k=r+s-1>0,

    h(P_chart,Q_chart)=C X^(-k).

Raise this identity to the r-th power. The substitution of the original
source field into C(X,Y) is injective and X^r=x, so it implies the rational
identity on the original cylinder

    h(P_rat,Q_rat)^r=C^r x^(-k).                            (2)

Now evaluate (2) in the *balanced* polynomial chart x=x, y=1+xv from
obstruction.md, independently of the r,s,epsilon used to obtain (2).
That chart has

    D(U,V)=4V^2-(U-1)(2U+1)^2,
    D(P_0,Q_0)=x^2 E(x,v)/16,
    E=8xv^3+24v^2+9.

Both irreducible divisors x=0 and E=0 map dominantly to D=0. Their
multiplicities are respectively 2 and 1, and x is a unit at the generic
point of E. Hence for every nonzero rational target function h,

    ord_(x=0) h(P_0,Q_0)=2 ord_D h,
    ord_E h(P_0,Q_0)=ord_D h.

Taking the E valuation in (2) gives r ord_D h=0, so ord_D h=0. Taking the
x=0 valuation then gives 0=-k, a contradiction. This proof covers both
signs and all unequal charts; it does not assume that their exceptional
images are curves. In fact it rules out constant-Jacobian rational target
compositions even before requiring the composed components to be polynomial.

The obstruction is the simultaneous presence of an unramified and a
ramified preimage of the same target divisor, with different orders of x.
The balanced chart furnishes these two valuations of the *same original
source field*. No auxiliary field or inverse-sheet identification is used.

This is a complete negative classification for the displayed monomial
source substitutions followed by arbitrary rational target maps. It does
not assert that a different source transformation or a different seed pair
is impossible. No genuine plane Keller counterexample results.

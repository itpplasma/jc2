# Independent audit of all monomial source charts

VERDICT: PASS.

REVIEWED SCOPE: `target/all-monomial-charts.md`, SHA256
`ccc792252944df9931a99132eadd169ce722c15ce8fa34fed9f1914d22126b34`.
The balanced-chart divisor computation was independently checked in the
accompanying `report.md` and verifier.

FIRST BAD BRIDGE: none.

For x=X^r,y=epsilon+X^s Y, substitution gives W exactly as displayed.
When s<r, the two W summands have strictly different orders, and the
lowest term of W^2 is 4 X^(2(s-r))*Y^2. Its negative order cannot cancel
against y. Thus polynomiality of the pair is equivalent to s>=r.
The source substitution determinant is r X^(r+s-1), yielding the stated
transformed Jacobian. Both exceptional images are calculated correctly.

The source substitution induces an injective map C(x,y) into C(X,Y):
X is algebraic over x and Y=(y-epsilon)/X^s, so the two substituted
coordinates are algebraically independent. A constant-Jacobian rational
target composition would force h(P_chart,Q_chart)=C X^-k with
k=r+s-1>0. Raising to the r-th power makes both sides belong to the
image of C(x,y), giving precisely the rational identity (2). There is
no descent of a chosen r-th root in this argument, only descent of its
r-th power by injectivity.

The balanced source substitution y=1+xv is birational, so its two
divisors define valuations of the same original source field used in
(2). At E, x is a unit and h pulls back with order ord_D h, hence (2)
forces r ord_D h=0. At x=0, its pullback order is 2 ord_D h; the same
identity then forces 0=-k. This is a contradiction. The argument does
not depend on the chosen epsilon or whether s=r.

REPLACEMENT ARGUMENT: none needed.

UNNECESSARY DEPENDENCIES: Polynomiality s>=r is needed for the separate
classification of polynomial source charts, but not for the stronger
rational target-repair obstruction. The proof requires only r,s>=1,
the exact source Jacobian, and the two balanced valuations.

NON-CLAIMS: This is a complete negative result only for the specified
monomial substitutions of the specified rational seed, followed by
rational target modifications. It does not exclude a different seed,
a different source transformation, or an algebraic extension of the
target field. It is not a JC2 exclusion.

REOPENING CONDITION: A new construction outside the stated class needs
its own valuation comparison; this proof cannot be transferred without
retaining its exact source-field identity and pair of valuations.

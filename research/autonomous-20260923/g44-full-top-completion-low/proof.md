# G44 full-top completion: first forced defect survives

AUTHOR-PROOF / exact scoped computation, 2026-09-23.

Input is the reviewed column-and-face presentation in
`../row8c-g44-bracketx-consumer-low/proof.md` and its Luna review.
This is a polynomial bracket-divisor x problem, not a Keller pair in the
new frame. Write p=xy a(xy^3), q=x b(xy^3), with degrees 5,8 and
[p,q]=-x. The original-source admission is not supplied here.

## Uniform first-jet statement

For every such face over characteristic zero, let w be arbitrary and
V=y∂x−y²/(2x)∂y. Then p4=−3w V(p), q4=−3w V(q) are polynomials.
Indeed every monomial of p,q has positive x exponent, so the apparent
1/x introduces no negative exponent. V lowers (3,-1) weight by four.
It preserves the two-form x dx∧dy, since V(x)+x div(V)=y−y=0.
Consequently [V(p),q]+[p,V(q)]=V([p,q])+div(V)[p,q]=0.
Thus p+p4,q+q4 satisfy the bracket equation through defect four.
Their new coefficients at x^5 y^17 and x^8 y^25 are respectively
6w a5 and 9w b8: V acts on x^i y^j with multiplier i−j/2.
These are precisely the first off-face binomial coefficients of
c y^16(y+αx)^6 and d y^24(y+αx)^9, with w=1/α.
No preceding defects were gauged away: setting them zero constructs
one admissible truncated solution, and does not claim every solution
can be normalized so.

## Exact completion with preceding defects free

For the pinned quadratic-field face in the input packet, write
P_n=y^(n−2) U_n(z), Q_n=y^(n−3) V_n(z), z=xy³.
Polynomiality and total-degree bounds allow indices
max(0,ceil((2−n)/3))≤i≤floor((24−n)/4) for U_n, and
max(0,ceil((3−n)/3))≤i≤floor((36−n)/4) for V_n.
U_0=z a, V_0=z b. At defect n the linear operator is

L_n(U,V)=−3 U' V_0−(n−2)U V_0'+(n−3)U_0' V+2U_0 V'.

The right side is the negative sum over 1≤i<n of
(n−i−3)U_i' V_(n−i)−(i−2)U_i V_(n−i)'.
`complete.sage` solves this exact linear equation over the explicit
quadratic field with all previous parameters free. The kernel dimensions
at n=1,2,3 are 1,2,2. At n=4, imposing U_4[5]=6wa5,
V_4[8]=9wb8 leaves dimension one. All compatibility residues vanish
identically, giving six arbitrary parameters and arbitrary w.
`jet.json` stores the full parametrization. The independent `oracle.sage`
reconstructs bivariate polynomials and differentiates directly; it verifies
that every coefficient of bracket defect 0 through 4 vanishes and both
forced top coefficients hold, without trusting the linear-system formula.
The degree bounds are also checked directly.

## Scope

This excludes a contradiction based only on bracket defects through four
and the first forced full-top coefficients, even retaining all lower
parameters. It does not construct an exact full bracket pair with the
complete G44 top forms. Higher bracket defects and the forced top
coefficients at defects 8,12,... remain unresolved. In particular this
is not a G44 exclusion, nor a counterexample to G44 admission or JC2.
Next distinct checkpoint: defect eight with all intermediate defects free.

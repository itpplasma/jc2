# First free nonmonomial stage: exact checkpoint and missing global bridge

23 September 2026. AUTHOR-PROOF/control, not independently reviewed.
Owner: row8c_nonmonomial_poleone_low. No authority change is proposed.

## Target and first gap

The target is the nonmonomial extension of the reviewed adjacent-coordinate
entrance: on the original polynomial plane with the marked leaf M of volume
order two and its neighbour E of volume order one, actual Keller outputs
regular at M and of E poles (2,3) should force a global coordinate of E
pole one. I have NOT proved this. The first-free-stage reduction below
isolates an exact remaining global equation; it does not classify later
key-polynomial stages or all nonmonomial E.

The reviewed source is `../row8c-admission-max/proof.md`, Theorems A/B,
with `review-luna/review.md`. The closest controls are its section 6 and
`../row8c-twoform-boundary-low/proof.md`. The latter already rules out
local/formal Keller substitutions for the global equation. This packet
does not strengthen that formal control; its useful checkpoint is the
first nonmonomial normal form and the failure of transporting the
monomial complete-line argument into it.

## 1. First free extraction from a toric predecessor

Suppose the predecessor D0 is monomial in global coordinates x,y, has
volume order zero, and has one negative weight. Primitivity and the
monomial volume formula give weights (-m,m+1), m>=1. Put

    t=xy, B=x^(m+1)y^m,
    x=B/t^m, y=t^(m+1)/B.

These generate the SAME rational function field. At a torus point B=c,
c nonzero, blow up with B=c+ts. The new E is t=0, and exactly

    dx wedge dy = -dt wedge dB/B
                = -t/(c+ts) dt wedge ds.                 (1)

Thus E has volume order one and the same values (-m,m+1) on x,y,
but is nonmonomial because v_E(B-c)=1. In the P2 coordinates 1/x,y/x,
D0 is the primitive ray (m,2m+1); successive boundary point blowups
extract it. The free blowup at c and a further free blowup at s=l are
therefore boundary blowups of the original plane. The latter creates
a (-1) leaf M with volume order two, leaving the affine plane unchanged.

This is conditional classification of precisely one free extraction
from a toric predecessor, not a classification of arbitrary E. For m=1
the desired coordinate already exists. For m>=2, the reviewed
coordinate-pole divisibility lemma applies: every polar global coordinate
has pole divisible by m, since x has pole m and y is bounded. Hence none
has E pole one. A positive admission theorem must exclude these carriers
using the genuine global Keller equation and/or extra row-8c markings.

The monomial proof's premise does not survive. For every i>=1,

    R_i=x^i(B-c)^(mi)

is E-regular, but R_i(x,0)=(-c)^(mi)x^i is nonconstant. This is an exact
counterexample to “bounded E pole forces constant restriction to y=0”
at the first nonmonomial stage. No Keller claim is attached to R_i.

## 2. A simultaneous polynomial control, including the full-line Jacobian

Take m=2, c=1 and obtain M by blowing up s=0, so s=tw. Define ORIGINAL
polynomials, with no rational source replacement,

    G=x(1-x^3y^2),
    P=G^2-y,
    Q=G^3+G-3xy/2.

Their E poles are exactly (2,3). Indeed G=-(1+ts)s/t, while y has
positive E value. On the SAME M chart,

    x=(1+t^2w)/t^2, y=t^3/(1+t^2w), G=-(1+t^2w)w,
    dx wedge dy=-t^2/(1+t^2w) dt wedge dw.

Both outputs are regular along the entire affine part of M and restrict
to (w^2,-w^3-w), an immersed nodal polynomial parametrization: its two
identified parameters have w^2=-1, and their tangent vectors differ.
At E and M every polar coordinate has even pole, by the same reviewed
divisibility lemma. Thus the desired coordinate does not exist here.

On the entire ORIGINAL coordinate line y=0, direct differentiation gives

    P=x^2, Q=x^3+x, P_y=-1, Q_y=-3x/2,
    J(P,Q)|_(y=0)=2x*(-3x/2)-(-1)*(3x^2+1)=1.              (2)

But globally the Jacobian is

    1-12x^11y^6+21x^8y^4-9x^5y^2-4x^3y^2-3y/2.           (3)

It is nonconstant. This is NOT a Keller pair, a row-8c realization, or a
counterexample to admission with its genuine hypotheses. It refutes only
the weakened implication replacing the global Keller identity by its
restriction to the full bounded-coordinate line, even with all displayed
pole, volume, regularity and nodal data retained simultaneously. The
full-line identity alone is insufficient when neither output is constant
on that line. The stronger pre-existing formal control remains separate.

## 3. Exact surviving global equation for escalation

For arbitrary ORIGINAL polynomials P,Q put

    A(t,B)=P(B/t^m,t^(m+1)/B),
    C(t,B)=Q(B/t^m,t^(m+1)/B).

They belong to the specific subring

    C[B/t^m,t^(m+1)/B] subset C[t,t^-1,B,B^-1].

The genuine global Keller condition is the rational-function identity

    A_t C_B-A_B C_t=-kappa/B, kappa nonzero.               (4)

After B=c+ts it becomes J_(t,s)(A,C)=-kappa*t/(c+ts).
The E budgets mean A(t,c+ts) has t-order -2 and C has order -3;
the same-M regularity is imposed by s=l+tw. These conditions must be
enforced in the displayed original polynomial subring, not merely in
the local completion. The local leading equation only forces the two
principal coefficients to be square/cube powers of a common polynomial;
it does not solve (4) globally. The formal control explains why solving
the latter only near M would still be insufficient.

The precise Max escalation is: exclude m>=2 solutions of (4) in this
subring with those SAME E/M bounds, or identify an actual covering
marking which forbids this first-free-stage carrier. I found no proof
or actual Keller countermodel for that statement. No equivalence with
JC2 is claimed. The geometric argument is explicitly two-dimensional;
it supplies no inversion argument for the three-dimensional control.

The accompanying exact checker verifies the displayed polynomial and
chart identities through both direct polynomial differentiation and the
independent rational chart Jacobian. No finite search is load-bearing.

# Coupling the two constant rows: one boundary root is forced monomial

17 September 2026. Status: AUTHOR-PROOF; independent review required.
This note consumes the useful constant-row theorem independently obtained on
`worker/r17-repeated-root-valuation-tower-20260917` at
`2b96bc8e4d1702896e8cd4ad278b958901792364`, and rederives the short global
consequence needed here. The conclusion uses BOTH rectangle edges and the RNS
hypothesis `u!=v`.

## 1. Constant-row equation on each edge

For the x-edge, note 10 has `N=u(r+s)-1` and

    u*a*T_N'+(ru-1)*a'*T_N=kappa/(r*a^(r-1)).

Put

    W_x=a^r*T_N,      c=kappa/r.

Then exactly

    u*a*W_x'-a'*W_x=c*a.                                  (1)

The repeated-root worker proves directly from (1) that `W_x` is a polynomial,
every zero of a is a simple zero of W_x, and a root of a can never have
multiplicity u. The same statements also follow by the local pole/order
calculation reproduced below when needed.

Exchange x and y. Because the original convention is
`J(P,Q)=P_x Q_y-P_y Q_x`, the exchanged edge sees `-kappa`. With the unique
monic degree-u edge root b(x), its endpoint polynomial satisfies

    v*b*W_y'-b'*W_y=-c*b.                                  (2)

Again W_y is polynomial, every root of b occurs as a simple zero of W_y, and
no root of b has multiplicity v.

## 2. Degree dichotomy for one constant row

Consider generally

    e*f*W'-f'*W=c0*f,      c0!=0,                          (3)

with f monic of degree d>0 and W nonzero polynomial of degree D>0. Comparing
leading terms gives

    (e*D-d)*lc(W)*y^(d+D-1)

on the left, while the right has degree d. Therefore

    D=1,  or  (D>=2 and d=e*D).                            (4)

The second alternative is the moment/degree identity proved more fully in the
repeated-root packet. For `D=1`, every root of f must be a zero of W, so f has
only one distinct root. Hence

    W linear  =>  f=(y-alpha)^d.                           (5)

In our centered edge normalization the coefficient of degree d-1 in f is
zero. Equation (5) therefore forces alpha=0:

    W linear  =>  f=y^d.                                  (6)

No generic-root assumption enters.

## 3. Opposite-edge consequence from u!=v

Apply (4) to (1): here `e=u`, `d=v`. Thus

    deg W_x=1,  or  v=u*deg W_x.                           (7)

Apply it to (2): here `e=v`, `d=u`. Thus

    deg W_y=1,  or  u=v*deg W_y.                           (8)

Since u and v are positive and unequal, at least one ratio is strictly below
one and its higher-degree alternative is impossible.

If `v>u`, (8) forces W_y linear and therefore, by the centered normalization,

    b(x)=x^u.                                               (9)

If `u>v`, (7) forces W_x linear and therefore

    a(y)=y^v.                                              (10)

This is a genuinely two-edge theorem: **every full RNS Keller solution would
have at least one completely monomial shared boundary root.**

There is a useful strengthening. If `v>u` and u does not divide v, then the
second alternative in (7) is impossible as well, so

    a(y)=y^v,  b(x)=x^u.                                  (11)

Symmetrically, if `u>v` and v does not divide u, both roots are monomial. Thus
only the integer-ratio strata

    v=k*u  or  u=k*v,   k>=2,                              (12)

can retain a nonmonomial root on the longer edge. In that stratum the
nonmonomial root is not arbitrary: the repeated-root worker's exact
classification supplies a square-free endpoint W of degree k whose simple
zeros carry the root multiplicities of a (or b), with the moment identities
recorded there.

## 4. Interaction with the new (2,3) third row

For `(r,s)=(2,3)`, note 09 is symmetric under edge exchange. Hence in addition
to the monomial-edge conclusion above it gives

    a | p1

for the first lower x-row, and

    b | p1_y

for the first lower y-row (where `p1_y` denotes the coefficient of
`y^(2v-1)` in P). If `v>u`, (9) makes the latter the literal original-ring
divisibility

    x^u | [y^(2v-1)]P.                                    (13)

If both roots are monomial, the highest horizontal and vertical edges of P
and Q contain only their common corner monomials, and (13) plus its x-edge
analogue constrain the first interior shell from both directions.

No incompatibility of the shared corner-adjacent coefficient follows from
(13) alone: the coefficient `x^(2u-1)y^(2v-1)` is allowed by both divisors.
This is an explicit falsification of the tempting claim that the first coupled
shell already closes RNS.

## 5. Literal U2 check

The new monomial-edge theorem does NOT yet satisfy an existing U2 hypothesis:

* U2's source-line lemma requires ALL positive-y coefficients of P to have a
  common root (equivalently after translation `P(0,y)` is constant). Equation
  (9) controls the highest-y coefficient only, not every positive-y row.
* U2 BP requires the displayed `S=y L(xy)` shape with all but one negative row
  literally divisible by the appropriate powers of L. A monomial top edge and
  (13) supply only the first such boundary divisor.
* U2 RB is a special repeated-block polynomial, not a consequence of (9).

Thus no U2 theorem is invoked by analogy. The next useful target is concrete:
propagate the monomial edge through successive NATIVE lower y-rows until either
all positive-y coefficients acquire the common factor x (triggering the
source-line lemma) or the first nondivisible row has exactly the BP form.

## 6. Endpoint versus finite-support route

This note also sharpens the bottom-up strategy. The corrected T-series itself
can be infinite (note 10), but the endpoint W is a genuine polynomial. The two
finite polynomial equations (1),(2) force (9)--(12) before any attempt to
propagate individual native rows. Hence subsequent finite-support work should
start from the monomial short edge rather than from arbitrary repeated a,b.

No full RNS exclusion or counterexample is obtained here.

Terminal verdict: OPEN.

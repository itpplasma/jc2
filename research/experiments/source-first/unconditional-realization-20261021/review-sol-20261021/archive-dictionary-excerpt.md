## 1. Part 1 — the dicritical places at infinity

**Lemma D0 (PROVED HERE).** For a divisorial `v` at infinity that is dicritical
with image curve `D_j`, one has

        ord_v(dx ^ dy) = e_j - 1 >= 0,       i.e.  e_j = 1 + ord_v(dx ^ dy).

*Proof.* `dP ^ dQ = c dx ^ dy`. Realise `v = ord_E` on a smooth model `W` with
local coordinates `(u,w)`, `E={u=0}`, at a generic point of `E`. Since `v` is
dicritical, `P,Q` are regular there and `E` dominates the curve `D_j`. Pick
target local coordinates `(g,h)` at the generic point of `D_j` with `g` a local
equation of `D_j`; `(g,h)` is an analytic coordinate change of `(P,Q)` there, so
`ord_E(dP^dQ)=ord_E(dg^dh)` after multiplying by a unit. By definition of the
divisorial index and of `E->Z_j` being birational (QUOTED, BUDGET Section 3),
`g(P,Q)=u^(e_j) * unit`, while `h(P,Q)=h_0(w)+u(...)` with `h_0'(w)!=0` for
generic `w` (this is `k_j=1` generically). Then
`d(u^(e_j) eps) ^ dh(P,Q)` has `u`-order exactly `e_j-1`. QED

For the monomial valuation with `v(x)=a, v(y)=b` one has `ord_v(dx^dy)=a+b-1`
(PROVED HERE, standard toric computation; the case `(1,1)` is the ordinary
blowup). So a monomial dicritical needs `a+b>=1`.

**Lemma D1 (PROVED HERE; uses the ALIGNED ROWS).** Every dicritical `v`
satisfies `v(x)*v(y) < 0`.

*Proof.* `v` is at infinity, so `min(v(x),v(y))<0`. Write
`P=sum_j d_j(x) y^j` with `d_(beta p)=x^(alpha p)` and `deg d_j<=alpha p-1` for
`j<beta p` (first aligned row), and `P=sum_i c_i(y)x^i` with
`c_(alpha p)=y^(beta p)` and `deg c_i<=beta p-1` for `i<alpha p` (second row).
Three cases.
(i) `v(x)=-r<0, v(y)=0`: `v(d_j y^j) >= -r(alpha p-1) > -r*alpha p =
v(x^(alpha p) y^(beta p))`, so the corner term is the *unique* minimiser and
`v(P) = -r*alpha p < 0`.
(ii) `v(x)=0, v(y)=-s<0`: symmetric with the second row, `v(P)=-s*beta p<0`.
(iii) `v(x)=-r<0, v(y)=-s<0`: over the whole rectangle `-ri-sj` is uniquely
minimised at `(alpha p,beta p)`, so `v(P)=-(r*alpha p+s*beta p)<0`.
In all three cases `v(P)<0`, so `v` is not dicritical. QED
COMPUTED corroboration: `scripts/monomial_exclusion.py`, exhaustive over 1344
weights on 8 parameter tuples, zero failures.

**Theorem A (PROVED HERE; uses KELLER).** No monomial valuation of `C(x,y)` in
the coordinates `(x,y)` is dicritical.

*Proof.* By D1 only `a*b<0` survives. Say `v=v_(a,b)` with `a<0<b`. A monomial
valuation takes the exact minimum over the support, so `v(P)>=0` forces
`ai+bj>=0` for every `(i,j) in Supp(P)`; taking `j=0` forces `i=0`, i.e.
`P(x,0)` is constant; likewise `Q(x,0)`. Then `P_x(x,0)=Q_x(x,0)=0`, so
`[P,Q](x,0)=0!=c`. Contradiction. The case `b<0<a` gives `P(0,y),Q(0,y)`
constant and `[P,Q](0,y)=0`. QED
COMPUTED corroboration: `scripts/monomial_exclusion.py`, 77350 exhaustive
weight/support pairs, zero failures.

**Consequence (PROVED HERE).** *Every* dicritical place of this sector is a
NON-monomial (infinitely near) place with `v(x)*v(y)<0` and
`ord_v(dx^dy)>=0`. In particular the whole toric boundary of every toric
compactification of the source lies in `D_infty` (`P` or `Q` has a pole there).

**Non-claim.** A *complete list* of dicritical places is **not** determined by
the normal form (CONJECTURAL that one exists at this level of data): the
conditions above are necessary, and the set of non-monomial places satisfying
them is infinite, cut down only by the actual interior coefficients `p_ij,q_ij`,

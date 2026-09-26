# Same-source collision equations: exact remaining bridge

26 September 2026. Independent continuation for
`W16/uniform-chart-exact-j/source-restriction-injectivity`, consumer
`W16_SCOPE_ASSEMBLY`. This packet gives a precise block on the requested
same-source consequence. It does not promote a graph node or claim an actual
Keller collision.

## Scope and source bookkeeping

Keep one source `S=C[x,y]`, one unchanged pair `F=(P,Q)` with
`J(P,Q)=kappa in C*`, and every actual missing prime `M_i`. Write
`a(y)=P(0,y)`, `b(y)=Q(0,y)`, `r(y)=P_x(0,y)`, and `v(y)=Q_x(0,y)`.
For each admitted chart retain its own `q_i,e_i,beta_i` and the complete
source coefficient arrays `P=sum_l p_l(x)y^l`, `Q=sum_l q_l(x)y^l`.
The coefficient extraction identity from the reviewed result gives, for
every actual chart,

`[w_i^(q_i m)] H_(i,l,P) = [x^m]p_l(x)` and
`[w_i^(q_i m)] H_(i,l,Q) = [x^m]q_l(x)`.

These statements apply at `q_i=1` and `q_i>1`. At `q_i>1`, the coefficients
of powers of `w_i` not divisible by `q_i` vanish; they are not additional
coefficients of the source. The common Kummer coordinate `z` (with
`x=z^N`) is only a cover coordinate. The retained source line is `x=0`
(and its inverse image `z=0`); it is not any missing-prime boundary `u_i=0`.
No cancellation is made after passing to the cover.

## What the common arrays say at a collision

The line divided differences are

`D_a(s,t)=(a(s)-a(t))/(s-t)`, `D_b(s,t)=(b(s)-b(t))/(s-t)`.

Suppose `(s0,t0)` is an off-diagonal common zero. For every `i`, the
constant rows `m=0` of its complete chart arrays recover these same
identities `a(s0)=a(t0)`, `b(s0)=b(t0)`. They do not give separate chart
collisions. Every positive row `m>=1` records the same source coefficients
`[x^m]p_l,[x^m]q_l` in all charts. Thus cross-prime equality is an identity
of one source array, including when some `q_i>1`; it supplies no second
value of either line polynomial at `(s0,t0)`.

The exact-J restriction at the two source points gives

`r(s0)b'(s0)-a'(s0)v(s0)=kappa`,
`r(t0)b'(t0)-a'(t0)v(t0)=kappa`.

Subtracting yields the exact relation

`(r(s0)-r(t0))b'(s0) + r(t0)(b'(s0)-b'(t0))`
` - (a'(s0)-a'(t0))v(s0) - a'(t0)(v(s0)-v(t0)) = 0`.

This is a same-source relation between the first transverse row and the
line data, but it is only the difference of two already-required source
Jacobian rows. It does not imply that the collision is absent: the
Jacobian row at either point permits a collision, as the reviewed local
control demonstrates. Pullbacks to every chart are those same rows after
chain rule, so changing `q_i,e_i` does not make them independent equations.

More generally, the positive rows are not disposable: the full identity
`P_x Q_y-P_y Q_x=kappa` couples them to each other and to the constant row.
A new proof of unit generation must eliminate an off-diagonal common zero
using that entire coupled system (or another source-global theorem). The
coefficient compatibility alone merely identifies the rows; it does not
eliminate them. This identifies the precise unproved bridge without claiming
that the complete system has a solution with a collision.

## Scope boundary and precise block

For an actual source, `P,Q` lie in every actual chart ring because they are
the target coordinate functions pulled back to the actual finite normalizer.
The reviewed all-chart intersection is the integral closure `A` of `R` in
the source field, and membership of `P,Q` there is automatic. It gives no
additional source-line evaluation. Consequently, the chart-membership
statements and their cross-prime coefficient equalities, by themselves,
produce no new collision equation beyond the common source arrays above.
This is not a claim that the whole geometry of actual primes is irrelevant;
using it to force injectivity would require a further theorem coupling the
higher source rows to the collision ideal.

Exact status: the requested consequence reduces to proving, for a globally
polynomial pair satisfying the full exact-J identity and all actual-source
boundary hypotheses, that

`(D_(P(0,y)),D_(Q(0,y)))=C[s,t]`.

The complete-chart coefficient identities currently give no such Bezout
certificate, and the available exact-J rows reproduce (rather than augment)
the source identity. I find no valid elimination of the positive rows and
return this as a precise block. This does not prove the implication false,
construct an actual source, or confuse a formal/Kummer control with one.

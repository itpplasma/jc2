# G10 — Actual-source gradient obstruction to the G09 polar signs

24 September 2026. **AUTHOR-PROOF / exact source-global reformulation; no status promotion.**

## Question and disposition

For an actual polynomial Keller pair (F=(P,Q)) on the whole original plane

\[
J(P,Q)=P_xQ_y-P_yQ_x=1,
\]

G09 asks whether every target-polar valuation satisfies

\[
M_E:=\max\{-v_E(x),-v_E(y)\}\ge q_E
\quad(E\in H_P),
\qquad
M_E\ge p_E
\quad(E\in H_Q).
\]

The following identities are source-global and exact:

\[
q_E-M_E=v_E((P_x,P_y))\quad(E\in H_P),
\qquad
p_E-M_E=v_E((Q_x,Q_y))\quad(E\in H_Q),             \tag{G10}
\]

where (v_E((A,B))=\min(v_E(A),v_E(B))) is the divisorial order of the
gradient ideal. Consequently G09 is equivalent to saying that the relevant
target-polar valuations do not have positive order on the corresponding
gradient ideal. This exposes the exact remaining obstruction: an actual
counterexample to the sign inequalities would be a dicritical valuation at
source infinity where both partial derivatives of the nonconstant output
vanish to positive divisorial order.

This is a reduction, not a proof that such valuations cannot occur and not an
actual Keller counterexample. The G09 inequalities remain OPEN for arbitrary
actual Keller pairs. The derivation does identify a concrete global geometric
subproblem and rules out deriving the signs merely from affine smoothness of
the output map.

## Proof on (H_P)

Fix (E\in H_P). Put
\[
\alpha=-v_E(x),\qquad \beta=-v_E(y),\qquad q=-v_E(Q)>0.
\]
The residue of (P) is nonconstant. View the function field
\(\mathbb C(x,y)\) as a one-variable function field over \(\mathbb C(P)\).
The valuation (v_E) is a place over this base; its residue extension is
separable in characteristic zero. Choose a uniformizer (s) at that place.
The derivation
\[
D_P=P_y\,\partial_x-P_x\,\partial_y
\]
annihilates (P), and the Jacobian identity gives
\[
D_P(Q)=P_yQ_x-P_xQ_y=-1.
\]
Thus over \(\mathbb C(P)\), locally (D_P=c(s)\,d/ds\). Write
\(Q=s^{-q}h(s)\) with (h) a unit. In characteristic zero,
\(v_E(dQ/ds)=-q-1\), so \(D_P(Q)=-1\) forces
\(v_E(c)=q+1\).

For a rational function (g) with (v_E(g)=-a<0), its derivative in
characteristic zero has order \(v_E(dg/ds)=-a-1\). For a coordinate regular
along (E), the coefficient of (s^0) is algebraic over \(\mathbb C(P)\)
and is killed by the extended \(\mathbb C(P)\)-derivation, so its derivative
has nonnegative order. Since \(M_E>0\), at least one of (x,y) has a pole;
for every pole coordinate the exact calculation gives
\[
v_E(P_y)=q-\alpha\quad\text{if }\alpha>0,
\qquad
v_E(P_x)=q-\beta\quad\text{if }\beta>0.
\]
For a regular coordinate the corresponding derivative has order at least
\(q+1\), which is strictly larger than (q-M_E). Thus the minimum of the
two partial-derivative orders is attained at a coordinate with pole order
\(M_E\), and equals
\[
v_E((P_x,P_y))=q-M_E.
\]

## Proof on (H_Q)

For (E\in H_Q), put \(p=-v_E(P)>0\) and use
\[
D_Q=Q_y\,\partial_x-Q_x\,\partial_y.
\]
Then \(D_Q(Q)=0\), \(D_Q(P)=1\), and the same uniformizer calculation
with (P=s^{-p}h(s)) gives (v_E(c)=p+1) for
\(D_Q=c(s)d/ds\). For each pole coordinate the orders are
\[
v_E(Q_y)=p-\alpha\quad(\alpha>0),
\qquad
v_E(Q_x)=p-\beta\quad(\beta>0).
\]
Regular coordinates contribute order at least (p+1), so
\(v_E((Q_x,Q_y))=p-M_E\), proving (G10).

## What polynomial source data do and do not add

Because (J=1), (P_x,P_y) have no common zero in \(\mathbb A^2\):
otherwise the Jacobian would vanish there. By the Nullstellensatz,
\((P_x,P_y)=\mathbb C[x,y]\). The same holds for \((Q_x,Q_y)\).
Thus a positive value in (G10) cannot be centered at an affine source point;
it can only occur over the projective boundary. This is the precise
source-global location of a possible sign failure. The affine unit-ideal
statement does not exclude it: a divisorial valuation at infinity can assign
positive orders to both generators while polynomial coefficients in a Bezout
identity have poles at that valuation.

The independently reviewed original-plane polar floor for (t=xy) gives
\(q\le\alpha+\beta\) on (H_P), and symmetrically \(p\le\alpha+\beta\)
on (H_Q). Hence any failure of G09 has the sharper profile
\[
0<q-M_E\le\min(\alpha,\beta)\quad(E\in H_P),
\]
or its (H_Q) analogue. In particular both source coordinates have poles
there. This rules out a failure at a divisor where only one of (x,y) has a
pole, but leaves the two-coordinate boundary valuations open.

The gradient-ideal viewpoint gives a global boundary-intersection avenue:
one must rule out a common infinitely-near zero of the two partial
derivatives along a divisor on which the other output is polar and the first
output is dicritical. There are no common affine zeros, but the projective
closures of the two derivative zero curves can meet on the line at infinity,
and subsequent blowups can retain positive orders. Bezout bounds on the finite
projective base locus do not by themselves force zero order on these
valuations or compare that order with (q-M_E). No such exclusion is
established here.

## Consumer and exact scope

If an independent source theorem proves
\(v_E((P_x,P_y))\le0\) on all (H_P) and
\(v_E((Q_x,Q_y))\le0\) on all (H_Q), then (G10) supplies exactly G09's
fixed inequalities. G09's finite-generic-direction argument then gives one
linear source direction with all requested target-polar signs, and G08's
signed UFC consumer simplifies to its nonnegative-floor form. Without that
gradient-valuation exclusion, genericity cannot repair a failed divisor.

This result concerns target-polar divisors on a common resolution of the
original source. It does not identify them with actual missing primes of the
finite normalizer, does not assign them finite-map ramification indices, and
does not prove any inverse identity. The closest reviewed controls remain:
G09's rational full-J local model (not polynomial on the affine source), and
the reviewed (t=xy) polar floor (which gives only the sum
\(\alpha+\beta\), not the maximum required by G09).

## Provenance

Source files were available and their byte hashes are recorded in
`freeze.json`. The authoring checkout was exactly `main@7b3e037070d46d1ef2f7575299fb413451e6dde9`.
No authoritative project files were edited. This packet has no independent
review yet.

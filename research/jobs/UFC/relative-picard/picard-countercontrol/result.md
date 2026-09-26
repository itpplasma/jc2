# Countercontrol for generic relative Picard bounds

25 September 2026. **SCOPED NO-GO for generic-class-only bounds.**

The closest hostile control is the reviewed rational full-J family
\[
x=s^{-1}+s^{n-1}t,\quad y=s,\quad P=t,\quad Q=t^3+s^n/n,
\qquad P^*=P+Q^{-1},\quad Q^*=Q .
\]
On \(D_0=(s=0)\), \(P^*|_{D_0}=t+t^{-3}\) and
\(Q^*|_{D_0}=t^3\), so \((d_{P^*},d_{Q^*})=(4,3)\) while
\(k_{D_0}=n-1\). The polar divisor \(E_\infty\) has \(q=n\), coordinate
pole order \(M=n-1\), and gap \(q-M=1\). On a generic \(P^*=\lambda\)
fibre the complete \(dQ^*\) divisor has canonical class; the Kummer equation
\[
s^n=n\big((\lambda-t)^{-1}-t^3\big)
\]
has genus \(g=(4n-3-\gcd(n,3))/2\). Thus the full generic class identity
accommodates unbounded positive \(k_{D_0}\) when \(n\) varies.

This decisively falsifies a bound inferred only from the complete generic
Picard identity, the displayed restriction degrees, and the polar gap. It is
not a polynomial Keller source: the rational coordinates and outputs have
poles on affine loci. It therefore does not falsify a stronger theorem using
extension across all of \(U=\mathbb A^2\), nor realize a positive-gradient
Keller source.

The formulas and this scope are covered by the independently reviewed
research/coord-20260924/queue/ufc/strong-dicritical-budget/ packet. Keep
the polynomial-source transfer as the open step; do not import the rational
control as a counterexample to JC2. Exact base and patch digest are in
freeze.json.

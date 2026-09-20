# E continuation: all-degree polynomial Weyl-orbit control

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
No JC2 closure is claimed. Base inspected by Astra: 33ae6c7e.

## Result

Finite polynomial operator windows, complete value-polynomial moment recurrences,
and a bounded polynomial unit row do not force the weighted residue cancellation
needed by the E filtered primitive problem. An all-degree quartic family gives
literal J=1, an actual finite normalization, arbitrarily long polynomial Weyl
prefixes, and a nonzero weighted moment.

## Construction

For n>=2 with gcd(n,3)=1, set

\[
q=w^4+sw,\quad E=s+4w^3,\quad B_*={\bf C}[s,w,E^{-1}],
\]
\[
P_n=s+q^n,\qquad Q=q,\qquad x=E^{-1},\quad y=-E^3w.
\]

Then
\[
w=-x^3y,\quad s=x^{-1}+4x^9y^3,\quad
q=-x^2y-3x^{12}y^4,
\]
and dP_n wedge dQ=dx wedge dy; the source is localized, not a
polynomial Keller counterexample. The generic missing index is two and the
finite-pole lattice is M=E^{-3} C[s,w].

Take
\[
f_n=q^{2n-3}w^3/E^3=-x^{12}y^3q^{2n-3}.
\]
At the two generic q-poles its valuations are 9 and 4n, so f_n lies in
the complete bounded space F while having missing-divisor order -3=1-2e.

For the ambient source valuation nu_x,
\[
\nu_x(P_ng)=\nu_x(g)-1,\quad \nu_x(Qg)=\nu_x(g)+2,
\]
\[
\nu_x(D_0g)\ge\nu_x(g)+1,\qquad
\nu_x(D_Qg)\ge\nu_x(g)-2.
\]
Since nu_x(f_n)=4n+6, every word of length at most 2n+3 in
P_n,Q,D_0,D_Q is a literal polynomial in x,y, and all Weyl commutators
hold exactly. Nevertheless P_n^(4n+7) f_n has an uncancelled x^(-1)y^(2n)
term, so the complete orbit eventually leaves the polynomial ring.

## Nonzero weighted obstruction

The source trace is
\[
\operatorname{Tr}(f_n)=\frac{3q^{2n-3}s^2}{27s^4+256q^3}.
\]
On the missing normalization, Q(w)=-3w^4 and
T_n(w)=-4w^3+(-3)^n w^(4n). The residue functional has
\[
\Lambda(f_n)=-\frac1{12}\operatorname{Tr}_{C(w)/C(t)}
\frac{Q'(w)Q(w)^{2n-3}}{T_n'(w)^2}.
\]
At a nonzero critical point a with
a^(4n-3)=3/(n(-3)^n), the two colliding branches give
\[
\operatorname{Res}_{t=T_n(a)}(\Lambda(f_n)dt)
=\frac{a^2Q(a)^{2n-3}}{12(4n-3)}\ne0.
\]
Thus the weighted moment obstruction survives arbitrarily long exact
polynomial operator prefixes.

The same source has bounded polynomial sections
\[
g_1=E^{-3}=x^3,\qquad g_2=P_n^3E^{-3}=(1+xR)^3,
\]
with R=4x^9y^3+q^n and the explicit Bezout identity
\[
1=(1-3z+6z^2)g_2-R^3(10+15z+6z^2)g_1,\quad z=xR.
\]
Yet Lambda(g_1) has a nonzero residue at the same critical value. Unit
generation is therefore not filtered exactness.

## Controls and boundary

The construction is a localized Jacobian-one control; before localization
J_(s,w)(P_n,Q)=E, so it is not a characteristic-zero polynomial Keller pair.
It retains the quartic normalization and all generic q-poles. It does not claim
the exceptional cusp is covered, nor any all-component source theorem.
Automorphisms and the previously reviewed non-Keller derivative controls remain
separate. No trace regularity, bounded decomposition, Rees surjectivity or
finite-transport theorem is assumed.

## First unsupported implication

\[
\boxed{\text{complete polynomial Weyl orbit of the actual whole-plane witness}
\Longrightarrow\tau(c\rho(f_*))=0.}
\]

The control only proves that every fixed finite orbit window, moment recurrence,
or polynomial unit-row substitute is insufficient. The missing source-global
weighted-moment cancellation remains open.

## Finite Luna checks

1. Verify the four valuation inequalities and the first negative Laurent term.
2. Replay both infinity expansions and M=E^{-3}C[s,w].
3. Recompute the trace and the critical-value residue, retaining all conjugates.
4. Verify the displayed Bezout identity and its nonzero weighted residue.

**Verdict: CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS.**

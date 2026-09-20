# Luna review: all-degree polynomial Weyl-orbit control

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**
Reviewed against E04 on current main.

## Passed control

For \(n\ge2\), \(\gcd(n,3)=1\), with
\[
q=w^4+sw,\quad E=s+4w^3,\quad P_n=s+q^n,\quad Q=q,
\]
and localized source \(B_*=\mathbf C[s,w,E^{-1}]\), one has
\[
dP_n\wedge dQ=dx\wedge dy,\qquad x=E^{-1},\quad y=-E^3w.
\]
The two generic \(q\)-infinity branches give \(v(f_n)=9,4n\) for
\(f_n=q^{2n-3}w^3/E^3\), while \(v_E(f_n)=-3\) for \(e=2\); the complete
bounded-space inequalities therefore pass.

The \(x\)-valuation estimates
\[
\nu(P_ng)=\nu(g)-1,\quad \nu(Qg)=\nu(g)+2,\quad
\nu(D_0g)\ge\nu(g)+1,\quad \nu(D_Qg)\ge\nu(g)-2
\]
are correct. Hence every word of length at most \(2n+3\) is polynomial, while
\(P_n^{4n+7}f_n\) has the claimed uncancelled \(x^{-1}y^{2n}\) term.

The quartic trace, residue functional and critical-value calculation pass:
\[
\operatorname{Tr}(f_n)=\frac{3q^{2n-3}s^2}{27s^4+256q^3},
\quad
\operatorname{Res}_{T_n(a)}(\Lambda(f_n)d t)
=\frac{a^2Q(a)^{2n-3}}{12(4n-3)}\ne0.
\]
The displayed Bézout identity for \(g_1=x^3\), \(g_2=(1+z)^3\) is exact and
its weighted residue is nonzero.

## Scope boundary

This is a localized Jacobian-one control; before localization
\(J_{s,w}(P_n,Q)=E\), so it is not a polynomial Keller pair. It proves that no
fixed finite Weyl-orbit window, complete moment recurrence, or polynomial
unit-row condition supplies the source-global weighted cancellation.

**First unsupported implication:** a complete Weyl orbit for an actual
whole-plane Keller witness forces the weighted moment
\(\tau(c\rho(f_*))\) to vanish. No E or JC2 closure follows.

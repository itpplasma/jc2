# Luna exact check: finite conormal repair of the conductor control

20 September 2026. Frozen base `1b5a110d1c5fa44a2c75d2a886318974f5e42b8b`.
Exact arithmetic with SymPy 1.14.0; no promotion to a Keller construction.

## Replay

For the control
\[
P_c=H+V,\qquad Q_c=\tfrac14H^2+WH^2(28+27H^2),
\]
the exact calculation gives `H^2 | J(P_c,Q_c)`. In the `(W,V)` chart,
\[
J(P_c,Q_c)=1+(140+\tfrac92V)W
 +(672V-\tfrac{15}{2}V^2)W^2+O(W^3).
\]
For \(P=\sum\Pi_i(V)W^i\), \(Q=\sum\Theta_i(V)W^i\), the coefficient
functional is
\[
D_n=\sum_{i+j=n+1}(i\Pi_i\Theta_j'-j\Pi_i'\Theta_j).
\]
The first equations are `D_0=D_1=D_2=0`, `D_3=-1`, `D_4=12V`.

## Finite repair

The source elements
\[
R_P=L-V^2+H(K+2L^2-U),\qquad R_Q=-U+V^3-3HLU
\]
together with the checked finite `W`-polynomial corrections below remove the
first `W` defect:
\[
\begin{aligned}
\delta P={}&2V^3W+(V^3-11V^4)W^2
 +(66V^5-6V^4-V)W^3\\
&+(-438V^6+39V^5+8V^2)W^4,\\
\delta Q={}&-3V^4W+18V^5W^2-115V^6W^3
 +(792V^7-2V^3)W^4\\
&+\tfrac{1280}{43}HW^3-\tfrac{2484}{43}W^5
 -\tfrac9{10}VW^5-V^4(5757V^4-28)W^5.
\end{aligned}
\]
The resulting pair satisfies
\[
J(P,Q)=1-(1008V+\tfrac{123}{2}V^2)W^2+O(W^3).
\]
On the conductor curve `C:K=0`, with `s=z+z^5`, the correction preserves both
node action values and tangent determinants. On the disjoint curve `C_H`, it
preserves `J(P,Q)\equiv1\pmod H`.

## Exact boundary of the result

There is no obstruction at this finite conormal order. This is only a finite
jet in `S`, not a global pair with `J=1`; `H^2|J(P_c,Q_c)` remains for the
uncorrected control. The first unsupported implication is now the extension
of compatible finite recurrences to an exact polynomial pair in `S`, without
completion descent or bounded-degree exhaustion. Localized/formal controls and
automorphisms remain at their prior scopes.

## Finite next checks

Continue the exact `W^2,W^3` recurrence while retaining both conductor nodes
and `C_H`; compute the degree-5/6 E-leading module modulo the conductor; and
solve the exact parity equations with all retained components. Any exact
survivor must still prove `J=1` and noninvertibility before being relevant to
JC2.

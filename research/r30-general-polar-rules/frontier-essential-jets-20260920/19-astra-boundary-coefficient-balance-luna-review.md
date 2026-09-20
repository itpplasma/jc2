# Luna review: Astra boundary coefficient balance

20 September 2026. **FAIL WITH SCOPE.** Reviewed against the fixed HK source
algebra, the signed-factor constraint note, and the current main history
through `bd26bf02` (the algebraic source is unchanged by later integration).

## Safe core

At a generic smooth boundary point, with
\(f=s^4u\), \(g=g_0(t)+O(s)\), and
\(dx\wedge dy=s^3a(s,t)ds\wedge dt\), coefficient comparison gives
\[
4u_0g_0'=j_0a_0,
\qquad j_0=J(h,\ell)(P,Q)|_E.
\]
This is a generic local identity. Division by (g_0') is not valid at
ramification points, and (a_0) is a local coefficient rather than a fixed
global scalar.

The corresponding divisor relation is valid only after choosing the
normalization/compactification and retaining signed (E)-orders together
with both infinity zeros and poles. It is bookkeeping, not a contradiction.

The gradient identity
\[
\nabla f=
\begin{pmatrix}P_x&Q_x\\P_y&Q_y\end{pmatrix}\nabla h(P,Q),
\quad J(P,Q)=1,
\]
does imply equality of the two gradient ideals. No Fitting positivity or
factorwise regularity follows.

## Exact first unsupported implication

The unproved step is excluding the signed records from note 18—or proving a
positive Fitting/conductor/filling defect—from (A1), (A2), (B1), and the
finite source data. The localized Keller and fixed-algebra controls show why
the local identities do not suffice. No trace regularity, boundary constancy,
or JC2 conclusion is promoted.

# Exact-J residue forces a missing beta coefficient to vanish

Disposition: source-side chart restriction; author proof, independent review pending.

## Scope

Fix an actual polynomial pair (P,Q\in\mathbb C[x,y]) with
\(J_{x,y}(P,Q)=\kappa\in\mathbb C^*\). Assume an admitted per-prime chart
has coordinates \((u,c)\), integers \(q,e\ge1\), \(n=q+e\), and
\[
 x=u^{-q},\qquad y=u^n\bigl(c-\beta(u^{-1})\bigr),\qquad
 \beta(w)=\sum_{j\ge1}b_jw^j,
\]
with \(A=P\circ\lambda, B=Q\circ\lambda\in\mathbb C[u,c]\). These are
the chart hypotheses in `W16_SOURCE_CHART_COVERAGE_PARTITION`; for \(q>1\)
the formulas are in the admitted Kummer function field, and no identification
of that field with \(\mathbb C(x,y)\) is made. The statement is conditional
on this actual-source chart, not a source-existence claim.

## Theorem

Under these hypotheses,
\[
                         b_e=0.
\]

### Proof

Exact Jacobian gives a polynomial primitive \(H\in\mathbb C[x,y]\) such
that
\[
                    P\,dQ=\kappa x\,dy+dH.
\]
Indeed, \(d(P\,dQ-\kappa x\,dy)=0\), and every closed polynomial
one-form on \(\mathbb A^2\) is exact. Pull this identity to the chart
function field. Since \(A,B\) are polynomials, \(A\,dB\) has no pole at
\(u=0\). Also, \(H(x(u),y(u,c))\in\mathbb C[u,u^{-1},c]\). The coefficient
of \(u^{-1}du\) in the normal part of the differential of any Laurent
polynomial in \(u\) is zero: a term \(a(c)u^m\) contributes
\(m a(c)u^{m-1}du\), and exponent \(-1\) would require \(m=0\), whose
derivative vanishes. Thus the \(u^{-1}du\) coefficient of \(dH\) is zero.

Expanding the chart coordinates gives
\[
 x\,dy
 =u^e\,dc+n c u^{e-1}\,du
   -\sum_{j\ge1}b_j(n-j)u^{e-j-1}\,du.
\]
Only \(j=e\) contributes to \(u^{-1}du\), and its coefficient is
\(-b_e(n-e)=-q b_e\). Comparing residues in the pulled-back primitive
identity yields \(0=\kappa(-q b_e)\). Characteristic zero and
\(\kappa q\ne0\) give \(b_e=0\). This computation takes place in the
common chart field, so it also applies when \(q>1\).

## Consequence for the selected q=1, e=2 chart

If \(q=1,e=2\), then \(n=3\), and the theorem forces the interior
quadratic coefficient \(b_2\) to vanish. The reviewed BGV chart admission
also says that the interior coefficients \(b_1,b_2\) cannot both vanish:
otherwise a lawful source shear linearizes the transition, contradicting
the admitted affine-normalizer hypotheses. Hence \(b_1\ne0\). The legal
q=1 source shear removes the terms of degree at least three, and scaling
normalizes \(b_1=1\). Therefore every actual chart already satisfying
\(q=1,e=2\) reaches the selected \(\beta(w)=w\) chart after the recorded
legal changes.

This does **not** prove that any hypothetical source has a prime with
\(q=1,e=2\); it does not handle other \((q,e)\), establish literal target
ring integrality, or prove JC2. It does show that the admitted \(q=1,e=2\)
class with nonzero quadratic beta coefficient is incompatible with the
full exact-J source identity, even before imposing a particular coefficient
profile such as \((2,3)\).

## Evidence status and next use

This is an author proof derived from the exact-J primitive theorem and the
reviewed per-prime chart formulas. Independent reconstruction is pending.
The proposed consumer is to refine `W16_Q1_SELECTED_CHART_ADMISSION_SCOPE`
and retire the q=1,e=2 nonzero-\(b_2\) residual from exact-J chart work if
review passes. The proof graph and queue have not been changed.

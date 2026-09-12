# Arithmetic intake: do not re-solve coprime component powers

10 September 2026. QUOTED AND CHECKED statement and chart adapter; the external
paper is not formally verified here. This is allocation/provenance, not a new
special-case JC2 theorem or an exhaustive literature audit.

Primary source: Vered Moskowicz, *A variation on Magnus' theorem and its
generalizations*, arXiv:1810.08202v2, Theorems 2.6 and 2.7, Section 4.
https://arxiv.org/html/1810.08202v2

For a Keller pair, use the source invariants

 A_inv=gcd(deg_y P,deg_x([y^(deg_y P)]P)),
 C_inv=gcd(deg_y Q,deg_x([y^(deg_y Q)]Q)).

Theorem 2.6 gives automorphy in the positive-leading-degree, equal-normalized-
ratio case when gcd(A_inv,C_inv) is 1 or 2, or one invariant is 1, 4, or a
prime. Theorem 2.7 retains the individual-invariant condition without those
ratio hypotheses. Do not apply the larger gcd list in Theorem 2.4 to our
equal-ratio chart; that theorem has a different hypothesis.

For our aligned primitive leading rows, the adapter is immediate:

 deg_y P=beta*p, deg_x([y^(beta*p)]P)=alpha*p,
 deg_y Q=beta*q, deg_x([y^(beta*q)]Q)=alpha*q,
 gcd(alpha,beta)=1.

Therefore A_inv=p, C_inv=q, and both normalized pairs are (alpha,beta).
A counterexample in this chart must satisfy

 gcd(p,q)>=3,
 p,q not in {1,4} union {prime numbers}.                     (1)

In particular, the primitive `d=1,2` 2:3 sectors have `(p,q)=(2,3)` and
`(4,6)`, hence `(A_inv,C_inv)=(2,3)` and `(4,6)`; Theorem 2.7 closes both in
the aligned chart. This is QUOTED/CHECKED external arithmetic input, not a
new internal proof or a terminal unrestricted-JC2 result. They should be
retained as regression controls, not reopened as live higher-band routes.

In the existing minimal-counterexample sector retain also p does not divide
q and q does not divide p. These arithmetic requirements do not eliminate
all pairs; they are not another proof of unrestricted JC2.

The all-parameter (4,6) and (6,9) vertical-degree calculations in theorems.md
have component powers (p,q)=(2,3), so they are calibration of the proposed
valuation/recurrence method, NOT new special-case progress on JC2. Earlier
wording which left all coprime component-power cases in the active frontier
was too broad. Component powers p,q must not be confused with vertical
degrees beta*p,beta*q: the latter always have a common factor beta here.

A separate primary-source correction concerns generic finiteness. Theorem
2.3, Corollary 2.4 and Remark 2.5 of Guccione--Guccione--Valqui,
*A system of polynomial equations related to the Jacobian Conjecture*,
arXiv:1406.0886v3, already provide the derivative-Bezout isolation mechanism.
https://arxiv.org/html/1406.0886v3
The reduced resultant/cofactor derivation in theorems.md uses this mechanism,
but must not be advertised as discovering generic finiteness. Generic
finiteness is not integrality at the normalization pole.

No external source code, proof prose, figures, or formalization was copied.
The formulas and chart substitutions here are independently written.

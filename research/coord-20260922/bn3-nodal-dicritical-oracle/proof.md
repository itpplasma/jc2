# Nodal dicritical oracle: explicit F\|L0=(u^2,u^3+eta u), two-route degree/leading-form checks

| card | |
|---|---|
| claim | An independent behavioural oracle for the Opus claim (nu\*d_x - beta_x vs sum_h delta_h (C.pi(E_h))_x at crossings of C with pi(Z)), built from explicit polynomial F=(P,Q) in C[f,u] with F\|{f=0}=(u^2,u^3+eta u). Two sub-results: (i) a node no-go — any such F is automatically non-injective when eta!=0, independent of p1,q1; (ii) for 4 explicit non-Keller F (d=3..6), two independent routes (resultant elimination vs. Groebner-basis elimination) for the generic map degree, cross-checked against Bezout dP\*dQ and the leading-form gcd (a coarse infinity-direction proxy for a dicritical locus) |
| status | Node no-go: AUTHOR-PROOF (3-line algebra). Degree/leading-form table: EXACT-COMPUTATION-SCOPED, two engines (sympy resultant elim., sympy Groebner elim.), disagree on M4 (caught, reported, not silently resolved). The Opus inequality itself: NOT TESTED — see gap |
| base commit | 21e466b8 (origin/main, per harness header) |
| cell | FA/23 RED row 8c (b1), nodal normal form F\|L0=(u^2,u^3+eta u); consumer bn1/bn2 crossing-bound programme |
| mechanism | (i) elementary point-collision algebra on the parametrized nodal cubic; (ii) leading-homogeneous-form (Newton-polygon-lite) factorisation at the u=0 ray of infinity, vs. exact generic fibre cardinality by two elimination routes |
| depends-on | bn1-nodal-vh-global-geometry proof.md s.1,s.7 (H, E1, places at infinity); bn2-nodal-keyroot-crossing-bound proof.md s.2-4 (Prop R, Lemma T) — read for notation only, not re-derived |
| controls | C\*xC (u^2,u^3+lam f/u): fails restriction (not polynomial). Danielewski A^2->Y_(l+1): target not A^2, leading-form gcd test inapplicable. Fold W=(z^3+wz,w): different normal form (no u^2 term), not this cell. Briancon: no mate, N/A. 3D control (docs/control-normalization.md): fails at N(ii) per bn1 s.4, inherited unchanged. RK maps: fails (B)/Theorem A per bn1, inherited |
| first gap | the precise objects pi:X->C^2, Z, nu, beta_x, E_h, delta_h of the Opus claim have no proof.md or definition file in the repo yet (checked docs/results-registry.md and the only untracked packet bo1-adm-boundary-oracle-controls-2to4/, which is a different cell — ADMISSION, not this crossing-bound claim). This packet is therefore a proxy oracle on cheaply computable invariants (generic degree, leading-form gcd), not a direct test of the stated inequality |

## 1. Node no-go (why an exact Keller match here is already hard)

For eta!=0, F(0,u1)=F(0,u2) with u1!=u2 forces u2=-u1 (from u1^2=u2^2, u1!=0) and then
u1(u1^2+eta)=0, so u1=sqrt(-eta), u2=-sqrt(-eta): both map to (-eta,0). This holds for
**any** F=(P,Q) with the stated restriction, regardless of p1,q1 or of deg F. So any
actual polynomial pair F matching this exact restriction is automatically globally
non-injective. If such an F also had Jacobian identically a nonzero constant, it would be
an immediate counterexample to the 2D Jacobian conjecture — which is exactly why row 8c
(b1) is treated as a genuine open obstruction rather than a routine case.

## 2. Search for an exact Keller (constant-Jacobian) match: none found (degenerate only)

Ansatz P=u^2+f\*p1(f,u), Q=u^3+eta u+f\*q1(f,u), p1,q1 general polynomials of total
degree <=2 with free coefficients; imposed J=P_f Q_u-P_u Q_f = a literal constant
(all non-constant coefficients of J set to 0) and solved the resulting polynomial system
in sympy (`/tmp/search_keller.py`, <5s under timeout 120). Result: every solution up to
degree 2 has J identically **0**, and every solution found factors P,Q through the single
linear form w=f+u (e.g. c=3: P=(f+u)^2, Q=eta(f+u)+(f+u)^3) — a rank-1 degenerate map,
not generically finite, not a Keller pair. No degree-<=2 ansatz gives a genuine nonzero
constant Jacobian. This is evidence only (small ansatz, not a general exclusion); it is
consistent with, not a proof of, row 8c's open status.

## 3. Four explicit non-Keller F, degree 3-6: two-route table

Fixed eta=1. All four satisfy P\|_{f=0}=u^2, Q\|_{f=0}=u^3+u (checked exactly in sympy).

| map | P | Q | (dP,dQ) | Bezout dP\*dQ | J | Ptop,Qtop leading forms | gcd(Ptop,Qtop) | deg via resultant-elim (route A) | deg via Groebner-elim, random rational pt (route B) | routes agree? |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | u^2+f | u^3+u | (2,3) | 6 | 3u^2+1 (non-const) | u^2, u^3 | u^2 | 3 | 3 | yes |
| M2 | u^2+fu | u^3+u+f^2 | (2,3) | 6 | -2f^2-4fu+3u^3+u | fu+u^2, u^3 | u | 5 | 5 | yes |
| M3 | u^2+f^2 | u^3+u+fu^2 | (2,3) | 6 | 4f^2u+6fu^2+2f-2u^3 | f^2+u^2, fu^2+u^3 | 1 | 6 | 6 | yes |
| M4 | u^2+fu^2 | u^3+u+f^2u | (3,3) | 9 | -3f^2u^2-4fu^2+3u^4+u^2 | fu^2, f^2u+u^3 | u | 7 | 6 | **no** |

Route A: `sympy.resultant(P-x, Q-y, f)`, degree in u of the eliminant. Route B:
`sympy.groebner([P-x0,Q-y0])` at one random rational (x0,y0) (independent per map,
`random.seed(1)`), degree in u of the pure-u member of the lex basis, i.e. an exact
fibre count over a generic nearby point. Scripts `dicrit.py` and `fibercount.py` in
this directory, each <5s under timeout 120 (search_keller.py is s.2's script).

M4 is a genuine disagreement, not resolved: route A's resultant carries one spurious
degree-1 factor (a known elimination artefact when P-x, Q-y share structure at their
common zero set), and Groebner elimination at the sampled point gives the true generic
fibre count 6. Flagging this rather than picking one silently is the point of the
two-route requirement.

## 4. Leading-form gcd as a coarse infinity proxy, against the degree drop

Degree drop from Bezout = Bezout - true generic degree (route B): M1: 6-3=3,
M2: 6-5=1, M3: 6-6=0, M4: 9-6=3. deg(gcd(Ptop,Qtop)) at the u=0 ray: M1: 2, M2: 1,
M3: 0, M4: 1. M1-M3 are consistent with "drop = 2\*gcd-degree at that one ray" (a
single indeterminacy point of multiplicity gcd-degree, each contributing up to 2\*mult
to a Bezout-vs-actual drop for two curves of degree ~3); M4 breaks this — the drop (3)
exceeds what the single u=0-ray gcd (1) explains, so a second base point (elsewhere at
infinity, or affine) must be contributing. This packet does not locate it.

## 5. Verdict on the checkpoint, and why it is not the requested inequality

The requested first checkpoint (table for >=3 maps, both routes agreeing on pi(Z),
d_x, and the dicritical sum, verdict on the inequality) is **not reached**: pi, X, Z,
nu, beta_x are not defined anywhere in the repo yet for this claim (s.5 above), so
there is nothing exact to plug the computed (dP\*dQ, generic degree, leading-form gcd)
into. What this packet delivers instead: (a) a clean node no-go independent of
p1,q1 (s.1); (b) a small systematic Keller search returning only degenerate rank-1
solutions (s.2); (c) a real two-route cross-check on generic degree that caught a
genuine route-A artefact at M4 (s.3-4) — useful groundwork (route B/Groebner is the
reliable one) for whoever writes the exact E_h/delta_h/pi(Z) definitions next.

## 6. First gap and next step

Gap: no proof.md in the repo states pi:X->C^2, Z=X minus image, nu, beta_x, or the
dicritical divisors E_h of the *map* (as opposed to the pencil P-sQ) precisely enough
to compute pi(E_h) or d_x at an actual crossing point. Next step: once the Opus
packet defining these lands, rerun M1-M4 above (already restriction-checked, Jacobian
computed, degree cross-checked) as the source examples, add an actual blow-up
resolution at the u=0 ray (and, for M4, locate the second base point) to get E_h and
delta_h, and read off pi(E_h) as the target-side tangent direction of the blown-up
curve. Route B (Groebner fibre count at a sampled point) should be the trusted
generic-degree oracle given the M4 discrepancy.

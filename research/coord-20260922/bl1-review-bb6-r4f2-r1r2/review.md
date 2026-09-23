# Fresh independent review: bb6 R1 (mu=11 budget pin) and R2 (shapes of D, D')

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for R1 in full, and for R2 except one sub-claim.
  R2's "D' has only smooth branches" is CONDITIONAL on Theorem ZC (docs/zero-correction-cyclic-germs.md,
  AUTHOR-PROOF, review pending). The C3 audit says explicitly that ZC is not used there, so ZC is not covered by
  any reviewed input. No bridge that the smooth-D' closure uses is bad.
- SCOPE: an actual plane Keller map with an e=3, f=2 boundary component E and field degree mu=11. Then (i) the boundary
  is exactly E (3,2) over D plus one E' (2,1) over some D' != D, with b'=0 everywhere. There are no other missing
  curves, ramified or not, so C = D u D' and the ramified part is exactly D u D'. (ii) The map D^nu -> D is injective, and after a
  target automorphism D = {x^2 = y^3}; D has one place at infinity, [1:0:0]. (iii) D' has normalisation A^1 and one place at
  infinity. Its local branches: smooth, CONDITIONAL on ZC.
- RESULTING STATUS: "R4 f=2, mu=11, smooth D'" becomes INDEPENDENT-PASS-WITH-SCOPE. The chain is R1 + R2(i-iii) above, then
  SP (IPWS) for separated ends, Lemma T (vacuous disjoint case, Opus IPWS), then Lemma F/SF + SE (Opus IPWS) for shared ends. None of these consumers
  uses the ZC-dependent sub-claim, because smoothness of D' is the case hypothesis there.
- FIRST BAD BRIDGE: none for the closure. The unreviewed step is R2's "b'=0 implies smooth branch". A local germ-level
  counter-model shows it needs the plane endpoint input of ZC (s.3). So the residual "singular D'" at mu=11 is: every A^1-normalised D' that is not smooth.
  Cuspidal branches are not removed at reviewed level. bb7 s.4 drops (V)/S5c/S4c-type cusp partners "because b'=0", and that step is conditional on ZC.
- CHECKS RUN: independent reconstruction of the arithmetic (s.1). budget_enum.py enumerates the cost patterns (arithmetic
  sanity only, not an oracle; exit 0). cusp_line_B.sage was rerun under timeout 120, exit 0, and its output is identical to the author's log
  (cusp_line_B.rerun.log). The Palka arXiv:1405.5391 abstract was fetched and matches the quoted statement.
- BASE: dd735ccc (HEAD; origin/main c492bd5b does not touch the inputs). The object proof.md sha256 is 763f8ea4d35cdf5e...
  The C3 note sha256 a35f88a0 equals the audited target. The audit sha256 is fab03e23...; IB file bb1eaa33...; ZC file 3b845218...
- NON-CLAIMS: this review does not cover R3-R6, the (L) orbit, or singular D'. It does not cover mu>=12, JC2, or any status change. It does not review ZC.
  The file was written to the harness-assigned directory, not bb6-r4-f2-smallest/review-opus/.

## 1. Reconstruction of R1 (budget pin)
Inputs, with their evidence labels:
- (B1) mu-1 = sum_j e_j f_j + sum b and the pointwise fibre formula (HS3). These are IPWS via the source-index review, as the C3 audit
  substitutes them.
- C3 (IPWS, Luna audit): (C3.3) gives cost(E) = 4 m0 + 2 sum_{q!=q0} beta(q). Section 6 defines beta(q) by the smooth rows of the table:
  0 for a smooth selected branch, 2m-2 >= 2 for rank one (pair (m,2m+1), m>=2), and 2m-3 >= 3 for rank zero with k=1 (m>=3).
  The audit reviewed both smooth rows. Only the singular-X row is conditional, and it is unused because E is smooth along all of its length.
  A smooth branch forces rank one with m=1 (the rank-zero k=1 case has multiplicity >=3), so beta=0. So beta takes values in {0} u [2,inf).
- IB, in the form the C3 audit reconstructs: a sole branch curve has non-injective normalisation. Delta is the branch locus.
  Unramified missing curves are allowed (the IB proof uses the whole cover pi^{-1}(Y - Delta)).

Arithmetic. mu-1 = 10 and cost(E) >= 8, so 4m0 + 2s <= 10. That gives m0 = 2 and s <= 1, and s is not 1, so every beta is 0 and cost(E) = 8.
The leftover is 2. Every other component costs e f + sum b >= 1, and any other e=3 component costs >= 3. So no second e=3 component
exists. The author cites (6.1) here. That is correct but not needed, and it avoids (6.1)'s f=1 clause, which uses the singular row.
Injectivity. D^nu -> D is injective. At a collision v, E has two points of length >= 3 over each of the two values (8 at q0), so
the fibre length is >= 12 > 11. Equivalently PF(b): m_D >= 6 > mu/2. Suppose every ramified component lies over D, so Delta = D. IB then
contradicts injectivity. So some ramified E' lies over some D' != D. Its cost e'f' + b' <= 2 with e' >= 2 forces (2,1) and b' = 0, and then nothing is left.
All four leftover patterns ([2] as (2,1,0), (1,2,0) or (1,1,1), and [1,1]) were checked. Every pattern except (2,1,0) over D' != D gives Delta = D.
R1 is VALID. The cell moves to reducible C, which is R7, and the ramified part is exactly D u D'. That is the premise SP and SE need.
The author's first-pass option (b) (a second branch of D) is correctly retired.

## 2. Reconstruction of R2 (shape)
D. Injectivity is shown above. D^nu = A^1 follows from BUDGET / Jelonek (the bb7 review quotes it), so D is homeomorphic to C and therefore contractible. Palka
Theorem A (arXiv:1405.5391; the abstract fetched here reads "every topologically contractible algebraic curve in the complex affine plane
has equation X^n=Y^m in some algebraic coordinates") gives u^n = v^m with gcd = 1 and n > m >= 1. Irreducibility forces the gcd condition.
The only singular point of D is the q0 branch, with pair (m0, 2m0-1) = (2,3). The curve u^n = v^m has pair (m,n) at the origin, so
{m,n} = {2,3}, and after a swap D = {x^2 = y^3} with one place at infinity, [1:0:0]. A target automorphism preserves the Keller condition, mu, and every
(e,f,ell,b). VALID. Registry gap: docs/literature-statements.yaml has no Palka / Lin-Zaidenberg entry. The quote lives only
in IB's source file and in this check.
D', global. The normalisation is A^1 (same input), so D' has one place at infinity. A second branch at infinity is impossible, and there are
no companion lines because the budget is exhausted. At a D-D' mutual point the fibre costs 6 + 2j (smooth D point) or 8 + 2j
(the cusp), where j is the number of D' branches. So j <= 2 and j <= 1 respectively. The author writes "6+2b'", a notational slip for 6+2j that has no
effect. D' self-points cost 2j <= 11. VALID.
D', local branches. b' = 0 at every point. "Therefore every branch is smooth" needs ZC's direction "b=0 => X smooth, branch smooth".
C3 supplies this only for e=3 smooth points, and the C3 audit states "zero-correction is unused". The claim is therefore CONDITIONAL.

## 3. Why the D'-smoothness step genuinely needs ZC (germ-level no-go for a purely local proof)
Take the local model X_z = {w^2 = g(x,y)}, with g = x^2 - y^3, mapping to (x,y). It is finite and flat of local degree 2 = e k, so b = 0.
It is branched exactly along the cusp {g=0}, and X_z is normal with an A_2 point. So finite flatness plus b=0 does NOT force a
smooth branch at the germ level. Only the actual plane-endpoint input used in ZC (Orevkov-type endpoint knot, ZC s.3-5) can exclude this.
ZC's own s.6 hostile control makes the same point. The consequence: until ZC is reviewed, the mu=11 residual includes D' with cusp-type
branches. Their costs are admissible: a D' cusp point costs ell = 2 with b' = 0, as in the model. That adds the cusp-vs-cusp partners (V), S5c
and S4c to the open list next to (L) and the nodal quartics. It does not reopen the smooth-D' closure.

## 4. Consumers use exactly what R1-R2 give
- SP (bb4, IPWS): requires the ramified part to be exactly two components with separated ends, with any singularities and any Y. It is supplied by R1.
- Lemma T (Opus IPWS): uses D = {x^2=y^3} (R2) and D' rational (A^1-normalised). Both are supplied without ZC.
- Lemma F / SF + SE (Opus IPWS): use a ramified part exactly D u D' (R1), D singular with its end [1:0:0] (R2), and D' smooth (the case
  hypothesis). They also use the affine mutual point (Lemma T). They do not use b' = 0.
- The 8+2 split and the move to R7 are consumed as stated. The R3 meridian classes 3^2 1^5 and a transposition follow from the tame local form (HS6), given R1.
The bb7 Opus review's conditional "(4) given R1, R2" is now discharged on the smooth-D' sub-case.

## 5. Controls
- C*xC: mu=1 has no E, so R1's first line fails. Danielewski A^2 -> Y_(l+1): the target is not A^2, so Palka and IB do not start (R2's "D contractible
  in C^2 => normal form" fails). Fold cusp W: e=2 and one branch curve, so the E hypothesis fails. Briancon: there is no finite normalisation budget with an e=3,f=2
  prime. 3D control: the boundary is a surface, and the componentwise A^1/R-H count behind C3 has no analogue (C3 audit). RK: the source is not A^2, so (B1) fails.
- Sharp models (C3 s.7): they realise the local (3,2) data with 4m sheets and are not Keller. They fail R1 at (B1) (no plane U). They are not a counter-model
  to R1.

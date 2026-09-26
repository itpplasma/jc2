# Étale maps D -> C^2 from the Danielewski surface D={Y^2B=Z(Z-1)}: audit and attack

26 September 2026. Producer result, not independently reviewed. Consumer: W16_SCOPE_ASSEMBLY
(pure-beta q=2,e=1 residual). **Status: audit passes (review still required); the block is confirmed
to be JC-strength. Neither non-existence nor a construction is achieved.** Shared docs were not edited.

## 1. Audit of e1-pure-beta-all-ell Theorem A

- Ring: O(D)=C[Y,Z,B] with Y=y, Z=xy^2, B=x(xy^2-1). These are regular on both charts (x,y) and
  (x'=x-y^-2, y) (script checks 1-4), and x itself is not (check 5). D is covered by
  U1 ∪ U2 ≅ A^2 ∪ A^2 glued over y≠0, so O(D)=C[x,y] ∩ C[x',y]. That this equals C[Y,Z,B] is the
  standard presentation of the Danielewski surface x^2y=p(z) with p simple of degree 2. The identification
  with C[x,y] ∩ C[u,c] depends on the reviewed B2 intersection, which was not re-derived here.
- Units: O(D)* ⊂ C[x,y]* = C*. So a nonvanishing J_omega is constant, and "étale" is the same as
  "constant nonzero J_omega". This supports the formulation in (ii).
- ZMT step (b): this is correct. Suppose f=F|U1 is injective. Then f is an automorphism (Keller plus
  injective, by Ax–Grothendieck/Białynicki-Birula–Rosenlicht), so F is birational. A quasi-finite,
  separated, birational map onto the normal target C^2 is an open immersion (ZMT, EGA IV 8.12.6).
  Then F(U1)=C^2 forces F(L1) ⊂ F(U1), which contradicts injectivity. Local check: dx^dy=-omega (check 6).
- Euler characteristic: chi(D)=chi(U1)+chi(L1)=2. The same value comes from the C*-fibration Z. Its
  fibres over Z≠0,1 are C* (chi 0), and over Z=0 and Z=1 each fibre is two crossing lines (chi 1).
  Note on the task statement: the A^1-fibration is Y, not Z. The Y=0 fibre is the two disjoint
  lines {Z=0} and {Z=1}. Z has no double fibre. The involution (Y,Z,B)->(-Y,1-Z,B) swaps the
  two lines (check 7).

## 2. Attack results

**Lemma 1 (equivalence strength).** Existence of an étale F: D->C^2 is the same as existence of a
Keller map f: C^2->C^2 for which f(x'+y^-2,y) is polynomial. Every such f is a JC2
counterexample (Theorem A(b)). So "no étale D->C^2" is a *special case* of JC2 and is implied by it.
The converse is not known: a general counterexample need not satisfy the membership condition.

**Lemma 2 (degree bounds inherited).** Any such F has deg_{x,y} max(P,Q) > 100, by Moh's
verification of JC2 up to degree 100. The pair (deg P, deg Q) must also avoid every case where JC2
is known: gcd ≤ 2 (Magnus), gcd prime or ≤ 8 (Appelgate–Onishi, Nagata). This is imported
literature and was not re-checked here.

**Euler count (no contradiction).** Take F of generic degree mu, with strata s of the non-properness
set S_F and fibre counts n_s. Then 2 = chi(D) = mu - Σ_s (mu-n_s) chi(s). For f the same count
gives 1 = mu - Σ_s (mu-n^f_s) chi(s). Subtracting leaves Σ_s (n_s-n^f_s) chi(s) = chi(L1) = 1.
This is an identity, because the points of L1 are counted over F(L1). The strata of a
C-uniruled curve (Jelonek) may have chi ≤ 0, so the count cannot rule out mu ≥ 2.
The chi(D)=2 vs chi(C^2)=1 idea therefore gives nothing beyond Theorem A(c).

**Literature.** A web search found no theorem that excludes, or constructs, étale maps
from a Danielewski surface x^n y=p(z) (n≥2) to A^2. The known generalized-JC results concern
étale *endomorphisms*: Miyanishi and coauthors on Q-homology planes and surfaces with G_m-actions,
and Kaliman on pseudo-planes. None of them applies to a map D -> A^2 with a different target. There is a
related warning: "the Jacobian conjecture fails for pseudo-planes" (Miyanishi school). So
étale non-injectivity on ML-nontrivial non-planes does occur, and D alone gives no obstruction
without the target being C^2. Zotero was not searched. The citation details above come from memory
and snippets and should be verified before promotion.

**No construction.** The only way to build F is to build a JC2 counterexample of degree > 100. No
attempt was made, and none is plausible here.

## 3. Status

This is a precise block, now shown to be JC-strength with no extra leverage. The extension across L1
supplies only the membership condition. Neither the chi count nor fibre restrictions nor the
involution turn it into an obstruction. Recommendation: record the pure-beta q=2,e=1 residual as
"equivalent to a special case of JC2 (Keller maps extending to the Danielewski surface)". Close
it only by a producer that is not a generic JC argument, for example a proof that F|{Y=0 lines} is
injective combined with a D-version of Gwoździewicz. Independent review is still needed for §1.

Script: `check_danielewski.py` (sympy, seconds) prints `10 True []`.

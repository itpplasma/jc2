# Audit-2: primary-source check of Lin-Zaidenberg, Fujita 1982, Mueller 1995, Razar 1979

| Source | Status | Page(s) | Verdict |
|---|---|---|---|
| Lin-Zaidenberg 1983 | QUOTED-CHECKED (sketch only) | Thm A, p.207 | statement matches Lemma CUSP exactly; stays CONDITIONAL (source is a Dokl. announcement, proof only sketched) |
| Fujita 1982 | QUOTED-CHECKED | Cor. 2.5, p.513 | statement matches torsion note 11's use exactly |
| Mueller 1995 | MISMATCH | Thm, pp.3-4 | torsion note 44's exception list is incomplete/imprecise |
| Razar 1979 | QUOTED-CHECKED (intro paraphrase) | Thm 3, pp.97-98 | matches genus-0 consumer's use; resolves docs/literature.md's "not read" flag |

## 1. Lin-Zaidenberg, Soviet Math. Dokl. 28 (1983) No.1, p.207

THEOREM A (exact, p.207): "If the polynomial p is irreducible and the curve
l_p={p(x,y)=0} is simply connected, then there exist an automorphism a in
Aut C^2 and relatively prime positive integers k, l such that p(a(x,y)) =
x^k - y^l. In particular, an irreducible simply connected algebraic curve in
C^2 cannot have more than one singular point."
Hypotheses: p irreducible; l_p simply connected (the intro treats this as
equivalent to "homeomorphic to C" for an irreducible affine algebraic curve,
since its normalization is a compact Riemann surface minus finitely many
punctures — simply connected forces genus 0, one puncture). No separate
smoothness/singularity restriction is a hypothesis; "at most one singular
point" is a conclusion, not an assumption.
dictionary.md Lemma CUSP (line 326-341): assumes S_F irreducible and
homeomorphic to C, applies Theorem A verbatim to get S_F={x^a=y^b} in target
coordinates, gcd(a,b)=1, then a Puiseux/monodromy argument reaches a
contradiction with (B). Hypotheses match Theorem A exactly — no gap.
Caveat: the retrieved PDF is a Doklady announcement ("Our aim is to give a
sketch of the proof"), not the full paper. Statement-level match is exact;
proof-level rigor is not established from this source. CUSP should remain
CONDITIONAL-on-LZ (not promotable to unconditional) until a full-proof
source is checked — the review-opus/review.md's "CONDITIONAL... every other
step checks" (line 7) is the correct characterization.

## 2. Fujita 1982, J. Fac. Sci. Univ. Tokyo Sect. IA 29, p.513

COROLLARY (2.5) (exact, p.513, "almost due to Ramanujam [Ra]"): for a
quasi-complete algebraic surface S, "b_j(S)=0 for any j>0" is equivalent to
"S is affine, A(S)^x=C^x, Pic(S) is a torsion group, p_g(S̄)=q(S̄)=0, and
b_1(D)=0." The a)=>b) direction is the one used: all higher Betti numbers
vanishing (i.e. contractibility of the smooth algebraic surface) implies S
is affine.
torsion note 11 (line 3, 17, 56) cites "Fujita: contractible smooth surface
implies affine" as the first import feeding Ramanujam's theorem. The note's
own checklist (line 58 item 4) requires deriving full contractibility
(b_j=0 all j>0) from pi_1=1 and H_2=0 via Hurewicz/Whitehead on a 2-complex
— that derivation is internal to the note, not part of Fujita's statement.
Given that derivation holds, (2.5) applies exactly as invoked. No mismatch.

## 3. Mueller 1995, Contemp. Math. 186, pp.3-4 ("2.2 Notations and Main Result")

Exact THEOREM (p.3-4): for f in C[X] indecomposable, monodromy group G is:
C_p or D_p (p prime, infinite series); or A_n (n odd) / S_n; or one of the
finite sporadic list PSL2(11) [deg 11], PGL3(2) [deg 7], PGL3(3) [deg 13],
PGL4(2) [deg 15], PΓL3(4) [deg 21], PGL5(2) [deg 31], M11 [deg 11], M23
[deg 23], PGL2(5) [deg 6], PGL2(7) [deg 8], PΓL2(8) [deg 9], PΓL2(9)
[deg 10].
torsion note 44 (section 2) describes the sporadic list as "PSL(2,11) and
M_11 in degree 11, M_23 in degree 23, PGammaL(2,8) in degree 9, and a few
PGL(2,q)/PSL(2,q) cases of degree q+1" — this OMITS the higher-rank
projective-linear sporadic cases PGL3(2), PGL3(3), PGL4(2), PΓL3(4), PGL5(2)
(degrees 7, 13, 15, 21, 31) entirely. Also, note 44's consequence-list item
2(b) treats "A_4 (deg 4)" as one of Mueller's exceptional monodromy types,
but A_4 does not appear anywhere in the actual theorem (only A_n for n odd,
plus the fixed sporadic list above) — its inclusion is unverified against
this source and may be an error or need a different citation.
Verdict: MISMATCH / incomplete transcription. Termination theorem A's
"finite list of monodromy types" (note 44 line, section 3 item 4) is
under-counted; the true exceptional list has 12 sporadic entries, not the
~4 implied. Needs repair before further promotion; does not by itself
invalidate note 44's qualitative conclusion (finiteness), only its
explicit enumeration.

## 4. Razar 1979, Israel J. Math. 32, pp.97-98

Theorem 3 restated in the Introduction (exact quote, p.98): "if f+c=0 is an
irreducible curve of genus 0 for all c in C and if J(f,g)=1, then
k[f,g]=k[x,y]." (k algebraically closed, char 0; full technical statement
of Theorem 3 with all hypotheses is later in Section 4, not read here.)
docs/literature.md (line 335, 444) currently flags "Exact statement not
read" / "original full text pending." This resolves the gap for the
genus-0 special case used by docs/irreducible-fiber-genus.md's consumer
(via Friedland, who "attribute[s] earlier genus results to Razar"): the
underlying Razar result is exactly the genus-0-fibers-implies-Keller-pair-
invertible statement the consumer needs. docs/irreducible-fiber-genus.md
itself does not quote Razar directly — it relies on Friedland's citation,
which this check confirms is an accurate paraphrase of Razar's Theorem 3.

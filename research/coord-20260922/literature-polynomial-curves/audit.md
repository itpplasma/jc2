# Literature audit: algebraic restrictions on rational-cuspidal/polynomial curve topology

Author: literature-extraction agent, 22 Sep 2026. Web search (arXiv API,
abstracts only, no PDFs read) against the gap flagged in `docs/repo-atlas.md`
section N ("NOT IN REPO: rational cuspidal curves ... Coolidge-Nagata,
Flenner-Zaidenberg, Koras-Palka, Tono, Fenske, Orevkov-Zaidenberg rigidity").
Consumer: torsion note 47 residual (`graph duals B_(r+1), non-ordinary
members, m'>1, REDUCIBLE UNIONS`) and T123 gluing.

## Card (scan first)

| item | claim in one line | read status | residual it could restrict |
|---|---|---|---|
| Koras-Palka 2014/17 (Coolidge-Nagata, now unconditional) | every C rational cuspidal curve is Cremona-equivalent to a line | abstract | non-ordinary members, m'>1 |
| Flenner-Zaidenberg 1995/97 | complete classification, cusp mult. deg-2 or deg-3: projectively rigid, Cremona-rectifiable | abstract | non-ordinary members |
| Orevkov-Zaidenberg 1996 | rigid rational cuspidal curves: finite moduli, listed | abstract | non-ordinary members |
| Tono 2009/12/14 | self-intersection bound of proper transform for >=1,2,3-cusp curves; equality case unique | abstract | graph duals B_(r+1) |
| Borodzik-Livingston 2013 | HF d-invariants bound Alexander polynomial of the one-cusp link, odd degree | abstract | m'>1, non-ordinary members |
| Artal Bartolo-Dimca 2015 | topological properties of plane curves with abelian complement pi_1 | abstract | reducible unions, T123 (abelian-excluded step) |
| Lin-Zaidenberg 1983 | already in repo (`docs/literature.md:331`): irreducible s.c. affine curve = u^a=v^b | inherited | baseline, not new |

## Details

**Koras, Palka**, *The Coolidge-Nagata conjecture* (Duke Math. J. 166 (2017)
3085-3145, arXiv:1502.07149) + Palka, *...part I* (Adv. Math. 267 (2014)
1-43, arXiv:1405.5917) + Palka, *...curves with more than four cusps*
(arXiv:1202.3491). Statement: every complex rational cuspidal curve
`E subset P^2` is Cremona-equivalent to a line. Hypotheses: `E` rational,
cuspidal (locally irreducible singularities), projective. Proof: log MMP on
`(X, 1/2 D)`. Read status: abstracts only, not the MMP argument. Relevance:
S_F components are images of `C` (rational), so any single irreducible
component with only cusps is rectifiable — a strong classification handle
on which singularity types ("non-ordinary members", `m'>1`) can occur, since
rectifiable curves have known bounded discriminant/cusp data (Palka 2012:
>=5 singular points forces <=9 maximal twigs in the resolution tree).

**Flenner, Zaidenberg**, *On a class of rational cuspidal plane curves*
(alg-geom/9507004, 1995) + *...of type (d,d-3)* (alg-geom/9709001, 1997).
Complete list of rational cuspidal curves with a cusp of multiplicity
`deg C - 2` (resp. `deg C - 3`); all projectively rigid, Cremona-rectifiable.
Hypotheses: >=3 cusps, one near-maximal cusp. Read status: abstracts.
Relevance: explicit finite family bounding "non-ordinary members" when the
residual member has a near-maximal cusp; not generic `m'>1` coverage.

**Orevkov, Zaidenberg**, *On rigid rational cuspidal plane curves* (Russian
Math. Surv. 51 (1996) 179-180, MR1392680). Rigid (no equisingular
deformation) rational cuspidal curves form a short explicit list. Read
status: title/MR record only, not the 2-page note. Relevance: rigidity is a
finiteness constraint on non-ordinary members; needs the actual list.

**Tono**, *On Orevkov's rational cuspidal plane curves* (arXiv:0909.2554),
*...two cusps* (1205.1248), *...self-intersection number ... at least three
cusps* (1408.0190). Sharp upper bound on the self-intersection of the strict
transform under minimal embedded resolution, for 1/2/>=3-cusp curves;
equality forces a specific curve (e.g. the 3-cusp quartic). Read status:
abstracts. Relevance: the bound is stated in terms of the resolution
graph's total weight — plausible sharp constraint on graph duals `B_(r+1)`.

**Borodzik, Livingston**, *Heegaard Floer homology and rational cuspidal
curves* (Forum Math. Sigma 2 (2014), arXiv:1304.1062); **Borodzik, Hom**,
*Involutive HF and rational cuspidal curves* (arXiv:1609.08303); **Borodzik**,
*Rational cuspidal curves in projective surfaces* (arXiv:1511.05694).
`d`-invariant/Ozsvath-Szabo inequalities constrain the Alexander polynomial
of the cusp link (one singular point, genus 0, odd degree); even degree
fails. Read status: abstracts. Relevance: a genuine link-type obstruction on
singularity type, independent of algebraicity — closest found item to the
"links at infinity" restriction on `m'>1`/non-ordinary members.

**Artal Bartolo, Dimca**, *On fundamental groups of plane curve complements*
(Ann. Univ. Ferrara 61 (2015) 255-262, arXiv:1507.08178). Topological
properties of (possibly reducible) plane curves whose complement has abelian
fundamental group; reproves/restates a Zariski result. Read status: abstract
only. Relevance: on-target for note 47's "most nonproper components have
pi_1=Z (abelian, excluded)" — candidate source for the converse
characterization needed to exclude reducible unions and feed T123 gluing,
but exact hypotheses (irreducible vs. reducible, degree bounds) unverified.

**Already in repo, not re-fetched**: Lin-Zaidenberg 1983 (`docs/literature.md:331`,
u^a=v^b), Nori 1983 Prop. 3.27 (`:333`, read primary), Oka-Sakamoto 1978
(`:324`, not read), Abhyankar-Moh 1973/75 (`:42,54`, partially read),
Nollet-Xavier / Nollet-Taylor-Xavier (`:322-323`, not read), Kulikov
(`:240`, bibliographic only — no dedicated search run here, per atlas gap
note it stays open).

## Not found / dropped

Fenske's papers not fetched (time budget); Chau, Vitushkin unchanged from
atlas. No "Q-acyclic surfaces" Flenner-Zaidenberg title distinct from the
rigid-cuspidal-curve pair above surfaced — likely same programme, needs a
second pass if load-bearing.

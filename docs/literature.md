# Canonical literature for JC2

This is the one place where a reader learns **what is already known, who proved
it, and what it does and does not give this project**. It is normative for
citations: any reference used in a note must agree with the entry here, and a
new reference is added here in the same commit that first uses it.

It is not a status system. `PLAN.md` is the live dashboard,
`docs/route-ledger.md` is the history of what was tried, and
`docs/proof-graph.yaml` is the dependency graph.
`docs/state-of-art-and-novelty.md` is the companion priority/novelty ledger:
proof status and novelty status are deliberately separate.

## How the entries are verified

Every DOI present in the 17 September corpus was resolved against the Crossref API on 17 September 2026. R30 additions on 18 September were verified against primary or authoritative records at J-STAGE, Numdam/Centre Mersenne, KCI/KoreaScience, EMIS, De Gruyter, author publication pages, or the DOI record as stated in the R30 provenance note. The authors, year, volume and pages printed here match those records. A DOI that does not resolve is not recorded. Where a work has no DOI or is unpublished, the entry says so and names the source used. Reading an abstract is not reading the paper: entries and the R30 provenance note state the read depth where it matters.
The 20 September state-of-art audit additionally checked Friedland 1999,
Chau 2008/2012, Siersma--Tibăr 2000, GGHV arXiv:2204.14178, Nguyen 2025,
and the explicitly versioned 2026 CAOS/SuperMind public records. Concurrent
web/repository claims are recorded as such and are not promoted to imported
theorems without manuscript-level review.

The rule that produced this file: **a literature theorem is not a verified
applicability.** Every entry therefore carries an explicit "does not give"
line. Two routes in this repository were retired after discovering that their
central question was already answered in the literature, once in the direction
opposite to the one the route needed.

## A. Classical plane-Jacobian corpus

| Work | Verified reference | What it gives us | What it does not give |
|---|---|---|---|
| Keller 1939 | Monatsh. Math. Phys. 47, 299-306 (no DOI) | The problem statement | - |
| Cassou-Nogues 2001 | *The effect of rational maps on polynomial maps*, Ann. Polon. Math. 76, 21-31; [primary IMPAN PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/85201), Theorems 1-2, printed pp. 22-23 read | Finite generators for the polynomial source intersection in its monomial-tail chart; the [reviewed adapter](../research/a1-20260922/cassou-ring-scope/01-primary-adapter-audit.md) covers every actual q=1 chart after lawful source shear | Not equality with literal C[A,B], integrality over that ring, or arbitrary q coverage |
| Orevkov, *Counter-examples to the “Jacobian Conjecture at Infinity”* (author-hosted manuscript; date unverified) | [Primary PDF](https://www.math.univ-toulouse.fr/~orevkov/jci-e.pdf), introduction, Proposition 0.2 and Sections 4.1–4.2/Lemma 4.2 read at statement and mechanism level; construction and figures not fully audited | An index-one non-flat meromorphic immersion need not embed; its particular data cannot be realized by a plane polynomial Keller map after simultaneous bounded Newton-support constraints in several charts | No universal row-8c admission or support bound from two local pole charts; Section 4.3 is explicitly nonrigorous |
| Dubouloz 2009 | *Surfaces de Danielewski et Conjecture Jacobienne*, Basel workshop, 12-13 November; [program p. 2](https://dubouloz.perso.math.cnrs.fr/GdTs/GdTAutos/Prog-Basel-09-11.pdf), complete abstract and rendered page read | Historical discussion of the exact surface x^2z=y^2-1 and the limits of differential cohomological methods | A workshop abstract is not a proof of nonexistence or evidence of present open status; no theorem imported |
| Peretz 2011 | *Etale exoticity of the Pinchuk surface*, Appl. Math. Lett. 24, 850-853, `10.1016/j.aml.2010.12.029`; [publisher preview](https://www.sciencedirect.com/science/article/abs/pii/S0893965910004908), Theorem 2.11 equation and Remark 2.10 checked | The displayed equation XZ=Y(Y+1) is an exponent-one comparison; the preview records a qualification of the function-class scope | Several formulas are absent from the preview; no full theorem or application to B2 is imported |
| Peretz 1996 | *On counterexamples to Keller's problem*, Illinois J. Math. 40(2), 293-303, `10.1215/ijm/1255986105`; metadata verified through Crossref | Bibliographic predecessor: Cassou-Nogues credits its N=1 case to this work | Publisher full text was not retrieved in this audit; no theorem or novelty claim is inferred |
| Ozsvath--Szabo 2003 | Geom. Topol. 7, 615-639, `10.2140/gt.2003.7.615` | `tau(T(A,B))=(A-1)(B-1)/2`; reflection changes the sign of tau | Does not identify the attaching knot or its orientation in the Keller compactification; that is proved in the R1 Stein-trace application |
| Mark--Piccirillo--Vafaee 2017/2020 | arXiv:1710.08346v1; J. Symplectic Geom. 18(1), 191-215, `10.4310/JSG.2020.v18.n1.a5` | For a knot-trace Spin-c structure with nonzero Heegaard--Floer map, `|<c1,[Sigma]>|+n<=2tau(K)`; the canonical Stein map supplies nonvanishing | Does not turn an abstract filling into a knot trace or determine the framing/Chern pairing; the actual source-to-trace adapter remains project-specific |
| Forstneric 2003 | J. Geom. Anal. 13, 77-94, `10.1007/BF02930998` | Full signed adjunction inequality for smoothly embedded closed oriented surfaces in Stein surfaces, including negative square and the homologically trivial sphere exception | Does not construct embedded representatives or prove their classes nonzero; those are source-specific obligations in the two-prime trace |
| Bass, Connell, Wright 1982 | Bull. AMS 7, 287-330, `10.1090/S0273-0979-1982-15032-7` | Degree reduction, formal expansion, the standard survey reductions | No plane case |
| Abhyankar, Moh 1973 I/II | J. reine angew. Math. 260, 47-83, `10.1515/crll.1973.260.47`; 261, 29-54, `10.1515/crll.1973.261.29` | Newton-Puiseux expansion, generalized Tschirnhausen transformation, approximate roots | The approximate-root apparatus alone does not close any Keller sector here; earlier repository routes using it stalled in remainder-degree bookkeeping |
| García Barroso--Płoski 2012 | [arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1), Theorem 6.4 and Corollary 6.5, pp.22--23; Theorem 3.2, p.12 | Primary statements and conductor-bound proof read: upper bound for the infinity conductor, with positive later-generator corrections; registry `GBP12-AM-CONDUCTOR` | Applies to one-branch curves, not only smooth affine lines. The low-node ambient descent and original-source transfer are separate project arguments; no general Keller degree reduction is imported |
| Schütt--Shioda 2009 | [arXiv:0907.0298v3](https://arxiv.org/pdf/0907.0298v3), local `literature/schutt-shioda-elliptic-surfaces-0907.0298v3.pdf`, Table 1, Corollary 6.13, §§8.4/8.8 | Primary fibre-valuation table, Shioda--Tate statement and rational-surface Picard calculation read; registry `SS09-ELLIPTIC-RANK-FIBRES` | These calculate section-group rank after verifying the actual minimal model. They do not themselves bound polynomial-section degrees; the local-logarithm and Keller-source adapters are separate |
| Stacks, surface duality and connected fibres | [Stein factorization](https://stacks.math.columbia.edu/tag/03H0), [surface duality](https://stacks.math.columbia.edu/tag/0FVU), [flat base change](https://stacks.math.columbia.edu/tag/02KH) | Primary statements and proofs checked in the connected-boundary and marked-adjoint reviews; registry `STACKS-CONNECTED-BOUNDARY-RESIDUE-TOOLS` | The source pole union and exact constant numerator map are project applications. Projective connected fibres do not establish affine Keller properness |
| Stacks, finite duality and plane adjunction | [Finite duality](https://stacks.math.columbia.edu/tag/0AWZ), [Koszul adjunction](https://stacks.math.columbia.edu/tag/0BQZ), [projective cohomology](https://stacks.math.columbia.edu/tag/01XS) | Primary statements and proofs checked in the finite-adjoint-carrier review; registry `STACKS-FINITE-DUALITY-PLANE-ADJUNCTION` | Supplies the imported geometric tools; the exact coefficient carrier and saturation are project arguments. It supplies no unit-section producer |
| Chau 2004 | [arXiv:math/0408077v1](https://arxiv.org/pdf/math/0408077v1), Automorphism Theorem p.1 and §4 p.5 | Primary generation theorem and division-lemma proof read; registry `CHAU04-JUNG-GENERATION` | The nodal control's nonrectifiability uses a separately proved normal-form degree argument; no arbitrary curve-ring generator is an ambient coordinate |
| García Barroso--Płoski, joint-curve inputs | Same v1, Theorems 2.2, 6.9, 8.4 and Remark 8.5 | Primary statements and proofs read: logarithmic branch contact, one-place pencil translates, and embedded-line degree divisibility; registry `GBP12-ONE-PLACE-PENCIL-AND-EMBEDDING` | Contact uses the chosen smooth branch. Joint-map finiteness and original-source transfer are project arguments, not imported conclusions |
| Lamy, Jung amalgam | [Author's English translation](https://www.math.univ-toulouse.fr/~slamy/stock/jung_translation.pdf), Theorem 2 p.1 and §4.2 p.15 | Primary amalgam statement and proof read; registry `LAMY-JUNG-AMALGAM` | The project separately linearizes its actual target involution. No lift to a Keller source follows |
| Stacks, finite-surface adapter | [Zariski's Main Theorem](https://stacks.math.columbia.edu/tag/03GS), [miracle flatness](https://stacks.math.columbia.edu/tag/00R3) | Primary statements and proofs read; registry `STACKS-03GS-00R3-FINITE-SURFACE` | Normality, dimension, scheme-length and no-omitted-point hypotheses must be checked on the actual normalization |
| Moh 1975 | J. reine angew. Math. 278/279, 301-306, `10.1515/crll.1975.278-279.301` | Approximate roots of a polynomial - the tool of the ansatz | Not a Keller statement |
| Moh 1980 | J. Algebra 65, 347-360, `10.1016/0021-8693(80)90224-0` | The algebraic form of approximate roots | - |
| Moh 1982 | J. Math. Soc. Japan 34, 637-652, `10.2969/jmsj/03440637` | Two fundamental theorems on approximate roots; the likely source for the ansatz's obligation 1 | Obligation 1 is still ours to prove for the pair |
| Abhyankar, Moh 1975 | J. reine angew. Math. 276, 148-166, `10.1515/crll.1975.276.148` | Embeddings of the line in the plane | Not a Keller statement |
| Moh 1983 | J. reine angew. Math. 340, 140-213, `10.1515/crll.1983.340.140` | Root configurations; the classical degree bound for small degrees | Bounded degrees only |
| Appelgate, Onishi 1985 | J. Pure Appl. Algebra 37, 215-227, `10.1016/0022-4049(85)90099-4` | Two-variable gcd restrictions on a counterexample | Does not reach the nondivisible RNS survivor |
| Heitmann 1990 | J. Pure Appl. Algebra 64, 35-72, `10.1016/0022-4049(90)90005-3` | `gcd(deg P, deg Q) >= 16`; exact-differential reformulation on the generic curve | A lower bound, not an exclusion of the surviving shape |
| Lang 1991 | J. Pure Appl. Algebra 72, 39-51, `10.1016/0022-4049(91)90128-O` | **Newton polygons of Jacobian pairs**: similar polygons, opposite-sign weights | The literal native adapter used by `R17_RNS_SHARED_SIGNED_FACE` is proved in this repository; the common-power principle is Lang's, not ours |
| Abhyankar, van der Put, Heinzer, Sathaye 1994 | Proc. Indian Acad. Sci. Math. Sci. 104, 515-542, `10.1007/BF02867118` | Newton-Puiseux, Taylor-resultant and characteristic-pair remarks; the weight-(1,0) control `C=x^2y(y+1)^3`, `D=xy(y+1)` | - |
| Oka 1983 | Kodai Math. J. 6, 419-433, `10.2996/kmj/1138036806` | Boundary obstructions; Cor. (6.2) support constraint; Rem. (6.4) critical-point filter | Its closing question (p. 432) was answered **against** the direction this repository needed; see section C |
| García Barroso, Gwoździewicz 2010 | Ann. Inst. Fourier 60(2), 683-709, `10.5802/aif.2536` | Jacobian Newton polygons and polar invariants of plane branches; background language for the R30 branch-critical-value viewpoint | Its generic-polar/transversality setting is not the prescribed non-generic gradient polar used by R30; no Keller consequence is imported |
| Dimca–Sticlaru 2024, Briançon fibres | [arXiv:2406.19795v4](https://arxiv.org/html/2406.19795v4), formula (1.5), Theorem 1.7(1),(2),(5) | Exact formula and theorem statements checked; all-fibre claims attributed to ACL1994, not reconstructed; registry `DIMCA-STICLARU24-BRIANCON-FIBRES` | The independent elliptic-volume/full-lattice calculation uses the original plane; it supplies no rational mate and fails base-field avoidance |
| Briancon 1985 | **Unpublished manuscript**; the polynomial is printed in Artal Bartolo, Cassou-Nogues, Luengo, Cours Inst. Fourier S24 (1993), p. 12, and was read there | A critical-point-free polynomial with top homogeneous part `x^4y^6` | It is not a Keller pair: it supplies no second component, so it refutes a `P`-only critical-point inference and nothing more |
| Artal Bartolo, Cassou-Nogues, Luengo 1993 | Cours Inst. Fourier S24, 11-23 (no DOI recorded) | Infinite families of critical-point-free polynomials in degrees 10, 16, `6n+4` | Shows no Newton-polygon classification of such polynomials exists |
| Lê, Weber 1994 | Kodai Math. J. 17, 374-381, `10.2996/kmj/1138040028` | Geometric approach with "no critical point" as standing hypothesis; Keller implies each coordinate has no critical point | Only the paper's stated compactification/bamboo cases are excluded; the hypothesis alone is not a general Keller theorem |
| Cassou-Noguès, Dimca 1999 | Kodai Math. J. 22(1), 131-139, `10.2996/kmj/1138043993` | Global polar curves of smooth affine fibres; topology/Euler characteristic via polar invariants | Generic polar sections, not R30's prescribed gradient-polar/shared-band mechanism |
| Gwoździewicz, Płoski 2001 | Univ. Iagell. Acta Math. 39, 109-133 (no DOI recorded) | Formulae for singularities at infinity; global Milnor/irregularity budgets and critical values | No shared-band Hermite compatibility theorem |
| Gwoździewicz, Płoski 2002 (infinity) | Rocky Mountain J. Math. 32(1), 139-148, `10.1216/rmjm/1030539613` | Coordinate iff Jacobian plus discriminant degree `d-1` in the stated frame; equivalent plane-JC reformulation | Does not provide the R30 shared-coefficient jet obstruction |
| Gwoździewicz, Płoski 2002 (polar quotients) | Kodai Math. J. 25, 43-53, `10.2996/kmj/1106171074` | Local polar quotients/contact invariants of analytic plane curves | Local analytic theory, not global original-source coupling |
| Joe 2010 | Bull. Korean Math. Soc. 47(1), 211-219, `10.4134/BKMS.2010.47.1.211` | Abstract states an invertibility criterion under an additional polar/intersection condition | Abstract-level audit only; no equivalence with R30 |
| Artal Bartolo, Cassou-Noguès, Maugendre 2003 | Ann. Inst. Fourier 53(2), 399-428, `10.5802/aif.1948` | Newton polygon of discriminant plus nonproperness locus linked to topology at infinity; JC consequences | No shared finite-band Hermite incompatibility result |
| Teissier 1977 | Invent. Math. 40(3), 267-292, `10.1007/BF01425742` | Foundational polar invariants and intersection-theoretic polar viewpoint | Local singularity framework, not a plane-JC closure |
| Gwoździewicz, Lenarcik, Płoski 2010 | Demonstratio Math. 43(2), 303-324, `10.1515/dema-2010-0207` | Intersection-theoretic polar invariants of plane curve singularities | Background only; no R30 global compatibility theorem |
| Guccione, Guccione, Horruitiner, Valqui 2017 | arXiv:1708.09367v2 | Approximate roots and intersection-number restrictions for hypothetical JC counterexamples | Different mechanism; compare before any R30 novelty claim |
| Jelonek 1993 | Ann. Polon. Math. 58, 259-266, `10.4064/ap-58-3-259-266` | Structure of the non-proper value set: empty or a hypersurface | Does not by itself exclude a line component |
| Chau 1999 | Ann. Polon. Math. 71, 287-310, `10.4064/ap-71-3-287-310` | Non-zero constant Jacobian maps of `C^2`; nonproper-set structure | - |
| Chau 2004 | Ann. Polon. Math. 84, 203-210, `10.4064/ap84-3-2` | Jacobian condition and the non-proper value set; the line-component theorem consumed by U2 and by the R17 first-face argument | The pinned statement is used at its exact scope; dicritical degree-ratio preservation does **not** imply the boundary parametrization is a power of one polynomial |
| Kaliman 1993 | Proc. AMS 117, 45-51, `10.1090/S0002-9939-1993-1106179-7` | Reduction of JC2 to a target component whose every fibre is irreducible; repository statement KAL93-T1 is primary-text checked | The target change alters degree/Newton data, so it cannot be silently combined with an RNS/minimal-degree normalization |
| Friedland 1999 | Ann. Polon. Math. 72, 219-249, `10.4064/ap-72-3-219-249`; [primary PDF](http://matwbn.icm.edu.pl/ksiazki/apm/apm72/apm7233.pdf) | Primary definitions pp.220,242, Theorems2.5/2.11 and Corollary5.2 checked: a NONINVERTIBLE plane Keller map whose every selected-component fibre is irreducible has generic compactified genus at least two | Friedland defines "Jacobian pair" to include noninvertibility. Neither generic rationality alone nor an irreducible-fibre normalization preserving the old polar data is proved by this statement |
| Chau 2008 | Ann. Polon. Math. 93, 247-251, `10.4064/ap93-3-5`; https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/93/3/85382/plane-jacobian-conjecture-for-simple-polynomials | A Keller map is invertible when one component is simple: every compactification-boundary component maps with degree 0 or 1 | Simplicity of an arbitrary Keller component is not known |
| Chau 2012 | Ann. Polon. Math. 105, 13-19, `10.4064/ap105-1-2`; https://geodesic.mathdoc.fr/articles/10.4064/ap105-1-2/ | Every polynomial C^2->C with irreducible fibres of the same genus is a coordinate; hence a counterexample cannot have all P-fibres irreducible of one constant genus | Does not exclude varying higher-genus fibres; any high-genus/infinity lane must start beyond this theorem |
| Moskowicz 2018 | [arXiv:1810.08202v2](https://arxiv.org/pdf/1810.08202v2), Theorems 1.1, 2.6 and 2.7; primary statements and proofs read | Theorem 1.1 closes total-degree gcd in `{1,8} union primes union twice-primes`; Theorem 2.6 also closes matched normalized partial-degree pairs when one of `A,C` lies in `{1,4} union primes` or `gcd(A,C)` is 1 or 2; Theorem 2.7 closes when one of `A,C` lies in `{1,4} union primes`. In particular, any exact partial degree 2, 3, or 4 on a component is already closed | These are source-coordinate statements for polynomial Keller pairs. The partial-degree filters use the actual leading-coefficient degrees in those coordinates; do not identify chart degrees with source partial degrees without an explicit source-preserving map |
| McKay, Wang 1991 | Proc. AMS 111, 35, `10.2307/2047856` | Jacobian condition with two points at infinity | - |
| Domrina, Orevkov 1998 | Math. Notes 64, 732-744, `10.1007/BF02313031` | Four-sheeted polynomial maps of `C^2`, irreducible ramification curve | Sheet-count-specific |
| Zoladek 2008 | Topology 47, 431-469, `10.1016/j.top.2008.04.001` | Newton-Puiseux charts applied to the Jacobian problem | Chart technology, not a closure |
| Friedland 2001 | Ann. Polon. Math. 76, 101-112, `10.4064/ap76-1-10` | Finitely generated modules and cohomologies attached to the Jacobian problem | Module finiteness is not polynomial descent |
| Dubouloz, Kishimoto 2016 | Nagoya Math. J. 223, 1-20, `10.1017/nmj.2016.22` | Families of affine ruled surfaces, existence of cylinders | Surface-side input only; no plane Keller consequence |
| Bonnet, Venereau 2008 | arXiv:0808.1821 | Relations between the leading terms of a polynomial AUTOMORPHISM; two elementary proofs of Jung-van der Kulk | Its hypothesis is automorphism, never Keller; applying it to a Keller pair assumes the conclusion |
| Makar-Limanov 2021 | arXiv:2106.06869 | The Newton polytope of a minimal counterexample; a sharper geometric-degree estimate; a new proof of Abhyankar's two-characteristic-pair case | Abstract read only |
| Guccione, Guccione, Valqui 2016/17 | arXiv:1605.09430v2 | Restrictions on the lower side of H(P) for a standard minimal pair, discarding corners and infinite families of Heitmann's Theorem 2.25 | The likeliest published collision with our slope-one closure; not yet read in full |
| Guccione, Guccione, Valqui 2017 | J. Algebra 471, 13-74, `10.1016/j.jalgebra.2016.08.039` | Elementary proof of Heitmann's `gcd >= 16`; shape of possible counterexamples | Degree-gcd minimality is **not** degree-sum minimality without the bridge lemma |

## A.1 Current plane frontier and concurrent public records

These records matter for priority and novelty. A preprint or public research
repository is **not** imported as a proof input until its exact statement,
revision and applicability have been independently audited.

| Work | Verified/current reference | What it gives or claims | Repository treatment |
|---|---|---|---|
| Guccione, Guccione, Horruitiner, Valqui 2022 | arXiv:2204.14178, https://arxiv.org/abs/2204.14178; local `literature/gghv-2022-degree.pdf`, Theorem 2.1, printed p. 2 | A noninvertible plane Keller pair has maximum component degree at least 125, except possibly (72,108) and its transpose; in particular every complex Keller pair of maximum degree at most 6 is an automorphism | Already represented by GGHV22-125 in `literature-statements.yaml`; preprint result, not a proof of JC2 or a bound on arbitrary row-8c chart degree |
| Helali 2026 | doi:10.5281/zenodo.21479814 v1.0.1; certificates github.com/bilLkarkariy/jc2-72-108-exact-certificates at c530fe4; local `literature/helali-2026-72-108-exact-exclusion-v1.0.1-c530fe4.pdf`, Thm 8.1, Cor 8.2 | Exact unit-ideal certificates exclude both GGHV22 Prop. 4.3 systems; hence max degree >= 125 conditional on that proposition | HELALI26-72-108; independently replayed externally (wstrinz adjudication); not replayed here |
| Thuy Nguyen 2025 | Quaestiones Mathematicae 48(9), 1291-1305, `10.2989/16073606.2025.2482655` | Peer-reviewed paper proving specified classes and a complex degree-104 result | Published state-of-art record; numerically weaker than the GGHV 108 preprint bound, so do not conflate publication status with strongest public numerical claim |
| Santibañez-Leal 2026 | Zenodo v0.32 (1 Aug 2026), https://zenodo.org/records/21740213 | Exact-arithmetic campaign on the (72,108) frontier; v0.32 explicitly leaves residual sections, complete (72,108), the planar degree floor and JC2 open | Concurrent evolving preprint/research record; freeze exact version before comparison or reuse |
| Santibañez-Leal 2026 v0.34 | Zenodo 10.5281/zenodo.22834215 (18 Sep 2026), local copy literature/santibanez-leal-2026-planar-keller-after-counterexample-v0.34.pdf | Update of v0.32: min deg <= 2 closed uniformly; perfect-power tops at bidegrees (2,n),(3,n); x-anchored Newton-top exclusions and vertex dichotomy; staircase transport of the Keller constant; exact (72,108) slice results (not a full-family exclusion) | Abstract read 23 Sep; compare with our (72,108) chart-cell exclusion and use as a CAS template for G44 (research/coord-20260922/lit-2k3k/external-2026.md) |
| SuperMindAI 2026 | https://github.com/SuperMindAI/Jacobian-Conjecture ; https://supermindai.github.io/Jacobian-Conjecture/ | Four manuscripts state bounded/conditional plane results and explicitly keep JC2 open; Paper IV claims a degree-at-least-125 theorem with exact certificates | Concurrent unreviewed work for this project. Treat as priority/prior-art evidence until manuscript and certificates are independently audited; do not import headline claims from a website summary alone |
| CAOS_RESEARCH methodology 2026 | https://github.com/fsantibanezleal/CAOS_RESEARCH | Exact/offline experiments, persisted artifacts, append-only history, context dossiers and adversarial validation | Methodology comparison only; shows that exact certificate + adversarial workflow is not unique to this repository |

For the current novelty verdict and publication gate see
`docs/state-of-art-and-novelty.md`.

## B. Applicability to the live frontier

The current survivor (`PLAN.md`, R17 section) is a nondivisible-degree pair
whose top form has at most two distinct linear factors, normalized to
`H=x^u y^v`, with `P=H^r+U`, `Q=beta H^s+V`, `1<r<s`, `gcd(r,s)=1`. Three
applicability questions are **open and must be settled before further staffing**:

0. **Answered and checked (17 September 2026), except for Heitmann's own text.**
   GGV 2017 and GGHV 2022 were read in the primary text: `B >= 16` where `B` is
   the minimum gcd over counterexamples, `gcd != 2p`, `B = 16 or B > 20` (a
   constraint on the minimum, not on each pair), and every degree pair with
   `max < 125` discarded except `(72,108)`. Applied to RNS in
   `research/r18-literature-constraints/01-degree-constraints.md`. Heitmann
   1990 and its 1993 corrigendum were obtained and read in the primary text
   later the same day: the corrigendum touches only Theorem 2.5 and the gcd
   bound stands, the corner identification is settled, and Theorem 2.25's
   corner list turns out to be submitted without proof.
   Superseded formulation, kept for the record: U5
   note 02 gives `deg H = gcd(deg P, deg Q)`, and RNS normalizes `H=x^u y^v`,
   so `u+v = gcd(deg P, deg Q)`. Heitmann's `gcd >= 16` therefore forces
   `u+v >= 16` for every survivor, and excludes the whole parameter region of
   the finite CAS corpus (`u+v` in `{3,5,10}`). Check Heitmann's exact
   hypotheses and Moh's exact degree statement against this identification
   before relying on it; if both hold, the smallest surviving parameter sets
   have `deg P > 100`. See `docs/critical-review-20260917.md` section 0.
1. Does Lang 1991 already classify this survivor's polygon, or only its
   similarity? The repository has read the abstract and proved its own native
   adapter; the full proof has not been obtained.
2. Do Heitmann 1990 or Appelgate-Onishi 1985 exclude any `(u,v;r,s)` reached
   here? Their bounds are on `gcd(deg P, deg Q)`, not on `(r,s)` directly.
3. Briancon's polynomial has top part `x^4y^6`, which is literally the
   `H=x^u y^v` shape of the survivor and of the CAS campaign's standing
   parameter point. Any argument that would exclude the survivor by a
   `P`-only support or critical-point property must be checked against it
   first.

## C. Prior-art collisions already paid for

- **Gradient/support route = Oka 1983.** The route independently rederived
  Oka's Cor. (6.2) and Rem. (6.4), and its proposed producer was verbatim
  Oka's closing question on p. 432, which Briancon answered affirmatively in
  1985 - the opposite direction to the one the route needed. Retired.
  `research/counterexample-target-20260910/LITERATURE-VERDICT.md`.
- **Common-power / similar Newton polygons = Lang 1991.** The R17 shared
  signed-face theorem proves the literal native adapter and explicitly
  declines novelty for the principle.
  `research/r17/repeated-face-global-closer/03-signed-face-adapter-and-prior-art.md`.
- **`gcd >= 16` is Heitmann's**, not GGV's; GGV give an elementary reproof.
- **Approximate roots are Abhyankar-Moh's**, and were already used by the
  retired Magnus/polynomial-part-crossing routes in this repository.

## D. Corrections applied on 17 September 2026

| Where | Was | Is | Evidence |
|---|---|---|---|
| `research/general-pq-carry-20260911/LITERATURE-FULL-AUDIT-20260915.md` | "Cheng, Wang, *Newton polygons of Jacobian pairs*, JPAA 72 (1991) 39-51" | Lang, same venue and pages | Crossref `10.1016/0022-4049(91)90128-O` returns author Lang |
| `literature-calibration-20260913.md`, `prior-art-chart-endgame-20260914.md` | Heitmann DOI `10.1016/0022-4049(90)90007-4` | `10.1016/0022-4049(90)90005-3` | The old string 404s at doi.org; the new one resolves to Heitmann, JPAA 64, 35-72 |
| `nonproper-curve-singularities-20260913.md` | Jelonek DOI `10.4064/ap-58-3-259` | `10.4064/ap-58-3-259-266` | The old string 404s; the new one resolves to Jelonek, Ann. Polon. Math. 58, 259-266 |
| `resume-inverse-sol.md` | Lam, Serre's Problem, DOI `10.1007/978-3-540-34578-5` | DOI removed; book cited by title, publisher and year | The string 404s at doi.org |
| `LITERATURE-FULL-AUDIT-20260915.md` | Moh, *On approximate roots of a polynomial*, Crelle **311/312 (1979/80) 540-550** | Crelle **278/279 (1975) 301-306**, `10.1515/crll.1975.278-279.301` | The old volume/page pair resolves to nothing; Crossref returns the 1975 paper for the title |

All 94 distinct DOI strings in the repository were extracted and resolved;
81 resolved through Crossref, four Zenodo records and one Osaka repository
record resolve through doi.org, three were dead and are corrected above, and
the remainder are URL artifacts inside links (a trailing `/xml`, `.pdf` or `/`)
or the version-range shorthand `...0171.v1/v2` for a withdrawn preprint, none
of which carries a citation claim that Crossref could confirm. The extraction
and resolution are reproducible: every DOI string in every `.md`, `.yaml`,
`.tex` and `.txt` file, resolved against `api.crossref.org/works/<doi>` and,
on failure, against `https://doi.org/<doi>`.

## E. Deeper audits, kept as evidence

- `research/general-pq-carry-20260911/LITERATURE-FULL-AUDIT-20260915.md` - full
  corpus audit with reading depth per item.
- `research/general-pq-carry-20260911/literature-calibration-20260913.md` -
  claim-by-claim calibration against quoted texts.
- `research/general-pq-carry-20260911/PROVENANCE-FULL-AUDIT-20260915.md`.
- `docs/literature-provenance-crosswalk-20260915.yaml`.
- `docs/external-source-and-copyright-policy.md` - what may be quoted and how.


## Fiber-labelled polar/delta intervention — 19 September 2026

- **Gwozdziewicz, Lenarcik, Ploski (2010),** *Polar invariants of plane curve
  singularities: intersection theoretical approach*, Demonstratio Math. 43,
  303--324; arXiv:0901.1552. Targeted interface for R30 note 31: the
  Jacobian/polar intersection identity and the section on pencils f-t*l^N.
  Exact hypotheses must be checked before importing a theorem into
  docs/literature-statements.yaml; in particular, do not silently replace the
  prescribed relative polar by a generic one.

- **Stacks Project, normalization/delta for reduced curves.** Use the
  normalization exact sequence and delta length with reducible fibers when
  auditing compactified-fiber genus budgets. This is supporting reference
  material, not an automatically imported JC2 theorem.

- **Assi, arXiv:1807.03991.** The arXiv record is withdrawn because the main
  argument was incomplete. Do not import its stronger rational-fiber claim as
  a theorem or use it to shortcut the fiber-genus programme.

- **msolve documentation.** For rational zero-dimensional systems the default
  solving path isolates real solutions; use Groebner/dimension/elimination
  modes or exact algebraic certificates for complex emptiness. The documented
  parser expects one occurrence of each monomial, so serialize expanded and
  collected polynomials and audit the round trip.

## Critical values at infinity and Newton data — 19 September 2026

These references were proposed, unverified, in section 9.2 of the 19
September review. None is an imported theorem: each was resolved against a
bibliographic authority below, and for each the read depth is stated. A
resolved bibliographic record is not an accepted interface, and none of
these entries yet has an applicability proof for the RNS family. Distinguish
throughout: arithmetic genus, local delta, the Milnor number `mu`, a
vanishing-cycle count, and this project's native residual scalar are five
different quantities and must keep five different symbols; several sources
below use `lambda` or `mu` for objects that are not the repository's
residual scalar. Isolatedness of singularities at infinity, tameness (in
Broughton's sense), Newton non-degeneracy, and the compactification used to
define a bifurcation set are none of them automatic on a degenerate RNS
face (repeated linear factors of the leading form `H=x^u y^v`); every
theorem below carries one or more of these as a standing hypothesis that
must be checked, not assumed, at each corner.

| Work | Verified reference | What it gives us | What it does not give |
|---|---|---|---|
| Suzuki 1974 | J. Math. Soc. Japan 26(2), 241-257, `10.2969/jmsj/02620241` | [Read: bibliographic record only; landing page paywalled, no abstract obtained.] Topological properties of two-variable complex polynomials and algebraic automorphisms of C^2; the paper the fiber-labelled Euler-characteristic-jump viewpoint traces to | No Keller statement; no theorem text has been read here, only the resolved citation |
| Ha Huy Vui, Le Dung Trang 1984 | Acta Math. Vietnam. 9, no. 1, 21-32, 1984 (no DOI recorded; not in Crossref's coverage of that journal/era; verified via zbMATH Zbl 0597.32005) | [Read: secondary — zbMATH review by S. Tajima, and the citing statement in Parusinski 1995 p.370, which names it "the Hà-Lê Theorem" and states it identically.] For `f: C^n -> C` polynomial and `z_0` a value: `f` is a locally trivial C^infty-fibration near `z_0` iff `z_0` is not a critical value AND the Euler characteristic of the fibre at `z_0` equals that of a nearby generic fibre | The RNS-specific budget numbers; not read in the primary 1984 text; the exact hypotheses (dimension, degree) are only as reported by the two citing sources |
| Broughton 1988 | Invent. Math. 92, 217-241, `10.1007/bf01404452` | [Read: zbMATH review (secondary), which quotes the theorem.] Defines "tame" (`||grad F(x)|| > a` for `||x|| > R`); under tameness, `F^{-1}(c)` has the homotopy type of a bouquet of spheres and `chi(F^{-1}(c)) = 1 - mu(F)` away from finitely many exceptional values, with `mu(F)` the sum of Milnor numbers of the finitely many critical points | Does not establish tameness for RNS sources; RNS's degenerate faces (repeated roots of the leading form) are exactly where a tame bound on `grad` can fail, so this theorem's hypothesis is the open question, not its conclusion |
| Siersma, Tibar 1995 | Duke Math. J. 80(3), 771-783, `10.1215/s0012-7094-95-08026-0` | [Read: bibliographic record only; no abstract obtained.] Stated role (per the review, not independently read here): for isolated singularities at infinity, `chi = 1 - mu - lambda` with `lambda` a vanishing-cycle count at infinity, distinct from the Milnor number `mu` of the affine critical points | Non-isolated singularities at infinity, which is the case a repeated-root RNS face can produce; the exact statement and hypotheses have not been read |
| Siersma, Tibăr 2000 | Publ. RIMS 36(6), 659-679, `10.2977/PRIMS/1195139641`; https://ems.press/journals/prims/articles/2701 | [Read: publisher abstract/introduction.] Global polar models and relative/geometric monodromy at atypical values of an arbitrary polynomial, explicitly including infinity; localization and zeta-function results. The introduction ties the two-variable motivation to the Jacobian problem | General monodromy-at-infinity machinery, not a Keller-specific contradiction. Any proposed path E high-genus route must prove a new source/Keller bridge rather than merely invoke existence of vanishing cycles or monodromy |
| Parusinski 1995 | Compositio Math. 97(3), 369-384, 1995 (no DOI recorded; Compositio's Crossref/DOI backfill starts at vol. 105, 1997; verified and read via Numdam, `http://www.numdam.org/item/CM_1995__97_3_369_0/`) | [Read: Theorem 1.4 read in the primary text.] For `f: C^n -> C` with isolated singularities `A={a_1,...,a_p}` at infinity (Definition 1.1: the singular locus of the family of projective fibre closures is finite) and `t_0` a regular value, TFAE: (i) `f` is C^infty-trivial near `t_0`; (ii) a stated gradient-growth condition (1.1) holds; (iii) the singularity families are `mu`-constant near `t_0`; (iv) the fibre Euler characteristic `chi(X_t)` is constant near `t_0`. If `t_0` is a bifurcation point, a generic fibre is obtained from `X_{t_0}` up to homotopy by attaching finitely many `n`-handles (a vanishing-cycle count, not a `mu` or `lambda` symbol as used elsewhere in this table) | Isolated-singularities-at-infinity is a standing hypothesis (Definition 1.1); it is not established for any RNS face here, and a repeated-root leading form is a natural place for it to fail |
| Nemethi, Zaharia 1990 | Publ. RIMS Kyoto Univ. 26(4), 681-689, `10.2977/prims/1195170853` | [Read: zbMATH review (secondary).] For Newton-non-degenerate polynomials, the bifurcation set and `mu + lambda` (affine plus at-infinity Milnor-type numbers) are computed from the Newton boundary | Newton non-degeneracy is a standing hypothesis, not proved for any RNS corner; degenerate faces from repeated roots of `H=x^u y^v` are exactly the excluded case |
| Kouchnirenko 1976 | Invent. Math. 32, 1-31, `10.1007/bf01389769` | [Read: bibliographic record only.] The Newton number and, under non-degeneracy, the local and global Milnor number formula from the Newton polyhedron | Non-degeneracy is a hypothesis to prove, not a consequence of writing down `H=x^u y^v`; the exact theorem text has not been read here |
| Bernstein 1975 | Funct. Anal. Appl. 9, 183-185, `10.1007/bf01075595` (English translation; Russian original Funkts. Anal. Prilozh. 9(3), 1-4, 1975) | [Read: bibliographic record only.] The mixed-volume count of solutions of a generic system of Laurent polynomials with given Newton polytopes (the Bernstein-Kouchnirenko-Khovanskii bound), relevant as a theorem source for R30 note 09's torus lattice determinant | Does not by itself certify genericity for the RNS system; the exact statement has not been read here, only the resolved citation |
| Jelonek 1999 | Math. Ann. 315, 1-35, `10.1007/s002080050316` | [Read: zbMATH review (secondary), which quotes the characterization.] A finite testing-set criterion: `f` is proper iff `f` restricted to the preimage of a suitable testing set `S` is proper onto `S` | Not a Keller exclusion; a properness test, not a properness proof for any RNS map |
| van den Essen 2000 | *Polynomial Automorphisms and the Jacobian Conjecture*, Progress in Mathematics 190, Birkhauser, `10.1007/978-3-0348-8440-2` | [Read: bibliographic record only (survey book; table of contents inspected).] The standard survey of reductions and known partial results | No new mechanism; a catalogue, not a theorem to import |
| van den Essen, Kuroda, Crachiola 2021 | *Polynomial Automorphisms and the Jacobian Conjecture: New Results from the Beginning of the 21st Century*, Frontiers in Mathematics, Springer, `10.1007/978-3-030-60535-3` | [Read: bibliographic record only (survey book).] An updated survey through 2021, including Mathieu-Zhao spaces and new equivalences | No new mechanism; a catalogue, not a theorem to import |
| Nakai, Baba 1977 | Osaka J. Math. 14, 403-409, 1977 (no DOI recorded; Osaka J. Math. has no Crossref registration at all; verified via zbMATH Zbl 0373.12010 and the Project Euclid landing page) | [Read: bibliographic record only.] A generalization of a degree-structure theorem attributed to "Magnus"; candidate background for the "nondivisible" hypothesis of the hard core | The identity of the "Magnus" theorem being generalized was not established here (see the Magnus 1955 rejection below); do not cite Nakai-Baba as the source of the nondivisible hypothesis without first re-deriving that chain, or use Heitmann instead as this repository already does |

**Not added — could not be resolved.** "W. Magnus, Monatsh. Math. 59 (1955)," as given in the 19 September review, does not resolve. The full table of contents of Monatshefte fur Mathematik vol. 59 (1955) (30 items, checked against both Crossref's journal listing and zbMATH) contains no paper by any Magnus, and a zbMATH author search for Wilhelm Magnus in 1955 returns three papers, none in Monatshefte fur Mathematik and none about polynomial degree or Jacobian identities. This citation is not recorded here and should not be relied on; if a Magnus-attributed degree theorem is needed, find and verify its actual source before using Nakai-Baba 1977 or any other secondary attribution.

## Path E boundary-lift sources and scope correction — 20 September 2026

| Source | Exact reference and read depth | Use | Does not supply |
|---|---|---|---|
| Stacks Project, Riemann--Roch | Section 53.5, Lemma 53.5.2, tag 0B5B, https://stacks.math.columbia.edu/tag/0B5B ; primary statement, degree and duality formulas inspected 20 September 2026 | Standard curve cohomology for the exact evaluation map L(E) -> O_Z and its cokernel dimension in E note 01 | No vanishing of the distinguished Keller jet class; no special-value extension |
| Chau, constant-genus criterion | arXiv:1005.3866v2 (3 June 2010), Theorem 3, first page, https://arxiv.org/abs/1005.3866v2 ; primary theorem page and journal metadata inspected; published reference remains the Chau 2012 entry above | Final consumer after constant genus of ALL irreducible P-fibers is proved | Generic isotriviality, a lift over C(r), or a finite sample of regular fibers does not establish the hypothesis |

E's scoped proofs, code, exact controls and read-depth provenance are in
`research/r30-general-polar-rules/path-e-high-genus-20260920/`. Their novelty is
**NOVELTY-UNRESOLVED**: pointed-curve deformation and Riemann--Roch methods are
classical. Author execution is not independent review or proof of a new JC2 case.

**Scope correction controlling future imports:** the earlier unqualified
Friedland genus-at-least-two wording must not be applied to all Keller pairs.
The automorphism P=x, Q=y has irreducible genus-zero fibers and is an immediate
positive control. E uses high genus only on a hypothetical noninvertible
reduced branch and keeps genus-zero degree-one closure separate. Fresh direct
retrieval of the Friedland PDF failed in this E session; no fresh primary
verification of its exact Corollary 5.2 wording is claimed. The corresponding
`FRIEDLAND99-C52` registry wording needs that source-level reconciliation before
use without the additional noninvertible-survivor qualification.

<!-- JC2-CRITICAL-REVIEW-20260920:docs/literature.md -->
## Critical-review imports — 20 September 2026

The accompanying AUDIT-* literature-statements records give hypotheses,
conclusions and limits. Primary texts actually inspected were BKK's dimension
arrows; Neumann–Norbury's irreducible rational-fibre theorem; Orevkov's theorem
and general boundary-budget lemmas; Domrina's degree-four theorem page;
Chau's Vitushkin-covering theorem and proof; Kallstrom's lifting theorem page;
and Miyanishi's pseudo-covering/Galois paragraph. This is not a claim of
independent full-proof verification of all these papers.

The new Chau reference is *A remark on Vitushkin’s covering*, Acta Math.
Vietnam. 24 (1999), 109–115, https://math.ac.vn/uploads/files/9901109.pdf .
It is distinct from Chau's other 1999 nonzero-Jacobian paper. The cusp is
already excluded as a complete nonproper locus, not a novel U4 target.
Orevkov's general-budget comparison needs the full compactification-to-
normalizer adapter, not just matching the numeral mu in two formulas.
<!-- END JC2-CRITICAL-REVIEW-20260920 -->

## Unblock round additions — 20 September 2026

The canonical filled-end construction in
`research/frontier-global-20260920/C/03-normalization-filled-end.md` uses three
classical inputs checked at statement level: affine-open boundary purity
([Stacks 0BCV](https://stacks.math.columbia.edu/tag/0BCV)); surface birational
factorization ([Stacks 0C5Q](https://stacks.math.columbia.edu/tag/0C5Q)); and
general Riemann existence ([Milne, version 2.10, Theorems 3.4 and
21.3](https://www.jmilne.org/math/CourseNotes/LEC210.pdf)). The Stacks proofs
and Milne's Section 21 sketch were read. Registry entries `STACKS-0BCV`,
`STACKS-0C5Q`, and `MILNE-LEC210-RET` state their scope. Their application to
the source-end filling remains an author proof, not an independent review.

Records resolved live through the Crossref or zbMATH Open APIs on 20 September 2026 (table in `research/unblock-round-20260920/`). Read depth is stated per row; "bibliographic" means the record was verified and the theorem text was NOT read in this round. Items already imported by the critical-review response (Chau 1999, Orevkov 1987, Domrina 2000, Neumann-Norbury 1998, BKK) are not repeated.

| Work | Verified reference | What it gives us | What it does not give |
|---|---|---|---|
| Artin 1947 | Ann. of Math. 48, 101-126, "Theory of braids" (bibliographic; statement known from Lin's abstract) | Transitive homomorphisms B_k -> S_k are conjugate to the standard one for k != 4, 6 | Not read at theorem level in this round; the k = 4, 6 exceptions are not listed here |
| Lin 2004 | arXiv:math/0404528, "Braids and permutations" (abstract read on 21 September 2026; theorem text NOT read) | Image of B_k -> S_n cyclic for n < k != 4; transitive image cyclic for 6 < k < n < 2k; exactly three noncyclic transitive B_k -> S_(2k) for k > 6, all imprimitive | The three degree-2k representations are not identified here; nothing for n > 2k |
| Lin 2004, statements read 21 September 2026 (arXiv PDF pp. 7-9: Theorems A, E, F, G, Definition 1.12) | as above | Exact statements: image cyclic for n < k, k > 4 (A); transitive B_k -> S(k+1) cyclic for k > 5 and -> S(k+2) cyclic for k > 4 (E); for 6 < k < n < 2k transitive implies cyclic, and for k > 6 every noncyclic transitive B_k -> S(2k) is conjugate to one of the three model homomorphisms phi_1, phi_2, phi_3 written out in torsion note 08 (F); transitive imprimitive with n < 2k, k > 4 is cyclic (G) | Proofs not read; k = 4 is excluded from A; k = 5, 6 have exceptions handled by computation |
| Ramanujam 1971 | Ann. of Math. 94, `10.2307/1970735` (bibliographic; theorem NOT read this round) | A smooth contractible affine surface that is simply connected at infinity is C^2; the bridge of torsion note 11 from a topological survivor to an actual polynomial counterexample | Hypotheses (affine, smooth) must be checked against X_(H,R); read at theorem level before load-bearing use |
| Fujita 1982 | J. Fac. Sci. Univ. Tokyo Sect. IA 29, 503-566 (no DOI; survey `10.1090/pspum/046.1/927964`) (bibliographic) | Smooth contractible algebraic surfaces are affine (used in note 11 to remove Ramanujam's affineness hypothesis) | NOT read; exact statement and its hypotheses unverified |
| Nagata 1959 / Zariski 1958 | Illinois J. Math. `10.1215/ijm/1255455255`; PNAS `10.1073/pnas.44.8.796` (bibliographic) | Purity of the branch locus: X_(H,R) is smooth and etale over A^2 away from the removed components | Standard; statement level only |
| Kaliman 1993 | Proc. AMS `10.1090/s0002-9939-1993-1106179-7` (bibliographic) | Every fibre of a component of a Keller pair is irreducible: the fibre-connectivity condition (K) of torsion note 10 | Exact hypotheses not re-read this round |
| Artin 1947 (DOIs) | Theory of braids `10.2307/1969218`; Braids and permutations `10.2307/1969131` | as the Artin 1947 row above | |
| Gurjar-Miyanishi 1988 | `10.1016/b978-0-12-348031-6.50014-0` (bibliographic) | Cross-check for the classification of smooth contractible affine surfaces | NOT read |
| Orevkov 1986 | math.univ-toulouse.fr/~orevkov/jc86.pdf (PDF in literature/, NOT read at theorem level this round) | Keller maps have no generic degree 2 or 3: finite cover of the complement of the branch curve, the subgroup H, Euler-characteristic constraint; the ancestor of the torsion-lane sequence D -> pi_1 -> H -> Euler | exact statements to be read |
| Orevkov 1988 (with 2003 retraction note) | math.univ-toulouse.fr/~orevkov/fg.pdf (PDF in literature/) | Presentations of complement groups of plane curves; its proposed reduction to JC was retracted in 2003: a warning for note 11 | read the retraction note before citing anything from it |
| Orevkov 1990 | math.univ-toulouse.fr/~orevkov/jc-example.pdf (PDF in literature/) | Uses Ramanujam's theorem exactly as note 11 does (a complement homeomorphic to R^4 would be C^2 and a counterexample): priority for the terminal step is Orevkov's | to be read |
| Nollet, Xavier, "On Kulikov's problem" | ResearchGate record (bibliographic) | Kulikov's generalized Jacobian construction: finite-index subgroups of pi_1(C^n minus D) generated by geometric meridians; ancestor of C4; Kulikov's example is the control that pi_1 = 1 does not give A^2 | NOT read |
| Nollet, Taylor, Xavier 2007 | arXiv 0705.0524 (PDF in literature/) | Birationality of etale morphisms via surgery: simply connected source, finite cover away from a hypersurface | NOT read |
| Oka, Sakamoto 1978 | J. Math. Soc. Japan 30, `10.2969/jmsj/03040599` (bibliographic) | Product theorem: transversal affine curves meeting only at affine points have complement group the direct product; precedent for the product fingerprints of torsion note 15, whose unions meet at O and are outside the hypothesis | NOT read; the extension to a common point at infinity is the open step |
| Fenn, Rolfsen, Zhu 1996 | Enseign. Math. 42, `L'Enseignement Math. (2) 42 (1996), 75-96, no DOI resolved; NOT the 1998 paper 'The singular braid monoid embeds in a group' whose DOI a Crossref query returned by mistake; ` (bibliographic) | Centralizer of a half-twist in B_n: < sigma_1 > x B_(1,n-2), generated by sigma_1, sigma_3..sigma_(n-1), sigma_2 sigma_1^2 sigma_2; used in torsion note 20 to identify the peripheral subgroup of the dual-of-graph curve with the centralizer | NOT read at theorem level; the exact generating set must be confirmed |
| Segal 1979 | Acta Math. 143, `10.1007/bf02392088` (bibliographic) | pi_1 of the space of based rational functions is Z: the universal group of the coprime-pair slices of torsion note 22 | NOT read; the exact space of monic coprime pairs of degrees (r, s) must be matched (Cohen-Cohen-Mann-Milgram, Guest-Kozlowski-Yamaguchi) |
| Guest, Kozlowski, Yamaguchi 1999 | Fund. Math. 161, `10.4064/fm-161-1-2-93-117` (bibliographic) | Spaces of polynomials with roots of bounded multiplicity and coprime pairs, used for the same import | NOT read |
| Dolgachev, Libgober 1981 | LNM 862, "On the fundamental group of the complement to a discriminant variety" (bibliographic) | Expected source for Conjecture G of torsion note 07 (discriminant slice has braid-group complement) | NOT read; applicability to the (a_1, a_0) coordinate slice unverified |
| Nori 1983, Prop. 3.27, independent re-read 21 September 2026 (numdam PDF pp. 330-331, read via helpy_pdf) | as registry NORI83-P327 | Confirms r(C) is the number of nodes of the irreducible curve C itself (Remark after 3.26: B(C) = C^2 - 2 r(C)); intersections with other components of D and with E are not counted; D nodal and transverse to E required | Conclusion is "kernel abelian with finite-index centraliser", nothing about pi_1(X - E) |
| Nguyen Van Chau 2003 | Ann. Polon. Math. 82, 39-44; arXiv:math/0408048 (read in primary HTML by `research/frontier-parallel-20260920/C0/04-integration-and-review-contract.md`) | Corollary 3: for a plane Keller map the exceptional set equals the nonproper set and cannot be simply connected; no line component | Does not classify non-simply-connected nonproper sets; the topological rederivation in the unblock round is a special case |
| Zaidenberg, Lin 1983 | Sov. Math. Dokl. 28, 200-204, zbMATH 0564.14014 (statement used at theorem level via `research/general-pq-carry-20260911/nonproper-curve-singularities-20260913.md`) | An irreducible simply connected affine plane curve is equivalent to `u^a = v^b`, coprime a, b | Not a no-cusp theorem; combined with Chau 2003 it is not needed for the exclusion |
| Vitushkin 1971 / 1975 | Math. USSR-Izv. 5, 278-288, zbMATH 0248.32020; Manifolds-Tokyo 1973, 415-417, zbMATH 0309.14010 (bibliographic) | The covering-over-the-complement programme that the sheet packets re-enter | Theorem text not read; Orevkov and Domrina are the worked cases |
| Nori 1983 | Ann. Sci. ENS (4) 16, 305-344, DOI `10.24033/asens.1450`, Proposition 3.27, p. 331; primary statement and proof read | Nodal divisor with component self-intersection greater than twice its node count has abelian complement kernel; `NORI83-P327` | Author application in `research/frontier-global-20260920/C/01-nori-nodal-exclusion.md` excludes complete irreducible nodal coprime-degree nonproper sets, all covering degrees; independent review pending |
| Ax 1968 | Ann. of Math. 88, 239-271, `10.2307/1970573` (bibliographic) | Injective polynomial maps of affine space are surjective | Not needed where a direct algebraic consumer exists |
| Ax 1969 | *Injective endomorphisms of varieties and schemes*, Pacific J. Math. 31(1), 1-7; [publisher PDF](https://msp.org/pjm/1969/31-1/pjm-v31-n1-p01-p.pdf), local `literature/ax-1969-injective-endomorphisms.pdf`; Theorem and Corollary 1, p.1 read | Injective finite-type endomorphisms are surjective; in particular, an injective morphism of a variety over an algebraically closed field is surjective on its rational points | Surjectivity alone is not a polynomial inverse; the terminal lemma uses the Keller and degree-one hypotheses in its reviewed automorphism step |
| Razar 1979 | Israel J. Math. 32, 97-106, `10.1007/bf02764906` (bibliographic) | Earliest genus bound for fibres of constant-Jacobian maps, credited by Friedland | Exact statement not read |
| Pinchuk 1994 | Math. Z. 217, 1-4, `10.1007/bf02571929` (bibliographic) | Real counterexample with nowhere-vanishing nonconstant Jacobian: every plane mechanism must use constancy, not only nonvanishing | Not a complex statement |
| Gwoździewicz 1993 | [arXiv:alg-geom/9305008v1](https://arxiv.org/pdf/alg-geom/9305008), Theorem 1.1 and proof, pp.1--2 | A plane Keller map injective on one actual source affine line is a polynomial automorphism | Primary statement and full two-page proof read; existence of that line remains a source obligation, not a higher-dimensional theorem |
| Rusek, Winiarski 1984 | Univ. Iagel. Acta Math. 24, 143-149, zbMATH 0551.32020 (bibliographic) | Inverse degree bound `deg F^-1 <= (deg F)^(n-1)`, with Bass-Connell-Wright; makes the B0 annihilator cutoff finite | - |
| Adjamagbo, van den Essen 2007 | Acta Math. Vietnam. 32, 205-214, zbMATH 1137.14046 (bibliographic) | Equivalence of Dixmier, Jacobian and Poisson conjectures for all n | Not a fixed-dimension equivalence; see the critical-review response on BKK |
| Tsuchimoto 2005 | Osaka J. Math. 42, 435-452, zbMATH 1105.16024 (bibliographic) | `JC_2n => DC_n` via p-curvature | No route from A_1 to plane inverses |
| Abhyankar 2010; Abhyankar, Luengo 2011; Abhyankar, Heinzer 2012 | Indian J. Pure Appl. Math. 41, 77-97, `10.1007/s13226-010-0017-x`; Amer. J. Math. 133, 1713-1732, `10.1353/ajm.2011.0045`; Amer. J. Math. 134, 171-192, `10.1353/ajm.2012.0002` (bibliographic) | Dicritical-divisor theory of the Jacobian problem | The repository's "dicritical" vocabulary is its own; no theorem imported yet |
| Cassou-Noguès 2011 | CRM Proc. Lecture Notes 54, 1-19, `10.1090/crmp/054/01` (bibliographic) | Newton trees at infinity of plane curves, the input for Zariski-van Kampen presentations of complements | Not read |
| Miyanishi, Sugie 1980 | Osaka J. Math. 17, 339-362, zbMATH 0457.13006 (bibliographic) | Generically rational polynomials | Not read |
| Alpöge with Claude Fable 5, July 2026; T. Tao, 21 July 2026; Gao 2026 | https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/ ; arXiv:2608.00222 | The Jacobian conjecture is false in dimension three and above; the plane case is explicitly stated to remain open; the three-variable map is the repository control (`docs/control-normalization.md`, `research/cx-20260910/README.md`) | No plane counterexample; the mechanism needs unequal degrees (idea pool row 33) |

## Certified root continuation import (21 September 2026)

Marco-Buzunariz and Rodriguez, *SIROCCO: A Library for Certified Polynomial
Root Continuation*, ICMS 2016, LNCS 9725, pp. 191--197,
DOI `10.1007/978-3-319-42432-3_24`, supplies the validated root-tube method
used in C/111--114. The primary seven-page paper and relevant installed
implementation were read. C/115 records and corrects the printed Newton
sign/exclusion typos; the actual validator uses subtraction. The import is
classical certified numerical continuation with a frozen library trust
boundary, not formal verification of Sage/MPFR/SIROCCO. The separately
reviewed radial paths, root docking and exact crossing audit establish this
particular degree-five application. Novelty is not claimed for the method.

## One-place-at-infinity strategy collision (20 September 2026)

A current literature check found a likely collision with the low-genus
one-place direction of the fibre-period packet. Mello--Xavier,
*Dynamics, points and places at infinity, and the inversion of polynomial
self-maps of R^2*, Expositiones Math. 38 (2020), states in its abstract that
by Abhyankar--Moh theory a polynomial local biholomorphism
`G=(G_1,G_2):C^2->C^2` is injective if `G_1` has one place at infinity.
The associated review attributes the complex statement to Abhyankar's
expansion theory and T. T. Moh, *On analytic irreducibility at infinity of a
pencil of curves*, Proc. AMS 44 (1974), 22--24.

Status here: **SECONDARY / VERIFY AT THEOREM LEVEL BEFORE GRAPH IMPORT.**
Moh's paper itself establishes persistence of analytic irreducibility in the
pencil; the exact classical chain from that result plus the Jacobian condition
to injectivity must be read in the primary sources before use. Until then this
is a strategic prior-art warning, not a formal premise.

Consequence for research allocation: do not spend frontier effort proving a
weaker genus-one/genus-two one-place period exclusion. The reviewed period
condition should instead be tested on positive-genus fibres with at least two
places at infinity, where its 2g projective-period coordinates may add
information not already covered by the classical one-place theory.

## Marked-continuation imports (21 September 2026)

Three primary sources were read at statement level for the author packet
`INFINITY-CORE/braid-growth-4a1f75f3/`. Campillo, Greuel and Lossen,
*Equisingular Calculations for Plane Curve Singularities*,
arXiv:math/0511407v2, Section 1, pp. 1--2, states the equivalence between
equisingularity, constant embedded topological type, constant branch Puiseux
pairs and constant pairwise intersection multiplicities for a flat family of
reduced plane curve germs with section. Mather, *Notes on Topological
Stability* (July 1970), Propositions 7.1 and 11.1, supplies compatible control
data for a submersion and local triviality of a proper stratified submersion.
Helmer and Nanda, *Conormal Spaces and Whitney Stratifications*, Found.
Comput. Math. 23 (2023), 1745--1780, DOI
`10.1007/s10208-022-09574-8`, Theorem 6.2, supplies a terminating
flag-subordinate projective Whitney stratification construction.

These are classical imported interfaces. Their hypotheses and the gluing from
local equisingularity to the complete marked projective pair and normal-tube
connector diagram remain part of the new author argument and require fresh
review. None of the cited results proves the six-sheet source exclusion,
AB4, universal special infinity, or JC2.

## Source-topology dossier references

The existing [source-topology dossier](c-topology-provenance.md) records the
read depth, theorem statements, and application limits for these sources.
Their titles and DOI metadata were checked against Crossref on 22 September
2026; this registration does not expand their reviewed mathematical scope.

- S. Nollet and F. Xavier, *On Kulikov's problem*, Archiv der Mathematik 89
  (2007), 385--389, DOI [10.1007/s00013-007-2244-x](https://doi.org/10.1007/s00013-007-2244-x).
- S. Nollet, L. R. Taylor, and F. Xavier, *Birationality of étale maps via
  surgery*, J. reine angew. Math. 627 (2009), 83--95, DOI
  [10.1515/CRELLE.2009.012](https://doi.org/10.1515/CRELLE.2009.012).
- Z. Jelonek, *On the preimage of a sphere by a polynomial mapping*,
  Manuscripta Mathematica 166 (2021), 271--276, published online in 2020,
  DOI [10.1007/s00229-020-01239-6](https://doi.org/10.1007/s00229-020-01239-6).


## Route-specific citation audit (22 September 2026)

The following additions distinguish primary theorem reads from bibliographic
or abstract checks. Exact statements, access limits and carrier comparisons
are recorded in the [algebra/operator audit](../research/autonomous-20260922/literature-algebra-operators/audit.md),
[surface/topology audit](../research/autonomous-20260922/literature-surfaces-topology/audit.md),
and [current-paper audit](../research/autonomous-20260922/literature-current-2026/audit.md).
These citations establish ancestry and scope; they do not promote an external
proof or establish priority for a repository result.

### Rational and elliptic fibres

The [primary comparison](../research/autonomous-20260922/literature-rational-fibres/audit.md)
records complete hypotheses, proof locations and version checks. Here k counts
mate-polar ends; it need not equal the total number of punctures or dicriticals.

| Work and canonical reference | Read depth and relevant conclusion | Does not give |
|---|---|---|
| A. Némethi and I. Sigray, *On the monodromy representation of polynomial maps in n variables*, Studia Sci. Math. Hungar. 39 (2002), 361–367; [10.1556/SScMath.39.2002.3-4.7](https://doi.org/10.1556/SScMath.39.2002.3-4.7) | Entire [author version](http://www.renyi.hu/~nemethi/sigray.dvi) read; §3 pp.5–6 requires EVERY fibre connected before Corollaries3.1–3.2. Rational fibres give inversion; generic elliptic fibres are impossible. Bibliography verified through the [author index](https://www.renyi.hu/~nemethi/pub.html) and Crossref DOI record | Abstract-level omission of the connectedness hypothesis cannot be used. The current g=1,k=1 source-integrality adapter meets it; reducible special fibres in g=0,k=2 or3 need not |
| Lê Dũng Tráng, *Simple Rational Polynomials and the Jacobian Conjecture*, Publ. RIMS 44 (2008), 641–659; [10.2977/PRIMS/1210167339](https://doi.org/10.2977/PRIMS/1210167339) | [Primary §3.1/Theorem3.2/Corollary3.8](https://ems.press/content/serial-article-files/41042), pp.650–658 and decisive proof read: a rational AND simple component gives inversion; simplicity concerns every dicritical | Degree-one mate-polar sections alone do not establish simplicity on finite-mate horizontal components |
| Nguyen Van Chau, *Pencils of irreducible rational curves and plane Jacobian conjecture*, Ann. Polon. Math. 101 (2011), 47–53; [10.4064/ap101-1-5](https://doi.org/10.4064/ap101-1-5) | [Full published text](https://www.impan.pl/shop/publication/transaction/download/product/85398), Theorem1, read: all pencil members aP+bQ=0 irreducible rational, with finite fibres, give inversion under Keller | One generic rational direction or three mate-polar ends do not establish the all-member hypothesis |
| Nguyen Van Chau, *Jacobian Pairs of Two Rational Polynomials are Automorphisms*, Vietnam J. Math. 42 (2014), 401–406; [10.1007/s10013-014-0088-9](https://doi.org/10.1007/s10013-014-0088-9) | Publisher metadata and full linked [arXiv:0804.3172v3](https://arxiv.org/pdf/0804.3172v3), Theorem2/proof read: BOTH components have irreducible rational generic fibres | Rationality of only one component is insufficient; the v3 §5 two-polar assertion has no proof there. Earlier versions acknowledge serious mistakes; published-text comparison remains pending |
| M. Razar, *Polynomial maps with constant Jacobian*, Israel J. Math. 32 (1979), 97–106 | Primary later bibliographies checked; original full text pending. Rational all-irreducible-fibres consumer is read with proof in Némethi–Sigray/Friedland | Do not label the original paper fully read or attribute an unchecked theorem number |
| R. Heitmann, *On the Jacobian conjecture*, J. Pure Appl. Algebra 64 (1990), 35–72; [10.1016/0022-4049(90)90005-3](https://doi.org/10.1016/0022-4049(90)90005-3); corrigendum 90 (1993), 199–200, [10.1016/0022-4049(93)90130-L](https://doi.org/10.1016/0022-4049(93)90130-L) | Primary later bibliographies and Crossref records checked; Crossref resolves the page range to 35–72; original and corrigendum full texts pending | No import from an uncorrected original statement |
| Lê Dũng Tráng and C. Weber, *Polynômes à fibres rationnelles et conjecture jacobienne à 2 variables*, C. R. Acad. Sci. Paris Sér. I Math. 320 (1995), 581–584 | Primary later bibliographies checked; original full text pending | The full proof actually read is the later rational/elliptic chain, not this original article |

The reviewed elliptic-one-polar argument proves every completed fibre integral;
its original affine fibres are nonempty irreducible opens. Thus it supplies the
classical all-fibres-connected premise. Its differential contradiction is an
alternative proof, not an established new elliptic exclusion. No checked
statement here directly absorbs the rational two-/three-polar source classes
without additional hypotheses. Their historical novelty remains unresolved.

### Resultants, integrality and differential operators

The [closed-image comparison](../research/autonomous-20260922/closed-image-literature-low/audit.md)
separates Stein's entire-function compact-open theorem from polynomial
base-adic closedness. Neither analytic convergence nor polynomial descent
is supplied by the accessible statement; the full Stein papers remain unread.
Friedland 2001, Theorem 1 and Corollary 2 (pp.105–106), assume polynomial
cokernel finiteness; the full-text comparison records its relation to JC2.

| Work and canonical reference | Read depth and relevant conclusion | Does not give |
|---|---|---|
| T. Sakkalis, *On relations between Jacobians and resultants of polynomials in two variables*, Bull. Austral. Math. Soc. 47(3) (1993), 473–481; [10.1017/S0004972700015306](https://doi.org/10.1017/S0004972700015306) | Primary §4, Lemma 2/Proposition 1, pp.479–480 and proofs read: bijectivity gives linear coordinate resultants with constant leading coefficients and polynomial inversion | Keller-to-bijective or W16 literal-ring integrality producer |
| J.-T. Yu, *Remarks on the Jacobian Conjecture*, J. Algebra 188(1) (1997), 90–96; [10.1006/jabr.1996.6816](https://doi.org/10.1006/jabr.1996.6816) | Publisher abstract/metadata only: coordinate-minimal-relation coefficients have no common zero; associated one-coordinate algebra is flat over the target ring | A unit leading coefficient, finiteness, or transfer to the cyclic chart; full theorem text remains unread |
| E. Formanek, *Two notes on the Jacobian Conjecture*, Arch. Math. 49 (1987), 286–291; [10.1007/BF01210711](https://doi.org/10.1007/BF01210711) | Bibliographic verification only; primary field-generation theorem/page still needs retrieval | No recalled field-generation statement is certified here; field generation alone would not imply literal integrality |
| K. Adjamagbo and A. van den Essen, *A resultant criterion and formula for the inversion of a polynomial map in two variables*, J. Pure Appl. Algebra 64(1) (1990), 1–6; [10.1016/0022-4049(90)90002-Y](https://doi.org/10.1016/0022-4049(90)90002-Y) | Publisher metadata/abstract; credited in Sakkalis's introduction | Exact criterion not freshly read; no unconditional inversion import |
| J. H. McKay and S. S.-S. Wang, *An inversion formula for two polynomials in two variables*, J. Pure Appl. Algebra 40 (1986), 245–257 | Bibliography checked in Sakkalis pp.473,481; original theorem text unread; unresolved DOI omitted | Historical resultant ancestry only |
| Y. Stein, *On linear differential operators related to the Jacobian conjecture*, J. Pure Appl. Algebra 57(2) (1989), 175–186; [10.1016/0022-4049(89)90114-X](https://doi.org/10.1016/0022-4049(89)90114-X) | Official metadata; theorem text inaccessible in this pass. Friedland 2001 discusses its Hamiltonian-cokernel ancestry | No polynomial surjectivity or target-ring-linear splitting certified from this unread text |
| Y. Stein, *Linear differential operators related to the Jacobian Conjecture have a closed image*, J. Analyse Math. 54 (1990), 237–245; [10.1007/BF02796150](https://doi.org/10.1007/BF02796150) | Publisher abstract: closed image on the Frechet algebra of entire functions for a plane Keller pair | Entire-function closedness is not polynomial surjectivity or a full-target-linear retraction; proof unread |
| A. van den Essen, *Eulerian operators and the Jacobian conjecture*, Proc. AMS 118(2) (1993), 373–378; [10.1090/S0002-9939-1993-1129883-3](https://doi.org/10.1090/S0002-9939-1993-1129883-3) | Author-uploaded primary pp.375–378, Proposition 3.1 and §4 read: generic translation gives the nice class; the quotient module has the specified operator torsion-freeness properties | Torsion-freeness does not imply zero quotient or supply the de Rham projection |
| J. Li, *A note on Poisson derivations*, Czechoslovak Math. J. 68(3) (2018), 657–660; [10.21136/CMJ.2017.0574-16](https://doi.org/10.21136/CMJ.2017.0574-16) | [Primary pp.659–660](https://dml.cz/bitstream/handle/10338.dmlcz/147359/CzechMathJ_68-2018-3_6.pdf), Theorem 2.1–Proposition 2.3 and proofs read: symplectic Poisson derivations are Hamiltonian; the plane slice/local-nilpotence implication is equivalent to JC2 | A slice does not establish local nilpotence or completeness; use the ordinary symplectic polynomial carrier |
| Friedland 2001, expanded comparison to the existing entry | Primary Theorem 1/Corollary 2, pp.105–106: no critical points and finite generation of the Hamiltonian cokernel over C[f] give trivial monodromy; irreducibility of every fibre then gives a coordinate | Neither module finiteness nor linearity over the full two-coordinate target ring is automatic |

### Surfaces, collisions and topology at infinity

| Work and canonical reference | Read depth and relevant conclusion | Does not give |
|---|---|---|
| A. Dubouloz and K. Palka, *The Jacobian Conjecture fails for pseudo-planes*, Adv. Math. 339 (2018), 248–284; [10.1016/j.aim.2018.09.020](https://doi.org/10.1016/j.aim.2018.09.020) | [arXiv:1701.01425v2](https://arxiv.org/pdf/1701.01425v2), equation(1.1), Theorems A–C/Corollary1.2, pp.2–3, and Lemma2.16, p.9 read. Nonproper etale self-maps lift to the covers x^r y=z^k−1 | Self-maps of these surfaces are not maps from the surface to A2 |
| A. Valette and G. Valette, *On the geometry of polynomial mappings at infinity*, Ann. Inst. Fourier 64(5) (2014), 2147–2163; [10.5802/aif.2907](https://doi.org/10.5802/aif.2907) | [Published Theorem3.2](https://www.numdam.org/item/10.5802/aif.2907.pdf), p.2159 and principal proof steps read: nonproperness is detected by H2 and intersection homology of the constructed N_F | No homology-vanishing producer; an arbitrary normalizer or filling is not N_F |
| Z. Jelonek, *A note on the Jacobian Conjecture*, Colloq. Math. 170 (2022), 85–90; [10.4064/cm8671-12-2021](https://doi.org/10.4064/cm8671-12-2021) | Explicit [arXiv:2011.03472v3](https://arxiv.org/pdf/2011.03472v3), Theorems1.1–1.2 and plane proof read. Smooth nonproperness set implies surjectivity; a plane nonproperness curve cannot be without self-intersections | Does not exclude the nodal C profile. Published full text unread. The [v6 withdrawal notice](https://arxiv.org/abs/2011.03472) declares v4/v5 incorrect and v1–v3 correct: never import the latest abstract's disconnectedness claim |
| S. Nollet and F. Xavier, *Holomorphic injectivity and the Hopf map*, Geom. Funct. Anal. 14 (2004), 1339–1351; [10.1007/s00039-004-0494-3](https://doi.org/10.1007/s00039-004-0494-3) | [arXiv:math/0501196v1](https://arxiv.org/pdf/math/0501196v1), Theorem1.1/Corollaries1.2–1.3 read: connected rational inverse images of every target line meeting the image characterize injectivity for the stated etale map | Generic-line information alone, or an arbitrary single source line, does not meet the quantifier |
| V. Shpilrain and J.-T. Yu, *Polynomial retracts and the Jacobian conjecture*, Trans. AMS 352(1) (2000), 477–484; [10.1090/S0002-9947-99-02251-5](https://doi.org/10.1090/S0002-9947-99-02251-5) | [Published author-hosted PDF](https://shpilrain.ccny.cuny.edu/retracts.pdf), Theorem1.3 and Corollaries1.5/1.7, pp.478–479 read: a Keller component generating a retract, or a fixed nonconstant polynomial, gives inversion | The published formulation corrects the stronger preprint Conjecture R; nowhere-zero gradient alone does not force a retract. Electronic publication was 1999; DOI metadata resolved through Crossref |
| V. Shpilrain and J.-T. Yu, *Test polynomials, retracts, and the Jacobian conjecture*, Contemp. Math. 369 (2005), 253–259 | [arXiv:math/0405179v1](https://arxiv.org/pdf/math/0405179v1), Theorems1–2/Corollary and relevant proofs read: test polynomials are outside every proper retract; the stated injective polynomial-endomorphism witness gives inversion | A rational inverse or collision coboundary is not that polynomial witness |

The F carrier is exactly the Dubouloz–Palka cover with k=r=2:
`x=P, z=1+27v/2, y=729W/4` transforms its equation into `x^2 y=z^2−1`.
The required bracket-one map to A2 is still absent. This exact identification
is a useful control and precludes novelty claims for the surface itself.

### Current papers already used by the programme

| Work and pinned source | Read depth and relevant conclusion | Does not give |
|---|---|---|
| A. Borisov, O. Gabber and A. Vasiu, *On endomorphisms of affine spaces and the Jacobian problem*, [arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1), 4 September 2026 | Primary Theorem11.2(p.52), Theorem16.8(p.72), Proposition16.15(p.78) and characteristic qualifications read. The surface theorem requires a connected normal affine surface containing A2 as an open subset with irreducible complement. Image stabilization applies under the stated quasi-finite or dimension/finite-missed-set hypotheses | Stabilization is not inversion. The live v1 is 175 pages, labeled Version356; the older local dossier's 176-page/hash/cache claims are not silently reassigned to it |
| W. Zhang, *Keller maps and holonomic D-modules*, [arXiv:2609.10180v1](https://arxiv.org/html/2609.10180v1), 9 September 2026 | Primary Theorems1.1–1.3, Proposition2.3/Remark2.4/Example2.6 read. Arbitrary-extension uniqueness is characteristic p; Theorem1.3's holonomicity/finite-length conclusion is characteristic-free | Functorial extension uniqueness differs from arbitrary uniqueness in characteristic zero; finite length does not imply simplicity or polynomial inversion |

Both current records had v1 only at this audit. Existing BGV dossiers and
scoped reviews retain their own frozen provenance; this entry does not
certify their entire arguments or correct their hashes retrospectively.


### Relative logarithmic duality inputs (22 September 2026)

The all-genus logarithmic-module author and fresh reviewer read the following
primary Stacks statements/proofs at the exact scope recorded in
`unrestricted-producer-next/proof.md` and its review. These are standard
geometric inputs, not new Keller-source theorems.

| Primary source | Imported interface | Remaining adapter |
|---|---|---|
| [Stacks 53.4, Lemmas 53.4.2--53.4.3](https://stacks.math.columbia.edu/tag/0E31) | Duality for the dualizing module of a proper Cohen--Macaulay curve; no global invertibility is assumed | Reduced connected source fibres and marked smooth points must be established |
| [Stacks 30.22.1](https://stacks.math.columbia.edu/tag/07VK) | Proper cohomology/base change for the coherent base-flat sheaf | Constant fibre dimensions and the local PID argument produce the stated free module |
| [Stacks 48.28.5](https://stacks.math.columbia.edu/tag/0E2X) | Open-local relative-duality construction | The retained smooth family and wedge with actual du identify coefficients in the original plane |


### Regular Gauss--Manin subconnection input (22 September 2026)

**DELIGNE-REGULAR-GAUSS-MANIN.** Pierre Deligne, *Equations différentielles
à points singuliers réguliers*, LNM 163 (1970),
[author-hosted scan](https://publications.ias.edu/sites/default/files/Number9.pdf),
with the [April 1971 erratum](https://publications.ias.edu/sites/default/files/Erratum%20to%20SLN%20163.pdf).
The finite-connection consumer author and independent reviewer checked
II.6.13 (p.106), II.7.9 and proof through II.7.10 (pp.118--120), II.5.9
(p.97), adjacent setup and the full erratum. These supply generic relative
de Rham comparison, regularity for the stated smooth nonproper morphisms,
and full faithfulness for regular algebraic connections. The erratum does
not withdraw these conclusions. This is a scoped primary import, not a
reproof of Deligne's dependency closure.

The [reviewed source adapter](../research/autonomous-20260922/finite-connection-consumer-low/review-astra/review.md)
identifies the actual generic Hamiltonian cokernel with curve de Rham H1.
A finite stable submodule then inherits regularity at infinity. The import
does not make the whole source cokernel finite or torsion-free; the adjoint
orbit's finite-generation producer remains open.


### Strategy-round sources added to the local library (24 September 2026)

| Work | Verified reference and local copy | Read depth and use | Does not give |
|---|---|---|---|
| W. D. Neumann and P. Norbury, *Vanishing Cycles and Monodromy of Complex Polynomials*, Duke Math. J. 101(3) (2000), 487--497, [10.1215/S0012-7094-00-10134-2](https://doi.org/10.1215/S0012-7094-00-10134-2); [author-hosted preprint](https://www.math.columbia.edu/department/neumann/preprints/monodromy3.pdf), arXiv:math/9805093; local `literature/neumann-norbury-2000-monodromy.pdf` | First three pages were read from the local paper for the strategy round; the result is retained as a monodromy reference | No new JC2 source-admission or covering theorem is imported by this bibliographic addition |
| M. Schütt and T. Shioda, *Elliptic Surfaces*, arXiv:0907.0298v3; local `literature/schutt-shioda-elliptic-surfaces-0907.0298v3.pdf` | Existing statement-level read depth and scope remain in the table above; this versioned local copy was used in the strategy round | The survey alone does not supply a Keller-source adapter or a new JC2 conclusion |

The PDFs were copied from the strategy-round packet into `literature/` without
modification. SHA-256: Neumann--Norbury `2899e2545c11931eefa97cf102d0725dff318f7ef90890b16773860422571533`;
Schütt--Shioda `eeac47d53b52e96a1d2457a131dcce474332dd6b226e4dcd944575e995aa44b1`.

### Breakthrough-strategy source registered 4 October 2026

| Work | Verified reference and read depth | Does not give |
|---|---|---|
| I. P. Shestakov and U. U. Umirbaev, *Poisson brackets and two-generated subalgebras of rings of polynomials*, J. Amer. Math. Soc. 17 (2004), no. 1, 181–196, [10.1090/S0894-0347-03-00438-7](https://doi.org/10.1090/S0894-0347-03-00438-7) | Bibliographic data cross-checked against AMS; introduction, Section 4 Theorem 3 and degree estimate, Corollary 10, and the explicit examples were read from the author-uploaded text for the 2026-10-04 breakthrough-methods note | The three-variable degree estimate is not a plane-source membership theorem and supplies no JC2 adapter by analogy |

### Degree-bounded deformation and tame limits (4 October 2026)

- D. J. Anick, *Limits of tame automorphisms of k[x1,...,xN]*, Journal of Algebra 82(2) (1983), 459-468, [DOI](https://doi.org/10.1016/0021-8693(83)90160-6). Primary journal abstract, opening topology/Theorem 1 and conclusion read from the author-text copy. Tame density is in the spatial formal topology, not a uniform source/inverse-degree bound. The separate parameter-jet adapter is written in the order-four packet; no complete reconstruction of Anick's proof is claimed.
- Additional selective read of the already registered Borisov--Gabber--Vasiu arXiv:2609.05746v1: Section 26, Proposition 26.1, Remark 26.2, Lemma 26.3, Proposition 26.7(1), Corollary 26.9, Lemma 26.10 and Theorem 26.17. Printed pp.119 and 123 inspected as page images. Scaling/connectedness, closed degree strata and the explicit monomial infinitesimal obstruction must not be rediscovered as a general JC2 theorem. The order-four packet does not claim historical priority for its coefficient extension.

### Moving-cover transport and height-scope check (4 October 2026)

Primary Stacks HTML for Section 53.12 (tag 0C1B) and Lemma 53.12.4 (tag 0C1F) was read for the tame differential/Riemann-Hurwitz calculation used in the moving-cover-transport proof. The finite-etale affine-line consequence is reconstructed there; no new Keller theorem is imported from it.

T. Shioda, *Mordell-Weil lattices for higher genus fibration*, Proc. Japan Acad. Ser. A 68 (1992), 247-250, [DOI](https://doi.org/10.3792/pjaa.68.247). Author-uploaded primary text: introduction (rational-point and trivial-trace hypotheses), height construction and Theorem 2.4 read selectively; not a full reconstruction of every statement. The attempted direct PDF fetch did not succeed in this pass. The existing integral multisection normalization is retained, not replaced by an assumed rational point. No independent upper budget follows merely by citing the pairing.

## OpenAI math intake, 2026-10-07

The [source and method audit](openai-math-methods-20261007.md) pins the local
clone to `adc7f1241b42e322a6451854ab7e4b4c146bf78a` and separates read statements,
reconstructed mechanisms, formalization catalogue scope and actual JC2 adapters.
The six primary PDF records are in `literature-manifest.yaml`; the statement
interfaces are `OPENAI039-ROW-INTERPOLATION`, `OPENAI049-RIGIDITY-INTERFACE`,
`OPENAI048-FREE-TANGENT-CLAIM`, `OPENAI047-CANCELLATION-SCOPE` and
`OPENAI019-EXTERIOR-SHEET-SCOPE` in `literature-statements.yaml`.

Family 049 supplied a concrete two-grading experiment, family 039 supplied
constructive interpolation, and 048/047 supplied extension/stabilization warnings.
The two executed transfer screens have pinned independent reviews in the proof
graph. No classical JC2 result was found; no external whole theorem is accepted
merely from the catalogue or a neighboring Lean formalization.

## Full OpenAI proof-content intake, 7 October 2026

The [full corpus report](openai-math-corpus-mining-20261007.md) replaces title-led
selection with matches from all manuscript, formalization and released summary
content against current and declared archived JC2 evidence. The
[ingredient note](openai-math-ingredients-20261007.md) supplies independently
reconstructed rational-system multiplicity (Moura/Bostan--Dumas mechanism),
weighted transverse multiplicity versus Bezout, shared-packet determinant
orders, global formal section counts, and a project Hermite extension of
Nagata row interpolation. Exact primary locations and hypotheses are in that
note and the statement ledger; review and source hashes are in its packet.
These tools need the specified actual source adapters; no headline theorem or
new Keller exclusion is imported. Further content matches retain source-only
status until reconstruction.

Additional proof-context reads are the ordinary-double-point lifting lemma,
bounded-klt-complement adapted presentations, log-concave sampling tensor
divergence, fourfold termination normalization/conductor relations, elliptic
squares differential multiplicity, elliptic two-converse Fourier intersections,
and entropy/simplex transport energy. The corpus report links exact pinned
primary sections and states each missing hypothesis. Their source-only status
does not accept the headline theorems.

## Actual-source degree budget checkpoint, 7 October 2026

[The reviewed norm-budget packet](../research/experiments/source-first/nonproper-degree-field-budget-20261007/result.md)
combines full normalization norm divisors and Chau 2004 Theorem 1 to give
`mu<=d-1-r*tau*ceil(3/tau)`, in particular `mu<=d-4`. The polynomial parameter
may cover its image more than once; the proof divides its projective degree
by the actual field degree. The local primary PDF and exact candidate are
hashed in the packet; independent reconstruction is in its `review.md`.
No claim of novelty or of full JC2 closure is made. This argument does not
consume the separate pending global Euler-characteristic calculation.

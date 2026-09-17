# Full literature audit for the plane JC2 / B16 / formalization programme

**Audit date:** 15 September 2026.  **Scope:** the mathematics currently used
or contemplated on `itpplasma/jc2` and the proof infrastructure implemented in
`itpplasma/jc2-formal`, with special attention to sources that are close enough
that they must be cited even when no theorem is literally imported.

This file supersedes `LITERATURE.md` **as the current audit**, but does not
delete it: the older file is a dated 12 September snapshot and is useful for
claim-history reconstruction.  This is a bibliography/provenance audit, not a
novelty certificate and not an independent mathematical review.

## 0. Scope correction after the 2026 dimension-three counterexample

The target of this repository is the **plane / two-dimensional Jacobian
conjecture**.  The unrestricted all-dimensional conjecture was refuted in
2026 in dimension three; the plane case remains open.  A self-contained
published/preprint account is S. Gao, *Counterexamples to the Jacobian
conjecture in dimensions greater than two*, arXiv:2608.00222.  Independent
Lean verifications of the explicit three-dimensional example also exist.
None of those results resolves, weakens, or replaces the present plane target.
Repository prose should therefore say “plane Jacobian conjecture”, “JC2”, or
“two-dimensional Jacobian conjecture” whenever ambiguity is possible.

## 1. Foundational plane-Jacobian and approximate-root literature

These are inherited background, not repository novelty.

1. O.-H. Keller, *Ganze Cremona-Transformationen*, Monatsh. Math. Phys. 47
   (1939), 299–306.  Historical source of the Jacobian problem.
2. H. Bass, E. H. Connell, D. Wright, *The Jacobian conjecture*, Bull. Amer.
   Math. Soc. 7 (1982), 287–330.  Classical reductions and survey.
3. S. S. Abhyankar and T.-T. Moh, *Newton-Puiseux expansion and generalized
   Tschirnhausen transformation I, II*, J. Reine Angew. Math. 260 (1973),
   47–83, and 261 (1973), 29–54.
4. S. S. Abhyankar and T.-T. Moh, *Embeddings of the line in the plane*,
   J. Reine Angew. Math. 276 (1975), 148–166.
5. T.-T. Moh, *On approximate roots of a polynomial*, J. Reine Angew. Math.
   278/279 (1975), 301–306, DOI 10.1515/crll.1975.278-279.301.  (Corrected
   17 September 2026: this entry previously read "311/312 (1979/80), 540–550",
   which does not resolve.  See `docs/literature.md`.)  Companion papers:
   *On the concept of approximate roots for algebra*, J. Algebra 65 (1980)
   347–360, DOI 10.1016/0021-8693(80)90224-0; *On two fundamental theorems for
   the concept of approximate roots*, J. Math. Soc. Japan 34 (1982) 637–652,
   DOI 10.2969/jmsj/03440637.
6. P. Russell, *Good and bad field generators*, J. Math. Kyoto Univ. 17
   (1977), 319–331; and related approximate-root work.
7. T.-T. Moh, *On the Jacobian conjecture and the configurations of roots*,
   J. Reine Angew. Math. 340 (1983), with the companion root-configuration
   development below.
8. J. Biggers, T.-T. Moh, M. Fried, *On the Jacobian conjecture and
   configurations of roots*, J. Reine Angew. Math. 340 (1983), 140–213.
9. S. S. Abhyankar, M. van der Put, W. Heinzer, A. Sathaye, *Some remarks on
   the Jacobian question*, Proc. Indian Acad. Sci. Math. Sci. 104 (1994),
   515–542, DOI 10.1007/BF02867118.  Especially relevant to the repository’s
   Newton–Puiseux, Taylor-resultant, characteristic-pair, and expansion
   arguments.
10. H. Appelgate, H. Onishi, *The Jacobian conjecture in two variables*,
    J. Pure Appl. Algebra 37 (1985), 215–227,
    DOI 10.1016/0022-4049(85)90099-4.
11. R. Heitmann, *On the Jacobian conjecture*, J. Pure Appl. Algebra 64
    (1990), 35–72, DOI 10.1016/0022-4049(90)90005-3.  Contains the classical
    `gcd(deg f,deg g) >= 16` lower bound and an exact-differential
    reformulation on the generic curve.
12. J. Lang, *Newton polygons of Jacobian pairs*,
    J. Pure Appl. Algebra 72 (1991), 39–51,
    DOI 10.1016/0022-4049(91)90128-O.  (Corrected 17 September 2026: this
    entry previously named Cheng–Wang; Crossref resolves the DOI to Lang.
    See `docs/literature.md`.)  Directly adjacent to the repository’s
    weighted-face / signed-strip / Newton-edge language.

## 2. Newton polygons, boundary charts, valuations at infinity

This is the closest historical cluster to the current R1–R3/H6 atlas.

13. M. Oka, *On the boundary obstructions to the Jacobian problem*, Kodai
    Math. J. 6 (1983), 419–433, DOI 10.2996/kmj/1138036806.  Weighted
    homogeneous rational functions and boundary obstructions are a clear
    precursor to face-by-face pole arguments.
14. S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*, Math.
    USSR-Izv. 29 (1987), 587–596 (Russian original 1986).  Excludes generic
    multiplicity 2 or 3 Keller maps.
15. A. V. Domrina and S. Yu. Orevkov, *On four-sheeted polynomial mappings
    of C^2. I. The case of an irreducible ramification curve*, Math. Notes
    64 (1998), 732–744, DOI 10.1007/BF02313031.
16. A. V. Domrina, *On four-sheeted polynomial mappings of C^2. II. The
    general case*, Izv. Math. 64 (2000), 1–33.  Low-sheet boundary geometry
    is not consumed directly here but is important context for any
    “finite contact/boundary” novelty claim.
17. H. Żołądek, *An application of Newton–Puiseux charts to the Jacobian
    problem*, Topology 47 (2008), 431–469,
    DOI 10.1016/j.top.2008.04.001.  **Mandatory close comparison:** its
    multivalued Newton–Puiseux charts near divisors at infinity and resulting
    simplified Jacobian equations are very close in spirit to the present
    adapted birational/cyclic H6 chart and pole/valuation arguments.
18. A. Borisov, *Frameworks for Two-Dimensional Keller Maps*, Electron. J.
    Combin. 27 (2020), P3.54, DOI 10.37236/9210.  Compactification/Picard
    combinatorics, Belyi-type constraints and boundary configurations form a
    distinct but nearby global approach.
19. J. A. Guccione, J. J. Guccione, C. Valqui, *The lower side of the Newton
    polygon of hypothetical counterexamples to the plane Jacobian
    conjecture*, Quaestiones Math. (accepted/in press, 2026),
    DOI 10.2989/16073606.2026.2701437; preprint arXiv:1605.09430.  Must be
    checked against every claimed new corner restriction.
20. L. Makar-Limanov, *On the shape of a counterexample to the
    two-dimensional Jacobian conjecture*, Serdica Math. J. 51 (2025),
    299–314, DOI 10.55630/serdica.2025.51.299-314.
21. L. Makar-Limanov, L. Trakhtenberg, *Properties of a Jacobian mate*, São
    Paulo J. Math. Sci. 20 (2026), article 16,
    DOI 10.1007/s40863-025-00520-4.  Current constraints on possible mates
    should be cited wherever the paper uses “mate” rigidity or integrality.

## 3. GGV standard pairs, B=16, canonical systems and ODE reductions

These are load-bearing external sources and must be distinguished from
repository author proofs.

22. J. A. Guccione, J. J. Guccione, C. Valqui, *On the shape of possible
    counterexamples to the Jacobian Conjecture*, J. Algebra 471 (2017),
    13–74, DOI 10.1016/j.jalgebra.2016.08.039; arXiv:1401.1784v3.
    This is the principal source for standard pairs, corner restrictions,
    `B=16 or B>20`, and the GGV results quoted in R2/R6.
23. J. A. Guccione, J. J. Guccione, C. Valqui, *A differential equation for
    polynomials related to the Jacobian conjecture*, arXiv:1310.8249v3 / Pro
    Mathematica 27 (2013), 83–98.  Direct source for the B16 scalar ODE
    system; the repository uses its own audited **corrected** initial
    conditions and must not silently import the printed inconsistent one.
24. J. A. Guccione, J. J. Guccione, C. Valqui, *A system of polynomial
    equations related to the Jacobian Conjecture*, arXiv:1406.0886
    (current v3, 2024).  The exact equivalence/finiteness framework is
    inherited; later residual presentations here are refinements, not a new
    invention of “polynomializing JC”.
25. J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, 2022
    degree-frontier work, arXiv:2204.14178.  It supplies the degree-125
    frontier used in the B16 story; finite B16-family exclusions covered by
    this paper are prior art.
26. C. Valqui, M. Solórzano, *The Gröbner basis of a polynomial system
    related to the Jacobian conjecture*, Pro Mathematica 28 (2014), 25–40;
    arXiv:1409.6390.  **Previously missing and mandatory comparison:** it
    computes a related Gröbner basis using a recursive Catalan formula.
    This is close to the present Catalan/rational-Catalan fingerprints and
    residual Gröbner experiments, although the current ideal is not thereby
    identified with their system.
27. C. Valqui, V. Ramírez, *The Gröbner basis and solution set of a
    polynomial system related to the Jacobian conjecture*, Pro Mathematica
    33(65) (2025), 50–66, DOI 10.18800/promathematica.202401.003;
    arXiv:2506.05697.  Complete solution of a special related system; no
    all-degree B16 conclusion follows from it.
28. Y. Stein, *The Jacobian problem as a system of ordinary differential
    equations*, Israel J. Math. 89 (1995), 301–319.  Direct prior context
    for coefficient ODE/triangular-recursion approaches.

## 4. Magnus expansions and fractional-power/root-projection methods

This cluster is the **closest literature to R4 and to `jc2-formal` module 1**.
Any publication of the finite root-projection / positive-part normal form must
cite it explicitly.

29. A. Magnus, *Volume-preserving transformations in several complex
    variables*, Proc. Amer. Math. Soc. 5 (1954), 256–266.  Original source
    of the homogeneous/fractional-power formula used in later JC work.
30. A. Magnus, *On polynomial solutions of a differential equation*, Math.
    Scand. 3 (1955), 255–260, DOI 10.7146/math.scand.a-10443.
31. Y. Nakai, K. Baba, *A generalization of Magnus’ theorem*, Osaka J. Math.
    14 (1977), 403–409, DOI 10.18910/8846.
32. W. E. Hurst, K. Lee, L. Li, G. D. Nasr, *On the two-dimensional
    Jacobian conjecture: Magnus’ formula revisited, I*, arXiv:2201.06613
    (later Rocky Mountain J. Math.).  Proves a generalized Magnus formula.
33. J. Glidewell, W. E. Hurst, K. Lee, L. Li, *... Magnus’ formula revisited,
    II*, arXiv:2205.12792.  Introduces the remainder-vanishing conjecture.
34. J. Glidewell, W. E. Hurst, K. Lee, L. Li, *... Magnus’ formula revisited,
    III*, Contemporary Mathematics 791 (2024), DOI 10.1090/conm/791/15869.
35. K. Lee, L. Li, *... Magnus’ formula revisited, IV*, arXiv:2408.01279.
    Particularly close to the present approach: approximates `G` by sums of
    `c_gamma F^((e-gamma)/d)` and studies inner polynomials/Newton regions.

**Comparison boundary.**  The repository’s exact finite marked Laurent
projection, endpoint matching, descent constraints, affine Laurent regrading,
and finite-prefix root uniqueness are more specialized than “Magnus formula”
alone.  No exact published theorem matching that *combined marked package* was
located in this audit.  That is only a negative search result, not a novelty
claim.

## 5. ODE, Wronskian and residue rigidity

36. H. Żołądek 2008, item 17 above, includes closely related rational
    Newton–Puiseux chart ODE restrictions; its Appendix/Lemma-level
    Wronskian arguments should be compared lemma by lemma with any paper ODE
    rigidity statement.
37. J. G. Alcázar, C. Hermoso, *Nonzero Constant Wronskians of Polynomials
    and Laurent Polynomials*, Amer. Math. Monthly 133 (2026), 250–267,
    DOI 10.1080/00029890.2025.2601468; preprint arXiv:2410.18867.
    **Mandatory close comparison:** classifies constant-Wronskian polynomial
    and Laurent-polynomial situations and explicitly links them with Euler
    differential equations.
38. PalomarArchive `dcposch--jc2-lean--e2c6525da39f`, `theorem-a/` (2026),
    a kernel-checked theorem that `A C' - nu A' C = c != 0` forces
    `deg A <= 1` in characteristic zero, plus a characteristic-p variant.
    Its challenge explicitly credits Żołądek and Alcázar–Hermoso for nearby
    cases.  This formal record is prior public work relative to any identical
    ODE lemma formalized here.

Formal Laurent residue facts used in the present project (residue of a
derivative is zero; change of parameter; residue-at-infinity calculus) are
classical.  The novelty question, if any, concerns how they are coupled to the
marked JC chart, not the residue identities themselves.

## 6. Generative polynomials, centralizers and composition strata

These are directly relevant to current H10 R8 work.

39. I. Arzhantsev, A. Petravchuk, *Closed and Irreducible Polynomials in
    Several Variables*, arXiv:math/0608157.  Defines/uses generative
    polynomials and the representation `f=F(h)` with a closed primitive
    polynomial `h`; uniqueness up to affine change is load-bearing for the
    H10 composite-stratum parameter count.
40. I. Arzhantsev, A. Petravchuk, *Closed polynomials and saturated
    subalgebras of polynomial algebras*, Ukrainian Math. J. (2007/08),
    DOI 10.1007/s11253-008-0037-4.
41. D. I. Efimov, A. P. Petravchuk, M. S. Sydorov, *Centralizers of
    Jacobian derivations*, Algebra Discrete Math. 36 (2023), 22–31;
    arXiv:2311.04866.  The kernel of `D_f` is `K[p]` for a generative
    polynomial `p`; this is very close to the exact centralizer language
    used in H10 and should be cited even where the proof consumes [39].

**Boundary:** the repository’s exact H5 marked composition-degree divisibility,
full support inheritance, kernel dimensions after gauge, and codimension/pivot
cover formulas are project-specific consequences of the marked support plus
these classical centralizer/generative inputs; no exact all-in-one published
match was located.

## 7. Key polynomials, valuations and contact/ramification mechanisms

The repository’s “key polynomial” and valuation language belongs to a large
pre-existing valuation theory.  Unless a theorem is genuinely imported, these
references are **conceptual provenance / inspiration**, not hidden premises.

42. S. Mac Lane, *A construction for absolute values in polynomial rings*,
    Trans. Amer. Math. Soc. 40 (1936), 363–395,
    DOI 10.2307/1989629.
43. M. Vaquié, *Extension d’une valuation*, Trans. Amer. Math. Soc. 359
    (2007), 3439–3481, DOI 10.1090/S0002-9947-07-04184-0.
44. M. Vaquié, *Famille admissible de valuations et défaut d’une extension*,
    J. Algebra 311 (2007), 859–876,
    DOI 10.1016/j.jalgebra.2007.02.038.
45. F. J. Herrera Govantes, M. A. Olalla Acosta, M. Spivakovsky,
    *Valuations in algebraic field extensions*, J. Algebra 312 (2007),
    1033–1074, DOI 10.1016/j.jalgebra.2007.02.022.
46. W. Mahboub, *Key polynomials*, J. Pure Appl. Algebra 217 (2013),
    989–1006, DOI 10.1016/j.jpaa.2012.09.023.
47. C. Favre, M. Jonsson, *The Valuative Tree*, LNM 1853, Springer 2004,
    DOI 10.1007/b100262.  Important broad context for divisorial valuations
    and two-dimensional valuation geometry.

The current H9 contact termination, source-contact catalogue, cyclic-cover
valuation estimates and rational-factorization exclusion are not consequences
of Mac Lane/Vaquié theory as cited here; they use actual JC bracket/source
identities.  But paper language should not suggest that “key polynomial” or
valuation-chain methods originated in this project.

## 8. Residual ideals: complete intersections, Hilbert series, apolarity,
##    Frobenius pairings, Fitting support and maximal-rank multiplication

This cluster is directly relevant to the current shortest B16 route.

48. D. Eisenbud, *Commutative Algebra with a View Toward Algebraic
    Geometry*, GTM 150, Springer 1995, DOI 10.1007/978-1-4612-5350-1.
    Standard source for regular sequences, Koszul complexes, free
    resolutions, determinantal/Fitting arguments, Hilbert functions and
    specialization principles.
49. W. Bruns, J. Herzog, *Cohen–Macaulay Rings*, Cambridge Studies in
    Advanced Mathematics, 1993/1998 revised edition.  Standard complete
    intersection/Gorenstein background.
50. D. G. Northcott, *Finite Free Resolutions*, Cambridge Tracts 71 (1976),
    especially Ch. 3 on Fitting/MacRae invariants and Chs. 4–7 on finite
    free resolutions and multiplicative structure.
51. Stacks Project, sections on Fitting ideals (e.g. Tag 0C3C and the
    algebraic precursor in More on Algebra).  A presentation’s minors define
    Fitting ideals and their localizations; this is standard, not project
    novelty.
52. R. Fröberg, *An inequality for Hilbert series of graded algebras*, Math.
    Scand. 56 (1985), 117–144, DOI 10.7146/math.scand.a-12092.  The current
    MR note correctly uses the lexicographic form as background and must not
    upgrade it to an unproved weighted coefficientwise theorem.
53. A. Iarrobino, V. Kanev, *Power Sums, Gorenstein Algebras, and
    Determinantal Loci*, LNM 1721, Springer 1999,
    DOI 10.1007/BFb0093426.  Classical source for Macaulay inverse systems,
    catalecticant/determinantal loci and Artinian Gorenstein methods.
54. J. Elias, M. E. Rossi, *The structure of the inverse system of
    Gorenstein k-algebras*, Adv. Math. 314 (2017), 306–327,
    DOI 10.1016/j.aim.2017.04.025.  Modern inverse-system context.
55. G. Scheja, U. Storch, *Differentielle Eigenschaften der Lokalisierungen
    analytischer Algebren*, Math. Ann. 197 (1972), 137–170.  Classical
    duality/residue context for finite complete-intersection algebras.
56. R. P. Stanley, *Weyl groups, the hard Lefschetz theorem, and the
    Sperner property*, SIAM J. Algebraic Discrete Methods 1 (1980),
    168–184, DOI 10.1137/0601021.
57. T. Harima, J. C. Migliore, U. Nagel, J. Watanabe, *The Weak and Strong
    Lefschetz properties for Artinian K-algebras*, J. Algebra 262 (2003),
    99–126, DOI 10.1016/S0021-8693(03)00038-3.
58. D. Armstrong, B. Rhoades, N. Williams, *Rational associahedra and
    noncrossing partitions*, Electron. J. Combin. 20 (2013), P54,
    DOI 10.37236/3432, and D. Armstrong, *Lattice Points and Rational
    q-Catalan Numbers*, Ann. Comb. (2026).  The quotient
    `[a+b choose a]_q/[a+b]_q` is standard rational q-Catalan territory;
    the project’s appearance of such a quotient in the **formal CI Hilbert
    product** is therefore a recognition/comparison, not a novelty claim.

**Important scope distinctions for B16.**

- “Regular sequence ⇒ Artinian complete intersection with Koszul Hilbert
  series” is textbook mathematics.
- “Finite free cover ⇒ perfect complementary monomial pairing” is a concrete
  Frobenius/Gorenstein realization of classical duality; the determinant-one
  formula for the project’s specific normal basis may still be a useful new
  explicit lemma, but the abstract phenomenon is not new.
- Macaulay inverse systems, Betti tables, Fitting support and multiplication
  matrices are classical tools.  The possible novelty is the **specific exact
  residual ideal `I_d/J_d`, its all-d presentation, and the structural theorem
  that would force its low-coordinate support to the origin**.
- Strong/weak Lefschetz literature concerns generic/degree-one multiplication
  in standard graded Artinian algebras.  It is suggestive for the project’s
  `MR_d`, but does **not** prove maximal rank for the canonical weighted
  residual rows.  The paper must not cite Lefschetz theory as a substitute
  for the missing canonical minors.

## 9. Formalization and machine-verification provenance

59. L. de Moura, S. Ullrich, *The Lean 4 Theorem Prover and Programming
    Language*, CADE 28 (2021), LNCS 12699, 625–635,
    DOI 10.1007/978-3-030-79876-5_37.
60. The mathlib Community, *The Lean Mathematical Library*, CPP 2020,
    367–381, DOI 10.1145/3372885.3373824.
61. Palomar Registry, public specification/about pages (2026).  Palomar’s
    Comparator separates statement and proof, replays exported proofs through
    Lean and the independent NanoDa kernel, and records formalization
    provenance.  Palomar explicitly does **not** certify novelty or fully
    guarantee informal/formal alignment.  This matches the governance policy
    of `jc2-formal` and should be cited in any Palomar-facing paper section.
62. `PalomarArchive/dcposch--jc2-lean--e2c6525da39f` (public archived 2026
    formalizations).  It contains the ODE rigidity theorem described in item
    38 and a vertex-gap formalization.  The old repository bibliography said
    this project was “not yet read”; this audit removes that stale statement.
63. Independent 2026 Lean verifications of the dimension-three
    Alpöge/Fable counterexample (e.g. Pablo Nogueira Grossi,
    DOI 10.5281/zenodo.21514514) are formal-methods context only; they concern
    `n>=3`, not the present plane theorem.

### Comparison with `jc2-formal` module 1

The following are **formal implementations of project lemmas**, not claims
that the underlying constructions were invented by Lean:

- rational cubic substitution and Jacobian chain rule — standard algebra;
- Laurent coefficients, reversal, residue at infinity — classical formal
  Laurent/power-series mathematics;
- fractional binomial root and finite-prefix power comparison — closest JC
  prior art is the Magnus / Magnus-revisited series (items 29–35);
- affine Laurent regrading and finite triangular root-prefix uniqueness —
  elementary/formal algebra packaging, with no exact published match located;
- root-projection carrier satisfying descent, degree, top-form and top-row
  constraints — project-specific assembly; compare Magnus IV before making a
  novelty claim;
- `Challenge`/`Solution` separation and permitted-axiom reporting — formal
  verification methodology, not mathematical novelty.

## 10. Computational algebra provenance

64. J. Berthomieu, C. Eder, M. Safey El Din, *msolve: A Library for Solving
    Polynomial Systems*, ISSAC 2021; arXiv:2104.03572.  The project’s 64-bit
    indexing fork changes implementation capacity, not the underlying Gröbner
    algorithms.
65. G.-M. Greuel, G. Pfister, H. Schönemann, *SINGULAR — A computer algebra
    system for polynomial computations* (standard SINGULAR citation).
66. D. R. Grayson, M. E. Stillman, *Macaulay2, a software system for research
    in algebraic geometry*; and D. Eisenbud et al. (eds.), *Computations in
    Algebraic Geometry with Macaulay 2*, Springer 2001.
67. The FLINT team, *FLINT: Fast Library for Number Theory* (version pinned by
    the computational environment when used).  Exact number-field and modular
    arithmetic should cite the software actually used in final certificates.

All finite-field/modular experiments remain evidence/mining unless an exact
lifting/nonzero-minor theorem is supplied.  A software citation is not an
independent mathematical review.

## 11. Recent 2025–26 work and public-project watchlist

Peer-reviewed / primary-source items of immediate relevance:

- Guccione–Guccione–Valqui lower-side paper (item 19, 2026 in press).
- Makar-Limanov 2025 and Makar-Limanov–Trakhtenberg 2026 (items 20–21).
- Alcázar–Hermoso 2026 constant Wronskians (item 37).
- Ramírez–Valqui 2025 Gröbner solution-set paper (item 27).
- Shaska, *Graded Keller maps and the Jacobian Conjecture*, arXiv:2607.20210
  (2026 preprint).  It proves strong results for equivariant/graded Keller
  maps; it is adjacent to weighted-homogeneous reasoning but does not replace
  the ungraded plane problem.

Public, not automatically peer-reviewed, but worth monitoring for overlap:

- `Kakarottoooo/jacobian-2d-research`: exact `(72,108)`-frontier work.
- `SuperMindAI/Jacobian-Conjecture`: four bounded/conditional plane-Keller
  manuscripts (August 2026), explicitly not claiming a full plane solution.
- `PalomarArchive/dcposch--jc2-lean--e2c6525da39f`: formal ODE/vertex-gap
  results, already compared above.
- other public “formal JC2 solution” repositories must be treated as claims,
  not prior theorems, unless their exact statements and proofs are independently
  audited.  A compiling Lean file does not by itself establish relevance,
  novelty, or correspondence with the plane conjecture.

## 12. Technique-to-literature crosswalk

| Current project technique | Closest prior literature | Provenance classification |
|---|---|---|
| approximate roots / Tschirnhausen / root configurations | Abhyankar–Moh; Moh; Biggers–Moh–Fried | inherited |
| standard pairs, B=16 dichotomy, GGV corners | GGV 2017 | quoted-checked external input |
| Newton/signed-strip/corner faces | Lang; Oka; GGV; 2026 lower-side paper | inherited framework + project-specific sharpening |
| adapted/cyclic Newton–Puiseux chart | Żołądek 2008; Oka; valuation literature | very close prior mechanism; exact marked chart project-specific |
| fractional powers / positive parts / root projection | Magnus 1954/55; Magnus Revisited I–IV | very close prior mechanism; exact finite marked projection not matched |
| residue/ODE collapse | Magnus; Stein; Żołądek; Alcázar–Hermoso | close prior mechanism; JC-specific marked coupling may be new |
| key-polynomial / valuation continuation | Mac Lane; Vaquié; Spivakovsky school | terminology/framework inherited; project source identities specific |
| generative polynomial / centralizer | Arzhantsev–Petravchuk; Efimov et al. | inherited theorem, explicit H10 consequences project-specific |
| residual polynomial system | GGV system papers; Valqui–Solórzano; Ramírez–Valqui | inherited problem class; actual corrected all-d residual ideal project-specific |
| regular sequence / Koszul CI | Eisenbud; Bruns–Herzog | standard commutative algebra |
| Macaulay inverse system | Iarrobino–Kanev; Elias–Rossi | standard tool; computed family-specific structure project-specific |
| finite-free Frobenius pairing | CI/Gorenstein duality; Scheja–Storch | abstract phenomenon inherited; determinant-one basis formula explicit |
| Fitting support / minors | Northcott; Stacks | standard tool; exact residual presentation project-specific |
| Fröberg/truncated Hilbert fingerprint | Fröberg 1985 | prior framework; equality for canonical rows unproved uniformly |
| maximal-rank multiplication / Lefschetz analogy | Stanley; Harima–Migliore–Nagel–Watanabe | inspiration only; does not prove canonical weighted MR |
| rational q-Catalan factorization | rational q-Catalan literature | known polynomial family; occurrence in residual CI is project observation |
| Gröbner/CAS certificates | Buchberger tradition; SINGULAR/Macaulay2/msolve | standard algorithms; exact problem/certificates project-specific |
| Lean formalization / statement-proof separation | Lean 4; mathlib; Palomar | formal-method infrastructure |

## 13. Publication rule resulting from this audit

For every load-bearing theorem in the eventual paper, use one of the following
labels internally before publication:

- **INHERITED / QUOTED-CHECKED:** exact external theorem is a premise;
- **INDEPENDENT REPROOF OF KNOWN/NEARBY RESULT:** project proof may be new but
  theorem/mechanism has prior art;
- **PROJECT-SPECIFIC CONSEQUENCE OF STANDARD TOOLS:** e.g. explicit residual
  matrices, marked-support codimensions, determinant-one basis calculation;
- **CANDIDATE NEW MECHANISM — NEGATIVE SEARCH ONLY:** no exact match located;
- **OPEN:** no theorem exists yet.

Never turn “no exact match located” into “first/new in the literature” without
a targeted expert prior-art review.  The especially sensitive comparisons are
Żołądek 2008, Magnus Revisited I–IV, GGV/Valqui residual-system papers,
Arzhantsev–Petravchuk centralizers/generative polynomials, and the
MacLane–Vaquié valuation/key-polynomial tradition.

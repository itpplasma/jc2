# Prior-art audit: unrestricted front end, root trace, and finite Magnus packet

13 September 2026. Literature/provenance audit against the current `jc2/main`
frontier. This note is a **scoped prior-art comparison, not a historical novelty
certificate**. It does not change any proof status and does not claim JC2.

Current source theorem under audit:

- `unrestricted-minimal-source-front-end.md`
- `logarithmic-root-trace-primitive-elimination.md`
- `zero-endpoint-source-consequences.md`
- `integral-characteristic-magnus-contact.md`
- `finite-magnus-transverse-packet.md`
- `source-euler-finite-reconstruction-20260913.md`

The audit compares theorem statements and mechanisms visible in primary or
authoritative indexed sources. Old Abhyankar/Moh material is extensive and not
fully searchable; every positive novelty statement below must therefore remain
qualified until a human lemma-by-lemma audit of the original monographs/papers.

## 1. Executive verdict

The present programme is **not novel because it uses minimal pairs, rectangles,
approximate roots, Tschirnhausen normalization, two points at infinity, root
configurations, or Magnus expansions**. All of those are established literature.

The strongest defensible current claim is narrower:

> The 13 September repository appears to assemble the classical Newton/
> approximate-root reductions into a more literal source-chart interface, and
> then adds root-trace and finite source-covariant Magnus mechanisms for which
> no exact published statement was located in this audit.

In particular, the following should **not** be advertised as new:

1. existence of a rectangular Newton-polygon normalization for a hypothetical
   plane Keller counterexample;
2. the fact that the leading geometry has at most two points/factors at
   infinity and unequal multiplicities;
3. elementary source automorphisms reducing Newton-polygon size in the
   forbidden slope cases;
4. standard/minimal-pair reductions, complete-chain/corner restrictions, or
   approximate-root/Tschirnhausen machinery;
5. generalized Magnus expansions themselves, or the strategy of proving a
   remainder-vanishing statement to obtain JC2.

The potentially new material is therefore the **exact conjunction and downstream
interfaces**, especially:

- degree-sum-minimal counterexample -> literal marked source chart with complete
  degree accounting and no fixed tuple/generic-stratum assumption;
- simultaneous full source rectangles + aligned top coefficients + signed-strip
  + monic/depressed literal pullback + both marked source descent ideals;
- logarithmic-root-trace elimination of the full primitive saturated 2:3 system
  with moving/repeated roots retained;
- the actual-source residue theorem forcing `kappa0=0` and monomial zero
  endpoints uniformly in `gcd(p,q)`;
- the finite source-covariant Magnus packet, integral cover, exact transverse
  derivative detector, and finite multimode reconstruction/source-ideal
  formulation.

No exact match for these combined statements was located. That is a negative
search result, not a priority claim.

## 2. Abhyankar--Moh--Biggers/Fried: classical part of the current front end

Classical sources include:

- S. S. Abhyankar and T. T. Moh, *Newton-Puiseux expansion and generalized
  Tschirnhausen transformation I, II*, J. Reine Angew. Math. 260/261 (1973).
- S. S. Abhyankar, *Lectures on expansion techniques in algebraic geometry*,
  TIFR 57 (1977).
- T. T. Moh, *On the concept of approximate roots for algebra*, J. Algebra 65
  (1980).
- R. Biggers, T. T. Moh, M. Fried, *On the Jacobian conjecture and the
  configurations of roots*, J. Reine Angew. Math. 340 (1983), 140--213,
  DOI `10.1515/crll.1983.340.140`.
- S. S. Abhyankar et al., *Some remarks on the Jacobian question*, Proc. Indian
  Acad. Sci. Math. Sci. 104 (1994), 515--542.

These sources make approximate roots, generalized Tschirnhausen transforms,
Newton--Puiseux/root configurations, characteristic pairs, and degree-reduction
at infinity inherited technology. Biggers--Moh--Fried is especially close in
spirit to any argument phrased in terms of root clusters or characteristic
root configurations. The present root-trace proof must therefore be compared
at the level of its **specific residue identity and universal exclusion**, not
at the level of "using roots at infinity".

Abhyankar's two-characteristic-pairs theorem and its later expositions also
show that strong restrictions on characteristic data at infinity are classical.
The repository must not present the mere reduction to a two-line/finite-root
configuration as novel.

## 3. McKay--Wang and the two-points-at-infinity geometry

J. H. McKay and S. S. Wang,
*A Note on the Jacobian Condition and Two Points at Infinity*, Proc. AMS 111
(1991), 35--43, DOI `10.2307/2047856`, proves for a negative-slope Newton edge
of a Jacobian pair that the edge form has at most two distinct irreducible
factors, their relevant exponents are unequal, the slope has a restricted
integer/Egyptian-fraction form, and an elementary automorphism reduces the
Newton polygon. Their introduction explicitly notes overlapping earlier work
of Abhyankar, Makar-Limanov, Moh, and Appelgate--Onishi.

**Audit consequence.** The current front-end step producing two independent
linear eigenforms with positive unequal exponents should be regarded as very
close to classical two-points-at-infinity structure. Its exact derivation from
the repository's positive-weight Hamiltonian eigenform is useful internally,
but historical novelty should not be claimed without proving that its precise
hypotheses/conclusion are strictly stronger than McKay--Wang/Abhyankar/Moh.

Likewise, the reciprocal-slope source shear used to lower both component
degrees is conceptually adjacent to the classical elementary degree-reduction
step. The repository contribution, if any, is the exact simultaneous degree
bookkeeping required by its global `deg(P)+deg(Q)` minimality, not the existence
of degree-reducing source automorphisms in general.

## 4. Rectangle normalization is already explicit recent literature

K. Lee and L. Li,
*On the two-dimensional Jacobian conjecture: Magnus' formula revisited, IV*,
arXiv:2408.01279 (2024), recalls as Theorem 3.2 a well-known result that a
nonbijective plane Jacobian pair can be sent by a polynomial automorphism to a
polynomial whose augmented Newton polygon lies in a rectangle with the
northeastern corner present. Their Corollary 3.3 gives a convenient variation
making the augmented Newton polygon exactly a rectangle. The paper attributes
this circle of results to older Newton-polygon literature, including Abhyankar
and Makar-Limanov.

The same paper recalls radial similarity of the augmented Newton polygons of a
Jacobian pair and formulates a rectangle-based Conjecture B equivalent, through
its stated reductions, to JC2.

**Audit consequence.** "Every minimal counterexample enters a rectangle" and
"both Newton polygons are radially similar" are prior art. The repository's
possible delta is the stronger **literal marked chart package** obtained after
rectangle normalization: common monomial top form in the chosen coordinates,
noncoprime alignment bookkeeping, signed-strip inequalities, monic/depressed
literal pullback, exact source character, and the two marked descent ideals.
That package should be compared as a conjunction; none of its classical
subcomponents should be claimed individually as new.

## 5. GGV standard/minimal pairs are not the same minimality used here

Guccione--Guccione--Valqui and related work develop standard `(m,n)` pairs,
minimal pairs, regular corners, admissible complete chains, and exact polynomial
systems for hypothetical JC2 counterexamples:

- J. A. Guccione, J. J. Guccione, C. Valqui,
  *On the shape of possible counterexamples to the Jacobian Conjecture*,
  J. Algebra 471 (2017), 13--74; preprint arXiv:1401.1784.
- J. A. Guccione, J. J. Guccione, C. Valqui,
  *The two-dimensional Jacobian conjecture and the lower side of the Newton
  polygon*, arXiv:1605.09430; journal version accepted/in press 2026.
- J. A. Guccione, J. J. Guccione, C. Valqui,
  *A system of polynomial equations related to the Jacobian Conjecture*,
  arXiv:1406.0886.

Their commonly used minimality parameter is the minimum possible
`gcd(deg P, deg Q)` among counterexamples, and the associated standard ratio
parameters `m,n` are taken coprime. The current repository instead chooses a
counterexample minimizing the **sum of the two ordinary degrees** and retains
possibly noncoprime exponents `p,q` in the primitive top form `H^p,H^q`.

This distinction is real but should not be overstated. If `d=gcd(p,q)`, the
reduced degree ratio is `(p/d):(q/d)`, so part of the apparent
"arbitrary gcd(p,q)" novelty is a choice to keep the primitive top carrier and
the common power separate rather than absorb `d` into the carrier. A novelty
claim must therefore concern what the repository proves **uniformly before
making that absorption** (notably its literal source ideals/endpoints), not the
bare fact that one can write noncoprime exponents.

The GGV literature already gives very strong lower-side/corner restrictions.
Any claim that the repository's signed-strip theorem is new requires a direct
lemma-level comparison with those lower-side results and with Lang's
`Jacobian pairs II` (1991), where an adjacent-edge slope criterion is equivalent
to JC2. This audit did not locate an exact published statement of the specific
inequalities `j-i <= p*(beta-alpha)` and `j-i <= q*(beta-alpha)` for the
simultaneously aligned literal pair together with the repository's marked
source ideals; however the surrounding Newton-boundary phenomenon is classical.

## 6. Makar-Limanov: minimal-counterexample Newton shape is prior art

L. Makar-Limanov,
*On the Newton polyhedron of a Jacobian pair*, Izvestiya Math. 85 (2021),
457--467, DOI `10.1070/IM9067`, explicitly introduces and describes the Newton
polytope associated with a "minimal" counterexample and derives sharper degree
information and a new proof of Abhyankar's two-characteristic-pairs case.
His later paper *On the shape of a counterexample to the two-dimensional
Jacobian conjecture*, Serdica Math. J. 51 (2025), 299--314,
DOI `10.55630/serdica.2025.51.299-314`, obtains further Newton-polygon/leading
form restrictions.

**Audit consequence.** The phrase "minimal-counterexample Newton shape" is
not novel. The current source front end should be sold, if it survives full
review, as an **explicit interface theorem feeding the later source/Magnus
machinery**, not as the first geometric classification of a minimal
counterexample.

## 7. Magnus I--IV: generalized Magnus and remainder vanishing are known

The recent series

- Hurst--Lee--Li--Nasr, *Magnus' formula revisited, I*, arXiv:2201.06613;
- Glidewell--Hurst--Lee--Li, *Magnus' formula revisited, II*, arXiv:2205.12792;
- subsequent III/IV papers, including Lee--Li IV, arXiv:2408.01279,

proves a generalized Magnus expansion and explicitly introduces a
**remainder vanishing conjecture** as a route to JC2. Paper IV develops inner
polynomials/principal polynomials and refined Newton constraints while retaining
the generalized expansion.

Therefore neither fractional-power Magnus expansion nor the slogan "prove the
remainder vanishes" is a repository novelty.

No exact match was located, however, for the current repository theorem that
starts from its literal source chart and constructs the **finite scalar-window
representative** with source covariance, retains the discarded completion as
`G_low`, passes to the integral packet `V=P*U_box`, proves a monic annihilator
of bounded degree, and then gives the explicit higher transverse-derivative
mode detector whose regularity is equivalent to fixed-field/original-plane
membership. The finite source Taylor reconstruction and multimode marked-ideal
emptiness formulation also did not appear in the Magnus I--IV statements
inspected here.

Safest wording:

> The finite source-covariant packet/detector is closely related to the modern
> generalized-Magnus/remainder-vanishing programme; no exact statement matching
> the repository's packet, integral cover, detector and marked source
> reconstruction was located in the scoped audit.

## 8. Logarithmic root-trace primitive elimination

The root-configuration literature makes the general language of moving roots,
clusters and characteristic data inherited. The present theorem should be
compared only at its exact endpoint:

- reconstruct the full primitive saturated 2:3 Laurent pair;
- allow moving and repeated roots rather than a squarefree frozen model;
- derive the antiderivative/Hensel-cluster trace identity whose Laurent residue
  forces cluster-center coincidence;
- conclude incompatibility with the primitive saturated reduction.

No exact published theorem or formula matching that complete statement was
located in Biggers--Moh--Fried, the modern GGV/Makar-Limanov statements found
by this search, or Magnus I--IV. Searchability of the 1983 root-configuration
paper is limited, so the status is **candidate novel mechanism, high prior-art
risk until human audit**, not established novelty.

The same caution applies to the actual-source residue theorem forcing
`kappa0=0` and both monomial zero endpoints. Residue/antiderivative methods at
infinity are classical broadly; the exact uniform source identity was not
located as a published statement in this search.

## 9. Claim-by-claim publication wording

| Current repository statement | Literature verdict | Safe wording |
|---|---|---|
| approximate roots / Tschirnhausen / root configurations | classical | inherited |
| rectangle normalization | classical / explicitly recalled in Magnus IV | inherited |
| two factors / two points at infinity / unequal exponents | classical McKay--Wang + earlier work | inherited or rederived |
| degree-lowering source shear in forbidden slope cases | classical phenomenon | rederived with current degree bookkeeping |
| standard/minimal pair framework | classical GGV | inherited neighboring framework |
| global degree-sum-minimal choice | elementary selection; exact use differs | project normalization, no strong novelty claim |
| simultaneous literal marked source chart, arbitrary retained gcd | no exact package found | candidate strengthening/synthesis |
| signed-strip + both marked descent ideals in that literal chart | close to classical lower-side theory; exact package not found | candidate strengthening, requires direct GGV/Lang audit |
| logarithmic root-trace exclusion of full primitive 2:3 system | no exact match located | candidate novel mechanism; high Moh/BMF audit priority |
| source residue forcing kappa0=0 + monomial endpoints | no exact match located | candidate novel scoped theorem |
| generalized Magnus expansion / remainder-vanishing strategy | known Magnus I--IV | inherited strategy |
| finite source-covariant Magnus packet + integral cover + transverse detector | no exact match located | candidate novel packet/interface |
| finite multimode source reconstruction / marked-ideal emptiness formulation | no exact match located | candidate novel formulation/interface |
| fixed `(72,108)` exclusions | known 2026 external work | not novel |

## 10. Concrete publication/audit consequence

The repository should **not** lead a future paper with "a new reduction of every
JC2 counterexample to a rectangle/two-points-at-infinity form". That would be
misleading relative to Abhyankar/Moh/McKay--Wang/Makar-Limanov and Magnus IV.

A defensible paper structure, if the mathematics survives review, is instead:

1. cite the classical rectangle/two-points-at-infinity/approximate-root
   reductions explicitly;
2. state the repository's front end as an exact compatibility/interface theorem
   whose value is that it lands in the **literal marked source chart required by
   the later packet**, with all transformations invertible and degree effects
   tracked;
3. isolate the genuinely new-looking theorem candidates as the root-trace
   elimination, source-residue endpoint theorem, finite packet/detector and
   multimode reconstruction;
4. compare each of those line by line with Biggers--Moh--Fried, GGV and Magnus
   before making a priority statement.

## 11. Sources checked in this audit

Primary/authoritative sources consulted on 13 September 2026 include:

- Biggers--Moh--Fried 1983, DOI `10.1515/crll.1983.340.140`.
- Appelgate--Onishi 1985, DOI `10.1016/0022-4049(85)90099-4`.
- McKay--Wang 1991, DOI `10.2307/2047856`.
- Abhyankar et al. 1994, DOI `10.1007/BF02867118`.
- Guccione--Guccione--Valqui, arXiv:1401.1784, arXiv:1406.0886,
  arXiv:1605.09430 and the accepted 2026 journal record.
- Makar-Limanov 2021, DOI `10.1070/IM9067`.
- Makar-Limanov 2025, DOI `10.55630/serdica.2025.51.299-314`.
- Hurst--Lee--Li--Nasr, arXiv:2201.06613.
- Glidewell--Hurst--Lee--Li, arXiv:2205.12792.
- Lee--Li, arXiv:2408.01279.

This is still not exhaustive of Abhyankar's Engineering Book, Moh's complete
1980--83 corpus, Heitmann, Lang, Nagata, Oka, and non-English/less-indexed
literature. Those are the mandatory next sources before historical novelty
language is used in a manuscript.

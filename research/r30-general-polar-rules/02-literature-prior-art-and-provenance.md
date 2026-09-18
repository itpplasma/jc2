# R30 literature prior-art and provenance audit

18 September 2026. This note records the closest literature found for the R30
polar-budget/shared-band programme and the read depth used in the repository.
It is a **prior-art boundary**, not a novelty certificate and not a proof
dependency. A negative search for an exact match is not evidence of novelty.

## 1. Closest global Jacobian/infinity literature

| Source | Verified record / read depth | Relation to R30 | Boundary |
|---|---|---|---|
| Lê Dũng Tráng--Weber 1994 | Kodai Math. J. 17(3), 374--381, DOI `10.2996/kmj/1138040028`; primary J-STAGE record checked | Explicit geometric approach to plane JC through polynomial fibres/infinity | Does not supply the R30 shared finite-degree band/Hermite compatibility argument |
| Cassou-Noguès--Dimca 1999 | Kodai Math. J. 22(1), 131--139, DOI `10.2996/kmj/1138043993`; primary J-STAGE PDF introduction/main-result description read | Global polar curves of smooth affine fibres; topology/Euler characteristic via polar invariants | Uses generic polar hyperplanes/sections; R30 uses a prescribed gradient-polar pair |
| Gwoździewicz--Płoski 2001 | Univ. Iagell. Acta Math. 39, 109--133; EMIS full text, abstract/introduction read | Global formulas for singularities at infinity, Milnor/irregularity budgets and critical values | No shared-band Hermite compatibility theorem |
| Gwoździewicz--Płoski 2002 | Rocky Mountain J. Math. 32(1), 139--148, DOI `10.1216/rmjm/1030539613`; primary full text, Theorem 4 read | For `deg_Y f=deg f=d`, coordinate iff Jacobian plus `deg Disc_Y f=d-1`; reformulates plane JC as a discriminant-degree condition | Very close in global philosophy, but no R30 branchwise shared-coefficient jet compatibility |
| Joe 2010 | Bull. Korean Math. Soc. 47(1), 211--219, DOI `10.4134/BKMS.2010.47.1.211`; official KCI/KoreaScience metadata and abstract only | Invertibility criterion for a Jacobian polynomial under an additional polar/intersection-dimension condition | Abstract-level provenance only; no equivalence with R30 is claimed |
| Artal Bartolo--Cassou-Noguès--Maugendre 2003 | Ann. Inst. Fourier 53(2), 399--428, DOI `10.5802/aif.1948`; primary Numdam/Centre Mersenne record and abstract read | Relates Newton polygon of discriminant union nonproperness locus to topology at infinity and derives JC consequences | No shared finite-band Hermite incompatibility result |
| McKay--Wang 1991 | Proc. AMS 111, 35 ff., DOI `10.2307/2047856`; inherited canonical provenance | JC under two-points-at-infinity hypotheses | Not the R30 all-passport mechanism |
| Moh 1983 | J. reine angew. Math. 340, 140--213, DOI `10.1515/crll.1983.340.140`; inherited canonical provenance | Root configurations and classical restrictions | Root-configuration machinery is prior art; novelty requires statement-level comparison |

## 2. Closest local polar / Newton-polar literature

| Source | Verified record / read depth | Relation to R30 | Boundary |
|---|---|---|---|
| Teissier 1977 | Invent. Math. 40(3), 267--292, DOI `10.1007/BF01425742`; author-hosted primary PDF introduction checked | Foundational polar invariants/intersection viewpoint | Local/generic singularity theory; not plane-JC closure or R30 global shared-band condition |
| Gwoździewicz--Płoski 2002, polar quotients | Kodai Math. J. 25, 43--53, DOI `10.2996/kmj/1106171074`; primary metadata verified | Polar quotients/contact orders of analytic plane curves | Local analytic polar theory, not simultaneous original-source polynomiality across infinity roots |
| García Barroso--Gwoździewicz 2010 | Ann. Inst. Fourier 60(2), 683--709, DOI `10.5802/aif.2536`; primary Centre Mersenne record read | Jacobian Newton polygons of plane branches; polar invariants and approximate roots | Generic/local branch setting; no direct Keller theorem imported |
| Gwoździewicz--Lenarcik--Płoski 2010 | Demonstratio Math. 43(2), 303--324, DOI `10.1515/dema-2010-0207`; primary PDF abstract/introduction checked | Intersection-theoretic polar invariants/contact orders | Background only; no R30 global compatibility theorem |

## 3. Closest JC intersection-number / approximate-root work

Guccione--Guccione--Horruitiner--Valqui, *The Jacobian Conjecture: Approximate
roots and intersection numbers*, arXiv:1708.09367v2, translates Xu-type
intersection-number restrictions into the Guccione--Guccione--Valqui
framework. It is a high-priority comparison before any publication-level
novelty statement about R30.

The existing canonical rows for Guccione--Guccione--Valqui, McKay--Wang, Moh,
Oka, Chau and Lang remain binding.

## 4. R30 novelty boundary

Established prior art includes polar/intersection methods for polynomial
fibres, critical/singularity geometry at infinity in plane JC,
polar/discriminant criteria for coordinate polynomials, and restrictions via
root configurations, Newton polygons, approximate roots and intersection
numbers.

The narrower R30 candidate mechanism is that local high-contact requirements
at several distinct repeated infinity roots are not independent because the
same finite-degree native coefficient polynomials must realize all of their
jets; hence the demanded jet vector must satisfy explicit
confluent-Vandermonde/Hermite compatibility equations.

No verbatim theorem of that exact shape was located in this audit. This is only
a negative search result. Until a statement-by-statement comparison with the
closest papers is complete, use "candidate project-specific combination" or
"open research hypothesis", never "new theorem" or "novel method".

No prior occurrence was located for the candidate formulas
`I_primary(r)=10r^2-6r-1` and `I_primary=M(D-k-1)-b`, but finite
computational agreement is not novelty evidence and both remain OPEN.

## 5. Provenance policy

- R30 sections 1--2 are repository derivations; external polar literature is
  context, not proof.
- Gwoździewicz--Płoski 2002 Theorem 4 is recorded in
  `docs/literature-statements.yaml` as a checked imported comparison.
- Joe 2010 remains abstract-level provenance until the full article is read.
- No theorem from the polar literature is a hidden implication in the current
  R30 proof graph.
- Before publication-level novelty wording, read Lê--Weber 1994, Joe 2010,
  Gwoździewicz--Płoski 2002, Artal Bartolo--Cassou-Noguès--Maugendre 2003,
  and Guccione et al. 2017 statement-by-statement against the final theorem.

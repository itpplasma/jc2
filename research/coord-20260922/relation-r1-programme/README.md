# How the coord-20260922 generation rounds relate to the 21 September R1 programme

Coordinator note, 23 September 2026, base 1872505e. STRATEGY/CROSSWALK, not a
theorem. T/ = research/unblock-round-20260920/torsion/, W/ = T/workers-20260921/,
R/ = research/coord-20260922/.

## 1. The same problem under three names

| coord-20260922 name | 21 September name | where |
|---|---|---|
| Gen_P, tube-frame generation, (E), G-Gen, U_rho | CLEAN-CHAIN, (BAD) existential tube generation | W/R1-nofold, W/R1-clean-chain |
| node-term problem NA_rho (Theorem R(iii)) | dirty bases, far-arm residual | W/R1-straight-arm |
| C/284 fixed-sheet consumer | same (reviewed C/284, C/285) | frontier-global C/ |
| N1 model (A_2, one node, mu=4) | (T1) of BP21-02: one A_{2h} + N nodes forces mu=2e, e=h+1 | W/R1-no-fixed-sheet |
| curve B (4,5), 3 cusps, 3 nodes, G=B_5 | generic graph dual k=5 (dual of a quintic graph) | T/07, T/13, C/100-101 |

## 2. What the older programme already has, which the coord rounds re-derived or missed

* W/R1-clean-chain Theorem T: a clean basis transports along the generic
  no-fold stratum U_{n,s}. One clean member per type therefore closes the
  whole type at every mu with C/284. The types closed at author level are
  (3,4),(3,5),(3,7),(4,5),(4,7),(4,9),(5,6),(5,7),(5,8),(6,7), plus via
  W/R1-straight-arm (3,8),(3,10),(4,11),(4,13),(5,9),(5,11),(6,11),(7,8),(7,10).
  Curve B lies in U_{4,5}, so it is already covered at author level (the v6
  strategist found this independently).
* The n=3 Farey/SL(2,Z) reduction (W/R1-clean-chain E3) predates
  R/r1-r4-tube-chain-n3 (Gen_3, 13 cusp types). The two are consistent. The
  newer packet has a scoped Opus review; the older one does not.
* W/R1-nofold (S4): the fibre-level "star of disks generates" lemma is FALSE
  in general. R/w4r2-gen-p-general-degree Lemma S carries an explicit
  star-realizability hypothesis, so it is consistent with this, but that
  hypothesis is exactly what fails.
* W/R1-straight-arm: STRAIGHT-ARM, the uniform canonical-basis conjecture, is
  REFUTED by exact dirty bases (N37, N49, N411s2, N413s8). The far-chamber
  weakening is refuted too (N411s2 from x_0 = 2000+5i). Theorem C (chambers
  and walls) makes cleanliness a finite computation per curve. So no uniform
  canonical basis exists, and a uniform Gen_P proof must choose the basis
  curve by curve, or work at G or rho level (the coord rounds'
  Lemma C/Theorem R direction is the right one).
* W/R1-k38-full-factorisation (review 0dceeda3): the rigid (3,8) A_2+A_8
  member is CLOSED (tube groups generate F_3). The residual item E.1 in note 47
  is stale.
* W/R1-no-fixed-sheet (T1) with W/R1-embedding-E-in-Y: one A_{2h} point plus
  nodes forces mu = 2h+2, e = h+1. e=2 (mu=4) is excluded by Domrina-Orevkov,
  now reinforced by Domrina 2000 (R/w3r1-l1-lit-oka-domrina). So the w5r3 N1
  model (mu=4) is dead classically. The live NA_rho content is h >= 2 (e >= 3).
* Braid-group side for graph duals: T/08 (Lin's theorem kills every degree
  <= 2k for k >= 7; B_3 has no half-twist-generated proper subgroup),
  T/09 (the Burau B_4 cover at mu=342 passes C2-C4 and dies only by the Euler
  bound EB), T/31 (E6-degenerate graph duals have pi_1 = B_5 by a Hopfian
  squeeze), commit 99538cf7 (retained-set scans B_5, B_6: no survivor).

## 3. Consequence for the frontier

The irreducible class (I) residual is NOT "all curves with cusps and nodes".
It is: the no-fold types outside the 19 closed ones, the non-generic members
of every type (several singular points in one fibre; strata whose
connectivity is unproved), and the FOLD class (W/R1-fold-inclusive). The
decisive uniform question stays open: for every type, does some basis exist
whose tube groups generate (not the straight-arm one)? Future tasks must
start from W/R1-straight-arm Theorem C and Theorem T, not from scratch.

# Literature check for the series-A normalizer packet

2026-11-11. Compares the claims of [result.md](result.md) ("the packet") with
published work. Not an independent review of the packet's mathematics.

Tags. **VERIFIED**: read in the named source at the named place.
**VERIFIED (quoted)**: the statement of paper X was read only as quoted in
paper Y; X itself was not accessible. **RECALLED**: from memory or from the
repository's own literature tables (`docs/literature-statements.yaml`,
`docs/restriction-library.md`), not checked here. **INFERENCE**: my deduction
from verified statements, not found in a source. **NOT FOUND**: searched for,
without claim of completeness.

Notation. Series A member R (odd, >= 3) has degrees 16(3j+1, 2j+1) with
j = (R-1)/2; j = 1, 2, 3, 4 are (64,48), (112,80), (160,112), (208,144). The
packet's n is this j. The sources index the same family differently:
Heitmann's k and the j of Guccione, Guccione, Valqui (GGV) equal this j; the
family F1 of Guccione, Guccione, Horruitiner, Valqui (GGHV) uses j-1 and
lists the degrees in the other order. A "corner" is the upper right vertex of
the Newton polygon of P divided by deg P / gcd(deg P, deg Q); Heitmann writes
it (12,4), GGV (4,12); its coordinate sum is the gcd of the degrees. The
"index" of a Danilov-Gizatullin surface is the self-intersection of the
removed section (section 4).

## Bottom line

1. The packet's reduction and its three excluded members have a published
   counterpart. GGV 2017 bring a counterexample of minimal gcd 16 to a
   normal form, and GGV 2013 reduce that form to one differential equation
   for two polynomials in one variable and report that a computer solved the
   three lowest cases and not the fourth. By the dictionary in section 1
   (INFERENCE) these are R = 3, 5, 7 and R = 9, and the packet's system is
   the special case of their section 3.4. So (160,112) is not a new
   exclusion, although GGV give no details and never name that pair.
2. The ring of Proposition 1 is known: it is one of Wright's rings (1997)
   and a case of a theorem of Cassou-Nogues (2001). Rodriguez Diaz (2024,
   preprint) states that the normalization of a Keller map missing one curve
   is the Danilov-Gizatullin surface of index 3 with ring
   C[y, xy, x^2 y, x^3 y + a x]; his argument fits ramification index 2 and a
   simple pole, which are the packet's hypotheses (INFERENCE, section 3). He
   calls the question whether this ring contains a Keller pair "the simplest
   unknown case of Wright's conjecture".
3. GGV 2013/2017 do not cite Wright or Peretz, and Rodriguez Diaz does not
   cite GGV, Heitmann or Moh. NOT FOUND: a source that identifies GGV's
   normal form with Wright's ring. That link, the chart (r,v) of the packet's
   section 3, may be the packet's own contribution.
4. For R >= 9 there is no uncontested exclusion. Two claims that would cover
   all of series A exist: one is disputed in print, the other was dropped by
   its authors in the second version of their paper.

## 1. Exclusions of members of series A

**Series A is a known family.**
- VERIFIED. Heitmann 1990, Theorem 2.25, p. 70: for the corner (12,4) the
  degree ratios are (p,q) = (3k+1, 2k+1). The theorem is "submitted without
  proof". Corollary 2.26, p. 70: below degree 100 only (64,48), (75,50),
  (84,56), (99,66). Section 3, pp. 70-71: for the corner (12,4) with degrees
  (48,64) a direct computation "proved to be impossible".
- VERIFIED. GGV 2016 (arXiv:1605.09430v2), p. 1: "the family
  16(1+2j, 1+3j) yields for j = 1 the first case found by Moh".
- VERIFIED. GGHV 2017a ("Some algorithms", arXiv:1708.07936v1), p. 25:
  family F1, corner (4,12), ratios (2j+3, 3j+4), j >= 0; p. 27: the list of
  all pairs with maximum degree <= 150 contains from F1 only (3,4), maximum
  64, and (5,7), maximum 112. So (160,112) belongs to a listed family but is
  beyond every published table of single pairs.
- VERIFIED. Orevkov, author-hosted jci-e.pdf, section 2.4, p. 13: the
  smallest solution has degrees 48 and 64 and "is discussed in" Heitmann's
  section 3; four solutions lie below 100, "exactly the four difficult cases
  in Moh's paper".

**Which infinite families GGV 2016 discard.**
- VERIFIED. GGV 2016, Remark 3.31 and the following paragraph, pp. 16-17:
  the families (5k+3, 3k+2) and (4k+3, k+1) of the corner (7,21), and the
  corners (10,25), (14,35), (8,32). The family of the corner (4,12) is not
  among them.

**Degree bounds.**
- VERIFIED. GGHV 2022 (arXiv:2204.14178v1), Theorem 2.1, p. 2: a
  counterexample has max(deg P, deg Q) >= 125 or degrees (72,108), (108,72).
  Preprint; NOT FOUND: a journal version. Same page: "In [4] this case
  [64] and the case (deg P, deg Q) = (80,112) have been discarded", where
  [4] is GGV 2013; the table on p. 3 gives "[4, section 3.5]".
- VERIFIED. Heitmann 1990, p. 36: Moh 1983 proved max > 100.
- RECALLED (repository tables): Helali 2026 excludes (72,108), so the bound
  is 125, conditional on GGHV 2022, Proposition 4.3; the peer-reviewed bound
  is 104 (Thuy Nguyen 2025).
- INFERENCE. These bounds exclude only pairs with maximum below 125. They
  exclude (112,80) and say nothing about (160,112).

**The published reduction and its lowest cases.** Here mu0, ..., mu3 are
GGV's constants (not the geometric degree mu of the packet), and A, S, q1 are
GGV's polynomials in y (not the packet's ring A).
- VERIFIED. GGV 2017 (J. Algebra 471, 13-74; read as arXiv:1401.1784v3),
  Theorem 8.12, p. 64: if the minimal gcd of degrees over all
  counterexamples is 16, the degree ratios are (3j+1, 2j+1) and
  automorphisms of K[x,y] and K[x,1/x,y] turn the pair into P6, Q6 in K[x,y]
  with [P6,Q6] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3, mu0 != 0, P6 cubic
  and Q6 quadratic in x, of y-degrees 3j+1 and 2j+1. The theorem is stated
  for the pair of their Corollary 7.13, p. 47 (a "standard minimal pair",
  which exists if the minimal gcd is 16); GGHV 2022 apply it to the single
  pair (80,112). Remark 8.13: the first step is Moh's reduction for the
  ratios (3,4).
- VERIFIED. GGV 2013 (Pro Mathematica 27 (2013) 83-98; arXiv:1310.8249v3),
  Theorem 2, p. 2, and section 3, pp. 6-7: writing
  P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y + x q1 + q0, the condition is
  equivalent to one differential equation for A and q1 with three initial
  conditions (their (3.8), (3.9)), an Abel equation of the second kind.
  Section 3.4, pp. 8-9: for mu3 = 0, which forces mu1 = 0, it reads
  3(A-S)^2 = 2yAA' - 2 mu2 y S + (5/12) mu2^2 y^2 - 3 mu0 y^3 with
  S = q1^2/4 + mu2 y/6, and "we couldn't find solutions with mu0 != 0 such
  that S - mu2 y/6 is a square".
- VERIFIED. GGV 2013, section 3.5, p. 9: "we were able to solve the cases
  deg(q1) = 2, 3, 4" with all mu_i and all coefficients as unknowns; every
  solution has mu0 = 0. "For deg(q1) = 5, after an hour the PC hadn't solved
  the resulting system." Also stated without proof: if mu1 = mu2 = 0 then
  mu0 = 0, for every degree. Conjecture: all solutions have mu2 = mu1 = 0,
  which would make the minimal gcd larger than 16. No details or
  certificates are given.
- INFERENCE. deg(q1) = j+1 (GGV 2013, p. 2 and section 3.2, and their worked
  case deg(q1) = 3 with y-degrees 7 and 5, degrees 112 and 80). Hence
  deg(q1) = 2, 3, 4 are j = 1, 2, 3, that is R = 3, 5, 7, and deg(q1) = 5 is
  R = 9, where the packet's computation also did not finish.
- INFERENCE. With x = v, y = r the packet's condition (K) is GGV's normal
  form with mu3 = mu1 = 0 and mu2, mu0 != 0, and the packet's system (I)-(II)
  is the equation of GGV's section 3.4.

**Claims covering all of series A, not reliable.**
- VERIFIED. Zoladek 2008 (Topology 47, 431-469), publisher abstract (via
  the CORE repository) and zbMATH review Zbl 1174.14054: the conjecture
  holds "for maps with gcd(deg f, deg g) <= 16". Full text not accessible.
- VERIFIED. GGV 2017 (arXiv v3), p. 2: Zoladek's Lemma 4.10 "has a gap", and
  his claims that the minimal gcd exceeds 16 and 33 "rely on the same flawed
  argument".
- VERIFIED. GGHV 2017b, arXiv:1708.09367v1, abstract, p. 14 and Theorem 4.1,
  pp. 16-17: with two intersection-number formulas of Yansong Xu
  (arXiv:1604.07683) all families of gcd below 36 are discarded up to two
  single pairs; for F1 the two numbers are 3(2j+3) and 3, "which eliminates
  the whole family". Version 2 (2018; Pro Mathematica 30 (2019) 51-89), p. 1
  and Theorem 3.25: the second formula holds only as an inequality,
  "consequently we cannot discard the infinite families as desired".

## 2. Theorems on one dicritical (one missing curve)

- VERIFIED (primary, read 2026-12-23). Wright 1997 (Illinois J. Math. 41,
  589-605, doi:10.1215/ijm/1256068982), also quoted in Rodriguez Diaz 2024,
  pp. 5-6, and Cassou-Nogues 2001, p. 28. Theorem 3.1 (p. 597):
  an affine surface V that is an A^1-bundle over P^1 has coordinate ring
  C[t0, ..., tm] with t0 = y, t1 = xy and
  t_i = x^i y + a1 x^(i-1) + ... + a_(i-1) x, where m >= 2 and the constants
  a_i are not all zero; the plane Spec C[x,y] is the complement of one
  fibre. Conjecture 3.2 (pp. 599-600): no pair in this ring has constant
  nonzero Jacobian. Theorem 3.3 (p. 600): this holds when a1 != 0. Theorem
  4.3 and the reach of both proofs: scope notes, section 8.
- INFERENCE. The packet's ring is m = 3, a1 = 0, a2 = -1. The position
  alpha2 != 0 that the packet excludes in its section 1 is Wright's proved
  case a1 != 0.
- VERIFIED. Rodriguez Diaz 2024, p. 6: the case m = 3, a1 = 0, a2 != 0 is
  "precisely the simplest unknown case of Wright's conjecture", with a
  reference to Wright, p. 601.
- VERIFIED (quoted). Wright's own zbMATH review, Zbl 0905.14017: the plane
  conjecture is equivalent to the non-existence of a map V -> A^2 that is
  Keller on A^2, where V is affine, V minus A^2 is one rational curve with
  normalization A^1, and V -> P^1 is an A^1-bundle outside the fibre
  V minus A^2. Peretz 1996 proved that no map of Pinchuk's type is a
  counterexample; his ring is C[y, xy, x^2 y + x] (Cassou-Nogues 2001,
  p. 28), the case m = 2.
- VERIFIED. Orevkov jci-e.pdf, p. 11 and reference list, p. 31: geometric
  degree <= 4 is excluded (Orevkov 1987, Domrina-Orevkov 1998, Domrina
  2000); the 1998 paper is "I. The case of an irreducible ramification
  curve", that is, one dicritical and degree 4.
- NOT FOUND: a theorem that excludes one missing curve for ramification
  index 2 in general, or for a simple pole in general, beyond Wright's
  a1 != 0.
- RECALLED (repository tables): the theorems of Le 2008 and Nguyen Van Chau
  2008 on "simple" polynomials need every dicritical of the pencil P = c to
  have degree one. They do not concern one missing curve of the map.

## 3. The normalization as a Danilov-Gizatullin surface

The integral closure of C[P,Q] and A^1-fibrations on it are an established
tool. Results of Miyanishi (Lecture Notes in Math. 857, 1981; Osaka J. Math.
22, 1985) say that the plane is open in the normalization, the complement is
a disjoint union of affine lines, the singularities are cyclic quotients,
and every A^1-fibration of the plane extends with base A^1 or P^1 (VERIFIED
(quoted) in Gurjar, Miyanishi, Michigan Math. J. 53 (2005), p. 52, who add
that the normalization has non-trivial Makar-Limanov invariant if it has at
least three singular points). Wright 1997 classifies the affine A^1-bundles
over P^1, gives their rings and states the conjecture of section 2 (VERIFIED
(quoted)). Cassou-Nogues 2001 (Ann. Polon. Math. 76, 21-31), Theorem 1,
p. 22, determines the polynomials P with
P(1/v^n, A1 v^n + ... + A_(m-1) v^(n(m-1)) + v^(nm-k) w) in C[v,w]; for
n = 1, m = 3, k = 0, (A1, A2) = (0, 1) the ring is
C[y, xy, x^2 y, x^3 y - x], the packet's Proposition 1 (VERIFIED).
Rodriguez Diaz 2024 (arXiv:2403.02219v2, preprint), Theorem 3.5 and
Propositions 3.6, 3.10: if the normalization misses one prime, it is smooth,
an A^1-bundle over P^1 and a Danilov-Gizatullin surface of index 3, with
ring C[y, xy, x^2 y, x^3 y + a x], a != 0 (VERIFIED). His only further
conclusion, Theorem 3.12, assumes that every Keller map misses at most one
prime. INFERENCE: his Corollary 2.6 counts the ramification divisor with
multiplicity one, and Theorem 3.5 takes the fibre at infinity as reduced.
For ramification index e the same computation gives a surface of index
e + 1, so his "index 3" is the case e = 2 with a simple pole. Dubouloz,
Palka (Adv. Math. 339 (2018) 248-284; arXiv:1701.01425v2, abstract only,
VERIFIED) treat etale endomorphisms of Q-acyclic surfaces of negative
Kodaira dimension, not the normalization of a plane Keller map.

Difference from the packet. The surface-side sources (Miyanishi, Wright,
Cassou-Nogues, Rodriguez Diaz) leave the open case as it is: none reduces it
to equations in one variable or decides single members. GGV do both, without
the surface.

## 4. The two classical facts

Notation: F_n is the Hirzebruch surface of index n >= 0 (this n is unrelated
to the packet's n), C0 its section with C0^2 = -n, F a fibre, S an ample
section.

(a) VERIFIED. Flenner, Kaliman, Zaidenberg, "On the Danilov-Gizatullin
isomorphism theorem", arXiv:0808.0459v1 (Enseign. Math. 55 (2009) 275-283,
doi 10.4171/lem/55-3-4), Theorem 1.1, p. 1: the isomorphism type of the
complement of an ample section S in a Hirzebruch surface depends only on
S^2. Attributed there to Danilov, Gizatullin, "Automorphisms of affine
surfaces II", Math. USSR Izv. 11 (1977) 51-98, Theorem 5.8.1, and to
Cassou-Nogues, Russell 2007, Corollary 4.8 (both VERIFIED (quoted)).
Rodriguez Diaz 2024, p. 5, calls S^2 the index.

(b) VERIFIED (quoted). Rodriguez Diaz 2024, p. 5: every A^1-bundle
V -> P^1 with V affine and nonsingular is F_n minus an ample section
S = C0 + (S^2 + n)/2 F with S^2 >= n + 2, and n and S^2 are determined by
the bundle. Sources given there: Danilov, Gizatullin 1977; Miyanishi,
"Curves on rational and unirational surfaces" (Tata Institute 1978), Lemma
5.5.1; Wright 1997, Theorem 2.3. The Picard group is generated by F and the
canonical class is (S^2 - 2) F. The packet's surface has n = 1, S^2 = 3 and
canonical class F, in agreement with its section 2.

Caveat for (a). INFERENCE: the theorem identifies surfaces, not a surface
together with the removed fibre. For index 3 there are two such
configurations, Wright's a1 != 0 and a1 = 0, and his Theorem 3.3 excludes
only the first.

## Sources

Read from existing local copies (`literature/`, not tracked):
heitmann-1990.pdf; ggv-2016-standard-pairs.pdf; ggv-2017-shape.pdf;
gghv-2022-degree.pdf; gurjar-miyanishi-2005-automorphisms-a1-fibrations.pdf.

Downloaded today and added to `literature/`:
ggv-2013-differential-equation-1310.8249v3.pdf;
gghv-2017-algorithms-1708.07936v1.pdf;
gghv-2017-intersection-numbers-1708.09367v1.pdf;
gghv-2018-intersection-numbers-v2.pdf;
rodriguez-diaz-2024-wright-conjecture.pdf;
flenner-kaliman-zaidenberg-2009.pdf;
cassou-nogues-2001.pdf;
orevkov-2001-jci-e.pdf (author-hosted file; published as Proc. Steklov Inst.
Math. 235 (2001) 173-201).

Obtained later and read in full (2026-12-23): Wright 1997,
wright-1997-affine-surfaces-ijm41.pdf. Not accessible: Peretz 1996 (Project
Euclid refuses automated access); Zoladek 2008 full text. Not read: Danilov, Gizatullin
1977; Cassou-Nogues, Russell 2007; Moh 1983.

## Follow-up: the solutions with degree gcd 28, 40, 52

Question: where do Orevkov's further one-dicritical solutions with the same
normalizer appear in the published lists? They are, with gcd 28, the degrees
28(3m-1, m) = (140,56), (224,84), (308,112), ... and 28(4,7), 28(7,12),
28(10,17); with gcd 40, (160,440) and (320,280); with gcd 52, (104,156),
(156,104), (208,780). In GGHV's tables deg P = m(a+b), deg Q = n(a+b) for the
corner (a,b), their index j starts at 0, and each row stands also for the
pair with m and n exchanged (GGHV 2017a, pp. 2, 19, 24, 27).

**F1. (140,56) is in the list of pairs with maximum degree <= 150.**
VERIFIED. GGHV 2017a, section 6, pp. 27-28, lists 34 pairs: 13 from the
families, 9 and 11 and 1 further ones. The 13, as (family, (m,n), maximum):
F1 (3,4) 64; F1 (5,7) 112; F2 (2,3) 75; F2 (3,5) 125; F3 (3,2) 75;
F7 (2,7) 147; F8 (3,7) 147; F9 (2,3) 84; F9 (3,5) 140; **F11 (2,5) 140**;
F17 (2,3) 99; F22 (2,3) 96 (discarded there, Proposition 6.1); F24 (3,4) 128.
The 9, as (corner, (m,n), maximum): (7,35) (2,3) 126; (7,42) (3,2) 147;
(7,42) (2,3) 147; (8,28) (3,4) 144; (8,28) (3,2) 108; (9,36) (3,2) 135;
(9,36) (2,3) 135; (11,33) (2,3) 132; (12,33) (2,3) 135. The 11: (8,32) (3,2)
120; (8,40) (3,2) 144; (9,27) (2,3) 108; (9,36) (2,3) 135; (10,40) (3,2) 150
twice; (12,30) (3,2) 126; (12,36) (2,3) 144 four times. The last one:
(12,36) (3,2) 144. So the corner (7,21) contributes (56,84), (84,140) and
(56,140); the other gcd-28 members lie above 150.

**F2. Families of the corner (7,21), gcd 28.**
- VERIFIED. Heitmann 1990, Theorem 2.25, p. 70, corner (21,7):
  (p,q) = (3k+1, 5k+2), (6k+2, 2k+1), (2k+1, k+1), (5k+3, 3k+2) or
  (4k+3, k+1). (21,7) is the only corner of sum 28 in Theorem 2.24, p. 69.
- VERIFIED. GGV 2016, p. 17: the last two are discarded.
- VERIFIED. GGHV 2017a, p. 25, corner (7,21): F9 (m,n) = (j+2, 2j+3);
  F10 (5j+7, 3j+4); F11 (j+2, 3j+5). Remark 5.1, p. 26, identifies
  Orevkov's own example (600,90) as F13, corner (9,21), with j = 1.
- INFERENCE. (4,7), (7,12), (10,17) is F10 exchanged, and Heitmann's
  (3k+1, 5k+2). The ratios (3m-1, m) are F11 exchanged, for every m >= 2;
  Heitmann's (6k+2, 2k+1) is only the part with m odd, so (5,2) and (11,4),
  that is (140,56) and (308,112), are missing from Heitmann's printed
  formulas but present in GGHV's. (4,7) occurs twice, also as F9 with j = 2.
  F9 is Heitmann's (2k+1, k+1). In the sources read none of F9, F10, F11 is
  discarded as a family, apart from the first version of GGHV 2017b that its
  authors dropped; GGHV 2022 discard only the single pair (56,84).

**F3. gcd 40 and 52.**
- VERIFIED. Corners of sum 40: Heitmann, Theorem 2.24, p. 69, has (28,12),
  (30,10), (32,8), the last only after (28,8); GGV 2017, Remark 7.14, p. 49,
  has (10,30), (12,28) and the pair of corners (8,28), (8,32). Neither
  source gives ratio formulas: Heitmann's Theorem 2.25 stops at (24,9), sum
  33, and GGHV 2017a tabulate families only for sums up to 35. The only
  gcd-40 pair in the list of F1 is (8,32) (3,2) 120, discarded in GGHV 2022,
  section 3. (160,440) and (320,280) are beyond every table.
- VERIFIED. Sum 52: Heitmann's and GGV's corner lists stop at 50, and no
  corner of sum 52 occurs in the list of F1. INFERENCE: it cannot, since
  52(2,3) already has maximum 156.

**F4. GGV's normal form: conditions, ring, and the way back.**
- VERIFIED. GGV 2013, pp. 6-7. Normalization: "q1(0) = mu3, q1'(0) = 0,
  p2(0) = mu3 and p2'(0) = 0", the last after replacing P by P - a21 Q.
  Definition: "A := y p1 - q1 p2 + (3/4) q1^2". Conditions (3.9), identical
  to (2) in Theorem 2, p. 2:
  "A(0) = -(1/4) mu3^2, A'(0) = mu2 and mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0)".
  The first holds by definition; "the other two conditions follow from the
  requirement that q0'(y) and p0'(y) defined by (3.5) and (3.6) are
  polynomials".
- INFERENCE (author and independent reviewer, `kindS-certificate/result.md`,
  (3)-(7)). That requirement gives mu3 A''(0) = -6 mu1 without the q1''(0)
  term, which is order y^2 of (3.8). So q1''(0) is free, and the printed
  third condition, which forces q1''(0) = 0 when mu3 != 0, is not derived.
- VERIFIED. GGV 2017, Proposition 8.11, p. 63: "(3) P6, Q6 in L", where
  L = K[x,y]; "(4) l_{1,-1}(P6) = x^3 y + mu3 x^2 and
  l_{1,-1}(Q6) = x^2 y + mu3 x" (leading forms for the weight (1,-1));
  (1), (2): the only edge of positive direction is (j,1), from (3,1) to
  (0,m) for P6 and from (2,1) to (0,n) for Q6. No subring of K[x,y] and no
  further condition at y = 0 is stated in either paper.
- INFERENCE. The leading forms say that the coefficients of x^3 and x^2 in
  P6 take the values 0 and mu3 at y = 0, and those of x^2 and x in Q6 the
  values 0 and mu3; and A'(0) = mu2 is p1(0) = mu2. For mu3 = 0 and mu2
  scaled to the coefficient of x^4 y these are the conditions of the
  packet's Lemma 3, that is, membership in the ring of Proposition 2(c).
- VERIFIED. The way back, GGV 2013, section 2, pp. 2-6, with substitutions
  psi3: x -> 1/x, y -> x^3 y; psi1: x -> y, y -> -x;
  phi0: y -> y - (mu0 x + mu1 + mu2/x + mu3/x^2);
  phi1: y -> y - 1/(mu0 x^4): P1 = psi3(P), P2 = phi0(P1), P3 = psi1(P2),
  P4 = psi3(P3), P5 = phi1(P4), the same for Q, with [P4,Q4] = 1; the
  leading forms of P5, Q5 for the weight (-1,4) are proportional to powers
  of y x^12 (y - 1/(mu0 x^4))^3. "If P5, Q5 in
  L, then we have a counterexample", of degrees 16m, 16n; otherwise up to
  three further substitutions y -> y - lambda_k x^(-k), k = 3, 2, 1, are
  applied "if necessary".
- INFERENCE (composite computed and checked symbolically). With
  w = x^3 y - 1/(mu0 x), the pair P5, Q5 is P, Q evaluated at
  X = 1/w, Y = -(mu0 x^3 y + mu1) w^3 - mu2 w^2 - mu3 w, and
  [X,Y] (X^4 Y + mu0 + mu1 X + mu2 X^2 + mu3 X^3) = -1; GGV print +1, which
  differs by an immaterial sign.

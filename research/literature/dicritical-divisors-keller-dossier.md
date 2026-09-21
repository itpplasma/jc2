# Dicritical divisors of Keller pairs: theorem-level literature dossier

21 September 2026. Literature dossier for the one-missing-prime core
(`research/final-assembly-20260921/03-conditional-assembly.md`, Section 12).
Read depth is stated per source. Lines marked QUOTED were read verbatim at the
cited page; lines marked DERIVED are this dossier's own inference and are NOT
claims of the cited paper. Nothing here is a proof of JC2 or a status
promotion. The authoritative registries `docs/literature-statements.yaml` and
`docs/literature.md` are not edited; the proposed registry fragment is
`research/literature/dicritical-literature-statements-proposal.yaml`.

Terminal verdict (Section 6): no imported theorem excludes the
one-missing-prime sector for general `mu`; the literature closes exactly its
`mu=4` instance (Domrina--Orevkov 1998 Theorem 1, Domrina 2000), and the
published frontier (Le--Weber 1994 "unsolved case 1 a iv", Domrina--Orevkov
1998 p. 848 remark) coincides with the programme's core.

## 0. Source passport

Downloaded to `/mnt/storage/claude-scratch/jc2/lit/` (sha256 prefix):

| file | source | hash | read depth |
| --- | --- | --- | --- |
| `heinzer-shannon-2017-abhyankar-dicritical-survey.pdf` | arXiv:1707.06733v1 | `0d48ba89` | pp. 1--10, 19--20 read; Sections 3--5 skimmed |
| `abhyankar-heinzer-2015-existence-revisited.pdf` | arXiv:1508.06015v1 (= Proc. Indian Acad. Sci. 121 (2011) 267--290) | `f74931ed` | abstract, Section 1 |
| `abhyankar-2011-more-about-dicriticals-procams.pdf` | Proc. AMS 139 (2011) 3083--3097, DOI 10.1090/S0002-9939-2011-10732-9 | `8595b247` | pp. 3083--3085, refs |
| `abhyankar-2011-pillars-towers-procams.pdf` | Proc. AMS 139 (2011) 3067--3082, DOI 10.1090/S0002-9939-2011-10731-7 | `9ae829a2` | abstract, intro, refs |
| `abhyankar-artal-2013-curvettes-dicriticals-procams.pdf` | Proc. AMS 141 (2013) 4087--4102, DOI 10.1090/S0002-9939-2013-12026-5 | `f3f43e57` | pp. 4087--4089 |
| `cossart-matusinski-2011-dicritical-after-AL.pdf` | arXiv:1103.0707v2 (= J. Algebra 342 (2011) 147--153) | `abdd75c2` | full text |
| `cossart-matusinski-moreno-2012-existence-dapres-abhyankar.pdf` | arXiv:1204.0629v2 | `1582f522` | not read (downloaded only) |
| `artal-luengo-melle-2014-highschool-dicritical.pdf` | arXiv:1408.0743v1 | `4f843da8` | pp. 1--3, 14--16, refs |
| `artal-veys-2025-dicritical-hypercurvettes.pdf` | arXiv:2505.24648v1 | `cdbb75f8` | abstract, intro |
| `artal-cassou-maugendre-2003-aif.pdf` | Ann. Inst. Fourier 53 (2003) 399--428, DOI 10.5802/aif.1948 | `21b7c381` | pp. 399--402, 410--411, 416, 419--421, 426--427 (OCR scan, formulas lost) |
| `cassou-nogues-daigle-2013-very-good-bad.pdf` | arXiv:1308.0154v1 (= Kyoto J. Math. 55 (2015)) | `cc324314` | pp. 1--5 |
| `domrina-orevkov-1998-mathnet.pdf` | Mat. Zametki 64:6 (1998) 847--862, Math-Net.Ru mzm1464 (Russian original; text layer garbled, pages 847--848, 852--853, 855, 858, 860, 862 read from rendered images) | `6883978d` | statements |
| `fourrier-1996-aif.pdf` | Ann. Inst. Fourier 46 (1996) 645--687, DOI 10.5802/aif.1527 | `24a07ce5` | intro (Theorems 1--2) |
| `chau-2010-note-plane-jc.pdf` | arXiv:1005.3866v2 | `d99b81bb` | pp. 1--2 |
| `chau-2009-pencil-rational-curves.pdf` | arXiv:0905.3939v3 | `c7eee42d` | p. 1 |
| `chau-2001-branched-value-set-line.pdf` | arXiv:math/0111300v1 | `01e7d0e8` | pp. 1--2 |
| `abhyankar-assi-2002-jacobian-pairs.pdf` | arXiv:math/0209159v1 | `2137ee81` | abstract, intro (no dicritical content) |
| local `literature/le-weber-1994.pdf` | Kodai Math. J. 17 (1994) 374--381 | (repo) | full text |
| local `literature/orevkov-1986-degree-2-3.pdf` | Izv. AN SSSR 50 (1986); Engl. Math. USSR-Izv. 29 (1987) 587--596 (re-typeset copy from the author's site) | (repo) | Sections 2, 4, 5 |
| local `literature/orevkov-1990-example-ramanujam.pdf` | Mat. Zametki 47:1 (1990) 127--136; Engl. Math. Notes 47 (1990) 82--88 | (repo) | pp. 82--83 |

Tooling: helpy `web_fetch` for arXiv API, Crossref, zbMATH Open API, publisher
pages; `helpy_pdf` text mode (page windows <= 8) and render mode for the
Russian scan. The SearXNG `web_search` backend returned unrelated results for
every query on this date (bing engine misrouting) and was not used.

## 1. Terminology map (programme <-> literature)

| Programme | Literature |
| --- | --- |
| `F=(P,Q)` Keller map, `mu=[C(x,y):C(P,Q)]` | Jacobian pair `(f,g)`; "topological degree" / "multiplicity" `N` (Orevkov), "geometric degree" |
| missing prime `M_j` (divisorial valuation `v` of `C(x,y)` centred at infinity of the source with `v(P),v(Q)>=0`, image a curve `C_j`) | "common dicritical of `f` and `g`" (Zoladek per ALM p. 3); "`(f,g)`-dicritique" (ACM 2003 p. 416); "dicritical component" `g~` with `F(g~) not subset L` (Domrina--Orevkov p. 847); component of `L_F` (Orevkov 1986 Section 2); "component of `Lambda-Lambda_inf` dicritical for both `phi` and `psi`" (Le--Weber case 1 a iv) |
| `a_j` (normal index) | branching order `n(g~)` (DO98 p. 852), multiplicity `mu_l f*` (Orevkov 1986 Section 4, see caveat in AUDIT-OREV87-L42), `b_{g~}` = coefficient of the ramification divisor (DO98 Lemma 12) |
| `f_j=[k(M_j):k(C_j)]` | `m(g~)` (DO98 p. 852: `m(g~)=1, n(g~)=2` for `mu=4`) |
| `K_Y = sum (a_j-1) M_j` | DO98 Lemma 12: `a_{g~} = b_{g~} = n(g~)-1`; Le--Weber p. 380 Proposition (divisor of `d phi ^ d psi` confined at infinity) |
| `deg(P|_{M_j}) = f_j [C(C_j):C(u)]` | "degree of the dicritical" `[k'(t):k(z)]` (Heinzer--Shannon Def. 2.10 p. 9; Cassou-Nogues--Daigle Def. 2.1 p. 3; Abhyankar 2010 p. 92 per CND Rem. 2.3) |

DERIVED adapter (own proof, to be reviewed): a missing prime is exactly a
boundary component of any regularizing compactification `X~` of the source on
which both `P` and `Q` are residually transcendental. If a divisorial valuation
with `P` residually transcendental had a point `x` of `X~` as centre, then every
exceptional curve over `x` carries the constant value `phi(x)` of the morphism
`phi = P~`, contradiction; so the centre is a curve `D_0`, and `D_0` is
dicritical for `phi` and for `psi = Q~` with no pole of `psi` along `D_0`.
Conversely such a `D_0` gives `v(P),v(Q)>=0` and a curve image. Residual
constancy of `Q` on a `P`-dicritical with `v(Q)>=0` would give a line
component `{v=c}` of `A_F`, excluded by CHAU04-C2, so "common dicritical" =
"`P`-dicritical with `Q` bounded" = missing prime for Keller pairs.

## 2. Theorems read, with adapters

### 2.1 Abhyankar's algebraic theory (definitions and the two structural theorems)

**HS17-DEF (Heinzer--Shannon 2017, Definition 2.4, Remark 2.5, pp. 6--7;
Definition 2.10, p. 9; primary text of the survey, secondary for Abhyankar).**
QUOTED: "Let `B` denote the bivariate polynomial ring `k[X,Y]` over a field
`k`, and let `L` denote the quotient field of `B`. Let `I(B/k)` denote the set
of DVRs `V` on `L` such that (i) `k ⊂ V`, (ii) the residue field of `V` is
transcendental over `k`, (iii) `B ⊄ V`. Let `f ∈ B \ k` and let `I(B/k,f)`
denote the set of `V ∈ I(B/k)` such that the image of `f` in the residue field
of `V` is transcendental over `k`." Remark 2.5: this finite set equals the set
of places at infinity of the generic curve `f = u` over `k(f)`. Definition
2.10: with `k'` the algebraic closure of `k` in the residue field `k'(tau)`,
"The degree of the field extension `[k'(tau):k(z)]` is called the degree of
`V` as a dicritical divisor."
Adapter: a missing prime `M_j` lies in `I(B/C,P) ∩ I(B/C,Q)` (Section 1); its
degree as a `P`-dicritical is `deg(P|_{M_j}) = f_j [C(C_j):C(u)]`.

**CND13-T25 (Cassou-Nogues--Daigle, arXiv:1308.0154, Definition 2.1 p. 3,
Remark 2.3 p. 3, Theorem 2.5 p. 5; primary).** QUOTED Def. 2.1: `V_inf(F,A)
= {R ∈ V(K/k(F)) : A ⊄ R}`, its elements are "the dicriticals of `F` in
`A`", `[R/m_R : k(F)]` "the degree of the dicritical". Remark 2.3: "Except for
the notations, our definitions of 'dicritical' and of 'degree of dicritical'
are identical to those given by Abhyankar in [Abh10] (see the last sentence of
page 92)." Theorem 2.5: "`gcd(d_1,...,d_t) = eta(Frac(A)/k(F))`. In
particular, if `F` is a field generator of `A` then `gcd(d_1,...,d_t)=1`."
Adapter: gives the page (92) of the inaccessible Abhyankar 2010 definition.
Theorem 2.5 constrains all `P`-dicriticals jointly; the missing primes are a
proper subset (ALM p. 3: not all can be common), so no constraint on `f_j` or
on the number of missing primes follows.

**AL11-MAIN (Abhyankar--Luengo, Amer. J. Math. 133 (2011) 1713--1732, main
theorem; NOT accessed. Read via (a) Cossart--Matusinski arXiv:1103.0707v2
Theorem 3.1 p. 2 and Corollary 4.2 p. 6, primary text of CM; (b) zbMATH review
Zbl 5994424 by A. Nobile.)** QUOTED (CM Thm 3.1): "Let `z ∈ QF(R)`, `z ≠ 0`.
Let `R_v` be a dicritical divisor of `z`. Suppose that there is `x ∈ m \ m^2`
and `m ∈ N` such that `z x^m ∈ R`. Then the element `t` of (2.5) can be chosen
so that `Res_v(z) ∈ K'[t]`." QUOTED (CM Cor. 4.2): "Let `R_v` a dicritical
divisor of `f ∈ k[x,y] \ k` in the sense of (4.1). Then the element `t` of
(2.5) can be chosen so that `Res(f) ∈ k'[t]`." (CM state the definition (4.1)
as `k[x,y] ⊄ R_v`, `k(f) ⊂ R_v`, `Res(f)` transcendental over `k`.)
Adapter: for each missing prime, `P` and `Q` restricted to `M_j` are
polynomials in a parameter of `M_j` with a single pole; combined with
BGV26-T11.2-5 (`M_j ≅ A^1`) both poles sit at the unique point at infinity of
`M_j`, so `M_j → C_j` is a polynomial parametrisation `t ↦ (p(t),q(t))` of
degree `f_j` onto its image. This is consistent with CHAU04-T1 and adds no
new constraint.

**AH12-EXIST (Abhyankar--Heinzer, Amer. J. Math. 134 (2012) 171--192; NOT
accessed; restated as Proposition 2.1 of Abhyankar, More about dicriticals,
Proc. AMS 139 (2011) p. 3084, primary.)** QUOTED: "Let `R` be a two
dimensional regular local domain with quotient field `L`. Let `U` be any
finite set of prime divisors of `R`. Then there exists `z ∈ L^×` such that
`D(R,z) = U`." Adapter: an existence theorem for rational functions with a
prescribed dicritical set; no Keller hypothesis. The Abhyankar--Artal (Proc.
AMS 2013) and Artal--Veys (arXiv:2505.24648, Theorem 1) papers extend this to
prescribed degrees via curvettes. None of these papers states a Keller-pair
theorem; "More about dicriticals" and "Pillars and towers" contain the word
Jacobian only in their reference lists.

**AB10 (Abhyankar, Dicritical divisors and Jacobian problem, Indian J. Pure
Appl. Math. 41 (2010) 77--97, DOI 10.1007/s13226-010-0017-x; NOT accessed,
Springer paywall.)** The printed abstract is one sentence. zbMATH review Zbl
5734650 (T. Krasinski): "The author describes (giving detailed various
motivations) the process of algebraization of the above topological and
geometrical notion of the dicritical divisors to the category of the general
two dimensional local rings. Considerations refers to the future articles by
the author in cooperation with Heinzer and Luengo." No theorem about Keller
pairs is reported by the reviewer or by any citing paper read here.

### 2.2 The two-polynomial results

**ALM14 (Artal Bartolo--Luengo--Melle, arXiv:1408.0743v1, pp. 2--3;
primary for ALM, SECONDARY for Abhyankar--Moh and Zoladek).** QUOTED: "The
Two Point Theorem. ([1]) If `f_1` and `f_2` is a Jacobian pair, then `f_1` and
`f_2` have at most two points at infinity." ([1] = Abhyankar, Tata Lectures
57, 1977.) QUOTED: "In fact if `f_1` and
`f_2 ∈ K[x,y]` is a Jacobian pair with two points at infinity it follows from
H. Zoladek in [29] that `f_1` and `f_2` have some common dicriticals. In fact,
not all the dicritical components can be in common because in such a case the
degree of the polynomial map from `C^2` to `C^2` vanishes, hence the Jacobian
is identically zero (private communication to the authors of Pierrette
Cassou-Nogues)." ([29] = Zoladek, Topology 47 (2008) 431--469.) QUOTED (p. 15):
"no polynomial with only one dicritical reaches the bound. Assume for
simplicity that the polynomial is primitive. Then, the only dicritical is of
degree 1, see e.g. [16]. Hence, by [27] all the fibers have only one branch at
infinity and by [21], there is no atypical value at infinity."
Adapter: "common dicritical" = missing prime; the Zoladek attribution says
`M ≠ ∅` in the two-points-at-infinity case, which is already CHAU07-EQ. The
Cassou-Nogues remark gives: at least one `P`-dicritical is NOT a missing prime
(`Q` has a pole there). Neither gives a lower bound `>= 2` on missing primes.

**LW94 (Le Dung Trang--Weber, Kodai Math. J. 17 (1994) 374--381; primary,
full text).** Standing hypothesis p. 377: "We assume that `f` has no critical
point." DERIVED: this holds for BOTH components of every Keller pair
(`P_x Q_y - P_y Q_x = kappa ≠ 0` forces `dP ≠ 0` and `dQ ≠ 0` everywhere), so
the registry caveat on LEWEBER94-HYP ("strictly stronger than our
`J(P,Q)=kappa`") is wrong; see Section 7.
QUOTED p. 377 (bamboo theorem): "Each connected component of `Λ − Λ_∞` is a
bamboo which contains a unique dicritical component of `φ` and this dicritical
component is the only irreducible component of the bamboo which meets `Λ_∞`."
QUOTED p. 378 (Proposition, proved in the text): "Assume that `f` has no
critical point and that `f` is not a locally trivial fibration. If all the
connected components of `Λ − Λ_∞` contain only one vertex, there is at least
one dicritical component `D` of `φ` on which `φ` has a critical point."
QUOTED p. 379 (definitions): "a dicritical component of `φ` is non-equisingular
if `D_0` belongs to a bamboo in `Λ − Λ_∞` of length at least two or if the
restriction of `φ` to `D_0` has at least one critical point. [...] `D_0` is
strongly non-equisingular if `D_0` belongs to a bamboo in `Λ − Λ_∞` of length
at least two or if `φ` has a critical point on `D_0`."
QUOTED p. 379 (MAIN THEOREM, stated without proof: "We can prove that ..."):
"Let `f` be a polynomial such that `C(f) = ∅` and `I(f) ≠ ∅`. Let `g` be a
polynomial with `C(g) = ∅`. Then the pair `(f,g)` cannot be a Jacobian pair if
at least one of the following conditions is fulfilled: 1. There exists a
strongly non-equisingular component of `φ` which is not dicritical for `ψ`;
2. There exists a strongly non-equisingular dicritical component `D_0` for
`φ` for which the restriction `φ|D_0` or `ψ|D_0` has degree one."
QUOTED p. 379: "In the unsolved case 1 a iv), we can conclude if we know that
one of the restrictions of `φ` or `ψ` on the dicritical component `D_0` has
degree one." (Case 1 a iv = "The component `D_0` is dicritical for
`G/T^{d'}`", i.e. a common dicritical.)
QUOTED p. 380 (Proposition, no proof given): "Let `(f,g)` be a Jacobian pair.
Let `w: Z → P^2` be the composition of a finite sequence of point blowing-ups
centered above the line at infinity `T = 0`, such that `F/T^d ∘ w` and
`G/T^{d'} ∘ w` define morphisms `φ` and `ψ` from `Z` to `P^1`. Then, the
support of the divisor of the 2-form `dφ ∧ dψ` is contained in `D_∞(Z) =
w^{-1}(T=0)`." and "if the dicritical component `D_0` of `φ` in `X` has a
negative multiplicity in the canonical divisor of `X` concentrated at
infinity [...] `ψ` has a pole along `D_0`. Therefore `D_0` cannot be a common
dicritical component."
Adapter (DERIVED): (a) for a Keller non-automorphism `I(P) ≠ ∅` (else `P` is a
fibration and the Corollary p. 375 makes `F` invertible), so by the p. 378
Proposition and Case 1 at least one strongly non-equisingular `P`-dicritical
exists; Main Theorem 1 then says it is a common dicritical, i.e. a missing
prime. In the one-missing-prime sector that prime is `M` itself, for `P` and
symmetrically for `Q`. (b) Main Theorem 2 is vacuous for Keller pairs: a
missing prime with `deg(P|_M) = 1` has `f=1` and `P` a coordinate on `M ≅ A^1`,
so `C_j` is the graph of a polynomial, `≅ A^1`, excluded by CHAU04-C2. (c) The
canonical-divisor multiplicity of `M_j` is `a_j − 1 >= 0` (programme `K_Y`),
so the p. 380 remark is the statement `a_j >= 1`. Net: LW94 confirms the
programme's picture and locates its own unsolved case exactly at the common
dicritical with both restriction degrees `>= 2`, which is the sector.

**ACM03 (Artal Bartolo--Cassou-Nogues--Maugendre, Ann. Inst. Fourier 53
(2003) 399--428; primary, OCR scan with formulas lost, French).** Standing
hypotheses p. 399: `f-a`, `g-b` without common factor for all `a,b`, `Φ=(f,g)`
dominant. Notation 3.2 (p. 410): for a resolution `π: X → P^2` of `h`, a
component `D` of `E = X \ C^2` is "`h`-infinie si `H(D) = ∞`; `(h,t)`-constante
si `H(D) = t ∈ C`; `h`-dicritique si `H|_D` est surjective." p. 416:
components that are both `f`-dicritical and `g`-dicritical are "notée
dorénavant `(f,g)`-dicritique". QUOTED Lemma 3.11 (p. 416): "Soit `K` une branche de
`S` en `(∞,∞)`; alors, il existe `A_i`, telle que `A_i` soit
`(f,g)`-dicritique, vérifiant `K = [image]`. Réciproquement, si `A_i` est
`(f,g)`-dicritique, alors `[image]` est une branche de `S` en `(∞,∞)`."
QUOTED p. 421: "Nous disons qu'un `f`-dicritique `D` est mauvais si `F|_D` est
de degré plus grand que 1 ou `D` est voisin de composantes `(f,t)`-constantes
dans la résolution minimale de `f`. Sinon, `D` est bon. On rappelle que `f`
est équisingulier à l'infini si et seulement si tous les `f`-dicritiques sont
bons." QUOTED Proposition 3.14 (p. 421, proved by "cas 1 et 2 du paragraphe
3.6"): "S'il y a un `f`-dicritique mauvais qui est `g`-infini, alors le lieu
jacobien de `Φ=(f,g)` est non vide." QUOTED Corollaire 4.10 (p. 426): "Si `f`
est un mauvais générateur de corps, alors, `∀g ∈ C[x,y]`, `(f,g)` a un lieu
jacobien non vide."
Adapter (DERIVED): Lemma 3.11 is the missing-prime/branch-of-`A_F`-at-infinity
dictionary: each `M_j` gives one branch of the closure of `A_F` at `(∞,∞)`
(consistent with `M_j ≅ A^1` and Chau's no-line theorem). Prop. 3.14 for a
Keller pair: every bad `P`-dicritical is `Q`-bounded, hence (Section 1) a
missing prime. Every missing prime is automatically bad, since
`deg(P|_{M_j}) = 1` would force `C_j ≅ A^1` (CHAU04-C2). So ACM03 yields the
same content as LW94 Main Theorem 1 with a proof in the source, and nothing
beyond `M ≠ ∅` for the count of missing primes. Cor. 4.10 needs `P` to be a
field generator (`mu = 1` for some rational mate), a hypothesis the sector
does not supply.

### 2.3 Small geometric degree and the one-dicritical case

**DO98 (Domrina--Orevkov, Mat. Zametki 64:6 (1998) 847--862; primary, Russian
original read from rendered pages; own translation).** p. 847 definition:
"Неприводимая компонента `g~` кривой `L~` называется дикритической, если
`F(g~) ⊄ L` и `F` непостоянно на `g~`" (an irreducible component `g~` of
`L~ = X~ \ C~^2` is called dicritical if `F(g~) ⊄ L = X \ C^2` and `F` is
non-constant on `g~`). p. 848 Theorem 1: "Не существует четырехлистного
локально обратимого полиномиального отображения `f: C~^2 → C^2`, имеющего
одну дикритическую компоненту" (there is no four-sheeted locally invertible
polynomial map having one dicritical component). p. 848 proof scheme: the
image of the dicritical component is made transversal to `L` by blow-ups; the
weighted dual graphs of `L~` and `L` are unimodular trees (splice diagrams);
finitely many combinatorial types for bounded topological degree; each is
excluded by `F*(dx~∧dy~) = const dx∧dy` written in terms of canonical divisors
(Lemma 12) and the splice-diagram formula for the coefficients of `K_{L~}`
(Lemma 4). p. 848 remark (own translation): "Example [4] (see also [6]) shows
that without additional restrictions this approach does not work for large
topological degrees. The topological degree of the map constructed in [4] is
36. By changing the numerical data one can lower the topological degree to 9;
this is the minimal possible degree for examples of this kind. Therefore it
seems very plausible that with the methods of this paper one can prove that
the topological degree of a possible counterexample to the Jacobian conjecture
is at least 9. Note that the degrees of the polynomials defining a map of
topological degree 9 must equal (48,64). This pair of numbers is given in
[10],[11] as the first difficult case." ([4] = Orevkov 1990; [6] = Orevkov,
On the Jacobian conjecture at infinity, preprint 1998; [10] = Moh 1983; [11] =
Heitmann 1990.) p. 852 (Section 2 reductions, citing [3] = Orevkov 1986,
Lemma 4.2 and the Remark to Lemma 5.3): the branching order of `F` along the
dicritical component is 1, 2 or 3; order 1 is impossible (unramified cover of
`C^2` minus finitely many points), order 3 is excluded by [3]; hence order 2,
`m(g~) = 1`, `n(g~) = 2`; after blow-ups (A) `g~` meets `L~_∞ = F^{-1}(L)` in
exactly one point, (B) `g = F(g~)` meets `L` transversally at one point and is
smooth there, (D) by a polynomial automorphism neither of `deg_x g`, `deg_y g`
divides the other, (E) minimality. p. 860 Lemma 12: "Пусть `K~ = Σ a_s~ s~`
разложение канонического дивизора многообразия `X~` по неприводимым
компонентам `s~` кривой `L~`. Тогда `a_g~ = 1`", proof `K~ = F*(K) + B`,
`a_g~ = b_g~ = n(g~) − 1 = 1`.
Adapter: DO98 "dicritical component" = missing prime (Section 1); `n = a_j`,
`m = f_j`. Theorem 1 is exactly the `mu = 4` instance of the one-missing-prime
sector (`h = 1`: `mu = 2h+2 = 4`, `a = h+1 = 2`, `f = 1`), and its reductions
(A),(B) match BGV26-T11.2-5 and the programme's sector data; Lemma 12 is
`K_Y = (a−1)M` with `a = 2`. AUDIT-DOM00-T1 excludes all of `mu = 4` anyway.
The p. 848 remark is a documented barrier: local-at-infinity data (splice
diagrams, canonical divisor, Jacobian identity) admit solutions at topological
degree 9 with polynomial degrees `(48,64)` that are not Keller maps.

**OREV86 (Orevkov 1986/1987; local re-typeset copy, page numbers of the
printed translation not visible; registry AUDIT-OREV87-T11/L42).** QUOTED
Corollary 4.3: "`Σ_{l ⊂ L_F} μ_l f* ≤ N − 1` where the equality is attained if
and only if `μ_x f* = μ_l f*` for each irreducible component `l ⊂ L_F` and for
all points `x ∈ π(l)`, `x ≠ ∞`." QUOTED Lemma 5.3: "Suppose that `N > 2`,
`l = L_F` (see §2) is irreducible, and `μ_l f = N − 1`. Then the restriction
of `f` to `l' = l − L_∞` is a biregular isomorphism, and hence, the curve
`f(l')` is nonsingular in `C^2`." QUOTED final Remark of §5: "Repeating the
above arguments, one can prove the following assertion. If `f: C^2 → C^2` is
a polynomial mapping satisfying condition (1), then the curve `L_F` (see §2)
cannot contain an irreducible component `l` such that `μ_l f* = N − 1`."
Adapter: `L_F` = set of missing primes (Section 2 of the paper: components of
`L` mapped into the finite target on which `f` is nonconstant). With
`μ_l f* = a_l` (generic local multiplicity; see the registered caveat that
this dictionary is unproved in the registry) the Remark excludes a missing
prime of index `mu − 1`. In the sector `a = h+1 = mu/2`, so it does not bite
for `h ≥ 1`. Corollary 4.3 gives `Σ a_j ≤ mu − 1`, weaker than the
programme's `Σ a_j f_j = e ≤ mu − 1`.

**OREV90-P01 (Orevkov 1990, Math. Notes 47, Proposition 0.1, p. 82; primary,
English translation).** QUOTED: "There exists a smooth (noncompact)
complex-analytic surface `X`, with a smooth curve `L` in it, isomorphic to
`CP^1`, with self-intersection number +1, and two functions `f_1, f_2`,
meromorphic on `X`, such that the mapping `X − L → C^2` determined by these
functions is locally one-to-one, but not injective." p. 83: the branching
image is a single polynomially parametrised rational curve `K` with one place
at infinity; "the Gauss degree of the mapping of `S` into the sphere [...] is
not one. Therefore the mapping constructed in this note cannot be extended to
a mapping providing a counterexample to the Jacobian conjecture. The fact that
this mapping is not extendible to a counterexample is also an immediate
consequence of Lemma 4.2 in [3]." Adapter: this is the "example of this kind"
of DO98 p. 848; it shows that irreducible `A_F`-type data with polynomial
parametrisation and the Jacobian identity near infinity do not force `X − L ≅
C^2`. Any closure of the one-missing-prime sector must use the source being
`A^2` (the programme's chart polynomiality / BGV's affine `X ∪ M_j`), not only
the divisorial data at infinity.

### 2.4 Other sources checked (no Keller-pair theorem to import)

* Chau, arXiv:1005.3866v2, Theorem 3 (p. 1, QUOTED): "A polynomial function
  `P: C^2 → C` with irreducible fibres of same a genus is a coordinate."
  Adapter: requires all fibres of `P` irreducible; not a sector hypothesis.
* Chau, arXiv:math/0111300v1, Theorem 1 (p. 1, QUOTED): "A polynomial
  dominanting map `f` of `C^2` with finite fibres and branched value set
  isomorphic to `C` is equivalent to the map `(x,y) ↦ (x^{deg f}, y)`."
  Adapter: reproves that `A_F ≅ C` is impossible for a Keller map with `mu>1`
  (the model has a critical locus); already covered by CHAU04-C2.
* Chau, arXiv:0905.3939v3 (pencil of irreducible rational curves): the
  hypothesis "all curves `aP+bQ=0` irreducible rational" is not available.
* Jelonek--Zoladek, arXiv:2004.05003: v2 is WITHDRAWN; the arXiv comment reads
  "The proof of theorem 2.1 contains a gap." Nothing imported.
* Fourrier 1996, Theorems 1--2 (p. 647, QUOTED in French): topological
  classification of a single polynomial at infinity by Puiseux pairs, links
  and dual trees; no Jacobian-pair statement in the introduction. The phrase
  "dicritical of the first/second kind" was not found in any source read.
* Heinzer--Shannon 2017, Abhyankar 2011 (both Proc. AMS), Abhyankar--Artal
  2013, Abhyankar--Heinzer 2015, Artal--Veys 2025: local algebraic theory
  (Rees valuations, complete ideals, curvettes, existence with prescribed
  degrees); no theorem with a Keller hypothesis.
* Abhyankar--Assi, arXiv:math/0209159: meromorphic Jacobian pairs, beta
  invariant; no dicritical statement.

## 3. Answers to the hunt list

(i) **Lower bound on the number of missing primes / components of `A_F`.**
None found. The literature gives `M ≠ ∅` (CHAU07-EQ; Zoladek via ALM p. 3 for
two points at infinity; LW94/ACM03 via badness) and "not all `P`-dicriticals
are missing primes" (ALM p. 3, Cassou-Nogues). No source states "at least
two". Domrina--Orevkov's title case "one dicritical component" shows the
one-prime case was treated as a live case, not an excluded one.

(ii) **Residue degrees / indices.** OREV86 Cor. 4.3 (`Σ μ_l ≤ mu−1`) and the
final Remark (no component with `μ_l = mu−1`); DO98 p. 852 for `mu=4`:
index 2, residue degree 1 forced. LW94 p. 380 / DO98 Lemma 12: canonical
multiplicity `a_j − 1`. CND13 Thm 2.5 constrains gcd of ALL `P`-dicritical
degrees, not the missing subset. Nothing constrains `f_j` beyond `f_j ≥ 1`.

(iii) **Kinds, curvettes, smooth ambient.** Abhyankar's "flat/sharp"
dicriticals (More about dicriticals p. 3084: residually a polynomial / a
generator) and ACM's "bon/mauvais" (p. 421) are the only kind-distinctions
found. AL11-MAIN makes every `P`-dicritical flat; ACM badness is automatic
for missing primes (Section 2.2). No source discusses smoothness of `X ∪ M_j`
(the partial normalisation) or a cyclic quotient point; BGV 2026 remains the
only reference for that object.

(iv) **JC2 equivalent to a single-dicritical statement.** LW94 p. 379:
JC2 reduces to the common-dicritical cases 1 a iv / 2 a ii with both
restriction degrees `≥ 2`; the "degree one" escape is exactly the Chau
no-line case. ALM p. 15 / LW94 p. 379 (Moh 1974): a polynomial with only one
dicritical has it of degree 1 and no atypical value at infinity, so a Keller
non-automorphism `P` has at least two dicriticals (one missing prime plus
one pole of `Q`). No source states an equivalence of JC2 with a property of
one missing prime.

(v) **Abhyankar degree-one / quasi-rational.** Not accessible (AB10
paywalled). The only trace is CND13 Rem. 2.3 (definition on p. 92) and the
zbMATH review (motivational paper). "Quasirational singularities" (Amer. J.
Math. 101 (1979)) is in AB10's reference list but no statement was read.

(vi) **Classification for small `mu`.** OREV86 (`mu ≤ 3`), DO98 (`mu=4`,
one dicritical), Domrina 2000 (`mu=4`, registered AUDIT-DOM00-T1), Zoladek
2008 abstract (`mu ≤ 5`; not accessed, not imported). DO98 p. 848 predicts
`mu ≥ 9` reachable by the same method and names `(48,64)` as the first
degree pair at `mu = 9`; Orevkov 1990 gives the non-Keller example at `mu=36`
(lowerable to 9) that bounds the method.

## 4. Access failures (recorded honestly)

| item | attempt | result |
| --- | --- | --- |
| Abhyankar 2010, IJPAM 41, 77--97 | Springer article page and content PDF | paywall; only the one-sentence abstract and reference list; zbMATH review read |
| Abhyankar--Luengo 2011, AJM 133 | doi.org and muse.jhu.edu PDF | Project MUSE verification wall; statement taken from Cossart--Matusinski and zbMATH (SECONDARY) |
| Abhyankar--Heinzer 2012, AJM 134 | not attempted beyond MUSE pattern | statement taken from Abhyankar 2011 Prop. 2.1 (primary restatement) |
| Abhyankar, Inversion and Invariance of Characteristic Terms I (Springer 2010) | not attempted | not read |
| Zoladek 2008, Topology 47 | sciencedirect (403 twice), CORE reader mirror on S3 (403), core.ac.uk download (404) | not read; attribution via ALM 2014 only |
| Cassou-Nogues 2001, Ann. Polon. Math. 76 | doi.org resolution to IMPAN | HTTP 502; a guessed IMPAN product id returned an unrelated 2012 article (deleted) |
| Cassou-Nogues 2005, Bad field generators, Contemp. Math. 369 | not attempted | not read |
| Orevkov 1998 preprints [5],[6] cited by DO98 | no locator | not read |
| Abhyankar--Artal 2014, Rev. Mat. Complut. 27 | not attempted | not read |
| Jelonek--Zoladek 2020 | arXiv | withdrawn by the authors |

## 5. What the sector inherits (exact scope)

For a Keller non-automorphism with exactly one missing prime `M`
(`f = 1`, index `a = h+1`, `mu = 2h+2`, `Y` smooth):

1. `M` is the unique bad `P`-dicritical and the unique bad `Q`-dicritical
   (ACM03 Prop. 3.14 + LW94 Prop. p. 378, via the Section 1 adapter); every
   other `P`-dicritical is good (`deg 1`, no adjacent constant component) and
   carries a pole of `Q`, and symmetrically. DERIVED, not in any source as
   stated.
2. `deg(P|_M) = [C(D):C(u)] ≥ 2` and `deg(Q|_M) ≥ 2` (CHAU04-C2; LW94 Main
   Theorem 2 adds nothing).
3. `P|_M`, `Q|_M` are polynomials in one coordinate of `M ≅ A^1`
   (AL11-MAIN via CM Cor. 4.2 + BGV26-T11.2-5).
4. `h = 1` is excluded (DO98 Theorem 1; AUDIT-DOM00-T1). `h ≥ 2` is open in
   the literature; DO98's own remark bounds its method below `mu = 9`.
5. `a = h+1 ≠ mu − 1` for `h ≥ 1`, so OREV86's Remark does not apply.

## 6. Assessment

No imported theorem, combined with the reviewed programme facts (total
missing degree `e ≥ 2` for complete irreducible `D`; one prime of residue
degree one and index `h+1`, `Y` smooth), excludes the one-missing-prime
sector for general `h`. The hypotheses that fail for each candidate: LW94
Main Theorem 1 needs a strongly non-equisingular component that is NOT
common (the sector's only bad component is `M`, which is common); Main
Theorem 2 needs a restriction of degree one (impossible by CHAU04-C2);
ACM03 Prop. 3.14 needs a bad `P`-dicritical that is `Q`-infinite (the
sector's bad component is `Q`-bounded); Cor. 4.10 needs `P` a field
generator (not given); OREV86 Remark needs index `mu−1` (`h=0` only); DO98
Theorem 1 needs `mu = 4`; CND13 Thm 2.5 and AL11-MAIN are consistent with the
sector. The published frontier is the sector: LW94's "unsolved case 1 a iv"
is a common dicritical with both degrees `≥ 2`, and DO98 p. 848 states that
the divisor-at-infinity method (splice diagrams, canonical divisor, Jacobian
identity) admits non-Keller solutions from `mu = 9` (Orevkov 1990). Any
exclusion must therefore consume the affineness/`A^2`-ness of the source
(BGV Cor. 11.8, the W16 chart polynomiality), which is what the programme's
Corollary 2 in Section 12 already isolates. Verdict: OPEN; literature
consistent, not closing.

## 7. Adjacent finding for the registry owner (not edited here)

`LEWEBER94-HYP` (docs/literature-statements.yaml) records the standing
hypothesis "f has no critical point" as "strictly stronger than our
`J(P,Q)=kappa`". It is implied by it: `P_x Q_y − P_y Q_x = kappa ≠ 0` at a
point forces `(P_x,P_y) ≠ 0` there. LW94 applies to both components of every
Keller pair. The Main Theorem (p. 379) and the canonical-divisor Proposition
(p. 380) are stated without proof in the Kodai lecture note; the registry
status for them should be UNPROVED-IN-SOURCE (ACM03 Prop. 3.14 and DO98
Lemma 12 supply proofs of the corresponding statements).

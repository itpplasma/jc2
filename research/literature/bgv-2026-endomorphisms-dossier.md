# Borisov--Gabber--Vasiu 2026: theorem-level dossier for the JC2 programme

21 September 2026. Literature dossier, read depth: primary text. Every
statement below marked QUOTED was read verbatim in the PDF at the cited page;
every line marked DERIVED is this dossier's own inference from the printed
proof and is NOT a claim of the paper. Nothing here is a proof of JC2 or a
promotion of any programme node. Terminal verdict for the programme: the paper
supplies structural constraints and one char-p control family; it yields no
contradiction in any live residual. Proposed registry entries are in
`research/literature/bgv-2026-literature-statements-proposal.yaml`; the
authoritative registries `docs/literature-statements.yaml` and
`docs/literature.md` are not edited by this dossier.

## 0. Source passport

* A. Borisov, O. Gabber, A. Vasiu, *On endomorphisms of affine spaces and the
  Jacobian problem*, arXiv:2609.05746v1 [math.AG], 4 Sep 2026 (printed date
  "September 9, 2026"; the authors call the version BGV356.pdf, p. 161).
  176 pages. Local file `literature/borisov-gabber-vasiu-2026-endomorphisms.pdf`,
  sha256 `814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`.
* Read with the helpy PDF text extractor, 4-page windows, all 176 pages
  extracted; Sections 1, 2, 6, 7, 8, 9, 10, 11, 15, 16 (statements), 17, 20,
  22, 25, 26 (Notation 26.12--Cor 26.14), 27, 29, 30 (Theorem 30.1 (1)--(3),
  Remark 30.2, Corollary 30.3), 31 (statements), 34 read at statement level;
  proofs of Theorem 11.2, Corollary 11.4, Corollary 11.8, Theorem 7.3,
  Criterion 10.7, Proposition 10.8, Proposition 27.5, Corollary 27.6 and
  Corollary 29.4 read in full. Sections 3--5, 12--14, 18--19, 21, 23--24, 28,
  32--33 are characteristic-p constructions or set-theoretic preliminaries and
  were only skimmed for characteristic-zero statements.
* Page numbers are the printed page numbers of the PDF (title page = 1).
* Two printing artefacts that matter for citation:
  1. Sections 2 and 11 cite "Theorem 30.1(1), (4), (5), (6)" (pp. 16, 55, 56)
     for the sphere-like surface theorem. The theorem printed as 30.1 (p. 137)
     is the geometric-degree-3 theorem; the sphere-like theorem is printed as
     **Theorem 11.2** (p. 52). All such cross-references are read as
     Theorem 11.2. The existing programme import (review-global-line-51b82ecf,
     Section A) already cites Theorem 11.2(5), consistently.
  2. The proof of Criterion 10.7 (p. 50) ends with "hence part (3) holds", but
     the printed statement has only parts (1) and (2). No part (3) is imported.
* Nothing from this paper is currently in `docs/literature-statements.yaml`
  or `docs/literature.md` (grep for Borisov/Gabber/Vasiu/2609.05746 returns
  nothing). Theorem 11.2(5) and Corollary 11.4(1) are used, unregistered, in
  `research/frontier-prompts-20260921/R1-TUBE/review-global-line-51b82ecf/review.md`.

## 1. Notation map (paper -> programme)

| Paper (Section 2, pp. 8--10; Notation 10.1, p. 47) | Programme |
| --- | --- |
| `e in EE_n(K)`, étale endomorphism, K algebraically closed, any char | Keller map `F=(P,Q): A^2_C -> A^2_C`, `n=2`, `K=C` |
| `deg(e)` geometric degree = `[K_s(x):K_t(x)]` | `mu` |
| `A^n_{K,s}`, `A^n_{K,t}` source/target | `X=Spec B`, `B=C[x,y]`; target `Spec R`, `R=C[U,V]=C[P,Q]` |
| `X_e = Spec A_e`, normalization of `A^n_t` in `Frac(A^n_s)` | `Y=Spec S`, `S` = integral closure of `R` in `L=C(x,y)` |
| `iota_e: A^n_s -> X_e` open embedding (ZMT) | `X subset Y` |
| `psi_e: X_e -> X_e` = (finite `X_e -> A^n_t`) then `iota_e`; "Jacobian variety/surface" | finite `pi: Y -> A^2` followed by the identification `A^2=X subset Y` |
| `Gamma_{psi_e} = X_e \ Im(iota_e)` | `M = Y \ X`, union of missing primes `M_j` |
| `rho(e) = |Irr(Gamma_{psi_e})|` "class rank"; footnote 4: `Cl(X_e) = Z^{rho(e)}` | number of missing primes; `Cl(Y) = (+) Z[M_j]` |
| `X_e^et` étale locus of `psi_e`; `rho^et(e)` = missing components with generic point in `X_e^et` | `X` union the missing primes with `a_j = 1` |
| `N_e = psi_e(Gamma_{psi_e})` non-proper locus; `nu(e) = |Irr(N_e)|` | `D = pi(M)`, the complete reduced nonproper divisor |
| `N_e^{n-et} = psi_e(X_e \ X_e^et)`; `nu_{n-et}(e)` | branch curve `pi(Ram)`, `Ram = sum (a_j-1) M_j` |
| `Gamma_e = A^n_t \ Im(e)`, `phi(e) = |Gamma_e|` | missed points |
| `F(e)` = set of non-generic fibre cardinalities | fibre-count set |
| `S^2_Y := Im(iota_e) union Y` for `Y in Irr(Gamma)` (Def 11.6) | `X union M_j` (the "canonical open affine cover") |
| sphere-like surface (Def 2.10) | connected affine normal surface containing `A^2` with irreducible complement |
| `q(Sigma)` (Thm 11.2(2)) | multiplicity of `M_j` in the polar fibre of the coordinate projection; DERIVED: `q = -v_{M_j}(x)` when `x` has a pole along `M_j` |
| "line bundle over `P^1`" | used for Zariski-locally trivial `A^1`-bundles: p. 16 calls `S^2 = P^1 x P^1 \ Delta` "a line bundle over `P^1`", Remark 25.6 (p. 115) identifies it with the non-trivial torsor under `O(-2)`. Read "line bundle" as "`A^1`-bundle/torsor", never as "has a zero section" |

The paper's canonical divisor of `X_e` is never discussed; no statement on
`K_Y` is available from it. Its only class-group statement is footnote 4.

## 2. Foundational statements that apply verbatim over C, n = 2

**BGV-L6.2 (Lemma 6.2, p. 28), QUOTED.** "Let d in QF_n(K). Then ... (1) The
endomorphism d is universally open. (2) The complement Gamma_d is closed and
either empty or of codimension at least 2. In particular, it is empty if n=1
and it is finite if n=2. (3) Viewing d^# as an inclusion, inside
K_s(x_1,...,x_n) we have K_t[x_1,...,x_n] = K_s[x_1,...,x_n] cap
K_t(x_1,...,x_n). (4) We have d in GA_n(K) iff d is birational". Adapter: a
Keller map is étale hence quasi-finite; (2) gives the missed set finite, (3)
gives `R = B cap K`, (4) gives `mu = 1 iff F` is an automorphism. Classical
(the paper attributes (2) to a variation of Razar). Registry: STACKS-0BCV
covers the codimension-one complement; (3),(4) are not in the registry.

**BGV-N10.1 (Notation 10.1, pp. 47--48), QUOTED.** "We have N_e = empty iff
Gamma_{psi_e} = empty iff iota_e is an isomorphism ... and iff e is finite. If
N_e != empty, then ... N_e = psi_e(Gamma_{psi_e}) is equidimensional of
dimension n-1. In general, the inequalities nu(e) <= rho(e) <= nu(e)[deg(e)-1]
hold and N_e is the smallest (hence reduced) closed subscheme of A^n_{K,t}
such that e is finite étale over A^n_{K,t} \ N_e. Similarly, N_e^{n-et} is
equidimensional of dimension n-1, the inequalities nu_{n-et}(e) <= rho(e) -
rho^et(e) <= nu_{n-et}(e)[deg(e)-1] hold ... Moreover, ... N_e^{n-et} subset
N_e and nu_{n-et}(e) <= nu(e)." Adapter: `|Irr(D)| <= #missing primes <=
(mu-1)|Irr(D)|`; branch curve is contained in `D`. One global missing prime
forces `D` irreducible. NEW to the registry.

**BGV-R10.2/E10.3 (Remark 10.2, Example 10.3, p. 48), QUOTED.** "if e is
non-finite (i.e., if F(e) != empty), then F(e) cap N* is non-empty"; "If
upsilon(e) = deg(e)-1, then psi_e is étale above the generic points of
irreducible components of N_{upsilon(e)}(e) and thus rho^et(e) >= ... >= 1; if
moreover, F(e) = {deg(e)-1}, then X_e is a finite étale cover of A^n_{K,t} by
the purity of the branch locus". Adapter over C: a non-finite Keller map has a
non-generic fibre of positive cardinality; if some fibre has exactly `mu-1`
points then an unramified missing prime (`a_j = 1`) exists; `F(e) = {mu-1}`
would make `Y -> A^2_C` finite étale, impossible for `mu > 1` (DERIVED, via
simple connectivity of `A^2_C`, not stated in the paper). NEW.

**BGV-E10.4 (Example 10.4, pp. 48--49), QUOTED.** "W_e^{0+} := A^n_{K,s}
x_{e,A^n_{K,t},psi_e} X_e ... Let W_e^0 := W_e^{0+} \ Im(1 x iota_e); ... W_e^0
is equipped with a finite surjective morphism f_e^0: W_e^0 -> A^n_{K,s} which
is generically étale of degree deg(e)-1 and flat in codimension at most 2.
Note that psi_e is regular (resp. étale) above Im(e) iff W_e^0 is regular
(resp. iff f_e is étale)." Adapter: this is the companion cover of
`docs/conductor-companion-intersection.md` (fibre product minus the diagonal
section), degree `mu-1` over the source. NEW to the registry; the programme's
companion construction is an INDEPENDENT-REDERIVATION of a standard object.

**BGV-P10.8 (Proposition 10.8, p. 50), QUOTED.** "Let e in EE_n(K). (1) We
have Gamma_e subset Sing(N_e) union [Reg(N_e) cap psi_e(X_e \ X_e^et)]. (2) If
psi_e is étale, then Gamma_e subset Sing(N_e)." Preceding sentence: "If
char(K) = 0 and e in EE_n(K), then Gamma_e subset Sing(N_e) by [Je], Cor. 1.2."
Adapter: over C the missed points are singular points of `D` (Jelonek); the
paper's own statement is the weaker characteristic-free version. Consistent
with the reviewed residual where every node of `D` is a missed point.
Registry: Jelonek is cited (JEL93-T15) but not this corollary.

## 3. Structure of the normalization Y and of each X union M_j

**BGV-L11.1 (Lemma 11.1, p. 51), QUOTED.** "Let X be a connected affine normal
surface over K with an open embedding iota: A^2_K -> X. For a projection
pi: A^2_K -> A^1_K, let chi(pi): A^2_K -> P^1_K be its composite with the open
embedding A^1_K subset P^1_K. Then ... (1) There exists a unique morphism
chi(pi)_X: X -> P^1_K such that chi(pi)_X o iota = chi(pi) ... (2) For each
Y in Irr(X \ Im(iota)), the restriction of chi(pi)_X to Y is constant."
Proof detail (p. 53, proof of Thm 11.2): "As X is separated, its local ring
O_{X,Q} at a point Q in Y(K) cannot dominate its local ring O_{X,iota(gamma_1,
gamma_2)} ..., hence beta_1 beta_2 = 0", i.e. at least one coordinate takes
the value infinity on Y. Adapter: `x` and `y` extend to `Y -> P^1`, each is
constant on every `M_j`, and for every `M_j` at least one of `v_{M_j}(x)`,
`v_{M_j}(y)` is negative. Hypotheses: none beyond normal affine connected,
any K, any char. NEW.

**BGV-T11.2 (Theorem 11.2, pp. 52--55), QUOTED.** "Let X be a connected affine
normal surface over K with an open embedding iota: A^2_K -> X. Assume that
Y := X \ Im(iota) is irreducible (i.e., X is a sphere-like surface). Then
(1) There exists an A^1-fibration Sigma: X -> P^1_K such that Im(iota) =
Sigma^{-1}(A^1_K) (hence Y = Sigma^{-1}(1:0)_red) and the induced morphism
Sigma^{-1}(A^1_K) -> A^1_K is a line bundle. (2) Let q(Sigma) in N* be the
multiplicity of Y in Sigma^{-1}(1:0). We have q(Sigma) = 1 iff Sigma is a line
bundle. (3) ... there exists a finite flat morphism c: C -> P^1_K with C a
smooth connected complete curve ... (3.a) The normalization of X x_{Sigma,
P^1_K,c} C has an affine open cover formed by line bundles over C. ...
(3.c) If char(K) does not divide q, then we can take c: P^1_{K,s} -> P^1_{K,t}
to be defined by the rule (x:y) -> (x^q:y^q) (hence C = P^1_K, |c^{-1}(1:0)|
= 1, and Frac(c) is cyclic). (4) The curve Y is rational with one point at
infinity. (5) We have Y = A^1_K. (6) We have |Sing(X)| <= 1. (7) If char(K)
does not divide q and |Sing(X)| = 1, then the singularity of X is a quotient
singularity by a subgroup of the cyclic group Z/qZ. (8) If char(K) | q and
|Sing(X)| = 1, then the singularity of X is a quotient singularity by a finite
group. (9) Each singularity of X is rational. (10) If char(K) = 0 and
|Sing(X)| = 1, then the singularity of X is log-terminal."
Proof of (2), p. 53: "If q = 1 ... then Sigma is an A^1-line bundle over
P^1_K by [KM], Thm. 1 and thus a line bundle by [BCW1], Thm. 4.4. So ... X is
regular and Y = A^1_K". Proof of (5)--(7), p. 54: "we choose c as in part
(3.c), so c is a finite Galois cover over P^1_{K,t} \ {(1:0),(0:1)} of Galois
group G = Z/qZ. Hence Sigma_1: X_C^n -> X is a finite Galois cover over the
complement of Sigma^{-1}(0:1) union B in X, where B is a finite subset of
Y(K). ... X = (X_C^n)^G ... there exists a unique point P_i in Y_i(K) such
that the stabilizer of P_i in G_i is non-trivial ... Sing(X) subset
{Sigma_1(P_i)}".
Adapter to each `X union M_j` (affine by Cor 11.4(2)): `Sigma` is the extension
of a source coordinate `u in {x,y}` with a pole along `M_j`; `q = -v_{M_j}(u)`
(DERIVED from (1): the fibre over infinity is the polar divisor of `u`). Over
C, (3.c),(7),(9),(10) always apply. Remark 11.3(2)--(3) (p. 55): "(1), (4),
and (6) in general and (5) in the case when X is regular are proved in [Mi3],
Sect. 2 and Lem. 1 provided char(K) = 0"; "If char(K)=0 and |Sing(X)|=1, then
the fact that the singularity of X is rational was first proved in [Mi3],
Thm. 1(1) and it also follows from ... [FZ], Thm. 0.3 or 1.12". Registry:
(5) is already used in review-global-line (unregistered); (1),(2),(3.c),(6),
(7),(9),(10) are NEW. DERIVED consequence: the quotient in (7) is by the
stabilizer `G_i`, which acts on a regular germ (`X_C^n` is covered by
`A^1`-bundles over `P^1`) and freely off `P_i` (the cover is étale over
`Y \ B` and over `Im(iota) \ Sigma^{-1}(0:1)`), so a singular point of
`X union M_j` is a cyclic quotient singularity of order `n = q/s` dividing
`q`, where `s` is the number of components of the fibre of `X_C^n` over
infinity; `X union M_j` is regular iff `s = q`.

**BGV-C11.4 (Corollary 11.4, p. 55), QUOTED.** "Let X be a connected affine
normal surface over K with an open embedding iota: A^2_K -> X which is not
surjective. Then (1) Each connected component of X \ Im(iota) is irreducible
and isomorphic to A^1_K. (2) Let Y in Irr(X \ Im(iota)). The union S^2_Y :=
Im(iota) union Y is an open affine subvariety of X and we have |Y cap
Sing(X)| <= 1." Adapter: missing primes pairwise disjoint smooth affine
lines; `X union M_j` affine; at most one singular point of `Y` on each `M_j`.
(1) already used in review-global-line; (2) NEW. Agrees with the programme's
author-level Theorem QS(a),(b) in
`docs/ramification-controls-normalization-singularities.md` and with
Borisov's earlier Theorem 3.4 credited there.

**BGV-C11.5 (Corollary 11.5, p. 55), QUOTED.** "X is a sphere-like surface iff
there exists a surjective A^1-fibration Sigma: X -> P^1_K with all fibers
irreducible and with at most one non-reduced fiber." NEW, adapter as above.

**BGV-T7.3 (Theorem 7.3, p. 39), QUOTED.** "Let e in EE_n(K) with n >= 2. Let
Y = Spec R be an open affine subvariety of X_e that contains Im(iota_e).
(1) The following statements are equivalent. (1.a) We have Y subset X_e^et.
(1.b) The generic points of the irreducible components of Y \ Im(iota_e)
belong to X_e^et. (1.c) We have Y = Reg(Y) and T_Y is trivial (i.e., Y in
Triv(X_e)). (1.d) The tangent bundle T_{Reg(Y)} over Reg(Y) is trivial.
(1.e) We have Y = Reg(Y) and ciedim(Y) in N. ... (3) The open regular subset
X_e^et of X_e is a maximal element of Triv(X_e). ... (5) We have the
relations rho^et(e) = rho^et(X_e^et) <= rho^et(X_e). (6) If psi_e is regular
but non-étale, then ciedim(X_e) = infinity." Proof of (1.d)=>(1.a), p. 39:
the determinant of `T(psi_Z)` "is a global function on Z that maps to
O(Im(iota_e)) = K*". Proof of (5): "Cl(X_e^et) = Z^{rho^et(e)}".
Adapter over C: (1.b)<=>(1.c) applied to `Y_j := X union M_j` says `a_j = 1`
iff `Y_j` is regular with trivial tangent bundle; hence every missing prime
with `a_j >= 2` carries either a singular point or a non-trivial tangent
bundle of `Y_j`. For `mu > 1`, `pi` is not étale (`A^2_C` simply connected),
so `Y` is never regular-with-trivial-tangent-bundle, and if `Y` is regular
then `Y` is not a complete intersection in any affine space ((6); the paper's
wording is "psi_e regular", i.e. `X_e` regular). The étale locus `X union
{M_j : a_j = 1}` is affine, regular, with trivial tangent bundle and a
complete intersection (Theorem 7.2(2), p. 37: "ciedim(X) in N iff T_X is
trivial"). Consistency check (DERIVED): `K_Y = sum (a_j-1) M_j` in `Cl(Y) =
(+) Z[M_j]` vanishes iff all `a_j = 1`, matching (1.c). NEW.

**BGV-Crit10.7 (Criterion 10.7, p. 50), QUOTED.** "Suppose that n >= 2. Let
e in EE_n(K). For Z in Irr(X_e \ X_e^et) let m_Z be the multiplicity of Z in
psi_e^{-1}(psi_e(Z)). Let Irr_t(X_e \ X_e^et) := {Z ... | char(K) does not
divide m_Z, Z -> psi_e(Z) is generically étale}. Let Y in Irr_t(X_e \ X_e^et).
Then (1) Let Q in Y(K) be a point such that we have psi_e(Q) in
Reg(psi_e(Y)). We assume that for each Z in Irr(X_e \ X_e^et) with Z not in
Irr_t(X_e \ X_e^et) or psi_e(Z) != Y we have Q not in Z(K). Then Q in
Reg(X_e). (2) If Irr(X_e \ X_e^et) = Irr_t(X_e \ X_e^et), then Sing(X_e)
subset psi_e^{-1}(union_{W in Irr(N_e^{n-et})} Sing(W)) cap (X_e \ X_e^et)."
Footnote 16: "If n = 2, the second condition always holds by Corollary
11.4(1) below." Proof: "we can identify R = K[[x_1,...,x_n]] in such a way
that x_1 = 0 defines the inverse image of psi_e(Y) to Spec R. The hypotheses
imply that the morphism Spec A -> Spec R is tamely ramified in codimension 1
and becomes etale after inverting x_1. From Abhyankar's Lemma for regular
divisors (see [Stacks2]) we get that S = R[t]/(t^{m_Y} - x_1), hence S is
regular." (The printed "psi_e(Z) != Y" is read as "psi_e(Z) != psi_e(Y)".)
Adapter over C, n = 2: all hypotheses of (2) hold (tame, residue extensions
separable), so `Sing(Y) subset pi^{-1}(union_j Sing(D_j)) cap M` where `D_j`
runs over the components of the branch curve `pi(Ram)`; a point of `M_j`
lying over a regular point of the irreducible curve `pi(M_j)` is a regular
point of `Y`. DERIVED sharpening (same Abhyankar argument, with `x_1` the
local equation of the image of the branch of `M_j` at `Q`, since `Ram` is
supported on `M` and `M_j` is smooth): `Y` is regular at every `Q in M_j`
whose image branch is a smooth branch of `pi(M_j)`, e.g. at points over
ordinary nodes; a singular point of `Y` can only lie over a point where
`M_j -> pi(M_j)` is locally not an immersion (a singular branch such as a
cusp). NEW.

**BGV-C11.8 (Corollary 11.8, pp. 56--57), QUOTED.** "For a non-finite e in
EE_2(K) let X_e = union_{Y in Irr(Gamma_{psi_e})} S^2_Y be the canonical open
affine cover ... (1) The following three statements are equivalent. (1.a)
The open subvariety S^2_Y is contained in the étale locus X_e^et of psi_e.
(1.b) The generic point eta_Y of Y belongs to X_e^et. (1.c) The tangent
bundle T_{S^2_Y} over S^2_Y is trivial. ... (3) The open subvariety X_e^et of
X_e is affine regular, contains Im(iota_e) = Im(psi_e), and the complement
X_e^et \ Im(iota_e) is a disjoint union of rho^et(e) irreducible components
of Gamma_{psi_e} isomorphic to A^1_K. (4) The complement X_e \ Im(iota_e) is
a disjoint union of rho(e) irreducible components of Gamma_{psi_e}
isomorphic to A^1_K. (5) If Y subset X_e^et then S^2_Y is regular, and if
Y subset X_e \ X_e^et then |Sing(S^2_Y)| <= 1. (6) We have |Sing(X_e)| <=
rho(e) - rho^et(e). (7) If Y in Irr_t(X_e \ X_e^et) is such that psi_e(Y) =
A^1_K, then Y subset Reg(X_e)." Adapter over C: (4) is the disjoint-lines
statement; (5),(6): at most one singular point per ramified missing prime,
none on unramified ones, `|Sing(Y)| <= #{j : a_j >= 2}`; (7): if the image
curve `pi(M_j)` is smooth (`= A^1`) then `Y` is regular along `M_j`. NEW
except (4).

**BGV-C11.10 (Corollary 11.10, p. 58; Definitions 2.10 p. 16, 11.9 p. 57),
QUOTED.** Sphere-like surfaces are classified as "(1) a pseudo-sphere if it is
not regular; (2) a quasi-sphere if it is regular but its tangent bundle is
non-trivial; (3) an almost sphere if it is regular with trivial tangent
bundle and X not = S^2_K; (4) a sphere if it is isomorphic to S^2_K", with
`S^2_K = Spec K[x,y,z]/(x^2 - x + yz)` (p. 14). "the canonical open affine
cover of X_e by sphere-like surfaces associated to iota_e consists of exactly
rho_1(e) spheres, rho_2(e) almost spheres, rho_3(e) quasi-spheres, and
rho_4(e) pseudo-spheres" with `rho_3 = rho - rho^et - |Sing(X_e)|`, `rho_4 =
|Sing(X_e)|`. Adapter over C: for each missing prime, `X union M_j` is a
pseudo-sphere (singular, `a_j >= 2`), a quasi-sphere (regular, `a_j >= 2`),
or an almost sphere/sphere (`a_j = 1`). NEW.

**BGV-T8.8/C8.10/P9.3 (Theorem 8.8 p. 44, Corollary 8.10 p. 46, Proposition
9.3 p. 47), QUOTED (statements).** Theorem 8.8: for a normal flat model `X` of
`P^1_K` over a DVR `D` "such that Psi_K([X]) = {O}" (one divisorial valuation
in the special fibre), "(2) The flat model Spec(K[t] cap O) of A^1_K has at
most one singular point. (3) The flat normal model X of P^1_K has at most two
singular points." Corollary 8.10: for `R = k[[x]] -> S` generically finite
Galois with group `G` acting on `S[t]`, "S[t]^G has at most one singular
point". Proposition 9.3: "Let D be a discrete valuation ring. Let R be a
D-subalgebra of Frac(D)[t] which is of finite type over D. Then the
normalization R^n of R has only rational singularities." Adapter: these are
the local mechanisms behind Theorem 11.2(6),(9); they apply to the
completed-base fibration `X union M_j -> P^1` at infinity. NEW; no direct
consumer.

**BGV-T29.3/C29.4 (Theorem 29.3 p. 136, Corollary 29.4 p. 137), QUOTED.**
Theorem 29.3: "Let (n,m) in (N* \ {1})^2 and R := K[x_1,...,x_n]. Let B be
the normalization of R in a finite field extension K_0 of K(x_1,...,x_n) of
degree m. Then (1) (Hochster) The short exact sequence 0 -> R -> B -> B/R ->
0 of R-modules splits. (2) If n = 2, then the R-module B/R is a free of rank
m-1 and we have edim(Spec B) <= m+1." Corollary 29.4: "Let e in EE_2(K) be
such that Psi_e is non-étale. Then (1) We have edim(X_e) in [4, deg(e)+1]. In
particular, deg(e) >= 3 and, if deg(e) = 3, then edim(X_e) = 4. (2) If psi_e
is regular, then edim(X_e) in {4,5}." Adapter: `S = R (+) R^{mu-1}` as
`R`-modules and `Y` embeds in `A^{mu+1}`. CAVEAT on the lower bound: the
printed proof of `edim >= 4` says "If edim(X_e) = 3, then X_e is a
hypersurface ..., hence a complete intersection, and this contradicts
Corollary 27.6(3)", but Corollary 27.6(3) (p. 126) is stated over `k` of
characteristic `p` for regular `A_e`; over C the corresponding tool is
Theorem 7.3(6), which also needs `X_e` regular. Import `edim(Y) >= 4` only
for regular `Y`; for singular `Y` the printed argument is incomplete. NEW.

## 4. Degree and existence constraints on finite maps Y -> A^2

**BGV-L15.1 (Lemma 15.1, p. 68), QUOTED.** "Let e := e(g_1,...,g_n) in
End_n(K) ... be such that q := prod deg(g_i) > 0. For i let h_i be the
homogeneous component of g_i of degree deg(g_i). Then (1) If e in D_n(K),
then deg(e) <= q. (2) If the only solution in K^n of the homogeneous system
h_1 = ... = h_n = 0 is (0,...,0), then e is finite. Moreover, if e in
QFE_n(K), then deg(e) = q." Adapter: `mu <= deg P deg Q`; if the leading
forms of `P,Q` have no common projective zero then `F` is finite (so `M =
empty`) with `mu = deg P deg Q`. Classical (Bezout). Not in the registry as
such; JEL93-T15's degree bound is a different statement.

**BGV-R26.13 (Notation 26.12, Remark 26.13, Corollary 26.14, p. 121),
QUOTED.** "let D_n be the set of all pairs (m,q) in (N* \ {1})^2 such that
m <= q^n ... and {e in EE_n(C) | deg(e) = m, pi(e) <= q} = empty." "The
classical Jacobian Conjecture in dimension 2 is equivalent to the identity
D_2 = {(m,q) in (N* \ {1})^2 | m <= q^2}. From [Z], Thm. 6.12 we get that
{2,3,4,5} x (N* \ {1,2}) subset D_2. If q ... is small, say q = 2 by [Wa2],
Thm. 62 (based on [Moh1], Sect. 6 and [Wa1] one could take q <= 100 and based
on [Ng], Thm. 3.6 one could take q <= 104), then [2,q^2] x {q} subset D_2."
Corollary 26.14(2): "There exists a smallest prime p_{n,m,q} such that for
each algebraically closed field kappa with char(kappa) >= p_{n,m,q}, the set
{e in EE_n(kappa) | deg(e) = m, pi(e) <= q} is empty." Adapter: over C,
`mu not in {2,3,4,5}` is attributed to Zoladek [Z] Thm 6.12 (registry has
Zoladek 2008 as chart technology only, not this theorem); the moduli
specialization says a char-0 exclusion of `(mu, algebraic degree)` pairs
holds in all large characteristics. Also p. 18: "In [Mos2], Thms. 3.2 and 3.3
it is claimed that there exists no e in EE_2(C) with deg(e) a prime number.
We do not know other general works on geometric degrees at least 3 for
n = 2." (The paper marks the prime-degree claim as "claimed", not
established.) SECONDARY for the Zoladek/Moskowicz content.

**BGV-C30.3 (Corollary 30.3, p. 146), QUOTED.** "Suppose that char(K) not in
{2,3}. Let e in EE_2(K) be such that deg(e) = 3. Then ... for each
irreducible component Y of N_e^{n-et}. (1) There is no a in GA_2(K) such
that a(Y) is the zero locus x_1 = 0 in A^2_K. (2) We have char(K) != 0, i.e.,
char(K) >= 5." Adapter: an independent proof that `mu = 3` is impossible over
C (via Theorem 30.1's `S_3` structure and the Abhyankar--Moh--Suzuki line
theorem). Redundant with Zoladek for the programme. NEW.

**BGV-P27.2/C27.3 (Proposition 27.2, Corollary 27.3, pp. 124--125), QUOTED,
characteristic p only.** "There exists no connected finite étale cover X of
A^n_k which is either of degree m in [2,p-1] or Galois of degree at least 2
and prime to p." Corollary 27.3(2): "If the field extension k_t(x) ->
k_s(x) induced by e^# is Galois, then the finite morphism X_e -> A^n_{K,t} is
Galois with deg(e) in {1} union pN* and hence psi_e is étale." Page 125: "the
classical results of Wright ... and Razar ... in characteristic 0 ... follow
also directly from Corollary 27.3(1) and (2) (respectively) ... the proof of
Corollary 27.3 applies over K as well". Adapter over C (DERIVED from the
printed proof of 27.3(2), which uses only Lemma 6.2(2), ZMT and purity): if
`L/K` is Galois then `Y -> A^2_C` is finite étale, hence `mu = 1` (Razar's
theorem). Registry: Razar 1979 is bibliographic only; AUDIT-MIY-PSEUDO-GALOIS
records the same Galois-implies-étale mechanism from Miyanishi.

**BGV-L6.8 (Lemma 6.8, p. 31), QUOTED.** "Suppose that char(K) = 0. Then e
is an automorphism iff it is a quasi-automorphism." Definition 6.7 (p. 30):
quasi-automorphism iff "There exists {y_1,...,y_n} in A_n(K) such that
D_{y_i}(Im(e^#)) subset Im(e^#) for each i". Adapter: if for some polynomial
coordinate system `(y_1,y_2)` of `C[x,y]` both partial derivatives map
`C[P,Q]` into itself, then `C[P,Q] = C[x,y]`. NEW; no consumer.

## 5. Jacobian-problem reductions proved in the paper (all characteristics)

**BGV-D22.2/L22.5 (Definition 22.2, Lemma 22.5, p. 103), QUOTED.** "We say
that e has type (resp. strong type or weak type) <= m if there exists a smooth
morphism (resp. a projection or a morphism) pi: A^n_{K,s} -> A^m_K such that
the product morphism pi x e: A^n_{K,s} -> A^m_K x A^n_{K,t} is quasi-finite,
is birational to the Zariski closure Im(pi x e) of its image, and has the
property that for each irreducible component Y of the closed subvariety
(pi x e)^{-1}(Sing(Im(pi x e))) of A^n_{K,s} of dimension n-1 we have
e^{-1}(e(Y)) = Y." Lemma 22.5: "Each e in EE_n(K) has weak type <= 2."

**BGV-P27.5 (Proposition 27.5, p. 125), QUOTED.** "Let e in EE_n(K) be of
weak type 1 in the sense of Definition 22.2. Then (1) If char(K) = 0, then
e in GA_n(K). (2) If char(K) = p, then Conjecture 2.11 holds for e." Proof
core: with `f` the irreducible equation of the image hypersurface (degree
`deg(e)` in `x_0`), the divisor of `f_{x_0}(g_0,...,g_n)` is `sum q_i Y_i`
with `e^{-1}e(Y_i) = Y_i`, so `f_{x_0} = beta prod h_i^{q_i}` modulo `f`,
"and by reasons of degrees in x_0 it follows that f_{x_0} = beta prod h_i^{q_i}
has degree 0 in x_0. Thus deg(e) = 1 if char(K) = 0". Section 2, p. 18,
phrases the hypothesis as: "e in EE_n(K) factors as the composite of a
quasi-finite morphism A^n_K -> A^{n+1}_K which is a locally closed embedding
at points of codimension 1 outside a specific finite subset with a projection
A^{n+1}_K -> A^n_K on the last n coordinates"; it "generalizes [Fo1], Thm. 1
which assumes ... that the morphism A^n_K -> A^{n+1}_K is actually a closed
embedding." Adapter (n = 2): choose `z in C[x,y]` with `L = K(z)`; let `Z
subset A^3` be the closure of the image of `(z,P,Q)` and `f(x_0,U,V)` its
equation. If every curve `Y_i subset A^2` on which `f_{x_0}(z,P,Q)` vanishes
satisfies `F^{-1}(F(Y_i)) = Y_i` (the target curve `F(Y_i)` has no other
source curve above it), then `F` is an automorphism. The hypothesis fails in
general precisely because the retained preimage of a nonproper or
discriminant curve can be reducible; the paper offers no way to force it.
NEW; consumer: none yet (see Section 8).

**BGV-C27.6 (Corollary 27.6, p. 126), QUOTED, stated over k.** "(1) If the
k_t[x]-algebra A_e is generated by 1 element, then psi_e is étale and
Conjecture 2.11 holds for e." Proof: "The Zariski closure of Im(pi x e) in
A^1_k x A^n_{k,t} is X_e itself; so e is of weak type <= 1". DERIVED
characteristic-zero instance (the printed proof uses only Proposition 27.5,
which is stated for all K, and normality of `X_e`, which makes the singular
locus of the model have codimension 2 so the divisorial condition is
vacuous): if the normalization `S` is monogenic over `R`, i.e. `S = R[z]`
for one `z in S`, then `mu = 1`. Equivalently, for `mu > 1` the `R`-algebra
`S` is never generated by one element, although `S` is `R`-free of rank `mu`
(Theorem 29.3(2)). This DERIVED statement is not printed for `K = C`.

## 6. Iterates (characteristic-free)

**BGV-T16.8/P16.15 (Theorem 16.8 p. 72, Proposition 16.15 p. 78), QUOTED.**
"Let e: X -> X be a quasi-finite endomorphism of a variety over K. Then (1)
We have iota(e) in N." "Let e: X -> X be an endomorphism of a variety over K
of dimension at most 2. If Gamma_e is finite, then iota(e) in N." Page 17:
"Previously, this was known only when K = C ..., X is affine, and e is
universally open with Gamma_e finite (see [PNCG], Thm. 1)." Adapter: for a
Keller map over C the images of the iterates stabilize; already known over C
by [PNCG]. Not a constraint on the missing divisor. Not proposed for the
registry.

## 7. Characteristic-p controls: what the formal structure alone cannot exclude

These are existence results over an algebraically closed field `k` of
characteristic `p`; they are NOT statements about C. They matter as controls:
any programme argument that never uses characteristic zero (simple
connectivity of `A^2_C`, Euler characteristics, meridian/braid monodromy,
Nori) cannot exclude the configurations below.

**BGV-T2.4 (Theorem 2.4, p. 10), QUOTED.** "(2) Let the triple (m,q,s) ...
with p^q >= s+1. Then there exists e in EE_2(k) defined over F_{p^q} and with
invariants deg(e) = pm, phi(e) = s, psi_e étale, rho^et(e) = rho(e) =
(pm-1)(s+1) ... (3) Let (m,q) ... be such that p divides mq. Then there
exists e in EE_2(k) defined over F_p with invariants deg(e) = mq, phi(e) =
mq-1, F(e) = {0,1,mq-1} ... and psi_e regular. If mq > 2 we have iota(e) =
1, rho^et(e) = mq-1, rho(e) = mq, and psi_e is non-étale". Section 2, p. 15:
for `(f,g) in Theta^1_{k,m}`, `X_{e_{f,g,k}} = S^2_{f,g,k} = Spec k[x,y,z]/
(x f(x) + y g(y) z)` (smooth hypersurface), with complement `(pm-1) z(tg)`
copies of `A^1_k`. Fact 2.9 (p. 15): "there exists a (monic) connected
smooth hypersurface in A^3_K which is the disjoint union of A^2_K and of m
copies of A^1_K and which is a finite flat cover of A^2_K of degree 2".
Control content: in char p there are Keller maps whose normalization is a
smooth hypersurface with trivial tangent bundle, an étale finite map to
`A^2`, and arbitrarily many missing lines (T2.4(2)); and Keller maps with a
regular normalization, exactly one ramified missing prime and `mq - 1`
unramified ones (T2.4(3), `mq > 2`; Remark 20.4, p. 93: the ramified
component `Y_e` has `S^2_{Y_e}` smooth, a quasi-sphere).

**BGV-E20.3 (Example 20.3, p. 93), QUOTED.** "Let l in N. We take g such that
z(tg) = l. ... N_e is the zero locus y g(y) = 0 and hence it is smooth and
isomorphic to l copies of A^1_k. In particular, if l = 1 ..., then N_e = A^1_k
is smooth and integral and therefore the Nollet--Xavier Conjecture over C
... becomes false over k even for n = 2." Control content: a smooth
irreducible nonproper curve `D = A^1` with one missing line over it is
realized in char p (with `psi_e` étale). Over C, Jelonek's `Gamma_e subset
Sing(N_e)` plus BGV-C11.8(7) show such a configuration forces `Y` regular
along `M` and `Gamma_e = empty`; it is not excluded by these statements.

**BGV-T2.7/C2.11 (Theorem 2.7 p. 11, Conjecture 2.11 p. 18, Theorem 2.12
p. 19), QUOTED.** Finite étale Galois covers of `A^2_k` with group
`SL_2(F_{p^q})` exist (2.7(1)); Adjamagbo's characteristic-p Jacobian
conjecture "If e in EE_n(k), then deg(e) in {1} union pN*" is false for all
`n >= 2` (Theorem 28.6, Corollary 28.7); "Suppose that p = 2. Then for each
(n,m) ... there exists e in EE_n(k) with deg(e) = m." Control content: the
geometric degree of a char-p Keller map is unconstrained; any degree
argument for C must use characteristic zero.

## 8. Open problems and what the authors say remains

* Conjecture 1.1 (p. 3): "Each complex Kraus-Keller map in dimension 2 is
  surjective." Stated as an implicit folklore conjecture, open.
* Conjecture 1.4 (p. 4): weak Jacobian conjecture in large characteristic;
  "its validity implies the classical Jacobian Conjecture. At this time we
  cannot prove or disprove it." Question (3), p. 5: "Can some of our examples
  and methods be used to prove or disprove the Surjectivity Conjecture over C
  in dimension 2?"
* Page 20: "In characteristic 0 there exist étale endomorphisms of surfaces
  that are not automorphisms ... but it seems that all of them are surjective
  (and in most cases one even expects that they are finite, see [Mi6],
  Sect. 4)."
* P7 (p. 158): "Given e in EE_n(K) and an open embedding iota: A^n_K -> X_e,
  is it true that Im(iota) subset X_e^et?" and whether every smooth affine
  surface containing `A^2_k` is an open subvariety of some `X_e`.
* P14 (p. 159): classify smooth affine surfaces with a proper open `A^2`,
  their embedding dimensions in `{3,4,5}` and complete-intersection status.
* P18 with Remark 34.8(1) (p. 159): "If e in EE_n(K), is it true that
  Sing(X_e) subset union_{(Y,Z) ..., Y != Z} Y cap Z?" "For n = 2, if this is
  true then Sing(X_e) = empty by Corollary 11.4(1), so X_e is regular." The
  authors therefore leave OPEN, in every characteristic, whether the
  normalization of a plane Keller map can be singular. The programme's
  Theorem QS restricts but does not exclude such points; BGV neither exclude
  nor exhibit one for `n = 2`.
* Remark 25.5 (p. 115): "Assume char(K) = 0. For l in N, we do not know if
  there exist étale morphisms A^2_K -> S^2_{t-1,t^l,K} with finite
  complements (cf. [Mi5], Lem. 1.9(2) which proves that generically Galois
  étale morphisms ... with finite complements do not exist)."
* Conjecture 34.11 (p. 160): for `char(K) = 0`, `n >= 3`, `deg e(g_1..g_n)
  <= prod_{i=1}^{n-1} deg(g_i)`, described as "what [Zh], Introd., Thm. for
  n = 2 would become for n >= 3" (the `n = 2` statement is attributed to
  [Zh] and was not verified here).

## 9. Which of the five bottlenecks it touches

Reviewed programme inputs used below: the one-bad reduction of
`review-global-line-51b82ecf` (actual Keller source, complete irreducible
`A^1`-normalized divisor `D` with `N >= 1` ordinary nodes and one unibranch
multiplicity-two point; `mu = 2e`, retained degree `d = e`, one missing prime
`M` of residue degree one and normal index `a = e`, `M = A^1`, local
normalizer germ `z^2 = u^v` at the unibranch point with `v = 1`), and the
author-level Theorem QS of `docs/ramification-controls-normalization-
singularities.md`. Notation warning: the PLAN's H_B gate writes `2e-1 | q`
for a target-cusp exponent; BGV's `q = q(Sigma)` is the pole order of a
source coordinate along `M`. They are different integers.

**H_A (retained pullback curve `E subset Y`, same-tube/no-fixed-sheet).**
No theorem of the paper concerns a retained curve, a tube, a fixed sheet, or
the monodromy of `pi`. What it adds is ambient structure only: `Y_M := X
union M` carries the `A^1`-fibration `Sigma` extending a coordinate `u` with
`v_M(u) < 0` (Theorem 11.2(1)); the fibres over `A^1` are the coordinate
lines `u = c`, which are closed in `Y_M` and disjoint from `M`; hence the
closure of `E` meets `M` only if `u|_E` is non-constant, and every closure
point of `E` on `M` lies over a singular point of `D` (Criterion 10.7 does
not apply to `E`; this last clause is the programme's own fact that `E` and
`M` meet only in fibres over `Sing(D)`, not a BGV statement). Remark 11.7(2)
(p. 56) gives the concrete model: "Z_e(pi_1,pi_2) [the Zariski closure of
the image of chi(pi_1) x chi(pi_2) x e in P^1 x P^1 x A^2_{K,t}] is an
approximation of X_e ... if pi_1 x pi_2 ... is an isomorphism, then
Z_e(pi_1,pi_2) is a model of X_e", i.e. `Y` is the normalization of the
closure of `{((x:1),(y:1),F(x,y))}`, in which `M` is the normalization of
`{(P_1,P_2)} x D`. Verdict: no new exact constraint for H_A.

**H_B (special-infinity equality residual).** Applying the paper to the
reviewed residual: (i) `Y = Y_M` is sphere-like; `|Sing(Y)| <= 1` (Theorem
11.2(6)); (ii) Criterion 10.7(1) makes `Y` regular at every point of `M`
over a regular point of `D`; the DERIVED Abhyankar sharpening makes `Y`
regular over the ordinary nodes too, and the reviewed `v = 1` germ makes it
regular over the unibranch point; so `Y` is regular; (iii) Theorem 7.3(1)
then forces the tangent bundle of `Y` to be NON-trivial (`a = e >= 2`), so
`Y` is a quasi-sphere with `Cl(Y) = Z[M]`, `K_Y = (e-1)M != 0`; (iv) Theorem
11.2(2),(3.c): with `q = -v_M(u)`, `Y = X'/(Z/q)` where `X'` is regular,
contains `A^2` and has `q` pairwise disjoint lines at infinity permuted
cyclically (DERIVED: regular `Y` forces `s = q`); if `q = 1`, `Y` is an
`A^1`-bundle over `P^1`, hence (DERIVED, from `Cl(Y) = Z` and `K_Y =
(e-1)M`) the non-trivial torsor under `O_{P^1}(-(e+1))`, which is affine by
Remark 25.6. None of this contradicts anything: quasi-spheres exist
abstractly for every `e`, and the paper has no theorem on finite maps from a
quasi-sphere to `A^2` ramified only along the line at infinity (in char p
Theorem 2.4(3) realizes exactly such a map with one ramified missing prime
and a regular `X_e`). Verdict: no contradiction; two exact constraints
(pole-order divisibility and singular-point location, Section 10) and the
quasi-sphere/torsor description are new inputs.

**H_C (arbitrary union action transport).** The paper's only reducible-
support statements are Corollary 11.4(1), Corollary 11.8(4) (pairwise
disjoint smooth lines, already in use), Corollary 11.8(6) (`|Sing(Y)| <=
#{a_j >= 2}`) and the counting inequalities of Notation 10.1 (`|Irr(D)| <=
#missing primes <= (mu-1)|Irr(D)|`). It contains no statement about
meridians, monodromy actions, or transport between unions. Verdict: no.

**Route A (regularity of `Tr(x^a)`, `Tr(y^a)`).** The paper contains no
trace statement in characteristic zero (its only trace lemmas, Lemma 31.4
and Corollary 31.5, are for `p = 2`, degree 3). Relevant algebra it does
supply: `S` is `R`-free of rank `mu` with `S/R` free of rank `mu-1`
(Theorem 29.3(2)); `S` is never monogenic over `R` for `mu > 1` (DERIVED from
Corollary 27.6/Proposition 27.5); `R = B cap K` (Lemma 6.2(3)). Verdict: no
input to the trace regularity.

**Final coverage.** The authors state the plane surjectivity conjecture
(Conjecture 1.1) and JC as open, and leave open (P18) whether `X_e` can be
singular for `n = 2`. Verdict: no coverage statement.

**Explicit failed-hypothesis list** (statements one might hope contradict
the residual, and the hypothesis that fails): Corollary 11.8(7) needs
`pi(M) = A^1`, but `D` has nodes and a cusp; Example 10.3 needs `F(e) =
{mu-1}`, but the nodes are missed points so `0 in F(e)`; Corollary 27.3(2)
needs `L/K` Galois, not given; Proposition 27.5 needs `F^{-1}(F(Y_i)) = Y_i`
for every discriminant curve `Y_i` of a primitive element, not given (the
retained preimage of `D` has degree `e` and may be reducible); Theorem
7.3(1.c) would need `T_Y` trivial, which nothing forces; Corollary 29.4(1)
`edim(Y) >= 4` is available only because `Y` is regular in this residual.

## 10. Immediately usable exact constraints (proposed, not promoted)

1. **Pole-order divisibility of quotient orders.** For each missing prime
   `M_j`, each polynomial coordinate `u` (member of an affine coordinate
   system of `C[x,y]`) with `v_{M_j}(u) < 0`, and each singular point `z` of
   `Y` on `M_j` with local cyclic order `n_z` (Theorem QS): `n_z` divides
   `-v_{M_j}(u)` (Theorem 11.2(7) with `q = -v_{M_j}(u)`; the identification
   of `q` with the pole order is DERIVED from 11.2(1)). Together with QS:
   `1 < n_z < a_j`, `gcd(n_z, a_j) = 1`, `n_z | gcd_u(-v_{M_j}(u))`.
   Consumer: `docs/ramification-controls-normalization-singularities.md`
   (QS2) and the T123 `higher-singularities` local templates.
2. **Location of singular points.** `Sing(Y) cap M_j subset pi^{-1}(Sing
   pi(M_j))` (Criterion 10.7(2)); DERIVED: only over points where `M_j ->
   pi(M_j)` is not an immersion. Consumer: same as 1; also any local-germ
   enumeration over nodes may assume `Y` regular there.
3. **Tangent-bundle/complete-intersection dichotomy.** `a_j = 1` iff `X
   union M_j` is regular with trivial tangent bundle (Theorem 7.3(1)); for
   `mu > 1`, `Y` is never regular with trivial tangent bundle; a regular `Y`
   is not a complete intersection in any `A^N` (Theorem 7.3(6)) and has
   `edim(Y) in [4, mu+1]` (Corollary 29.4 with Theorem 29.3(2)); `S = R (+)
   R^{mu-1}` and `S != R[z]` for all `z` (DERIVED). Consumer: any route that
   builds `Y` as a hypersurface or monogenic model must be rejected at once.
4. **Counting.** `|Irr(D)| <= #missing primes <= (mu-1)|Irr(D)|`, and
   `|Sing(Y)| <= #{j : a_j >= 2}`.
5. **Characteristic-p control.** Theorem 2.4(2),(3), Example 20.3 and
   Theorem 2.12 show that regular normalizations with one ramified missing
   line, smooth irreducible nonproper lines, and arbitrary geometric degrees
   all occur in characteristic `p`; a candidate exclusion that uses none of
   simple connectivity, Euler characteristic, braid/meridian monodromy or
   another char-0 input cannot be correct as stated. Consumer:
   `docs/route-ledger.md` controls.

## 11. Deliberately not imported, and caveats

* Theorem 30.1 (geometric degree 3, pp. 137--146) and Section 31: degree 3
  is already excluded over C; only Corollary 30.3(2) is recorded.
* Sections 12--14, 19, 21, 23, 25 (constructions), 28: characteristic-p
  families; recorded only as the controls of Section 7.
* Corollary 29.4(1) lower bound `edim >= 4`: printed proof relies on
  Corollary 27.6(3), stated over `k`; use only for regular `Y`.
* "Theorem 30.1(...)" cross-references in Sections 2 and 11 are read as
  Theorem 11.2; Criterion 10.7 has no printed part (3).
* Theorem 11.2(2) "line bundle": the paper's usage includes `A^1`-torsors
  without section (p. 16, Remark 25.6); no zero-section claim is imported.
* Every DERIVED line above (pole-order identification of `q`, cyclic order
  `q/s`, regularity over nodes, monogenicity, `F(e) != {mu-1}`, the
  `O(-(e+1))`-torsor description) is this dossier's inference and needs its
  own review before any node consumes it.
* Novelty: the paper explicitly credits Miyanishi [Mi3] and Flenner--
  Zaidenberg [FZ] for the char-0 regular/rational-singularity parts of
  Theorem 11.2 (Remark 11.3(2),(3)); Borisov's earlier Theorem 3.4 (credited
  in the programme) is the same at-most-one-point statement. The programme's
  Theorem QS is therefore an INDEPENDENT-REDERIVATION with additional
  arithmetic (`gcd(n,a) = 1`, `q = -a mod n`) not in BGV; BGV's `n | q(Sigma)`
  is not in QS.

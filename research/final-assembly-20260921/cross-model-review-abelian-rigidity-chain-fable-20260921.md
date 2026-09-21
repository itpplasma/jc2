# Cross-model review (Claude/Fable side): abelian-complement and canonical-rigidity chain

Date: 2026-09-21. Reviewer: Fable/Claude, fresh context, hostile. Role:
`cross_model_review:` candidate for (A) UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM
and (B) C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY with its member transfer
(C/265--266, C/122--123) and the noncoprime extension (C/298, C/301). This is
a review, not a promotion; Codex integrates. No file outside this review, its
check script and receipt was edited; no git command other than read-only
`rev-parse`, `hash-object`, `log`, `diff <blob> <blob>` was run.

## Frozen inputs

HEAD at start of review: `de646b58cb9eb8169fb73809d2ef7e67a30221fb`; the shared checkout advanced to `8b81fcd484c426dd9114731ac6e0c32bcfd0b8d6` during the review (unrelated commits); `git diff --stat de646b58 8b81fcd484c426dd9114731ac6e0c32bcfd0b8d6` on all thirteen input files below is empty, so every blob hash holds at both HEADs.
Git blob hashes (`git hash-object`); `C/` = `research/frontier-global-20260920/C/`,
`U/` = `research/unblock-round-20260920/`.

| file | blob | role |
|---|---|---|
| U/01-quasihomogeneous-nonproper-set-and-abelian-complement.md | `eff23c6cb4a4d7e9bcf4d45ef6992171c713cef1` | (A) source; sha256 `6d1e8c7d…8284d` matches U/02 |
| U/02-luna-review-abelian-complement.md | `6b1b64618ebacb83cd597119a70a49196b320cd9` | (A) review, PASS WITH SCOPE |
| U/01-referee-mathematics-opus.md, U/01-referee-replication-opus.md | `29ef2b1f…`, `f9c7c81a…` | prior controls, not read in full |
| C/canonical-parallel-slice-rigidity-20260921.md | `6e7760331372dcd0e8dad6c267271c5a9da167f2` | (B) theorem; sha256 `3d4e85d8…228e5` |
| C/290-luna-review-all-coprime-canonical-rigidity.md | `3d82be650c61b140a878b2fa974f5f14572ba66b` | (B) review of blob `53009b0c…`; the current blob differs only by the two wording repairs C/290 requested (`git diff 53009b0c 6e776033`, 9 added lines, no mathematical change) |
| C/265-luna-review-conductor-local-profile.md | `aaaa658e0d4921fbf2e5507903e952f853328b4c` | member profile (§§1--4 of TEMPLATE-REPAIR/03) |
| C/266-luna-review-conductor-member-composition.md | `052c973de0a0cec9ac0426693052e148cc43e9c2` | member composition (§§5--7) |
| C/122-directional-member-repair.md | `1b68d4abd6fbe0f9695fd0862ff766668c1bc395` | line lemma |
| C/123-luna-review-directional-member.md | `4d050985b3406f362d3637e4bd129f101a6fea00` | line-lemma review |
| C/125-luna-review-universal-affine-cusp-groups.md | `6b7533dd7d5ee967ab1b909187bc3753ccbc988d` | fibre-surjection lemma (lines 40--75 read) |
| C/298-luna-review-infinity-protected-conductor.md | `71e0166532dfc12ea9ff3a89ef9fed6bc210903f` | noncoprime adapter review |
| C/301-luna-review-infinity-protected-cyclicity.md | `6343ad0c41632b576fae401d2712db2575b4b47b` | noncoprime cyclicity review |
| C/infinity-protected-conductor-20260921.md | `79cb5ea489d47d5eba0b2503b4f9c75f3f96545e` | noncoprime adapter source (§§1--7 read) |
| C/check_parallel_profile_20260921.py | `5c8715342360e97260fb46761693f8f7c28b1c60` | author checker; sha256 `bfb6a252…25c0c` matches C/290; replayed 12/12, exit 0 |
| docs/proof-graph.yaml | record of node A at line 9680; rigidity node at line 11260 | dependents listed in section 5 |

Not read: TEMPLATE-REPAIR/03 itself (only through C/265--266), the two
Opus referee reports beyond their titles, Oka--Sakamoto 1978 and Hattori 1975
(imports taken at the reviews' quoted statements; both are classical and
I know them independently: O--S product for curves meeting in d1*d2
distinct affine points, Hattori for general-position hyperplanes).
Independent computation: Sage 10 with sirocco braid monodromy (see section 3
and the receipt `check_xmr_abelian_rigidity_20260921.receipt.txt`).

## VERDICT

**(A) UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM: PASS-WITH-SCOPE.**
The proof reconstructs completely from four inputs (finite etale complement
cover over the complement of the full nonproper set, transfer on H_1 with the
Alexander-duality meridian bases, the retained-sheet fixed point from
etaleness, normal generation of pi_1(A^2 minus D) by meridians of all
components of D), and every exceptional case I tried (component with no
retained sheet, total ramification over a missing prime, contracted curves,
empty S_F) is either excluded by the hypotheses or harmless. Scope is exactly
"the complete reduced nonproper set has abelian complement group"; the
statement gives nothing for a proper sub-divisor or a single component of a
reducible S_F.

**(B) C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY (with C/265--266, C/122--123)
and the C/298--301 extension: PASS-WITH-SCOPE.**
Theorem C (nonrigid canonical conductor space => pi_1(A^2 minus Gamma)=Z)
reconstructs from the C/265 fixed-profile neighbourhood, all-member
birationality, the Oka--Sakamoto marked product, the section-lifted
Zariski--van Kampen relation a = h_gamma(a), and H_1 = Z; the member
identification through the C/122 line lemma is correct with the verified
hypotheses (no whole bifurcation line; actual member outside S because its
bifurcation count equals the generic count). All eight Sage/sirocco controls,
including three nonrigid curves not chosen by the authors, agree with the
theorem's prediction. Scope: irreducible complete nonproper curve with a
birational monic polynomial parametrization of coprime degrees 2<=r<s in
lawful target coordinates (or, for C/301, a protected direction m in W minus
C[p]); it says nothing about rigid R1, reducible S_F, or the existence of a
non-shear direction.

## 1. (A) Correctness with exactly the stated hypotheses

Setting (U/01 §0, §2): F=(P,Q): X=A^2 -> T=A^2 Keller, S_F the nonproper
set (a curve or empty), Sigma=F^{-1}(S_F), mu=[L:K]. Reconstruction:

1. **Finite etale cover.** F is proper over T minus S_F by definition of
   S_F and quasi-finite/etale by the Keller condition, hence finite etale of
   degree mu; a finite etale morphism is a topological covering, and
   X minus Sigma = F^{-1}(T minus S_F) is connected. Completeness of D=S_F is
   used exactly here: over the complement of a proper sub-divisor F is not
   proper, there is no finite covering and no transfer. Nothing else in the
   proof needs "all components"; it needs "the complement over which F is a
   finite covering".
2. **Transfer.** For a finite covering p of degree mu, p_* tr = mu on H_1.
   H_1(T minus S_F)=Z^k on the target meridians m_i and H_1(X minus Sigma)=Z^c
   on the meridians of the components Sigma_l (Alexander duality in A^2;
   Sigma is a curve without isolated points because F is a local
   isomorphism). p_* of a meridian of Sigma_l is e_l [m_{i(l)}] with e_l>=1
   (in fact 1) where F(Sigma_l) is dense in h_{i(l)}. So
   mu[m_i] in span{[m_{i(l)}]} forces some l with i(l)=i.
   Quoted (U/01 §4): "mu.[m_i] lies in the image of H_1(X minus Sigma) ->
   H_1(T minus S_F) = Z^k, which is spanned by the classes [m_i(l)]".
   Two hidden hypotheses that I checked are genuinely available:
   (a) **no contracted curves**: a component of Sigma contracted to a point
   would still have a meridian with nonzero image (control: (x,y)->(x,xy)
   has Sigma={x=0} contracted to the origin and its meridian maps to the
   meridian of u=0), so the step "spanned by meridians of components over
   h_i" needs quasi-finiteness, which Keller supplies; the packet states
   this in Lemma 2.2 ("no contracted curves") and the review's "affine
   source component over it" uses it silently. Not a gap, but the review
   should name it. (b) mu is nonzero and Z^k is torsion-free.
3. **Every-sheet-missing case.** The question "what if a component of D has
   no retained sheet" is exactly what step 2 excludes: a component h_i with
   no component of Sigma over it would give mu[m_i] notin im(p_*). So for a
   Keller map the image of F meets every component of S_F in a dense open
   set (d_i>=1). This is a correct consequence, not an assumption.
4. **Retained sheet is fixed.** At a retained point s over a generic p in
   h_i, F is a local analytic isomorphism, so the meridian based near p
   lifts to a closed small loop around Sigma near s; rho(m_i) fixes that
   sheet. Meridians of one component are conjugate, and conjugate
   permutations share the fixed-point property, so the choice of base point
   is immaterial. Etaleness is load-bearing here (control (c) of U/01 §6:
   for a ramified quasi-finite map the meridian lifts to an e-fold loop and
   only rho(m_i)^e fixes the sheet).
5. **Abelian transitive => regular.** If a in rho(G) fixes s and b is any
   element, a(b s)=b(a s)=b s, so a fixes every sheet, so a=1. Correct.
6. **Normal generation.** pi_1(A^2 minus D) is normally generated by the
   meridians of the irreducible components of D, for any reduced curve D,
   because filling D back in gives pi_1(A^2)=1 and the kernel of
   pi_1(A^2 minus D) -> pi_1(A^2) is the normal closure of the meridians of
   the removed irreducible divisors. This is correct for the complete reduced
   S_F; it is also correct for any proper sub-divisor D' (with respect to
   pi_1(A^2 minus D')), but then step 1 fails, so the corollary cannot be
   run on D'. Hence rho is trivial; a connected covering with trivial
   monodromy has one sheet: mu=1.
7. **Totally ramified missing prime.** If the normalization Y of the finite
   cover has a missing divisor E_j over h_i with e_j=mu (all missing sheets
   in one cycle of rho(m_i)) nothing changes: the argument uses one fixed
   retained sheet, and step 5 kills rho(m_i) regardless of its action on
   missing sheets. Missing sheets never enter the argument. Likewise the
   residue degrees f_j are irrelevant.
8. **Exceptional cases.** S_F empty: G=1, F is a finite etale cover of the
   simply connected A^2, mu=1 (consistent, vacuous). mu=1 => polynomial
   automorphism is the standard birational-Keller interface (ZMT open
   immersion, complement of the image has no divisor because O(A^2)^* = C^*);
   the review calls it "the repository's established Keller degree-one
   interface", I checked it directly.

Verdict for (A): the theorem is correct with exactly the hypotheses
"F Keller, G=pi_1(T minus S_F) abelian, S_F the complete reduced nonproper
set in the original (or any lawfully transformed) target coordinates".
The review's reconstruction is independent of the quasi-homogeneous
Theorem F1 and of the Opus trefoil controls, as it says. I found no error.

## 2. (B) Correctness of the rigidity chain with exactly its hypotheses

Hypotheses of Theorem C (rigidity note §1): Gamma the image of monic
p,q in C[t], 2<=r=deg p<s=deg q coprime; I the polynomials whose germs lie
in the original completed local algebra A_P at every non-nodal finite
singular point P; L0 = I cap C[t]_(<=s-1); m in L0 minus C[p]. Claim:
pi_1(A^2 minus Gamma)=Z.

### 2.1 Member profile (C/265, §2 of the note)

Reconstructed and correct. For q_tau=q+tau m: (i) [C(t):C(p,q_tau)]
divides gcd(r,s)=1, so every member is birational with normalization
C[t]; (ii) the unique branch at infinity has orders (s-r,s) with
gcd(s-r,s)=1, one Puiseux pair, delta_inf=(s-r-1)(s-1)/2, so the finite
delta is (r-1)(s-1)/2 for every tau; (iii) m in A_P gives A_(tau,P) =
C[[p-p(P), q_tau-q_tau(P)]] subset A_P (a subring generated by two elements
of A_P), hence delta_(tau,P) >= delta_P, with the marked branches still
meeting at one point because elements of A_P have a common residue on all
branches; (iv) nodes persist by the IFT; (v) the budget is exhausted, so
equality holds everywhere: no new singular point anywhere in the finite
plane for small tau, and A_(tau,P)=A_P. I add the remark that for small tau
the map (X,Y)->(X, Y+tau f(X,Y)) is an automorphism of C[[X,Y]] so the
inclusion in (iii) is in fact an equality directly; the budget argument is
still needed for "no new points elsewhere". Quoted (C/265 §4): "all
inequalities are equalities: no extra singularity or branch occurs".

### 2.2 No persistent triple concurrence (§3)

Correct. On a component T of the ordered-triple root cover over generic u,
if the (1,m_i,q_i) determinant vanishes identically with three distinct
slopes, tau(T) = -(q_1-q_2)/(m_1-m_2) is a rational function on T; constant
tau_* would make three normalization points of the member tau_* collide over
generic u, contradicting birationality; nonconstant tau has cofinite image,
so arbitrarily small nonzero tau produce a point with >= 3 branches at a
p-value outside the finite set B, contradicting 2.1(v). The two-equal-slope
case is immediate. This is a clean argument; its two hypotheses are exactly
all-member birationality and the fixed profile, and the note's two
countercontrols (t^9,t^10,t^4) and (t^3,t^6+t^4,t^4) show that each is
load-bearing. Fourfold concurrence contains a triple.

### 2.3 Marked parallel product (§4)

For generic u0 the slice u=u0 of the universal one-line complement Y_m is
the (tau,v)-plane minus the r lines v=q(t_i)+tau m(t_i). With
h=[C(p,m):C(p)]>=2 (m notin C[p], and C[t] cap C(p)=C[p] since p is monic)
the lines fall into h parallel classes of k lines each; distinct classes
meet in k^2 distinct transverse finite points (2.2), and classes have
distinct points at infinity. Oka--Sakamoto applies inductively and gives
pi_1(W) = prod_j F_k. Marking: the natural map to prod_j pi_1(C^2 minus A_j)
is surjective because a fibre meridian of a class-j puncture maps to a
generator of the j-th factor and bounds a disc missing A_j' for j'!=j;
a surjective endomorphism of the finitely generated residually finite group
prod F_k is injective (Hopf). So the subgroup generated by the class-j
fibre meridians IS the j-th factor. Correct. (The Hopfian detour is not
even needed: Oka--Sakamoto's isomorphism is the natural one.)

### 2.4 Fusion of the factor images (§5)

Let s be the outside-root section of Y_m -> C^2_(tau,u) (monic resultant in
v). C/125's fibre lemma gives pi_1(F) ->> pi_1(Y_m)=G for the fibre F over
(0,u0); F is contained in W, so pi_1(W) ->> G and the images N_j of the
factors are normal, mutually commuting and generate G. For a loop gamma in
the u-line at tau=0 avoiding the discriminant of p and the q-collision
values, the semidirect-product relation s(gamma) a s(gamma)^{-1} = h_gamma(a)
holds in pi_1(Y_m restricted over that punctured line), and s(gamma) is
nullhomotopic in Y_m because s is defined over the contractible full base.
A braid automorphism sends the based meridian mu_i to a conjugate of
mu_(sigma(i)); normality of N_(j(sigma(i))) then puts mu_i into it, so
N_j subset N_(sigma(j)); a finite permutation of the blocks turns these
inclusions into equalities along sigma-orbits. The big u-loop gives the
regular r-cycle, whose invariant block systems are coset systems, hence
transitive on blocks. So N_1=...=N_h=G, and G=N_1 commutes with G=N_2:
G is abelian. The incidence hypersurface is the image of the irreducible
C^2_(tau,t) under a finite map (p monic), so H_1(Y_m)=Z and G=Z. Correct.
I checked the one place where a reader might object, "the relation is
only up to conjugation": normality of the N_j absorbs exactly that.

### 2.5 From the line to the full space and to the member (§6)

pi_1(Y_L) is a quotient of pi_1(Y_m)=Z by C/125's subspace clause (Y_m
contains the whole fibre over (q,u0)); H_1(Y_L)=Z (irreducible support)
excludes a finite cyclic quotient; so pi_1(Y_L)=Z. The member identification
pi_1(A^2 minus Gamma) = pi_1(Y_L) is C/266 §5 applying the C/122 line lemma
with Z=L, B=L x A_w (w=v-lambda u), l=u, F monic of degree s in l. I
re-derived the line lemma (see 2.6) and checked its two hypotheses at the
actual member: no whole w-line is in the discriminant support because a
fixed birational member has finitely many singular points and finitely
many lambda-tangents; the actual member is outside S because its
bifurcation values are #Sing + (s-1) - G distinct simple analytic graphs
in a neighbourhood (profile fixed by 2.1, residual derivative of fixed
degree s-1-G with leading coefficient s), so the generic w-degree N of the
reduced discriminant equals this count and the member has N distinct
simple roots. Since Gamma is irreducible, H_1(A^2 minus Gamma)=Z, so
"abelian" and "Z" coincide at every stage; the chain never relies on an
abstract isomorphism type, only on a quotient of Z with H_1=Z.

### 2.6 The C/122 line lemma itself

Reconstructed: U^o -> Z minus S is a locally trivial bundle of N-punctured
lines (all N roots distinct and finite off S); pi_1(U^o)/K = pi_1(Z minus S)
with K the fibre image; filling the vertical divisors (S_j x A_t) cap U,
which are nonempty irreducible (no whole line), kills the images of
meridians of S_j, which normally generate pi_1(Z minus S) since Z=A^M;
hence pi_1(U)=K, i.e. (L1). Over U the l-complement is a punctured-line
bundle with the outside-root section; filling the vertical divisors over
V(delta) with pi_1(B)=1 gives pi_1(Y)=F_d/<<g^{-1}beta(g): beta in im pi_1(U)>>
and the same for Y_z with im pi_1(U_z); (L1) makes the two images equal.
Correct. The lemma genuinely needs z notin S: see the control in 3.2.

### 2.7 The noncoprime extension (C/298, C/301)

Read C/infinity-protected-conductor-20260921.md §§1--7. The radial
substitution Phi_lambda(X,Z)=(X/(1+F_lambda), Z/(1+F_lambda)) has identity
linear part, is a formal automorphism, and satisfies
Phi_lambda(X(w),Z(w)) = (p/q_lambda, 1/q_lambda) exactly because
F_j(X(w),Z(w)) = m_j(1/w)/q(1/w); so C[[p/q_lambda,1/q_lambda]] = A_inf for
EVERY lambda (§2, verified). Degree-e normalization for a member would put
its infinity germ inside C[[w']] with w = w'^e (unit), whose fraction field
has index e in C((w)), contradicting Frac(A_inf)=C((w)) (§3, verified).
Hence all members are birational, finite delta is fixed by (4), the finite
profile persists (§4, same budget argument as 2.1), and the line lemma
applies at the actual member (§5, same count as 2.5). The only inputs of
Theorem C that used coprimality were all-member birationality and the fixed
infinity/finite profile, and both are supplied; the r-cycle at infinity and
C[t] cap C(p)=C[p] only need p monic. C/301's claim is therefore a correct
re-application at its stated scope (m in W minus C[p]). I did not replay
its checker; the C/298 review reports 15/15.

## 3. Checkable computation

### 3.1 Replay of the provided control

`python3 research/frontier-global-20260920/C/check_parallel_profile_20260921.py`
(sha256 `bfb6a252…25c0c`, identical to the one C/290 froze): exit 0,
`tests_run: 12, failures: 0`, Python 3.14.7. This checker exercises finite
line-arrangement and permutation mutations only; it cannot certify the
theorem and I do not count it as more than a spec-to-code control.

### 3.2 Independent numerical-topology controls (new)

Script `check_xmr_abelian_rigidity_20260921.py`, receipt
`check_xmr_abelian_rigidity_20260921.receipt.txt` (same directory). For
twelve parametrized curves it computes the exact finite singularity
profile (Tjurina number per point from the primary decomposition of
(f, f_x, f_y); tau=1 iff ordinary node) and pi_1(A^2 minus Gamma) by
Sage/sirocco braid monodromy, then compares with Theorem C. Results, all
consistent (`RESULT: ALL CONSISTENT`, exit 0):

| curve (p,q) | profile | canonical space | pi_1 | Theorem C |
|---|---|---|---|---|
| (t^2, t^3) | A2 | rigid | B_3 (S3 quotient) | silent, nonabelian allowed |
| (t^3, t^4) | E6 | rigid | nonabelian | silent |
| (t^2, t^3+t) | node | I=C[t], nonrigid | Z | predicts Z, OK |
| (t^2, t^5+t^3) | A2 + node | m=t^3 | Z | OK |
| (t^2, t^7+t^5) | A4 + node | m=t^5 | Z | OK |
| (t^4-2t^2, t^5) (author) | A4 + 4 nodes | m=t^2 | Z | OK |
| (t^3-3t, t^4+t) | 3 nodes | nonrigid | Z | OK |
| (t^3-3t, t^5+t^2) | 4 nodes | nonrigid | Z | OK |
| (t^3-3t, t^7-7t^2/2) | A2 + 5 nodes | m=t^2-2t | Z | OK |
| (t^3-3t, t^8-4t^2) | 2 A2 + 5 nodes | m=t^4-2t^2 | Z | OK |
| (t^3, t^5+t^4) | E6 + node | rigid (t^4 notin A_P) | **nonabelian** | silent |
| (t^3, t^7+t^5) | (3,5)-cusp + 2 nodes | rigid | Z | silent (converse not claimed) |

The membership claims "m in L0" were checked by hand: for A2 cusps the
local algebra is exactly {no linear term}, so m'(t_0)=0 is the condition;
for (t^2, t^7+t^5), t^5 = q/(1+p) in C[[p,q]]; for (t^3, t^5+t^4), t^4
would need an element of valuation 5, a semigroup gap, so it is not in A_P
and the family is rigid. Three of the nonrigid curves ((3,7), (3,8), (2,7))
were chosen by me to attack the theorem and were not in any author list;
all have cyclic complement as predicted. The rigid E6+node example shows
that the rigid case really contains nonabelian nodal curves, i.e. the
"R1" residue the chain leaves open is not empty.

### 3.3 Minimal control for the C/122 identification

Family q_a = t^3 + a t over p = t^2 (Z = A^1_a). The generic member is the
nodal cubic with pi_1 = Z (row 3), so by the fibre-surjection clause the
universal complement has pi_1 a quotient of Z with H_1 = Z, i.e. Z; the
special member a = 0 is the cusp with pi_1 = B_3 (row 1). So a special
member can have a larger group than the universal family. The hypothesis
of the C/122 line lemma that fails at a = 0 is "z outside S": for a
generic direction lambda the bifurcation values of a nodal member are
1 node + 2 tangencies = 3 = N, while at the cusp the derivative
3t^2 - 2 lambda t has the common factor t (G = 1), leaving 1 cusp + 1
tangency = 2 < N distinct values, so disc_t(delta) vanishes at a = 0 and
the member is in S. In the conductor framework this member is excluded
twice over: its canonical space is rigid (L0 = span{1,p}), and the nodal
members are not in any fixed-profile neighbourhood of it (C/265's
neighbourhood is exactly what puts the actual member outside S in
C/266 §5). The control therefore confirms that the profile hypothesis is
load-bearing and correctly placed.

## 4. Applicability to the actual Keller source and complete divisor

(A) is stated directly for the Keller map in its original ring: F=(P,Q)
polynomial, S_F the actual nonproper set, no transport. A lawful target
automorphism phi replaces F by phi o F, S_F by phi(S_F), and the complement
group by an isomorphic one; the node is therefore usable after the
triangular/linear target reductions that (B) needs. It is NOT usable for a
single component of a reducible S_F (the complement group of one component
is not the group of the complete complement), nor for the union of S_F with
a discriminant or branch curve of a non-etale map.

(B) at the source: the consumer sentence (rigidity note §6) is "For an
actual plane Keller map with COMPLETE irreducible reduced nonproper divisor
Gamma, the reviewed cyclic-complement source theorem excludes the nonrigid
case in source degree >1." The actual object is Gamma = S_F (reduced,
irreducible). Its hypotheses at the source: (i) Gamma is the image of a
polynomial map A^1 -> A^2 (Jelonek: components of the nonproper set of a
plane dominant polynomial map are polynomial curves); a non-birational
polynomial parametrization factors through a polynomial (C(p,q) cap C[t] =
C[g]), so a birational monic polynomial parametrization exists after target
scaling; (ii) after triangular target automorphisms v -> v - c u^k the
degrees can be assumed r<s with r not dividing s -- but NOT necessarily
coprime: types such as (4,6) with a second Puiseux pair at infinity are the
"noncoprime/special infinity" branch, covered by C/298--301 only when the
protected space W contains a non-shear direction, otherwise open; (iii)
r>=2, since r=1 is a graph and Gamma is then a coordinate line (Z anyway);
(iv) nonrigidity is a property of the actual curve's non-nodal local
algebras, computed at the actual member with nothing pulled back.
The transfer then reads: nonrigid => pi_1(A^2 minus S_F)=Z => (A) => mu=1.
Every hypothesis is a property of the actual Gamma; no member of the family
other than Gamma itself is ever declared a Keller nonproper divisor, and the
family is only a tool for computing pi_1 of the actual complement (via the
C/122 isomorphism). I found no illicit transport.

What the chain does NOT give at the source: any statement when the actual
Gamma is rigid (L0 = C[p]_(<=s-1)); any statement for reducible S_F, where
even an abelian product of cyclic component groups would need the joint
complement; any statement when W is only span{1,p} at special infinity.
The word "cyclic" in downstream summaries should be read as
"pi_1(A^2 minus Gamma)=Z for the complete irreducible Gamma", which is the
only form (A) consumes.

## 5. First unresolved ancestor and downstream dependents

Ancestors of (A): none unresolved. Its inputs are classical (finite
covering transfer, Alexander duality in A^2, normal generation by meridians,
etaleness/properness of a Keller map off S_F, the birational-Keller
degree-one interface).

Ancestors of (B), in dependency order, all reviewed at their exact scope:
C/265 (§§1--4 profile; PASS), C/122 line lemma (C/123 PASS with two wording
repairs, both present in blob 1b68d4ab), C/125 fibre-surjection/H_1 lemma
(read at lines 40--75; the subspace clause is exactly what §6 of the note
uses), C/266 (§§5--7 composition; PASS conditional on the above), and the
Oka--Sakamoto import. The C/290 review was made on blob 53009b0c; the
current blob 6e776033 adds only the two sentences C/290 asked for, so the
review remains valid for the current text. There is no unresolved
mathematical ancestor. The provenance item C/290 raised (integration YAML
`last_source_main` lag) is bookkeeping and was not re-audited here.

Downstream dependents (docs/proof-graph.yaml at HEAD de646b58; lines cited
are those returned by grep, not a completeness certificate):
- of UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (line 9680):
  C_20260921_CONDUCTOR_DELTA_SOURCE_FLOOR (line 728, INDEPENDENT-PASS-WITH-
  SCOPE, review C/266); C_20260920_NORI_COPRIME_NODAL_EXCLUSION (line 12229);
  C_20260920_SIMULTANEOUS_NORI_LEDGER (line 12258); through these
  C_20260921_NODAL_UNION_CONTACT_TREE (line 396); and the AUTHOR-PROOF
  UNBLOCK_20260921_DUAL_OF_GRAPH_FAMILY_BRAID_GROUP chain (lines 9986,
  10031). All of them consume the node only as "abelian complete complement
  => mu=1"; that consumption is valid.
- of C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY (line 11260,
  INDEPENDENT-PASS-WITH-SCOPE): the node-plus-unibranch shortest-path
  record at line 11355ff, which cites it as removing the projection-
  monodromy split and leaves the same-tube joint-generation producer OPEN;
  and the infinity-protected records at lines 11453--11516 (C/298, C/301).
The first OPEN dependent on this branch is therefore the rigid R1 case
(same-tube joint generation, C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION),
not anything inside the reviewed chain.

## Exact scope boundary

(A) holds for: F polynomial Keller on A^2_C; D = the complete reduced
nonproper set S_F (all components) in the original or a lawfully
transformed target; hypothesis pi_1(A^2 minus D) abelian. Conclusion mu=1,
hence polynomial automorphism. Not covered: any proper sub-divisor, any
single component of a reducible S_F, non-etale quasi-finite maps (branch
locus must then be added and retained meridians are no longer fixed),
non-affine sources (the H_1 transfer bases use H_1(A^2)=H_2(A^2)=0).

(B) holds for: Gamma irreducible, image of monic birational p,q with
coprime 2<=r<s (or, via C/298--301, monic primitive p,q with 1<=deg p<deg q
and the protected space W); I/L0 the literal full conductor jet space at
the actual non-nodal points (plus the literal infinity condition for W);
conclusion pi_1(A^2 minus Gamma)=Z whenever L0 (resp. W) contains an m
outside C[p]. Feeding (A) requires additionally that this Gamma be the
COMPLETE nonproper set. Not covered: rigid canonical spaces (R1), reducible
or intersecting complete supports, special infinity with W = span{1,p},
multibranch points only insofar as m must lie in their local algebras
(they are allowed, but they shrink I), and any converse (rigid does not
imply nonabelian: row 12 of the table).

## Reopening condition

Reopen (A) only if a Keller map is exhibited whose complement cover over
T minus S_F fails to be a finite covering (impossible by definition of S_F)
or if the normal-generation-by-meridians statement for affine plane curve
complements is disputed with a specific curve. Reopen (B) if: the C/265
profile neighbourhood is shown to fail for some full conductor space (e.g.
a non-nodal point whose local algebra membership does not preserve the
marked point); a curve with a verified m in L0 minus C[p] and nonabelian
complement is produced (the script above is the template: add the curve,
verify the profile and the membership, run); the Oka--Sakamoto import is
found to require more than distinct transverse finite intersections; or
C/122's line lemma is applied at a member whose bifurcation count is below
the generic count. None of these occurred in this review.

## Non-blocking remarks for the coordinator

1. U/02's reconstruction should name quasi-finiteness ("no contracted
   curves") explicitly in the transfer step; the packet has it in Lemma 2.2.
2. C/290 froze blob 53009b0c; the live blob is 6e776033 with exactly the
   two requested sentences added. The graph record should cite the live
   blob or note the diff.
3. C/301's infinity checker (15/15 per C/298) was not replayed here; the
   mathematics of the extension was reconstructed from the source note.
4. The proof-graph statement of C_20260921_ALL_COPRIME_CANONICAL_RIGIDITY
   says "cyclic complement"; the consumed fact is pi_1 = Z for the complete
   irreducible divisor, which is what (A) needs. Wording is consistent.

MODE / RESULT: CROSS-MODEL REVIEW / (A) PASS-WITH-SCOPE, (B) PASS-WITH-SCOPE.
FIRST GAP: none inside the reviewed chain; the first OPEN node downstream is
the rigid R1 same-tube joint-generation producer.

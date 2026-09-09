# Producer A: an unramified (line) fiber component

9 September 2026. Base commit 17e5e6f. Report of one worker on implications (A1) and (A2)
of CONTEXT.md. Author-level arguments only; no independent review; JC2 is NOT settled here.
Notation as in CONTEXT.md: F=(P,Q), R=C[P,Q], S=C[x,y], A, X=Spec A, pi:X->Y, j:U->X,
boundary Z = disjoint union of the lines E_j (e_j, f_j, psi_j, D_i), mu=[L:K].

Summary of outcomes.

- (A1), closed case (the component is closed in X): PROVED up to one literature theorem
  (Gwozdziewicz, QUOTED-UNCHECKED). Moreover the closed case of (A1) is EQUIVALENT to that
  theorem for the given map, so it cannot be proved inside the repository framework without
  re-proving Gwozdziewicz. The two non-Keller controls satisfy every hypothesis and every
  intermediate conclusion of (A1) and have mu=2: the Keller input sits entirely in the last step.
- (A1), punctured case (the closure adds e=1 boundary points): the etale part still gives
  closure ~ A^1 and Q an isomorphism on it, but the component itself is A^1 minus m>=1 points,
  AMS does not apply, and no replacement is available. First failed inference recorded.
- (A2): the closed-case hypothesis of (A1) is equivalent (mod Gwozdziewicz) to F being an
  automorphism; so (A2) is a reformulation of the target, not a producer. Two exact gaps are
  recorded: (A2.1) for non-rational generic fiber nothing forces a reducible fiber at all;
  (A2.2) whether the closure of a fiber component meets a boundary line is NOT a function of
  the Mordell-Weil datum ord_{E_j}(h). The control P=x^2y+x shows ord_{E_1}(h)=-1 with the
  closure avoiding E_1; a local computation shows ord=0 does not imply avoidance either.
- Adjacent observation (outside the assignment, flagged for audit, not used above): a
  per-fiber form of Suzuki's inequality gives, for every vertical line, an inequality on the
  local fiber lengths of pi at the boundary points; with a generic projection direction it
  forces b_j(t)=0 at EVERY boundary point. Combined with Theorem ZC this would give
  f_j=1 for all j, X smooth along Z, all selected image branches smooth, and
  mu-1 = sum_j e_j. See Section 4. Not used in (A1) or (A2).

## 1. Statement

Fix polynomial target coordinates (r,s) on Y (linear ones as in CONTEXT.md, or any
polynomial coordinate system; the framework objects R, A, X, pi, Z are unchanged by a target
automorphism because C[P,Q] = C[P',Q'] as subrings of S), such that no D_i is a vertical
line r = const. Write D_c = {r=c} = A^1_s and X_c = pi^{-1}(D_c) = Spec A/(P-c)A, U_c = {P=c} in U.

**(A1).** Suppose that for some such coordinates and some c the fiber U_c has an irreducible
component C' whose closure C'' in X meets no E_j with e_j >= 2. Then:

(A1a) C'' is finite etale over D_c, C'' ~ A^1, Q|_{C''} is an isomorphism onto D_c, and
      C' = C'' minus a finite set of points lying on lines E_j with e_j = 1. [PROVED HERE]
(A1b) If C' = C'' (closed case) then mu = 1 and all four inverse identities hold.
      [PROVED HERE modulo the QUOTED-UNCHECKED theorem of Gwozdziewicz; and equivalent to it]
(A1c) If C' != C'' (punctured case) the argument stops; the exact failure is in 2.5.

**(A2).** Existence of such a component for some linear combination: NOT PROVED; exact gaps
in Section 3.

## 2. Proof of (A1)

### 2.1 Structure of X_c

(i) X_c is a Cartier divisor on the normal surface X, hence Cohen-Macaulay of pure dimension
one, with no embedded points (X normal of dimension two is CM, Stacks 033P; a hypersurface in
a CM scheme is CM).

(ii) X_c is finite flat over D_c of degree mu (base change of pi).

(iii) X_c \cap Z is finite and nonempty on EVERY E_j. Indeed P|_{E_j} = r o (D_i^nu -> D_i)
o psi_j is a polynomial of degree d_j = f_j * delta_i >= 1 on E_j^nu = A^1_{w}, and the
normalization E_j^nu -> E_j is bijective (budget Theorem 1). So E_j \cap X_c is the zero set
of P|_{E_j} - c: at least one and at most d_j points, d_j counted with multiplicity
k(z) := ord_z(P|_{E_j} - c).

(iv) X_c is reduced and equals the closure of U_c. Every irreducible component of X_c is
one-dimensional, so not contained in the finite set X_c \cap Z; hence it meets U, where X_c is
the smooth (dP != 0) reduced curve U_c. Generic reducedness plus no embedded points gives
reducedness. Components of X_c correspond bijectively to components of U_c by C' -> closure,
C'' -> C'' \cap U (C' is closed in U, so closure(C') \cap U = C').

(v) At a boundary point z in E_j with e_j = 1, pi is etale at z (Theorem UR, part 1), hence
X_c -> D_c is etale at z, X_c is smooth at z, and exactly one component of X_c passes
through z.

(vi) Consequently, if C'' meets only e=1 lines, then C'' is a connected component of X_c:
in U distinct components of the smooth curve U_c are disjoint, and at each boundary point of
C'' it is the only branch. So X_c = C'' disjoint-union X_c' with X_c' -> D_c finite flat of
degree mu - deg(C'' -> D_c) (a direct factor of the flat C[s]-module A/(P-c)).

### 2.2 (A1a): the closure is a finite etale cover of the line

C'' -> D_c is finite (closed subscheme of the finite X_c). It is etale on C' because C' is
smooth and dQ|_{C'} != 0 (Keller: dP wedge dQ = kappa dx wedge dy and dP|_{C'} = 0 would
otherwise make dQ|_{C'} = 0). It is etale at each boundary point z of C'' by 2.1(v): C'' equals
X_c near z, and X_c -> D_c is the base change of the etale germ pi at z. Hence C'' -> D_c is a
finite etale morphism from an irreducible (connected) curve.

A connected finite etale cover of A^1_C is trivial: let n be its degree, Cbar the smooth
completion, g its genus; all ramification of Cbar -> P^1 lies over infinity, so Riemann-Hurwitz
(characteristic zero, Stacks 0C1B) gives 2g - 2 = -2n + sum_{over inf}(e_b - 1) <= -2n + (n-1),
i.e. n <= 1 - 2g <= 1. So n = 1 and C'' -> D_c is a finite birational morphism onto a normal
curve, hence an isomorphism. Thus C'' ~ A^1 via Q, and C' = C'' minus the finitely many
boundary points, each on an e=1 line. Both cases C' = C'' and C' != C'' are a priori possible:
by 2.1(iii) every e=1 line meets X_c, but 2.1(v) only says that each such point lies on SOME
component of X_c; the hypothesis does not say which.

A^2 input so far: none beyond the banked framework (UR uses purity of the trace defect and
the boundary separation, both plane-specific), plus the Keller condition for etaleness of Q
on fibers.

### 2.3 (A1b), closed case: reduction to injectivity on a line

Assume C' = C''. Then C' is a closed curve in U = A^2 with S/(h) ~ O(C') ~ C[t], where h is
the prime factor of P - c defining C' (fibers of P are reduced, so S/(h) is the coordinate
ring of C').

Abhyankar-Moh-Suzuki (Abhyankar and Moh, J. reine angew. Math. 276 (1975), main theorem;
Suzuki, J. Math. Soc. Japan 26 (1974)): a closed curve in A^2_C isomorphic to A^1 is the image
of the line x = 0 under a polynomial automorphism phi of A^2. Adapter: S = C[x,y], the
curve C' with S/(h) ~ C[t]. This is the first use of S = C[x,y] as the actual affine plane.

Put F' = F o phi. Then det JF' in C^*, and F' restricted to the line x = 0 is
y |-> (c, Q(phi(0,y))), which is injective since Q o phi: {x=0} -> C' -> D_c is the isomorphism
of 2.2. Also mu(F') = mu(F) since phi induces a K-isomorphism of L.

Keller identity on the line. Write P' = P o phi = c + x h', Q' = Q o phi. On x = 0:
P'_y = 0, P'_x = h'(0,y), so kappa = h'(0,y) Q'_y(0,y). Both factors are polynomials in y with
constant product, hence constants: Q'(0,y) = a y + b with a != 0, and h'(0,y) = kappa/a.
(Consistent with, and slightly sharper than, the isomorphism statement of 2.2.)

Finish by Gwozdziewicz. Recalled statement (QUOTED-UNCHECKED; the note was not available to
me in this run and I could not verify the exact wording): J. Gwozdziewicz, "Injectivity on one
line", Bull. Soc. Sci. Lett. Lodz Ser. Rech. Deform. 15 (1993), no. 1-10 (vol. 43), 59-60:
if F: C^2 -> C^2 is a polynomial map with det JF in C^* and F is injective on some affine line
L in C^2, then F is a polynomial automorphism. Adapter: apply it to F' and L = {x=0}; then
F = F' o phi^{-1} is an automorphism, mu = 1, and proof.md Theorem 2 gives all four identities.
If the theorem should require additional hypotheses (e.g. a specific normalization of the
line, or F(L) a line), our situation supplies them: F'(L) = D_c is a target line and F'|_L is an
isomorphism onto it, so the strongest natural form of the hypothesis holds.

Attempt inside the repository framework (did not close). With a_j(h) := ord_{E_j}(h):
in the closed case near each E_j the function h is a unit on U, so div_X(h) = C'' + sum_j a_j E_j
with C'' disjoint from Z. If all a_j = 0 then h in A (X normal, no poles along any divisor), the
norm N_{A/R}(h) vanishes exactly on pi(C'') = D_c with multiplicity 1, so N(h) = lambda (r-c),
the characteristic polynomial of h has constant term +-lambda(r-c), hence L = K(h); and
A/(P-c)A = O(C'') x O(X_c') with h = (0, unit). None of this yields mu = 1 and the norm
identity is consistent with the mu = 2 controls in Section 5. No claim.

### 2.4 The closed case of (A1) is equivalent to Gwozdziewicz's theorem

Converse. Suppose F is Keller and injective on a line L. F|_L = (p(y), q(y)) is an injective
immersion (JF invertible). Its image Gamma is closed in A^2 (the extension P^1 -> P^2 sends
infinity to the line at infinity), the map L -> Gamma is finite, birational (injective, char 0)
and unramified, so L -> Gamma^nu is an isomorphism and Gamma^nu -> Gamma is bijective and
unramified, hence Gamma is smooth and Gamma ~ A^1. By AMS on the TARGET, Gamma = {r' = c} for
a polynomial coordinate system (r', s') on Y; the framework objects are unchanged. L is a
component of F^{-1}(Gamma) = {P' = c}, and F: L -> Gamma is an isomorphism. Closure in X:
Lbar in X_c is finite over Gamma, its normalization Lbar^nu -> Gamma is finite and of degree
one because it contains L mapping isomorphically, so Lbar^nu = L and Lbar = L. Hence L is a
fiber component that is closed in X and meets no E_j at all.

Therefore, for a fixed Keller map F: [closed-case hypothesis of (A1) for some polynomial
target coordinates] <=> [F injective on some line]. So (A1b) is the same statement as
Gwozdziewicz's theorem, and an in-framework proof of (A1b) would be a new proof of that
theorem. This is not a defect of (A1); it is what (A1) is.

### 2.5 Punctured case: first failed inference

Now C' = C'' minus {z_1,...,z_m}, m >= 1, z_i in E_{j(i)} with e_{j(i)} = 1, Q(C') = A^1
minus {s_1,...,s_m}, s_i = s(pi(z_i)), and (c, s_i) in D_c \cap D_{i}. C' is a closed curve of
A^2 isomorphic to A^1 minus m points (m+1 places at infinity), F|_{C'} an injective immersion
onto a punctured line.

First failed inference: "C' is a closed curve in A^2 isomorphic to A^1" is false, so AMS is
unavailable and no source automorphism straightens C'. The Lin-Zaidenberg theorem (contractible
curves) does not apply either. No theorem of the form "Keller and injective on a curve with
several places at infinity implies automorphism" is available to me. What the framework still
gives: by Theorem UR, near each z_i the map pi is a local isomorphism X -> Y with
U = X minus (branch of D_i) locally, so F has near (c, s_i) one sheet equal to a neighbourhood
minus a smooth curve germ; by the Riemann-Hurwitz identity (F1) of plane-boundary-and-fibers.md
applied to C'', chi(C') = 1 - m. None of this is contradictory. Recorded as OPEN.

## 3. Attempt at (A2) and the exact first failed inference

### 3.0 What (A2) is

By 2.4 and 2.3, the closed-case hypothesis of (A1) for F is equivalent (modulo
Gwozdziewicz) to F being an automorphism. So (A2) in its closed form is a reformulation of
the target: it holds for every automorphism (every fiber is a line, Section 5) and fails for
every hypothetical counterexample. It is therefore not a mechanism that can be established
"for some fiber of some linear combination" by general position; it needs a global input
equivalent to the target. The two steps below record where the Mordell-Weil framework stops.

### 3.1 Step 1: a reducible fiber must exist (gap for g >= 1)

(A2) needs some c with m_c >= 2 for some linear combination, i.e. nu_P >= 1. By 2.1(iii)
every ramified line E_j meets every X_c, so in an irreducible fiber the unique component
meets every ramified line; the candidate component must coexist with other components
carrying all points of X_c on ramified lines.

Available: if g = 0 then nu_P = N + n_inf - 1 >= N >= 1 for a non-automorphism
(generic-fiber-mordell-weil.md Theorem 5.1 and budget Section 6). If g >= 1 the identity
rank Jac(k) = N + n_inf - nu_P - 1 allows nu_P = 0 for every linear combination: the Mordell-Weil
rank can absorb all N + n_inf - 1 boundary classes. FIRST FAILED INFERENCE for g >= 1:
"N >= 1 implies some fiber of some linear combination is reducible" is not derivable from
(U),(T),(G),(R),(C),(H),(S). (Literature note, QUOTED-UNCHECKED: Kaliman, Proc. AMS 117
(1993) 45-51, relates JC2 to irreducibility of the fibers of P; not verified, not used.)

### 3.2 Step 2: the relation lattice does not see intersections with boundary lines

Assume a reducible fiber P - c = prod_l h_l, and write a_{jl} = ord_{E_j}(h_l), so
sum_l a_{jl} = ord_{E_j}(P-c) = 0. The Mordell-Weil datum of h_l is
div_{Xbar_eta}(h_l) = sum_j a_{jl} E_j + sum_b ord_b(h_l) b. On the surface X,
div_X(h_l) = C''_l + sum_j a_{jl} E_j. The condition needed by (A1) is

    (AV_j)   C''_l \cap E_j = empty     for every j with e_j >= 2.

Exact relation between (AV_j) and a_{jl}:

(a) (AV_j) holds iff h_l * phi^{-a_{jl}} is a unit in a neighbourhood of E_j in X (phi a
    local equation of E_j), by comparing the two expressions for div_X(h_l).
(b) If a_{jl} = 0, then h_l is regular along E_j (normality) and (AV_j) holds iff h_l|_{E_j}
    is a nonzero constant on E_j ~ A^1. If all a_{jl} = 0 for the fiber, then
    prod_l (h_l|_{E_j}) = (P-c)|_{E_j} has degree d_j >= 1, so the d_j points of E_j \cap X_c are
    distributed among the components, and the lattice records only sum_l a_{jl} = 0, not the
    distribution. So a_{jl} = 0 is NOT sufficient.
(c) a_{jl} = 0 is NOT necessary: control (P,Q) = (x^2y+x, y), Section 5: the fiber component
    x = 0 has ord_{E_1}(x) = -1, ord_{E_1}(xy+1) = +1, and the closure of {x=0} avoids E_1.
    (E_1 is unramified there, but (a) is a local statement valid for any e_j.)

FIRST FAILED INFERENCE in Step 2: "ord_{E_j}(h) = 0 for every ramified E_j implies that the
closure of {h = 0} misses every ramified E_j" is false by (b), and the converse is false by (c).
The datum that decides (AV_j) is the local intersection (C''_l . E_j)_z at the finitely many
points z of E_j \cap X_c, i.e. which fiber component carries each of the d_j zeros of
P|_{E_j} - c. This is information about the closed fiber X_c, invisible in the generic fiber
X_eta and in Pic(Xbar_eta). The lattice of divisors of ALL units (in the rational case the full
degree-zero lattice ker(deg) in Z^N + Z^{n_inf}) certainly contains elements with a_j = 0 on
all ramified j (e.g. deg(b) E_{j'} - d_{j'} b for an unramified j'), but such an element is a
product of powers of fiber components, not a single prime factor of some P - c, and by (b),(c)
even a single prime factor with the right a_j's need not satisfy (AV_j).

What would be needed: a fiber-level (vertical) invariant controlling, for a ramified line E_j,
the distribution of the points of E_j \cap X_c among the components of X_c. The banked
framework has none: (U),(G),(R) live on the generic fiber; (S) and (H) are numerical. No
further inference was found. (A2) remains OPEN, and by 3.0 it is as hard as the target.

## 4. Adjacent observation, not part of (A1)/(A2): per-line Suzuki inequality forces b = 0

Flagged for audit; not used above; not written to docs. It uses only banked inputs.

**Lemma 4.1.** For every c (no D_i vertical): chi(U_c) = mu - sum_{z in X_c \cap Z} ell(z),
where ell(z) = dim O_{X,z}/m_{pi(z)} O_{X,z}.

Proof. Budget Section 6 integrates the constructible function ell over X against chi_c with
pi_* ell = mu. Restrict to the finite flat X_c -> D_c: integral_{X_c} ell dchi_c = mu chi_c(A^1)
= mu. On U_c, ell = 1 (F etale: Keller). So chi_c(U_c) + sum_{z in X_c \cap Z} ell(z) = mu, and
chi_c = chi for complex algebraic varieties. (An independent derivation via Riemann-Hurwitz on
the normalizations of the components of X_c, using dim O_{X_c,z}/(s - s(z)) = sum over branches
of the ramification indices for a reduced curve germ, gives the same identity.) QED

For generic c all boundary points of X_c are generic points of the E_j, d_j of them on E_j,
with ell = e_j; so chi_gen = mu - sum_j e_j d_j, consistent with (H)+(S) in CONTEXT.md.

**Proposition 4.2.** With lambda_c = chi(U_c) - chi_gen >= 0 (banked (S)), for every c

    sum_{z in X_c \cap Z} ell(z) <= sum_j e_j d_j,   equivalently
    sum_{z in X_c \cap Z} [ e_j k_j(t) (m(z) - 1) - b_j(t) ] >= 0,          (*)

where z = nu_j(t), k(z) = ord_z(P|_{E_j} - c) = k_j(t) m(z), and m(z) >= 1 is the
intersection multiplicity at pi(z) of the vertical line D_c with the branch of D_i selected
by psi_j(t). Summing (*) over c recovers (B1) exactly (sum_t (k(z_t)-1) = d_j - 1 and
sum_t (k_j(t)-1) = f_j - 1), so (*) is the per-line refinement of the budget.

**Corollary 4.3 (unaudited).** b_j(t) = 0 for every j and t. Proof: b is finitely supported;
for each of the finitely many target points v_0 = pi(z_0) with b(z_0) > 0 the directions in
which the line through v_0 is tangent somewhere to a branch of some D_i are finitely many
(tangent lines from a point to a curve containing no line through that point; lines D_i
through v_0 are excluded by non-verticality). Choose the target direction outside all these
finite sets and outside the directions of the D_i. Then on the vertical line through v_0 all
m(z) = 1 and (*) gives sum b(z) <= 0, contradicting b(z_0) > 0. QED

Consequences via Theorem ZC (zero-correction-cyclic-germs.md), if 4.3 survives audit:
k_j = 1 everywhere, hence f_j = 1 for all j; X smooth along Z; every selected image branch
smooth; local model (u,w) -> (u^{e_j}, w) at every boundary point; and
mu - 1 = sum_j e_j with the point corrections gone. This does not touch (A1)/(A2): in (A1)
the relevant points already have e = 1, and in (A2) the obstruction of 3.2 is a distribution
of points, not a local germ type. The control in obstructions.md Section 7 with b > 0 has a
non-A^2 source, where (S) is unavailable, so there is no conflict. For the non-Keller control
(x^2y+x, y) Lemma 4.1 visibly fails (ell = 2 at the interior ramification point of each
fiber c != 0), which localizes the Keller input at "ell = 1 on U".

## 5. Controls

(a) Automorphism. N = 0, mu = 1, every fiber of every linear combination is a closed line
mapped isomorphically by the other coordinate; (A1) hypothesis and conclusion hold, 2.1-2.3
are consistent (AMS trivial, Gwozdziewicz trivial), (A2) holds trivially, (*) reads 0 <= 0.

(b) Non-Keller P = x^2y + x with Q = y. dP never vanishes, all fibers smooth and reduced;
U_0 = {x=0} + {xy=-1} ~ A^1 + C^*, U_c ~ C^* for c != 0, generic fiber rational. F is
quasi-finite, mu = 2. Normalization: X = Spec C[r,s,u]/(u^2+u-rs) (u = xy), smooth;
U -> X is (x,y) |-> (x^2y+x, y, xy), an open immersion with boundary the single line
E_1 = {s=0, u=-1} ~ A^1_r, e_1 = 1, pi etale along E_1 (2u+1 = -1 there). X_0 = {u=0} + {u=-1};
the component x=0 closes to {r=0,u=0}, disjoint from E_1; the component xy=-1 closes to
{r=0,u=-1}, which contains the boundary point (0,0,-1). So the (A1) hypothesis holds in the
CLOSED case; 2.1-2.2 hold (C'' = {r=0,u=0} ~ A^1_s via Q); AMS holds (x=0 is a coordinate
line); F is injective on x=0 ((0,y) |-> (0,y)); the Keller identity step 2.3 fails
(det JF = 2xy+1) and Gwozdziewicz does not apply; mu = 2. Hence every step of (A1) before
the last is non-Keller-valid and the whole force of (A1b) is Gwozdziewicz. The budget
consumer "all e_j = 1 implies mu = 1" fails because pi is not etale on U (branch curve
4rs = -1 inside pi(U)), and Q|_{U_c} is 2:1 ramified for c != 0. For (A2): ord_{E_1}(x) = -1
(x = u/s, u = -1 on E_1), ord_{E_1}(xy+1) = +1 (div(u+1) = E_1 + {r=0,u=-1}), while the
closure of {x=0} avoids E_1: the divisor coordinate is not the avoidance invariant (3.2(c)).

(c) P = xy. With Q = y: F contracts the line y = 0, is not quasi-finite, and U -> X is not an
open immersion (the framework's first Keller-specific input, proof.md Theorem 3). With
Q = x + y: mu = 2, S is integral over R, A = S, X = U, N = 0. U_0 = {x=0} + {y=0}, both closed
lines mapped isomorphically onto {r=0} by Q; (A1) hypothesis holds vacuously; AMS and
injectivity on x = 0 hold; det JF = y - x is not constant; mu = 2. Again the only failing step
is the last one, and "N = 0 implies mu = 1" fails for lack of etaleness on U.

(d) obstructions.md Section 7 controls: relevant only to Section 4 (b > 0 with non-A^2 source
or non-constant Jacobian); none satisfies the hypotheses of (A1).

## 6. Sources

Repository (banked, author level): CONTEXT.md facts (U),(T),(G),(R),(C),(H),(S),(E);
docs/proof.md Theorems 1-4 and Section 6; docs/normalization-boundary-budget.md Theorem
BUDGET, Sections 5-6 (definition of ell, k, b; constructible integration);
docs/unramified-boundary-refinement.md Theorem UR (parts 1-3);
docs/zero-correction-cyclic-germs.md Theorem ZC (used only in Section 4);
docs/plane-boundary-and-fibers.md (F1); docs/generic-fiber-mordell-weil.md Theorem 5.1.

Literature (statements re-derived or quoted; no prose copied):
- Abhyankar, Moh, "Embeddings of the line in the plane", J. reine angew. Math. 276 (1975)
  148-166, main theorem; Suzuki, "Proprietes topologiques des polynomes de deux variables
  complexes...", J. Math. Soc. Japan 26 (1974) 241-257. Used: a closed curve in A^2_C
  isomorphic to A^1 is a coordinate line after a polynomial automorphism. QUOTED AND CHECKED
  as a standard statement; edition/page not re-verified in this run.
- Gwozdziewicz, "Injectivity on one line", Bull. Soc. Sci. Lett. Lodz 43 (1993) 59-60.
  Statement as recalled in 2.3. QUOTED-UNCHECKED.
- Suzuki (1974), same paper; Zaidenberg, Lin, Dokl. Akad. Nauk SSSR 271 (1983); Gurjar,
  "A new proof of Suzuki's formula", Proc. Indian Acad. Sci. 107 (1997). Used only in
  Section 4 as banked (S): chi(U_c) >= chi_gen for every c. Version/pages not re-verified.
- Kaliman, Proc. AMS 117 (1993). Mentioned in 3.1 only; QUOTED-UNCHECKED, not used.
- Stacks 033P (normal of dim <= 2 is CM), 0C1B (Riemann-Hurwitz).

Status. (A1a) PROVED HERE. (A1b) CONDITIONAL on Gwozdziewicz and equivalent to it.
(A1c) OPEN with the failed inference in 2.5. (A2) OPEN with the failed inferences in 3.1
and 3.2, and equivalent to the target by 3.0. Section 4 is an unaudited adjacent claim.
No file other than this report was edited; nothing committed.

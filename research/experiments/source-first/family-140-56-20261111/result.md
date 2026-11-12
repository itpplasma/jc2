# The degree pair (140,56) in Wright's ring: a pole count at infinity forces a normal form, and the normal form has no solution

2026-11-11. Read base: `51d06110a`. Two independent reviews, [proof](review-proof.md) and
[computation](review-computation.md) (every computed verdict reproduced), both
REPAIR; their repairs are not yet applied to this text. The descent of section 3
was not reviewed as a proof.
Scripts and logs are listed in section 8.

## Verdict

1. **(140,56) is excluded under two boundary hypotheses** (PROVED +
   COMPUTED). There is no Keller pair P, Q (Jacobian a nonzero constant)
   with deg P = 140, deg Q = 56 that satisfies
   - **(E)** the full normalization has one missing prime E, of index 2,
     along which some coordinate x of the source plane has a simple pole;
     by restriction-library rows F25 and C1 this means that the
     normalization ring is Wright's ring
     `A = C[y, xy, x^2 y, x^3 y - x]` in a frame (x,y);
   - **(B)** in that frame the leading form of Q for the usual degree is
     c x^42 y^14, and the face of the Newton polygon of Q for the weight
     v(x) = -2, v(y) = 7 is the segment from x^42 y^14 to y^2.

   The proof has two parts. First, the descent (section 3, PROVED,
   author-only): a count of the poles of P on the level curves of Q,
   together with the Newton polygon, forces a normal form. That count needs
   the geometric degree mu = 12. It follows from (E) through Orevkov's
   equations for maps with one dicritical (section 1); one missing prime
   of the normalization means one dicritical. Second, the normal form leads to
   two finite polynomial systems. Both are the unit ideal over Q: Singular,
   cross-checked with Maple (COMPUTED, section 4).
2. **Family 28(3m-1, m).** The descent holds for every member of the
   family, with mu = 6m, which is Orevkov's value for every member found.
   It leaves two cases: f1 = 0 and f1 != 0, where f1 is one coefficient of
   the normal form. Decided so far:

   | m | degrees | f1 = 0 | f1 != 0 |
   |---|---------|--------|---------|
   | 2 | (140,56) | excluded | excluded |
   | 3 | (224,84) | excluded | not finished |
   | 4 | (308,112) | excluded | not run |
   | 5 | (392,140) | not finished | not run |
   | 6 | (476,168) | excluded | not run |
   | 7 | (560,196) | not finished | not run |

   "Not finished" means no result within the 115 s limit. For f1 != 0 at
   m = 3 this holds for Singular over Q, Maple over Q and msolve modulo
   1000003.
3. **Win gate.** The result removes a nonempty class of hypothetical
   counterexamples: those of degrees (140,56) that satisfy (E) and (B).
   It does not remove (140,56) from the open list of Guccione, Guccione,
   Horruitiner and Valqui (arXiv:1708.07936v1, "GGHV" below) without these
   hypotheses. Hypothesis (B) is exactly their corner data for family F11
   at j = 0, provided their normalized frame is the frame of (E) with x and
   y exchanged; that identification is not proved here (section 1.2).
   Everything is author-only. The descent of section 3 needs an
   independent review before the exclusion counts as accepted.

## BEFORE / AFTER

**BEFORE.** (140,56) is one of the 34 degree pairs with maximal degree at
most 150 that GGHV could not exclude (family F11, j = 0, corner (7,21)). It
lies above the degree bound 125 of restriction-library row B7. Row F25 gives
the ring A under (E). The scope notes of the series-A packet contained only
an exploratory computation with conjectured supports; the normal form had
not been proved.

**AFTER (author-only, pending review).**

| class of hypothetical counterexamples | status |
|---|---|
| degrees (140,56), (E), (B) | removed (sections 3-4) |
| degrees 28(3m-1, m), m = 3, 4, 6, (E), (B_m), f1 = 0 | removed (f1 is defined in Theorem 8) |
| degrees 28(3m-1, m), m = 3, 4, 6, (E), (B_m), f1 != 0 | open; the finite system is written down but not decided |
| degrees (140,56) without (E) or without (B) | open |

(B_m) is (B) with the monomials x^(21m) y^(7m) and y^m in place of
x^42 y^14 and y^2.

In addition, as an unconditional statement about A (COMPUTED), no pair in
A with Jacobian a nonzero constant has the normal form of Theorem 8 for
m = 2.

## Notation

(x,y) is a polynomial frame of the source plane, and P, Q have constant
Jacobian kappa != 0. A is the full normalization (the integral closure of
C[P,Q] in C(x,y)), Y = Spec A, and mu is the geometric degree, that is,
the degree of the finite map (P,Q): Y -> C^2. Put

    X = x^3 y - x,    z = x^2 y,    L = C[X, 1/X, z].

The Newton polygon N(f) of f in L is taken in the plane of exponents
(a, k) of X^a z^k. For a weight w = (rho, sigma), v_w(f) is the maximum of
rho a + sigma k over the support of f, and l_w(f) is the part where it is
attained. [f, g] = f_X g_z - f_z g_X.

The family is deg P = 28(3m-1), deg Q = 28m, m >= 2, with ratio
r = (3m-1)/m. GGHV write their pair as (m_G, n_G) = (j+2, 3j+5) and list
degrees 28(m_G, n_G) with P and Q exchanged; their j + 2 is the m used
here.

## 1. Boundary data

### 1.1 Orevkov's equations: the missing prime, its index and mu (COMPUTED)

The enumerator of the pole-count packet
(`../../cross-library/orevkov-family-pole-count-20261110/family.py`,
author-only) implements Orevkov's equations (8)-(15) (jci-e.pdf,
Proposition 2.5). Substituting its own relations k0 = m x d1 d2,
k1 Dt1 = m x d2 R1 - 1, D1 = d1 Dt1 and D2 = d2 Dt2 into its degree
formulas gives

    deg P = D1 D2 (m x + a),    deg Q = R1 D2 (m x + a),    gcd(D1, R1) = 1.

Here m, x, d1, d2, Dt1, Dt2, D1, D2, R1, a are Orevkov's parameters as used
by the enumerator; his m is not the family index m. The identity is checked
on all 227 solutions with N <= 60 (`orevkov_degrees.log`). It fixes D1/R1
as deg P/deg Q in lowest terms and bounds D2 (m x + a) by the gcd of the
degrees, so all solutions with given degrees can be enumerated without a
bound on N. Result:

| degrees | solutions (N = mu, a, n, S1, D1, D2, k0, k1) |
|---|---|
| (140,56) | (12, 1, 2, 2, 5, 7, 3, 1) only |
| (224,84) | (18, 1, 2, 2, 8, 7, 3, 1), (18, 1, 2, 1, 8, 7, 6, 2) |
| (308,112) | (24, 1, 2, 2, 11, 7, 3, 1) |
| (392,140) | (30, 1, 2, 2, 14, 7, 3, 1), (30, 1, 2, 1, 14, 7, 6, 2) |
| (476,168) | (36, 1, 2, 2, 17, 7, 3, 1) |
| (560,196) | (42, 1, 2, 2, 20, 7, 3, 1), (42, 1, 2, 1, 20, 7, 6, 2) |
| exchanged pairs | none |

So a one-dicritical realization of (140,56) in Orevkov's sense has a = 1
(v_E(x) = -1) and n = 2 (index 2), which is (E), and mu = N = 12. Every
member listed (m = 2, ..., 7) has a = 1, n = 2 and mu = 6m. This rests on the author-only enumerator, whose
two printed examples (N = 9 and the (600,90) solution) were checked against
Orevkov's paper.

### 1.2 GGHV's corner data in the frame of A (translation PROVED; frame identification is a hypothesis)

GGHV, p. 25, family F11: A0 = (7,21), A'0 = (1,0), final corner
A1 = (13/7, 3), k = 2. For their degree-56 polynomial (our Q) with
m_G = 2, the edge from m_G A'0 = (2,0) to m_G A0 = (14,42) lies on the
line 7i - 2j = 14 in their exponents (i,j) of x_G^i y_G^j. Exchanging
x_G = y and y_G = x, the edge runs from y^2 to x^42 y^14 in the
direction of the weight v(x) = -2, v(y) = 7. That is (B).

**Lemma 1.** For f in A,

- the (-2,7)-weight of f in (x,y) equals v_(1,3)(f) in (X,z), and the
  leading forms correspond under X -> x^3 y, z -> x^2 y;
- in the same way the usual degree in (x,y) corresponds to v_(4,3).

*Proof.* The (-2,7)-leading monomial of X^a z^k is x^(3a+2k) y^(a+k), of
weight a + 3k. The map (a,k) -> (3a+2k, a+k) is injective, so leading
monomials of distinct (a,k) do not cancel. All other monomials of X^a z^k
have smaller weight, because x has weight -2 < 1 = weight of x^3 y. For the
usual degree the leading monomials are the same and the weight is 4a + 3k.
QED

So (B) reads: v_(4,3)(Q) = 56 with l_(4,3)(Q) = mu_Q X^14, and the (1,3)-face
of N(Q) is the segment from (14,0) to (-4,6). The final corner A1 says in
addition that the face polynomial is a pure sixth power. Lemma 8 below
proves this from mu = 12, so A1 is not used. Whether GGHV's normalized
frame of a hypothetical counterexample satisfying (E) is the frame of (E)
is not proved; (B) is therefore kept as a hypothesis. Orevkov's data for
the same solution (S1 = 2, D2 = 7) are consistent with a face of weight
(2,-7) at the point [0:1:0], but the tree for S1 = 2 has not been built.

## 2. Wright's ring in Laurent coordinates (PROVED)

**Lemma 2.**

(a) dX ^ dz = x^2 (z-1) dx ^ dy, checked symbolically in `identities.log`.
Hence (P,Q) is a Keller pair if and only if

    [P, Q] = kappa (z - 1) X^-2.                                   (K)

(b) A = sum over a >= 0 of X^a C[z], plus sum over j > 0 of
X^-j (z-1)^j z^ceil(j/2) C[z].

(c) Y minus {X = 0} is C* x C with coordinates (X, z). The curve {X = 0}
in Y is the y-axis together with the curve {x^2 y = 1} closed up by one
point of E.

*Proof.* (a) is direct. (b): this is the decomposition by the weight
wt x = 1, wt y = -2 in Proposition 1 of the series-A packet, rewritten
with x = X/(z-1). (c): on the chart (t,w) of the packet, X = w and
z = 1 + w t. QED

**Lemma 3 (charts).** For c in C[X], the map delta_c: (X, z) -> (X, z + c(X) X^2)
is an automorphism of A. In the chart (x', y') = (x o delta_c, y o delta_c)
the ring A has the same generators, and

    J_(x',y')(P, Q) = kappa j_c,    j_c = 1 - c(X) x'^2 (z' - 1),

where X = x'^3 y' - x' and z' = x'^2 y' (`identities.log`, c = c0 + c1 X).
The y'-degree of f is v_(1,1) of f written in (X, z'). QED

## 3. The descent (PROVED under (E), (B_m) and mu = 6m; author-only)

Put d = 3m, the z-degree of Q (Lemma 4), and sigma = 2m/(3m-1).

**Lemma 4 (shape).**
1. N(Q) lies in {a + 3k <= 7m}. Its columns have a >= -2m, column -2m is
   mu_Q (z-1)^(2m) z^m, and the coefficient of z^(3m) is mu_Q X^(-2m).
2. The (4,3)- and (1,3)-faces of P are r times those of Q. Column
   -2(3m-1) of P is mu_P (z-1)^(2(3m-1)) z^(3m-1).
3. As a polynomial in z over C((1/X)), Q - c has 3m roots, all of degree
   3 in X.

*Proof.*
1. By Lemma 2(b), a nonzero column -j contains a point with
   k >= j + ceil(j/2). Together with a + 3k <= 7m this gives j <= 2m.
   Column -2m then has degree exactly 3m.
2. Write Delta_w = v_w(P) + v_w(Q) - (rho + sigma) - v_w(J), where J is the
   right side of (K). If Delta_w > 0, then [l_w P, l_w Q] = 0, and so
   l_w(P)^m and l_w(Q)^(3m-1) are proportional. For rho, sigma > 0 we have
   v_w(J) = sigma - 2 rho, so Delta_w >= (28m - 6) rho - 2 sigma > 0 on the
   arc from (4,3) to (1,3). So the faces are homothetic with ratio r.
3. Point 1 and (B_m) make the upper Newton polygon of Q - c over C((1/X))
   one segment of slope 3. QED

**Lemma 5 (ends).** For general c, every end of the curve {Q = c} in Y
lies over X = infinity. The same holds for {P = c}.

*Proof.* The top coefficient mu_Q X^(-2m) has no zero in C*, so no root
escapes to z = infinity over X != 0. As X -> 0, the substitutions
z = 1 + X t and z = X^2 u reduce Q = c to a polynomial equation in t of
degree 2m with leading coefficient mu_Q, and to one in u of degree m with
leading coefficient mu_Q (columns -j contribute t^j, respectively
u^(j/2) for even j and nothing for odd j). This accounts for all 3m roots.
Their limits are finite points of Y: the point (t, 0) of the (t,w)-chart,
and the point (0, u) of the y-axis. P is handled the same way. QED

**Lemma 6 (pole count).** Let zeta_1, ..., zeta_3m be the roots of Q = c at
X = infinity, and set

    delta_i = sum over j != i of deg(zeta_i - zeta_j),    D = sum over i < j of deg(zeta_i - zeta_j).

Then the pole order of P along root i is p_i = 2 + 2m - delta_i > 0, and
the sum of the p_i is 3m(2 + 2m) - 2D = mu. With mu = 6m this gives
D = 3m^2.

*Proof.* (P,Q): Y -> C^2 is finite of degree mu, so P restricted to the
smooth curve {Q = c} is finite of degree mu, which is its total pole
order. By Lemma 5 all poles lie at X = infinity. Along a root,
pi_i(X) = P(X, zeta_i(X)) satisfies pi_i' = [P,Q]/Q_z, and

    Q_z(zeta_i) = mu_Q X^(-2m) prod_(j != i) (zeta_i - zeta_j),
    deg(zeta_i - 1) = 3.

So deg pi_i' = 1 + 2m - delta_i. This is never -1, since that would give
a logarithm, and it is not below -1, since the end lies at infinity and
P is finite. Hence deg pi_i = deg pi_i' + 1. QED

**Lemma 7 (Jacobian face).** Let f, g be (1,s)-homogeneous with top
vertices on one ray from the origin, f's being r times g's, and let
[f, g] be a nonzero multiple of X. Then the bottom vertex of g has
z-exponent at most 1, and every non-monomial factor of g is simple. The
same holds for f.

*Proof.* Euler's identity for the weight (1,s) gives
X [f,g] = v_f f g_z - v_g g f_z, with v_f = r v_g. If the bottom vertices
are not parallel, the lowest z-power of [f,g] is k_f + k_g - 1, which must
be 0. If they are parallel, h = f^m / g^(3m-1) tends to a constant at z = 0
and satisfies h_z = -(m c / v_g) X^2 f^(m-1) / g^(3m). The left side has
order > -1 at z = 0, the right side order -k_g (4m-1)/m, which forces
k_g = 0. A repeated non-monomial factor u of g divides [f,g] to order at
least its multiplicity minus 1, which is impossible for a monomial. QED

**Lemma 8 (clusters).** Group the roots of Q = c by common leading parts of
their Puiseux expansions. For a cluster C whose Q-vertex is (a_C, m e_C)
(so C has m e_C roots), the P-vertex is (r a_C, (3m-1) e_C). Along C,
v_(1,s)(J) = 1 for every level s < 3. Hence Delta >= ((1+r) m e_C - 1)
(s - sigma_C) with

    sigma_C = (2 - (1+r) a_C) / ((1+r) m e_C - 1),

and

    D(C) := sum over pairs in C of deg(difference) >= binom(m e_C, 2) sigma_C,

with equality if and only if C does not split at any level above sigma_C.

*Proof.* Above sigma_C the leading forms are an m-th and a (3m-1)-th power
of one form R, so a split at level s* gives children with m e_j roots and
vertices a_j = a_C + m (e_C - e_j) s*. The lower bound, as a function of s*,
is linear and equals the right side at s* = sigma_C. Its slope is

    m^2 sum over j<k of e_j e_k - sum over j of binom(m e_j, 2) (1+r) m (e_C - e_j) / ((1+r) m e_j - 1),

which is positive because (m e_j - 1)(1+r) m < m ((1+r) m e_j - 1) for
r > 0. At s = sigma_C, Delta = 0 and [l P, l Q] = -kappa c1 X (up to sign).
By Lemma 7 all roots of C then separate at level sigma_C, apart from at
most one root below. QED

For the whole set of roots, a = -2m and e = 3, so sigma = 2m/(3m-1) and
binom(3m, 2) sigma = 3m^2 = D (Lemma 6). So there is no split, and every
level above sigma is a shift of all roots together. The common part is
fixed by the Galois group of C((1/X)), so it has integer exponents in
(sigma, 3], that is, 1, 2, 3.

**Theorem 8 (normal form).** Under (E), (B_m) and mu = 6m:

- all roots of Q = c and of P = c' at X = infinity are
  f(X) + O(X^sigma) with one common polynomial
  f = -c1 X^3 + f2 X^2 + f1 X, where c1 != 0;
- after z -> z + f(X) the Newton polygons satisfy
  N(Q) in {(3m-1) a + 2m k <= 2m} and N(P) in {(3m-1) a + 2m k <= 2(3m-1)};
- in the chart delta_c with c = c0 + c1 X and c0 = -f2 (Lemma 3),
  deg_(y') Q = m and deg_(y') P = 3m - 1, and the top y'-parts are
  mu_Q X^(-2m) (z' - f1 X)^(3m) and mu_P X^(-2(3m-1)) (z' - f1 X)^(3(3m-1)).

*Proof.* The roots follow from Lemma 8. The bound on the Newton polygons
holds because all root degrees are at most sigma after the shift; the
elementary symmetric functions bound the coefficients. delta_c removes
c1 X^3 and f2 X^2 and is an automorphism of A. The shift by f1 X preserves
v_(1,1), and on the two regions v_(1,1) is attained only at
(-2m, 3m) and (-2(3m-1), 3(3m-1)). QED

Consistency check (by hand, not a claim). With the boundary data of
Moh's case, (64,48) and mu = 9, the same count gives Jacobian level 3/4
and D = 27 = (63 - 9)/2. The Newton polygon it predicts is the reviewed
cubic and quadratic normal form of the series-A packet.

## 4. The finite systems (COMPUTED)

`normal_form.sage` writes P and Q in the basis of A of y'-degree
<= 3m - 1 and <= m: x^j y^i with j <= 2i, and X^a z^l. It fixes the top
parts with mu_Q = mu_P = 1 (scaling P and Q). The support conditions after
z -> z + f1 X are linear and are solved exactly first. The torus
x -> lambda x, y -> lambda^-2 y then gives two cases: f1 = 0 with c1 = 1,
and f1 = 1 with c1 free and c1 c1inv = 1. The Keller condition of Lemma 3
gives the equations. `decide.sage` computes a Groebner basis over Q with
Singular's slimgb.

| m | case | unknowns | equations | Groebner basis over Q | Maple over Q |
|---|------|----------|-----------|-----------------------|--------------|
| 2 | f1 = 0 | 27 | 33 | [1], < 0.1 s | [1], < 0.5 s |
| 2 | f1 = 1 | 27 | 74 | [1], 2-8 s | [1], < 1.5 s |
| 3 | f1 = 0 | 41 | 49 | [1], < 2 s | [1], 102 s |
| 4 | f1 = 0 | 51 | 61 | [1], < 0.1 s | not run |
| 6 | f1 = 0 | 75 | 89 | [1], 0.1 s | not run |
| 3 | f1 = 1 | 41 | 202 | not finished in 115 s (also Maple; msolve mod 1000003) | |
| 5, 7 | f1 = 0 | 65, 89 | | not finished in 115 s (m = 5: slimgb and std) | |

Controls (`control.log`): replacing kappa j_c by kappa J(P0,Q0) for a
random pair from the same parametrization gives a non-unit ideal in both
m = 2 cases, and the planted values satisfy all equations. This checks
that the parametrization, the basis and the equations can report a
solution.

## 5. What did not follow

- (E) and (B) are not derived from the degrees. The unconditional status of
  (140,56) is unchanged.
- f1 != 0 for m >= 3 is undecided. A two-minute run is not enough at
  m = 3. The f1 = 0 systems at m = 5 and m = 7 did not finish, although
  m = 6 took 0.1 s.
- No argument for all m. The count of section 3 is uniform in m, but each
  finite system is decided separately.
- The descent does not show that f1 = 0. The coefficient f1 is a genuine
  modulus: the shift z -> z + f1 X is not an automorphism of A, and the
  translation x -> x + b does not preserve (B).

## 6. Limits

- Author-only. Sections 1.2, 2 and 3 have not been reviewed. Lemmas 6-8
  are the new step and need an independent check, in particular the
  Puiseux bookkeeping of Lemma 8 and the use of the Galois group.
- mu = 12 comes from Orevkov's equations through the author-only
  enumerator. Without it, Lemma 8 gives only mu <= 12, and the cases
  mu < 12 (splits) are not treated.
- (B) is GGHV's corner data only if their frame agrees with the frame of
  (E). Orevkov's data for S1 = 2 support (B) only by analogy with the rules
  checked for S1 = 1.
- Each Groebner basis over Q is exact. Singular and Maple agree on the
  three cases run in both. No certificate (cofactor representation of 1)
  is stored.

## 7. Prior work searched

Searched: docs/restriction-library.md (rows B7, B21, C1, C17, C22, F25,
W16), the live proof graph and `git show c63b7036:docs/proof-graph.yaml`,
and the idea reservoir (`proof_context.py ideas`) with the terms Wright
ring, Puiseux, pole count, F11, corner (7,21), one missing prime. Nothing
excludes (140,56) or proves a normal form for F11. The note
`research/coord-20260922/bm3-bm3-r8c-g44-moh-intersection/proof.md`,
section 5, records that F9's (7,-2)-face has two factors while F10 and F11
end in the final corner (13/7,3). This agrees with the single sixth power
of Lemma 8.

## 8. Files

| file | content |
|---|---|
| `orevkov_degrees.py`, `.log` | degree identity on all 227 solutions with N <= 60; complete list of one-dicritical solutions with the family degrees (section 1.1) |
| `identities.sage`, `.log` | dX ^ dz = x^2 (z-1) dx ^ dy; delta_c preserves A; chart Jacobian j_c (Lemmas 2-3) |
| `normal_form.sage` | the finite systems of Theorem 8 (bases of A, top parts, support conditions, Keller equations) |
| `decide.sage` | Groebner basis over Q (Singular); export to Maple |
| `decide.log` | all runs of section 4, including those that did not finish |
| `control.sage`, `control.log` | planted-solution controls, m = 2 |
| `maple_check.log` | Maple cross-check over Q, m = 2 (both cases) and m = 3 (f1 = 0) |
| `run_all.sh` | reproduces `decide.log`, `control.log`, `maple_check.log` (each run capped at 115 s) |

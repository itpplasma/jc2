# Producer C: the boundary line at its point at infinity

2026-09-09. Base commit 17e5e6f. Author calculation; independent review pending.
Outcome: NEGATIVE for the forcing e_j = 1. Every local identity at p_j is
computed exactly; the identities are consistent with every e_j >= 1, and the
exact first failed inference is recorded in Section 3. JC2 is not settled here.

## 1. Setup and notation

Model. W is the minimal resolution of indeterminacy of the rational map
F = [1 : P : Q] : P^2_source --> P^2_target by point blowups
(elimination of indeterminacy for a rational map from a smooth projective
surface, Beauville, Complex Algebraic Surfaces, Thm II.7; every center is a
base point of the net spanned by the pullbacks of the three target
homogeneous coordinates r_0, r_1, r_2, with H_t = {r_0 = 0}). Write
p : W -> P^2_source, q : W -> P^2_target, U = A^2 = W \ D,
D = p^{-1}(H_s). Since every center is a point of a smooth line or of a
previous exceptional curve, D is a simple normal crossings tree of P^1's
(normalization-boundary-budget.md, Section 2); the further SNC blowups
mentioned there are not needed.

Lattice. Let l be the class of p^*(line) and Ebar_1..Ebar_kbar the total
transforms of the successive exceptional curves; the intersection form is
diag(1,-1,...,-1). Let n = max(deg P, deg Q) be the polynomial degree and
nu_i the multiplicity of the base scheme of the net at the i-th center. Then

    M := q^*H_t = n l - sum_i nu_i Ebar_i,
    mu = M^2 = n^2 - sum_i nu_i^2,                       (C.0)
    K_W = -3 l + sum_i Ebar_i.

For a component E of D the following valuations are model independent:

    m_E   = ord_E(M)               (multiplicity in q^*H_t),
    a_E   = ord_E(omega),          omega := q^*(dr wedge ds),
    k_E   = ord_E(R_q) = a_E + 3 m_E   (zero order of det dq, from
                                        div(omega) = -3 q^*H_t + R_q).

Keller input. omega = kappa p^*(dx wedge dy), so a_E equals the SOURCE
coefficient of p^*(dx wedge dy): -3 on H_s and, for an exceptional curve
born at a center lying on curves of coefficients a (and b),
a + 1 (resp. a + b + 1) (plane-boundary-and-fibers.md, Section 5). This is the
only place where the Keller condition enters below; call it (KEL). For a
non-Keller map, ord_E(omega) = a_E^src + ord_E(p^* det JF) instead.

Four kinds of components of D (D_inf := Supp M):

  (h) horizontal at infinity: m_E > 0, q(E) = H_t;
  (c) contracted at infinity: m_E > 0, q(E) = a point of H_t;
  (d) affine dicritical: m_E = 0, q(E) = Dbar_i, the closure of an affine
      target curve; these are exactly the Ebar_j of (B3);
  (a) affine-contracted: m_E = 0, q(E) = an affine point.

For (d) and (a), omega is regular along E (dr wedge ds is regular on the
affine target), so a_E >= 0; for (a) additionally a_E >= 1 because dq kills
the tangent of a contracted curve, so det dq vanishes along it. For (d),
e_E - 1 = a_E (finite DVR extension, tame), i.e.

    e_j = a_{Ebar_j} + 1.                                (C.1)

Data on Ebar_j. E_j = Ebar_j \ {p_j} = A^1_w (B3). P_j = P|E_j, Q_j = Q|E_j of
degrees a_j, b_j (at least one positive; both positive in the fixed generic
target coordinates). Put n_j := max(a_j, b_j), delta_i := deg Dbar_i (the
degree of a reduced equation of D_i), f_j = deg(Ebar_j -> Dbar_i). Let
v_i := q(p_j) in H_t be the unique point at infinity of Dbar_i. Let G_j be
the component of D_inf through p_j, and C_1..C_m the other components of D
adjacent to Ebar_j.

Where S = C[x,y] and the A^2 source are used: the unimodular tree, the
negative definite p-exceptional lattice (Section 2, (L6)), the value -3 and
the recursion for a^src (KEL), and the one-attachment-point fact (B3)
(which needs the tree). Nothing else below uses A^2; the map-general
statements are marked as such.

## 2. Exact local identities at p_j

(L1) Intersections with D_inf. Ebar_j meets D_inf in exactly one point p_j
(B3). D is SNC, so exactly one component of D_inf passes through p_j, namely
G_j, transversally:

    (Ebar_j . G_j)_{p_j} = 1,   (Ebar_j . D_inf) = 1,
    (Ebar_j . G)_{p_j} = 0 for every other component G of D_inf.

(L2) The multiplicity of G_j in M. By (L1), Ebar_j . M = m_{G_j}. By the
projection formula, Ebar_j . M = f_j (Dbar_i . H_t) = f_j delta_i. Along
Ebar_j the map is w -> [1 : P_j(w) : Q_j(w)] = [z^{n_j} : z^{n_j}P_j : z^{n_j}Q_j]
with z = 1/w, so the pullback of H_t to Ebar_j has order n_j at p_j. Hence

    m_{G_j} = (Ebar_j . M)_{p_j} = n_j = max(a_j, b_j) = f_j delta_i.   (C.2)

In particular f_j divides max(a_j, b_j). (Map-general.)

(L3) The place of Dbar_i at v_i. Relabel so that a_j = n_j (i.e. P has the
maximal pole; otherwise exchange the roles of r and s in what follows). Let
beta_0 = lim_{w->inf} Q_j/P_j (zero if b_j < a_j) and
c_j := deg(Q_j - beta_0 P_j) < a_j. In the target chart (alpha, beta) =
(1/r, s/r - beta_0) at v_i the place of Dbar_i is parametrized by
tau, tau^{f_j} ~ 1/w:

    (alpha, beta) = (tau^{delta_i} unit, tau^{(a_j - c_j)/f_j} unit),
    multiplicity of the place = (a_j - c_j)/f_j,
    (Dbar_i . H_t)_{v_i} = delta_i = a_j/f_j.

The place is smooth at v_i iff a_j - c_j = f_j. (Map-general.)

(L4) Valuations of omega at p_j. Choose local coordinates (u, z) at p_j
with G_j = {u = 0}, Ebar_j = {z = 0}. Since q is a morphism and the only
component of D_inf through p_j is G_j with multiplicity n_j,

    r = p_1/u^{n_j},   s = p_2/u^{n_j},   p_1, p_2 regular, p_1(p_j) != 0

(the last after the relabeling of (L3)). Put beta = p_2/p_1. A direct
computation (checked symbolically) gives

    omega = dr wedge ds
          = -p_1^2 u^{-2 n_j - 1} Phi du wedge dz,
    Phi := (n_j - u d_u log p_1) beta_z + u (d_z log p_1) beta_u.       (C.3)

Along u = 0, Phi = n_j beta_z(0, z), and beta(0, z) is the target coordinate
of q|G_j. Therefore

    ord_{G_j}(omega) = a_{G_j} = -2 n_j - 1 + ord_{G_j}(Phi),
    ord_{G_j}(Phi) = 0  iff  G_j is horizontal (kind (h)),
    ord_{G_j}(Phi) >= 1 iff  G_j is contracted (kind (c)).             (C.4)

Equivalently k_{G_j} = n_j - 1 + ord_{G_j}(Phi): the resolved Jacobian
vanishes to order exactly m_G - 1 along a horizontal curve and to order at
least m_G along a contracted one. This is map-general and holds for EVERY
component G of D_inf with n_j replaced by m_G. Along Ebar_j itself,

    ord_{Ebar_j}(omega) = e_j - 1 = a^src_{Ebar_j}     (by (KEL) and (C.1)).

Since D is SNC and div(omega) is supported on D, near p_j

    omega = unit . u^{a_{G_j}} z^{e_j - 1} du wedge dz.               (C.5)

(L5) Adjunction on Ebar_j = P^1. (K_W + Ebar_j) . Ebar_j = -2 with
K_W = div(omega) gives, using (C.1), (L1) and the adjacency list,

    e_j Ebar_j^2 + a_{G_j} + sum_{l=1}^m a_{C_l} = -2.                (C.6)

Equivalent forms, using K_W = -3M + R_q and (C.2):

    R_q . Ebar_j = 3 n_j - 2 - Ebar_j^2,                               (C.7)
    (e_j - 1) Ebar_j^2 + k_{G_j} + sum_l k_{C_l} = 3 n_j - 2 - Ebar_j^2. (C.8)

Normal-bundle form (same content): with nu : P^1 -> Dbar_i the
normalization, deg N_nu = 3 delta_i - 2, and q_j = q|Ebar_j of degree f_j
with ramification divisor of degree 2 f_j - 2 (order f_j - 1 at p_j, since
Ebar_j is the only point over the one place at infinity, plus f_j - 1 on
the affine part by (B4)),

    N_{Ebar_j} = q_j^* N_nu (Ram q_j) (-R_q|Ebar_j),
    Ebar_j^2 = 3 n_j - 2 - R_q . Ebar_j,

which is (C.7) again. (C.6)-(C.8) are the requested exact identity relating
e_j, the coefficients of the curves meeting Ebar_j and Ebar_j^2.
(C.6) with (C.1) is the general tree identity (F4); it is an IDENTITY of the
point-blowup calculus and holds for every component of every such tree.

(L6) Sign of Ebar_j^2. The strict transform of H_s lies in D_inf: at a
generic point of H_s the pullback of [r_0 : r_1 : r_2] is
[z^n : P_n + O(z) : Q_n + O(z)] (top-degree forms), which lands on H_t.
Hence every affine dicritical Ebar_j is p-exceptional. The p-exceptional
curves span the orthogonal complement of l, which is negative definite for
diag(1,-1,...,-1). Therefore Ebar_j^2 <= -1, with the exact value

    Ebar_j^2 = -1 - pi_j,   pi_j := #{later centers lying on Ebar_j},   (C.9)

because Ebar_j = Ebar_{j'} - sum_{i proximate to j'} Ebar_i in the basis.
So "dicritical, not necessarily negative" is settled: it IS negative. (Uses
A^2 through P^2_source and point blowups.)

(L7) Position of Ebar_j in the minimal model (exact tree structure at p_j).
At a stage of the resolution, a point not lying on a curve of positive m is
not a base point, because there the pulled-back r_0 is a unit. Hence:

  (i) Every center lies on a curve of kind (h) or (c).
  (ii) Ebar_j is born either at a smooth point of a curve G^(0) with
       m_{G^(0)} > 0, or at a crossing G^(0) ∩ E_b with m_{G^(0)} > 0. In the
       crossing case m_{E_b} = 0: otherwise Ebar_j would meet D_inf in two
       points at birth; a later blowup at such a crossing inserts a curve E'
       with m_{E'} = m_{G'} - nu, and either m_{E'} > 0 (still two attachment
       points; iterate, the resolution is finite, so (B3) fails) or
       m_{E'} = 0, in which case E' is an affine curve adjacent to D_inf,
       hence a second dicritical root in the forest component of Ebar_j,
       contradicting Section 3 of normalization-boundary-budget.md. E_b is
       then affine-contracted (its forest component already has the root
       Ebar_j), so a_b >= 1.
  (iii) Later centers on Ebar_j lie at its current attachment point to D_inf
       (the only point of Ebar_j on a curve of positive m); each such blowup
       replaces the D_inf neighbour G^(k) by G^(k+1) with
       a_{G^(k+1)} = a_{G^(k)} + e_j and m_{G^(k+1)} = m_{G^(k)} - nu_(k+1) > 0.
       Every one of these curves lies in D_inf: a curve G^(k+1) with
       m = 0 would be an affine curve adjacent to D_inf, hence a dicritical
       root of the forest component of Ebar_j distinct from Ebar_j,
       contradicting Section 3 of normalization-boundary-budget.md.

Consequently the adjacency list of Ebar_j is {G_j} ∪ {E_b or nothing}, and
the recursion (KEL) at birth gives the exact birth identity

    e_j = 2 + a_{G^(0)} + [a_b],   [a_b] := a_b or 0,               (C.10)
    a_{G_j} = a_{G^(0)} + pi_j e_j,   G_j = G^(pi_j).                (C.11)

Substituting (C.9)-(C.11) into (C.6) gives -2 identically, as it must.
Two consequences of (C.4) and (C.10):

  * If G^(0) is horizontal then a_{G^(0)} = -2 m_{G^(0)} - 1 <= -3, so the
    smooth-point birth is impossible and the crossing birth needs
    a_b = e_j - 1 + 2 m_{G^(0)}.
  * If pi_j = 0 and the birth is at a smooth point, G_j is contracted
    (kind (c)) and q(G_j) = v_i, with a_{G_j} = e_j - 2 >= -1 and
    k_{G_j} = 3 n_j + e_j - 2.

## 3. Attempt to force e_j = 1, with the exact first failed inference

Inference chain.

  (1) (C.9): Ebar_j^2 <= -1. PROVED.
  (2) (C.6) and (1): e_j <= 2 + a_{G_j} + sum_l a_{C_l}. PROVED
      (equivalently k_{G_j} + sum_l k_{C_l} >= 3 n_j - 2 + e_j from (C.8)).
  (3) To conclude e_j = 1 one needs

        a_{G_j} + sum_l a_{C_l} <= -1,
        equivalently k_{G_j} + sum_l k_{C_l} <= 3 n_j - 1,
        equivalently (minimal model, (C.10)) a_{G^(0)} + [a_b] <= -1.

FIRST FAILED INFERENCE: (3). It is not derivable from (L1)-(L7), from
nefness of M, from M^2 = mu, from the connectedness of D_inf, from the
unimodular tree, or from (B1). Reasons:

  (a) (C.6) is an identity of the point-blowup calculus ((F4)), true for
      every component of every tree with any assignment of dicritical
      status; it therefore imposes no inequality. The whole content of the
      Keller condition at Ebar_j is (C.10): e_j - 1 is the P^2-discrepancy
      of Ebar_j, which is one more than the sum of the discrepancies of the
      curves through its birth center. Forcing e_j = 1 is exactly forcing
      the D_inf curve G^(0) carrying the birth center to have discrepancy
      -1 - [a_b].

  (b) Numerical witness T_n (a numerical tree, NOT asserted realizable by a
      polynomial map): chain H_s - E_1 - E_2 - E_3 - E_4, each center a
      smooth point of the previous curve, source coefficients
      (-3, -2, -1, 0, 1), self-intersections (0, -2, -2, -2, -1), base
      multiplicities nu = (n, n, n, n), polynomial degree 4n,
      M = 4n l - n (Ebar_1 + Ebar_2 + Ebar_3 + Ebar_4),
      m = (4n, 3n, 2n, n, 0). Then M . E_4 = n, M . E_3 = M . E_2 = M . E_1 = 0,
      M . H_s = 3n, M nef, M^2 = 12 n^2 = (4n)^2 - 4 n^2 = mu, D_inf =
      {H_s, E_1, E_2, E_3} connected, E_4 = Ebar_j affine dicritical with
      n_j = n, G_j = E_3 contracted with a_{G_j} = 0, k_{G_j} = 3n,
      pi_j = 0, and (C.10) gives e_j = 2. (C.6): 2(-1) + 0 = -2. (C.8):
      (2-1)(-1) + 3n = 3n - 1 = 3n - 2 + 1. (B1) is satisfiable
      (n = 1: mu = 12, f_j = 1, delta_i = 1, 2 + sum b = 11). Every identity
      of Section 2 holds with e_j = 2. Hence no inequality among
      (C.1)-(C.11), nefness, unimodularity and (B1) excludes e_j >= 2.

  (c) What (3) would require: an upper bound on the discrepancy of a
      contracted curve at infinity that carries a base point of the net of
      (P, Q, 1), i.e. by (C.4) a bound ord_{G^(0)}(Phi) <= 2 m_{G^(0)} - [a_b]
      on the contact order of the resolved map along that curve. The source
      side gives only the lower bound a_G >= -2 m_G - 1 (from (C.3)), which
      is the wrong direction. A bound of this kind is a statement about the
      pencil-at-infinity of a Keller map, not about adjunction at p_j.

Comparison with the Orevkov-style self-intersection statement. In the
minimal model, (C.9) gives Ebar_j^2 = -1 - pi_j, where pi_j counts the base
points of the net at the successive attachment points of Ebar_j to D_inf.
If the literature statement is that affine dicriticals of a Keller map are
(-1)-curves, that is the assertion pi_j = 0, which is not proved here and
which, by (C.10), is independent of e_j: e_j is determined at birth, before
any proximate blowup. So even the (-1)-curve property would leave (3)
unresolved. I did not consult the sources in this run and claim no theorem
number; see Section 5.

Consistency with the retained companion picture (CONTEXT (H)): (C.7)
contributes nothing new to Riemann-Hurwitz for Q on the generic fiber; the
degree-(2 f_j - 2) ramification of q_j is accounted for by f_j - 1 at p_j and
(B4) on the affine part, and (C.7) only redistributes it between
Ebar_j^2 and R_q . Ebar_j.

## 4. Controls

(a) Automorphism (x, y) -> (x, y + x^2). Base point [0:1:0], base ideal
(z + x^2, x^3), curvilinear along z = -x^2, which is TANGENT to H_s. Minimal
resolution: E_1 born on H_s (a = -2), E_2 born at E_1 ∩ H_s (a = -4), E_3
born at a smooth point of E_2 (a = -3). Multiplicities of M = 2 l - Ebar_1 -
Ebar_2 - Ebar_3: m = (2, 1, 2, 1) on (H_s, E_1, E_2, E_3); self-intersections
(-1, -2, -2, -1); M . H_s = M . E_1 = M . E_2 = 0, M . E_3 = 1, M^2 = 1 = mu.
E_3 is horizontal with a = -3 = -2 m - 1, confirming (C.4); H_s, E_1, E_2
contracted with a >= -2m (equality on E_1, E_2). No affine dicritical: N = 0,
(C.6)-(C.11) are vacuous, (F4) holds on every curve (e.g. E_3:
(-3+1)(-1) + a_{E_2} = 2 - 4 = -2). The same holds after composing with any
automorphism: X = Y, and every boundary curve of W^o is rho-contracted, so
every dicritical lies in D_inf.

(b) Non-Keller (xy, x + y), det JF = y - x, mu = 2, finite. Base points
[1:0:0], [0:1:0], each simple; E_1, E_2 horizontal with m = 1, a^src = -2;
H_s contracted, m = 2. Here ord_E(omega) = a^src_E + ord_E p^*(y - x):
ord(omega) = -3 on E_1, E_2 (= -2m - 1, so the map-general (C.4) holds for
omega), -4 on H_s, and +1 on the affine diagonal Delta = {x = y} ⊂ U with
e_Delta = 2. The Keller-specific step that visibly fails is (KEL):
a^src_Delta = 0 != 1 = ord_Delta(omega), and a^src_{E_1} = -2 != -3. All
ramification is affine, N = 0, and (C.1) has no boundary line to apply to.

(c) Non-Keller finite map (x^2 - (4/3) y^6, xy + y^4) of obstructions.md,
Section 7. det JF = 2 (x + 2y^3)^2; a generic fiber has 8 points and the
fiber over the origin is the single point (0,0) (Groebner check in this
run), so mu = 8 and the polynomial degree 6 gives the exact base-point
budget sum nu_i^2 = 36 - 8 = 28 by (C.0). The map is finite, so X = U and
N = 0. The ramification curve Gamma: x = -2y^3 lies in U with e = 3 and
ord_Gamma(omega) = 2 = e - 1, while a^src_Gamma = 0: (KEL) fails. Its image
is (r, s) = ((8/3) t^3, -t^2), t = y^2: one place at infinity, f = 2,
delta = 3, and the analogue of (C.2) reads max(6, 4) = 6 = f delta. So the
map-general identities (L2)-(L5) hold for an affine ramification curve of
a finite non-Keller map, and it is only (C.1)/(C.10) (the source-side
discrepancy) that has no counterpart. The full resolution of this map at
infinity was not computed; it is not needed for the failure, which is
affine.

(d) Quotient models pi_(n,m) : X_n = Spec C[A,B,C]/(AB - C^n) -> A^2
(ramification-controls-normalization-singularities.md, Section 4). They
have an actual affine boundary line E_(n,m) = A^1 with e = n + 1, image with
one place at infinity, and on any smooth compactification the map-general
identities (L1)-(L5) hold with e = n + 1 >= 3 (adjunction on the closure of
E is a tautology). The hypotheses they fail are precisely those used in
(L6)-(L7): the complement X_n \ E_(n,m) is not A^2 (it carries the
nonconstant unit (u + v^(nm-1))^n, whereas S^* = C^*), hence there is no
compactification obtained from P^2_source by point blowups, no
diag(1,-1,...,-1) lattice, no value -3 on a source line at infinity, and no
recursion (KEL) making e - 1 a P^2-discrepancy. This shows that the
map-general part of Section 2 cannot force e = 1 on its own; the A^2-source
input is (C.9)-(C.10), and (C.10) by itself is compatible with every
e_j >= 1 (Section 3(b)).

(e) Non-Keller pencil check requested by CONTEXT rule (b): for P = xy the
generic fiber of P is C^*, and the step "omega regular along every curve
over the affine target with order a^src" fails as in (b); nothing in
Section 2 uses irreducibility or smoothness of the fibers of P.

## 5. Sources

Repository (read, not modified): docs/normalization-boundary-budget.md
Sections 2-3 (tree, connectedness of D_inf, (B3), rho); docs/plane-boundary-
and-fibers.md Sections 4-5 ((F3), (F4), the coefficient recursion);
docs/same-normalization-infinity-balance.md ((JINF1)-(JINF6), skimmed;
consistent with (C.7): its infinity term is the residue counterpart of
R_q . Ebar_j, not used); docs/obstructions.md Section 7 (controls);
docs/ramification-controls-normalization-singularities.md Section 4
(quotient family); docs/proof.md Theorems 1-4.

Literature actually used: elimination of indeterminacy of a rational map
from a smooth projective surface by point blowups (Beauville, Complex
Algebraic Surfaces, Thm II.7); the intersection form of a point blowup and
adjunction on a smooth surface (Hartshorne, Algebraic Geometry, V.1.5 and
V.3.2-3.3); mu = n^2 - sum nu_i^2 is (C.0), reproved from the projection
formula. Orevkov (On three-sheeted polynomial mappings of C^2, 1986/1990)
and Le-Weber (A geometrical approach to the Jacobian conjecture for n = 2,
1995) are referred to only for the comparison in Section 3; they were NOT
consulted in this run and no theorem number or exact statement from them
is claimed or used.

Computations: /tmp scratch script (sympy) verifying (C.3) symbolically and
mu = 8 with a one-point fiber over the origin for control (c). No files
outside this report were created in the repository.

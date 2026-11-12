# One level curve cannot see a mixed-sign missing prime

Base 51d06110a. Author computation and proofs. Two independent reviews,
[proof](review-proof.md) and [computation](review-computation.md), both REPAIR;
their repairs are not yet applied to this text.

## Verdict

**REFUTED-BRIDGE.** No statement about ONE generic level curve
C = {aP+bQ = c} of degree d can exclude a mixed-sign missing prime, whatever
plane-curve tool it uses: genus and puncture bounds for plane curves of
degree d with prescribed places at infinity, deltas and conductors at
infinity (the missing inequality (8) of the
[reciprocity ledger](../reciprocity-ledger-20261021/result.md)),
Mason-Stothers/abc among functions on C, or semigroup data of the branches
at infinity. Explicit polynomial pairs (h,T) with

    J(h,T) = phi(h),   phi a NONCONSTANT polynomial in one variable,

have generic fibres C_t = {h = t} that carry every single-curve datum of a
Keller level curve: C_t is a smooth irreducible plane curve, T restricted to
C_t is etale of degree mu (no affine critical point, R_aff = 0), the Poincare
residue form omega = dx/h_y is exact with polynomial primitive
(dT = -phi(t) omega), and every identity of the plane ledger that reads only
the curve (Hurwitz, plane adjunction, the polar rewrite, the conductor at
each place) holds with its Keller value. The flagship (Family II, m0 = 2) has genus 1, 6 punctures,
mu = 12, exactly ONE missing prime, which is mixed-sign, unequal, coprime and
sharp, (M,a,e) = (1,6,6), and in one polynomial frame m_W >= 2e_W+2 at every
target-infinity place and d = 45 >= 2mu+5. The library rows C1-C3 and F1
hold at that prime, and the curve-level rows A2, B1-B4, G1-G3 and B16 hold
on the curve (section 3). Any law about one level curve therefore holds on
the control and cannot remove its profile.

**Located term.** The controls pay for their missing boundary with Jacobian
zeros on whole special members {phi(h) = 0} of the SAME pencil, on which T is
locally constant; a generic member never meets them. A valid law must read
more than one member (Lemma 3):

- one pencil with J nowhere zero is already Keller;
- exact residue forms on the generic members of two pencils force J constant;
- the residue of J along a missing prime E, read across the members, is
  phi(h|E); its constancy (the hypothesis of Theorem B, row C2) forces phi
  constant. This is why Theorem B is not a single-curve statement: the
  unsheared seeds violate its conclusion e > a-M on curves with all
  single-curve Keller data.

"The pencil has no critical point" is not enough either: h = x + x^k y
(k >= 3) has no critical point, all its fibres are smooth, and
J(h,(1+x^(k-1)y)^(k-1)) = (k-1)h^(k-1) with a sharp unequal mixed place
(1,k-1,k-1), though only with C^* fibres (section 5).

**Win gate.** Met only through the decisive refutation of a serious bridge:
the plane-curve route GM-03 of PLAN section 5 and the first candidate
formalism of PLAN section 6, step 3, in its single-curve form, including the
reciprocity ledger's hypothesis (8). No new restriction on Keller
counterexamples is proved.

## BEFORE / AFTER

BEFORE: survivors as in PLAN section 2 (unequal mixed-sign E profiles,
positive-sum W rows, resonant negative-sum poles, degrees above 125). The
route "bound genus and punctures of one level curve" was listed as running
and as the first formalism of step 3.

AFTER: the surviving class is unchanged. The route is closed in its
single-curve form for the realized profiles: one mixed-sign missing prime
with M = 1, a = 3m0, e = 3m0 (sharp; every m0 >= 1, mu = 3(3m0-2) >= 5 from
m0 = 2), residue degree 1, image curve h^(3m0-2) ~ T^3 (not a line), genus 1,
6 punctures, three target-infinity places. Family I adds the sharp profiles
(1,n,n) for every n >= 2 and the non-sharp (1,m,n), m < n, but with extra
finite missing places that are monomial (see Limits). Do not retry a curve
law for these profiles unless it consumes one of the inputs of Lemma 3.

## 1. Construction (PROVED)

**Lemma 1 (identity).** Let c >= 1, distinct x_1..x_k, integers a_i >= 1,
Pi = prod(x-x_i), G = prod(x-x_i)^(a_i), R in C[x]. Then

    J(y^c G, y R Pi) = -y^c G * L,
    L = c R' Pi + R sum_j (c-a_j) Pi/(x-x_j).

*Proof.* With h = y^c G, T = yS, S = R Pi: J = h_x T_y - h_y T_x
= y^c (G'S - cGS'). Since G' = G sum a_j/(x-x_j) and
S' = R'Pi + R Pi sum 1/(x-x_j), G'S - cGS' = G(R Pi sum (a_j-c)/(x-x_j)
- cR'Pi) = -G L. QED. Random instances: one_pencil_controls.log.

So J(h,T) is a constant multiple of h exactly when L is constant, i.e. when
the integral of prod(x-x_i)^(-a_i/c) dx equals R prod(x-x_i)^(1-a_i/c).

**Family II (flagship), m0 >= 1.** c = 3, roots the cube roots of unity, all
with a = 3m0+1. Let R = sum r_j x^j with r_1 = 1,
r_(N+1) = (N-3m0) r_(N-2)/(N+1) for N = 3,6,..., all other r_j = 0. Then
L = 3R'(x^3-1) - 3(3m0-2)x^2 R has x^N-coefficient
3[(N-3m0) r_(N-2) - (N+1) r_(N+1)] = 0 for N >= 1 and constant term -3; the
chain stops at r_(3m0+1) = 0, so deg R = 3m0-2. Hence

    h0 = y^3 (x^3-1)^(3m0+1),  T0 = R(x)(x^3-1) y,  J(h0,T0) = 3 h0.

At a cube root zeta, L = -3 gives R(zeta) = 1/((3m0-2) zeta^2) != 0.
The Laurent shear alpha: y -> y + (x^3-1)^(-m0) has Jacobian 1 on
{x^3 != 1} and gives

    h1 = h0 o alpha = ((x^3-1)^m0 y + 1)^3 (x^3-1),
    T1 = h1^(m0-1) (T0 o alpha) = R(x) ((x^3-1)^m0 y + 1)^(3m0-2),
    J(h1,T1) = h1^(m0-1) J(h1, T0 o alpha) = 3 h1^m0.

The automorphism X = x + y^2, Y = y (Jacobian 1) gives h2(X,Y) = h1(X-Y^2,Y),
T2 likewise, J(h2,T2) = 3 h2^m0. For m0 = 2: R = x - (3/4)x^4,
h1 = ((x^3-1)^2 y + 1)^3 (x^3-1) of degree 24, h2 of degree 45.
COMPUTED: the three Jacobian identities for m0 = 1..5 (family2_jacobians.log).

**Family I, c >= n >= 2.** Roots 0 (with a_0 = c+(c-1)n) and the n-th roots
of unity (a = 1), R = 1: L = (c-a_0)(x^n-1) + (c-1)n x^n = (c-1)n, so
h0 = y^c x^(a_0)(x^n-1), T0 = x(x^n-1)y, J(h0,T0) = -(c-1)n h0. The shear
y -> y + x^(-m), 1 <= m <= n, and the repair T1 = q(h1)(T0 o alpha) with
q = h+1 (c = n = m) or q = h^N (otherwise; x^(a_0-cm) divides h1 and
a_0 - cm >= c-n) give J(h1,T1) = -(c-1)n h1 q(h1). COMPUTED for
(c,n) = (2,2),(3,2),(3,3),(4,2),(4,3),(4,4),(5,3) with m = n
(one_pencil_controls.log) and for six shear depths m <= n
(shear_variants.log).

## 2. The generic member of Family II (PROVED, cross-checked)

Fix t != 0. Then dh1 != 0 on C_t = {h1 = t} (else J = 0), so C_t is smooth.
C_t avoids {x^3 = 1} (h1 vanishes there), and alpha maps it isomorphically
onto y^3 = t (x^3-1)^(-(3m0+1)). The exponent 3m0+1 is prime to 3, so the
curve is irreducible, and its completion is the cyclic triple cover of the
x-line totally ramified over the three cube roots and unramified over
infinity (total exponent divisible by 3): genus 1 - 3 + 3 = 1, punctures
3 + 3 = 6. On the curve T0^3 = t R^3 (x^3-1)^(2-3m0). Hence:

| places | count | T | index | v(x), v(y) after shear | frame X = x+y^2 |
|---|---|---|---|---|---|
| E, x -> oo | 3 (one prime, f = 1) | finite | e = 3m0 | -1, 3m0 | (-1, 3m0), mixed |
| W, x -> zeta | 3 | pole | e_W = 3m0-2 | v(x-zeta) = 3, -(3m0+1) | m_W = 2(3m0+1) |

So mu = 3(3m0-2), B = 9m0, chi = 2-2-6 = mu-B, R_aff = 0. On E the residue
of x^(3m0+1) y_old is nonconstant (its cube is t), so v_E is the monomial
valuation v(x) = -1, v(y_old) = 3m0+1, whose log discrepancy is
a(E) = a - M = 3m0; since v_E(J(h0,T0)) = v_E(3h0) = 0 and the image of E is
an affine curve, e = a(E) = 3m0 (identity (V) of
research/coord-20260922/cr1-valuative-tree-jacobian/proof.md; the function
field gives the same e); the shear term
(x^3-1)^(-m0) has value 3m0 < 3m0+1, so after the shear (M,a,e) =
(1,3m0,3m0) with e = a-M+1. E is one prime: with tau = lim x^(3m0+1) y_old
one has tau^3 = t and T1 -> r tau^(3m0-2) (r the leading coefficient of R),
so E maps birationally (gcd(3,3m0-2) = 1) onto the curve
{(tau^3, r tau^(3m0-2))}, rational, unibranch, not a line. There is no other
missing place. In the frame (X,Y): m_W - 2e_W - 2 = 4 > 0,
d = 2(9m0+3)+3 = 18m0+9 >= 2mu+5 = 18m0-7.

COMPUTED (family2.log; Sage function fields over QQ, fibre t = 2,
m0 = 1, 2): genus, all places at infinity, their degrees, valuations of
x, y, X, Y, T and indices agree with the table; dT = -phi(t) omega holds in
the function field and omega = dX/h2_Y; Hurwitz, sum m_p = d and plane
adjunction sum c_p = (d-1)(d-2) - 2g hold in both frames, with
c_p = (d-3)m_p - ord_p(omega); at every place the Keller conductor rule
c_p = (d-3)m_p + 1 - eps_p holds (eps = e at a missing place, -e_W at a
target-infinity place). Independently, Singular (hnoether delta, normal
genus; delta_inf2.log), m0 = 2, degree 24: delta 228 at [0:1:0] and 24 at
[1:0:0], Delta_inf = 252 = p_a - 1, genus 1.

Flagship data, m0 = 2, frame (X,Y): d = 45, genus 1, r = 6, mu = 12, B = 18,
E: (M,a,e) = (1,6,6), three W places with e_W = 4, m_W = 14,
Theta = 2 Delta_inf - r = 1884 = d(d-3) + mu - B.

Family I is the same analysis with a cyclic c-fold cover branched over the
n roots of unity and over x = 0 (ramification c/g0, g0 = gcd(c,n)):
genus 1 - c + (n(c-1) + c - g0)/2, r = n + g0 + c, mu = (c-1)n,
T0^c = t (1 - x^(-n))^(c-1); E at infinity (c places, one prime) has
(M,a,e) = (1,m,n) after the shear; n further missing primes E_zeta with
e = c-1 over the line {T = 0}; g0 places W. COMPUTED in fibre_check.log,
fibre_check_44.log (same checks as above, both frames) and delta_inf.log
(Singular: Delta_inf = 90, genus 1 for c = n = 3).

| Family I, (c,n), m = n | d (X,Y) | genus | r | mu | E_inf (M,a,e) | E_zeta e | W: count, e_W, m_W |
|---|---|---|---|---|---|---|---|
| (3,3) | 27 | 1 | 9 | 6 | (1,3,3) | 2 | 3, 2, 6 |
| (4,3) | 36 | 3 | 8 | 9 | (1,3,3) | 3 | 1, 9, 26 |
| (4,4) | 44 | 3 | 12 | 12 | (1,4,4) | 3 | 4, 3, 8 |

## 3. Every single-curve law is blind here (PROVED)

**Proposition 2.** Let Phi be a statement proved for level curves of Keller
pairs from hypotheses that read only the affine plane curve C, its embedding
in a fixed polynomial frame (degree, branches at infinity, Puiseux data,
deltas, contacts, conductors), the restrictions to C of polynomials in that
frame, and the constant J|_C. These hypotheses hold for C_t of Family II with
the same values (J|_{C_t} = phi(t) is a nonzero constant; replace T by
kappa T/phi(t)), so Phi holds for C_t. Since C_t carries the Family II
profile, Phi is compatible with it and cannot exclude it. The single-curve
forms of
rows A2 (m_W >= 2e_W+2, d >= 2mu+5, d >= 2mu+2n+S_pole), B1-B4 (mu >= 5),
C1 (not balanced), C2 (e > a-M), C3 (e <= M(deg G-3)), F1 (some e > 1),
G1-G3 (genus >= 1) and B16 (>= 4 punctures) hold at the single missing
prime of the flagship, so adding them to Phi changes nothing. Rows that read
the whole pair (S_F, monodromy, Newton polygons, degree gcd) are not
single-curve rows and are not claimed; the third clause of A2
(mu <= floor((d-2-r tau ceil(3/tau))/2)) was not evaluated.

In particular Theta = 2 Delta_inf - r = d(d-3) + mu - B holds with the Keller
values, so the reciprocity ledger's (8) reduces on the control to
B - mu = 2g - 2 + r = 6; and abc among the units x^3-1 and
(x^3-1)^m0 y + 1 of C_t is a theorem that holds there.

## 4. What a valid law must read (PROVED, elementary)

**Lemma 3.** Let h,T in C[x,y] with J(h,T) = phi(h).
(a) If J has no zero on C^2, phi is constant: a nonconstant h is surjective,
so a root c0 of phi gives zeros of J on h^(-1)(c0).
(b) If also J(h',T') = psi(h') for (h',T') an invertible linear change of
(h,T) with h' = alpha h + beta T, beta != 0, then J is constant: J(h,T) and
J(h',T') differ by a nonzero constant, so phi(h) = const*psi(h') with h,h'
algebraically independent.
(c) If E is a boundary divisor on which h is nonconstant and the residue of
J on E is constant (v_E(J-kappa) >= 1, the hypothesis of Theorem B), then
phi(h|E) is constant, so phi is constant.
(d) On a member h = c0 with phi(c0) = 0, dT vanishes on the smooth locus,
so T is constant on each component. In Family II the only such member is
h1 = 0 = ((x^3-1)^m0 y + 1)^3 (x^3-1), with a triple component.

Theorem B is not a single-curve statement: the seeds (no shear) have the
monomial profile (M,a,e) = (1,3m0+1,3m0), e = a-M, on curves with all
single-curve Keller data; Theorem B's proof uses (c).

The controls are not Keller pairs in disguise: h1 has the multiple fibre
component ((x^3-1)^m0 y+1)^3, while a component of a Keller pair has no
critical point.

## 5. A pencil without critical points is not enough (COMPUTED)

h = x + x^k y, T = (1 + x^(k-1) y)^(k-1), k >= 3: J(h,T) = (k-1) h^(k-1);
(h_x,h_y) is the unit ideal, so every fibre is smooth; the special fibre
h = 0 is {x = 0} (T = 1) disjoint from {1 + x^(k-1)y = 0} (T = 0). The
generic fibre is C^*, with one W place (e_W = k-1) and one mixed place
x -> oo, y -> 0 with (M,a,e) = (1,k-1,k-1), sharp and unequal; mu = k-1.
Checked for k = 3..6 (submersion_control.log). This kills the weaker
candidate "single-curve data plus a pencil without critical points" only
at genus 0 with two punctures; one search (h = x + x^k y^c, deg T <= 10)
found no submersion control of genus >= 1 with mu >= 2.

## 6. Falsifiers

- Automorphisms of unrestricted degree, (x+y^m, y+(x+y^m)^k): they are the
  case phi constant; Lemma 3 holds on them; nothing here asserts a necessary
  condition they could violate.
- Three-variable control: nothing is excluded, hence nothing in dimension
  three; Lemma 3 concerns J only.
- Non-Keller controls: G0 and the polar-unit pair have R_aff = 3a-1 and 11 on
  the generic level curve (boundary-defect-transport packet), so they never
  tested single-curve laws with R_aff = 0. The local realizations
  (Theorem A, residue-curve families) are Keller to any finite order along E
  but not on the generic curve. The new controls are the complementary type:
  Keller on every generic member of one pencil, not along E across members.

## 7. Limits

- Only M = 1 is realized. Family II gives a = e = 3m0 (and, by the same
  computation with shear depth j < m0, a = 3j < e; not run). Family I gives
  every a = n but has n extra finite missing primes E_zeta which in the
  translated frame (x - zeta, y) are monomial, (M,a,e) = (1,c,c-1), so
  e = a-M there: a law that also assumes Theorem B at every missing prime is
  not refuted by Family I, only by Family II. Sharp profiles with M >= 2,
  gcd(M,a) > 1 (row C4), f > 1 and positive-sum W rows are not realized.
- The h-direction is special for the controls: their Jacobian zeros lie on
  h-fibres, and for m0 >= 2 the h-lines pass through the point at infinity
  of the image curve T^3 ~ h^(3m0-2) of E (they meet it in 3 of its 3m0-2
  points). A single curve does not see the degree of that image curve; a law
  that uses it reads the pair, not the curve.
- Weighted-homogeneous seeds with an exact residue form (553 seeds, j <= 3;
  seed_search.log) were all monomial up to an automorphism (C^* fibres).
  This finite search proves nothing in general; the genus-one families are
  not weighted-homogeneous.
- Identity (7) and the local mate bound L_local of the reciprocity ledger
  depend on correction terms c_E from another packet and were not evaluated.
- The family statements are proved in sections 1-4; the exact computations
  are finite instances (Family II fibre data for m0 = 1, 2; m0 = 3 exceeded
  the two-minute limit and was not run). A submersion control of genus >= 1
  is open.

## Files

| File | Content |
|---|---|
| family2.py / family2.log / family2_1_2.json | Family II: Jacobian identities, fibre data in both frames, conductor rule, adjunction (m0 = 1, 2) |
| family2_jacobians.py / .log | Family II Jacobian identities for m0 = 1..5 |
| delta_inf2.sing / .log | Singular delta at infinity and genus, Family II, m0 = 2 |
| one_pencil_controls.py / .log / .json | Family I: exact construction, degree identity, profile table, random checks of Lemma 1 |
| fibre_check.py / .log / .json, fibre_check_44.log / .json | Family I: Sage function-field checks in both frames |
| shear_variants.py / .log / .json | Family I shear depths m <= n: profile (1,m,n) |
| delta_inf.sing / .log | Singular delta at infinity and genus, Family I, c = n = 3 |
| submersion_control.py / .log / .json | x + x^k y: no critical points, J = (k-1)h^(k-1), sharp mixed place |
| seed_search.py / .log | weighted-homogeneous seed search (exploratory) |
| freeze.json | base commit, SHA-256 of files and read sources, rerun commands |

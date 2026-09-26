# Coordinate squeeze: the tightness identity in every target direction

22 September 2026. Base revision `40603d4d` (origin/main). Author: Opus
frontier worker (round-5 task 5). No independent review.

Evidence status by item:

- Lemma 1 (every target coordinate is admissible): AUTHOR-PROOF, with part (b)
  CONDITIONAL on `CHAU07-LINECOMP` (QUOTED-CHECKED in
  `docs/literature-statements.yaml`), as in Theorem C of
  `../genus-drop-attack/proof.md`.
- Theorem T (per-coordinate tightness identity, T1-T5): AUTHOR-PROOF, given
  Lemma 1, Theorem A of `../genus-drop-attack/proof.md` and Theorems A-B of
  `../no-slack-genus-drop/proof.md`.
- Corollary N (counting cannot squeeze) and Proposition P (pencil through a
  point): AUTHOR-PROOF. They are statements that certain counts are identities.
- Section 6 controls: EXACT-COMPUTATION-SCOPED
  (`check_tightness_controls.sage`, final line `ALL OK`).
- The squeeze asked for (an incompatibility between directions): NOT FOUND.
  Section 5 explains why no counting version of it can exist.

## 0. Summary

Let F = (P,Q) be a noninvertible Keller map with finite normalizer
pi: X -> A^2, missing curves Z_1..Z_s, ramification indices m_i, local
degrees d_x, and excess E = sum_{x in Z}(d_x - m_i) = mu - 1 - sum m_i
(identity (B) of `../genus-drop-attack/proof.md`). For every target
automorphism A = (h,k), put w = h o F. Let g_h be the genus of the generic
w-fibre, n_h its number of places at infinity in X (poles of k o F), and
kappa_c the number of components of w^{-1}(c). Then, exactly:

    sum_{c in C} rank(T_c - I) = 2 g_h + (n_h + s - 1) - sum_c (kappa_c - 1),   (T3)

with the local form rank(T_c - I) = sum_{p in Z, w(p)=c} mu_p - (kappa_c - 1),
mu_p = 1 - d_p + e_p(m_i - 1). The invariant-cycle bound
sum rank >= 2 g_h is therefore equivalent to

    sum_c (kappa_c - 1) <= n_h + s - 1.                                      (T4)

The direction enters (T3) only through the degrees zeta_i^h = deg(w|Z_i). They
enter the supply sum mu_p and the demand 2 g_h with the same coefficients
(m_i - 1) and cancel. The slack n_h + s - 1 - sum(kappa_c - 1) is independent
of every moving tangency datum. The pencil of lines through a point (the
two-parameter family) gives the same cancellation (Proposition P). So no
Euler, Riemann-Hurwitz or invariant-cycle count over lines of the target can
contradict (B). This is the explicit reason the squeeze does not close.

Controls. On the punctured-plane models the slack is n - 1, with no s, because
chi(X) = 1 there instead of 1 + s. So the plane makes the count looser, not
tighter. The Briancon polynomial (plane, no mate) has slack exactly 1. That is
the minimal Keller value n = s = 1, so even the exact Keller slack is realized
without a mate.

## 1. Setting and direction-independent data

S = C[x,y]. F = (P,Q) with Jac F = 1 is noninvertible, of field degree mu >= 2.
As in `../genus-drop-attack/proof.md` Section 1: N is the integral closure of
C[P,Q] in C(x,y), X = Spec N contains C^2 as an open set,
pi: X -> A^2 is finite of degree mu, and Z = X \ C^2 = Z_1 u ... u Z_s.
By Theorem A there, the Z_i are pairwise disjoint and unibranch, each
nu_i: A^1 -> Z_i is a homeomorphism, X is a rational homology manifold and
chi(X) = 1 + s. Also S_F = pi(Z) = Gamma_1 u ... u Gamma_J.

Let A = (h,k) be a polynomial automorphism of the target, and F_A = A o F.
Then C[h o F, k o F] = C[P,Q] as subrings of S, so F_A has the same N, X, Z,
m_i, d_x and E. Its non-properness set is A(S_F). **The only thing that
changes with the direction is the function w = h o pi on X.** Linear
directions w = aP + bQ are the case A linear.

Direction-dependent data, for a fixed A:

- zeta_i^h = deg(w o nu_i), the degree of a polynomial in one variable (Lemma 1(b));
- for p in Z_i: e_p^h, the local degree of w|Z_i at p; d_p, the local degree
  of pi (fixed); r_p^h, the number of branches of {w = w(p)} at p;
- M_p, the Milnor-type fibre V_p n {w = t} of the polydisc neighbourhood
  V_p of `../genus-drop-attack/proof.md` Theorem D, and
  mu_p^h := 1 - chi(M_p);
- Chat_t = {w = t} in X, its smooth completion Fhat_t (genus g_h), n_h its
  number of places at infinity, kappa_c the number of irreducible components of
  w^{-1}(c) in C^2 (equal to the number of components of Chat_c, because
  Z n Chat_c is finite);
- T_c, the local monodromy on H^1(Fhat_t, Q) (rank 2 g_h) at finite c.

## 2. Lemma 1 (every target coordinate is admissible)

**Lemma 1.** (a) w is not composite. Hence the generic fibre of w is
irreducible, and Theorems A-B and Corollary C of
`../no-slack-genus-drop/proof.md` apply to u := w.
(b) (CONDITIONAL on `CHAU07-LINECOMP`.) w is nonconstant on every Z_i, and
w: S_F -> C is proper.
(c) For every compact K in C, w: X -> C is topologically trivial near
infinity over K. Every special value of w: X -> C is the image of one of
finitely many points of Z.

*Proof.* (a) Suppose w = R(w_0) with deg R >= 2. A nonconstant polynomial on
C^2 is surjective, since w_0 - a without zeros would be a nowhere-vanishing
polynomial, hence constant. Take a root r of R'; then dw = R'(w_0) dw_0
vanishes on w_0^{-1}(r), which is nonempty. But dw = dh o dF never vanishes,
because dF is invertible and dh is nowhere zero. By Stein factorization the
generic fibre of w is connected. It is smooth, hence irreducible.

(b) If w were constant (= c) on Z_i, then Gamma = pi(Z_i) would be contained in
{h = c} = A^{-1}(line). Being a component of S_F, it would equal that curve,
and A(Gamma) would be a line component of S_{F_A}. `CHAU07-LINECOMP` excludes
this for the Keller map F_A. So w o nu_i is a nonconstant polynomial and proper.

(c) This is Theorem C of `../genus-drop-attack/proof.md` with (P,Q) replaced
by (h o F, k o F). Its proof uses only properness of the first coordinate on
S_F, not the Kaliman hypothesis. Off a finite set of points of Z, pi is locally
(zeta, y) -> (zeta^{m_i}, y) with Gamma = {first coordinate = 0}, and
d(h|Gamma) != 0 there. Then w is a submersion of X at such points, and on C^2
it is a submersion. QED.

## 3. Theorem T (first checkpoint: the per-coordinate tightness identity)

**Theorem T.** In the setting of Section 1, for every target automorphism
A = (h,k):

(T0) mu_p^h = 1 - d_p + e_p^h (m_i - 1) for p in Z_i. It is 0 at all but
     finitely many p.
(T1) For every finite c, rank(T_c - I) = sum_{p in Z, w(p)=c} mu_p^h - (kappa_c - 1).
(T2) sum_{p in Z} mu_p^h = chi(X) - chi(Chat_t) = 2 g_h - 1 + n_h + s.
(T3) sum_c rank(T_c - I) = 2 g_h + (n_h + s - 1) - sum_c (kappa_c - 1).
(T4) sum_c (kappa_c - 1) <= n_h + s - 1 <= 2 mu - 2.
(T5) sum_p mu_p^h = sum_i (m_i - 1)(zeta_i^h - 1) - E, and
     2 g_h - 2 + n_h = sum_i (m_i - 1) zeta_i^h - mu        (RH_h).
     Given (B), (T2) is equivalent to (RH_h).

*Proof.* (T0) is (D1) of `../genus-drop-attack/proof.md`. The proof there is
local: M_p -> D_t is a degree-d_p branched cover with e_p branch points of
index m_i. It uses no Kaliman hypothesis. At a general point,
(d,e) = (m_i,1) and mu_p = 0.

(T2) Put Crit = w(special points), a finite set by Lemma 1(c). Over C \ Crit,
w: X -> C is locally trivial, so additivity of chi gives
chi(X) = chi(Chat_t)(1 - |Crit|) + sum_{c in Crit} chi(Chat_c). Cut and paste
at the polydiscs V_p gives chi(Chat_c) - chi(Chat_t) = sum_{p over c}(1 - chi(M_p)):
the complements agree, a cone has chi 1, and gluing circles have chi 0. The
places of Chat_t at finite points of Z are smooth points of Chat_t (general t,
local model of Lemma 1(c)). So Chat_t is Fhat_t minus the n_h places at
infinity, and chi(Chat_t) = 2 - 2 g_h - n_h. Finally chi(X) = 1 + s.

(T1) Fix c and a small disc Delta around it. Add the n_h discs at infinity,
which form a trivial family over Delta by Lemma 1(c). Resolve the finitely
many singular points of X over Delta. This gives a smooth surface Y, proper
over Delta, whose fibres are connected, with Y_t = Fhat_t. Theorem B(i)-(ii) of
`../no-slack-genus-drop/proof.md` is local over Delta, so
dim ker(T_c - I) = b_1(Y_c). Each exceptional set E_q is connected with
H^1(E_q, Q) = 0 (proof of (A1) in `../genus-drop-attack/proof.md`).
Collapsing the E_q therefore does not change H^1, and
b_1(Y_c) = b_1(Fhat_c). Here Fhat_c is singular only at the points of Z over c,
with r_p branches. Its normalization has kappa_c components with total genus
G_c. The normalization sequence gives

    b_1(Fhat_c) = 2 G_c + sum_p (r_p - 1) - (kappa_c - 1).

The same cut and paste as in (T2), on the compact curves, gives
sum_p mu_p = chi(Fhat_c) - chi(Fhat_t) = 2 kappa_c - 2 G_c - sum_p (r_p - 1) - 2 + 2 g_h.
Hence

    rank(T_c - I) = 2 g_h - b_1(Fhat_c) = sum_p mu_p - (kappa_c - 1).

(T3) Sum (T1) over c and insert (T2). (T4) Lemma 1(a) makes Corollary C of
`../no-slack-genus-drop/proof.md` apply, so sum_c rank(T_c - I) >= 2 g_h.
Insert (T3). Also n_h <= mu (the degree of k on Fhat_t is mu, Lemma 1(c)), and
s <= sum m_i <= mu - 1 by (B).

(T5) mu_p = (m_i - d_p) + (e_p - 1)(m_i - 1). Summing the first term gives -E.
For the second, nu_i is bijective and w o nu_i is a polynomial of degree
zeta_i, so sum_{p in Z_i}(e_p - 1) = zeta_i - 1. For (RH_h): k has degree mu on
Fhat_t. It is unramified on the etale cover F_t -> L_t, ramified of index m_i
at the zeta_i points of Z_i n Chat_t, and has n_h points over infinity with
total ramification mu - n_h. Riemann-Hurwitz gives
2 g_h - 2 = -2 mu + sum_i (m_i - 1) zeta_i + mu - n_h. Substitute
E = mu - 1 - sum m_i. The left side of (T2) becomes
sum_i (m_i - 1) zeta_i - mu + 1 + s. By (RH_h) this equals 2 g_h - 1 + n_h + s.
Conversely, (T2) and (B) give (RH_h). QED.

**Kaliman specialization.** If every w-fibre is irreducible (kappa_c = 1),
then Fhat_c is irreducible and b_1(Gamma_c) = sum_p (r_p - 1). (T3) reads

    sum_c rank(T_c - I) = 2g + n + s - 1 >= 2g + 1.

Adding sum_p (r_p - 1) recovers (D5) of `../genus-drop-attack/proof.md`
exactly, which checks consistency. In round-5 language
(`../big-picture/round-5.md` §4.5): rank(T_c - I) is not lambda_c. The exact
relation is

    rank(T_c - I) = lambda_c - (k - k_c) - sum_{p over c}(r_p - 1) - (kappa_c - 1),

with lambda_c = chi(F_c) - chi(F_t) (affine) and k - k_c the change in
affine punctures. The images V_c = im(T_c - I) are **not** independent: they
span H_1(Fhat_t) (Theorem A of the no-slack note), and
sum dim V_c - 2g = n + s - 1 >= 1. Homologically, the surjection from the
local vanishing homology onto H_1(Fhat_t) has two kinds of kernel: s
dimensions from H_2(X, Q) = Q^s, and n - 1 dimensions from the puncture loops
at infinity. By (T1) the correction kappa_c - 1 is local to c.

Novelty: (T4) is a Stein/Le-Weber-type bound on reducible fibres, of the
classical kind (number of dicritical horizontal components minus one). It is
recorded as a consequence, not claimed as new. (T1)-(T3) are the
Picard-Lefschetz bookkeeping of the no-slack and genus-drop notes, made
direction-uniform.

## 4. Comparing directions

**Corollary N (supply minus demand does not depend on the direction).** Call
supply(h) = sum_c rank(T_c^h - I) and demand(h) = 2 g_h, the invariant-cycle
requirement. For every target automorphism coordinate h,

    supply(h) - demand(h) = n_h + s - 1 - sum_c (kappa_c^h - 1).

It does not depend on zeta^h, on the tangency degrees e_p^h, or on the
positions of the sites.

*Proof.* This is (T3). By (T5), both sides are affine in the zeta_i^h, with
the same coefficients (m_i - 1). QED.

Fixed sites and moving sites, stated exactly. Split
mu_p^h = (m_i - d_p) + (e_p^h - 1)(m_i - 1).

- The first term is **fixed**. It is nonzero only at points of Z over
  Sing(S_F): over a smooth point of S_F the escaping cover of a small
  neighbourhood is a disjoint union of cyclic covers, since the local
  pi_1 is Z, so X is smooth there and d = m. Its total is **-E**. Fixed
  singular sites therefore *reduce* supply by the excess E. They do not add
  to it.
- The second term **moves**. It is the tangency order of the line
  {h = c} with the branch pi(Z_i) at pi(p). At a simple tangency at a smooth
  point of Gamma_j, the pieces contribute
  sum_{Z_i over Gamma_j} deg(Z_i/Gamma_j)(m_i - 1) = delta_j - b_j. Here
  delta_j = mu - #F^{-1}(q) and b_j is the number of missing points over a
  general q in Gamma_j. The genus drop there is
  sum deg(Z_i/Gamma_j) floor(m_i/2), which agrees with round-5 §3 and (E) of
  the genus-drop note. At a site through a singular point q, the moving part is
  (e_p^h - 1)(m_i - 1). For generic h, e_p^h is the local degree of
  Z_i -> Gamma_j at p times the multiplicity of the image branch.

The total moving supply is sum_i (m_i - 1)(zeta_i^h - 1), by Riemann-Hurwitz
for w o nu_i. The demand grows with the same sum_i (m_i - 1) zeta_i^h, by
(RH_h). Making the tangency sites move, for example with shears h = P + Q^N
that push zeta^h to infinity, raises supply and demand by exactly equal
amounts. This is the exact form of the negative count remark in round-5 §3.

**Proposition P (two-parameter family: pencil through a point).** Let q0 be a
general point of the target outside S_F. Let Y_X be X blown up at the mu points
pi^{-1}(q0), which lie in C^2. The lines through q0 give a fibration
Y_X -> P^1 by slope. Write g, n for the genus and number of places at infinity
of a general line's preimage. Then:

(P1) sum_sigma lambda^X_sigma = 4g + 2n + s + mu - 3, where
     lambda^X_sigma = chi(Chat_sigma) - chi(Chat_gen) and the sum runs over all
     slopes, including the directions at infinity.
(P2) (demand) sum_sigma rank(T_sigma - I) >= 4g.
(P3) (no new constraint) Let e_{inf,i} be the local degree at the point at
     infinity of the slope map Ztilde_i = P^1 -> P^1, which has degree
     deg(Z_i/Gamma_j) D_j, with D_j the projective degree of Gamma_j. The
     finite Z-sites contribute
     sum_Z mu = 2 sum_i (m_i - 1) zeta_i - mu + 1 + s - sum_i (m_i - 1) e_{inf,i}.
     Via (RH) for a general line, (P1) then forces the at-infinity slopes to
     contribute exactly sum_i (m_i - 1) e_{inf,i}. This is an identity. It is
     not an inequality against (B).

*Proof.* (P1) Distinct lines through q0 meet only at q0, and their points at
infinity differ. So the base locus in X is exactly pi^{-1}(q0): mu smooth
points with transverse fibres. Hence chi(Y_X) = 1 + s + mu. For a general
slope sigma, the point [sigma] at infinity of the target is not in the closure
of S_F. Near [sigma], F is a finite etale cover over (ball minus the line at
infinity), whose local pi_1 is Z. So the ends of the fibres form a trivial
family near general sigma. Additivity over the compact base gives
sum lambda = chi(Y_X) - 2 chi(Chat_gen) = 1 + s + mu - 2(2 - 2g - n).
(P2) A smooth compactification of Y_X is rational, so the proof of Theorem A
of the no-slack note (Leray, residues, Zariski) applies over
P^1 minus the special slopes. Thus H^0 = 0 on the compact H^1 system, and
dually for the symplectic dual. The local monodromies have product I, so
Scott's inequality gives sum_sigma codim ker(T_sigma - I) >= 2 dim = 4g.
Scott's inequality (L. L. Scott, 1977) is cited from memory and was not
re-read. The derived bound is not used anywhere else.
(P3) Use (T0) with the slope function in place of w. Then
sum_{p in Z_i, finite}(e_p - 1) = 2 zeta_i - 2 - (e_{inf,i} - 1) by
Riemann-Hurwitz for Ztilde_i -> P^1. Sum with -E, use (B), and compare with
(P1) and (RH) for a general line, 2g - 2 + n = sum_i (m_i - 1) zeta_i - mu. QED.

So the two-parameter family again balances exactly, with slack (P1) - 4g =
2n + s + mu - 3 before the kappa and infinity corrections. Varying the base
point q0 or the direction does not change any count. The target point at
which the pencil is centred only redistributes tangency sites.

**A consistent abstract count.** Take mu = 3. (B2) of the genus-drop note gives
s = 1, m = 2, E = 0. Let Gamma = pi(Z) be a singular polynomial curve with
Z -> Gamma birational, so delta = 2 and b = 1, and let n_h = 1 for generic
linear h. Then (RH_h) gives 2 g_h - 1 = zeta^h - 3 (zeta even). Supply is
zeta - 1 = 2 g_h + 1, and slack 1 = n + s - 1 holds for every zeta. (P1)
balances as in (P3). All counts in Sections 3-4 hold for every even
zeta >= 6 (g >= 2). Moh's bound (max degree > 100) and Heitmann's gcd >= 16
are degree statements about (P,Q). They do not enter these counts.

## 5. Why counting cannot close, and what is left

The explicit reason. Every count available over the lines of the target is a
linear combination of three things:

1. chi(X) = 1 + s. This is the only plane input, and it is equivalent to (B)
   given the local Euler integral.
2. Riemann-Hurwitz for the etale cover F^{-1}(L) -> L, i.e. (RH_h) or its
   pencil form.
3. Riemann-Hurwitz for the one-variable maps w o nu_i : A^1 -> C, or the slope
   maps P^1 -> P^1.

This covers Euler characteristic additivity, Suzuki's formula,
Riemann-Hurwitz over L_t, the vanishing-cycle rank sum, and the pencil through
q0. Item 3 holds for any polynomial curve, and item 2 holds for any finite
etale cover. So the direction-dependent unknowns cancel identically, and the
residual slack n_h + s - 1 - sum(kappa_c - 1) never involves them. The one
inequality, the invariant-cycle bound, becomes the reducible-fibre bound (T4).
Nothing in S_F geometry forces its violation. Reducible w-fibres need a line L
whose restricted cover L \ S_F is intransitive, and no mechanism here produces
more than n_h + s - 1 of them. In particular:

- "Drop sites forced but site supply too small" cannot happen. By (T2), supply
  equals 2g_h - 1 + n_h + s in every direction, and every direction has
  n_h + s >= 2.
- H_2(C^2) = 0 enters only as chi(X) = 1 + s. It makes the count **looser**
  by s compared with the punctured-plane controls (Section 6). It does not make
  it tighter.
- Fixed singular sites of S_F enter with total -E, direction-independently.
  Directions only move the (m_i - 1)(e - 1) parts, and those are already
  accounted for by item 3.

What a squeeze would need, therefore, is non-numerical data: the integral
symplectic structure of the local vanishing lattices V_c across directions,
or relations in pi_1 of the dual plane minus the discriminant (where the
fixed monodromy T_q at a singular point q of S_F must be compatible with the
tangency monodromies merging into it). Both are local compatibility statements.
Lê-Teissier polar theory makes them hold for any function germ on a normal
surface germ. So I expect no contradiction from them without the mate. That
last sentence is a forecast, not evidence. The Briancon control below shows
that the exact numerical Keller value of the slack is attained with no mate.

## 6. Controls (EXACT-COMPUTATION-SCOPED)

`check_tightness_controls.sage` (Sage 10.9 with Singular `normal.lib`).
Output:

    m=2 g=1 n=1 sum_mu=2 sum_rank=2 pred 2g-1+n=2 slack=0 OK
    m=3 g=1 n=3 sum_mu=4 sum_rank=4 pred 2g-1+n=4 slack=2 OK
    m=4 g=3 n=1 sum_mu=6 sum_rank=6 pred 2g-1+n=6 slack=0 OK
    m=5 g=4 n=1 sum_mu=8 sum_rank=8 pred 2g-1+n=8 slack=0 OK
    m=6 g=4 n=3 sum_mu=10 sum_rank=10 pred 2g-1+n=10 slack=2 OK
    Briancon 4I^3-J^2 = (-15116544) * U^2 * (9*U + 16)^2
      U=0 ordDelta=2 ordI=0 ordJ=0 type I_2 rank(T-I)=1
      U=-16/9 ordDelta=2 ordI=1 ordJ=1 type II rank(T-I)=2
    Briancon sum rank (Kodaira) = 3  slack formula = 3  slack = 1 (...)
    ALL OK

(1) Punctured-plane controls. These lack the plane: S' = C^* x C in X = C^2,
u = z^m + w^2 + w^3, s = 1, from `../genus-drop-attack/`. Genera come from
Singular `genus()`. The local mu_p come from Singular `milnor()` in `ds`
ordering at both critical points. Branch counts r and the places at infinity n
come from QQbar factor counts of the leading quasi-homogeneous parts. The
X-version of (T2) predicts sum mu_p = chi(X) - chi(Chat_t) = 2g - 1 + n, with
no +s because chi(X) = 1. It holds for m = 2..6. So does the Theorem-B form of
the rank sum. The slack is n - 1 (0 or 2), versus n + s - 1 >= 1 in the plane.
This isolates the plane's contribution as exactly +s.

(2) Briancon. This is the plane without a mate:
`../../autonomous-20260922/briancon-volume-low/`, g = 1, k = 3. The generic
fibre is w^2 = D_U(p). The discriminant of the quartic and its invariants I, J
give the Kodaira types by an independent oracle: I_2 at U = 0 (rank 1,
b_1 = 1) and II at U = -16/9 (rank 2, b_1 = 0). No other finite value has
monodromy. So sum rank = 3 = 2g + 1, and the slack is 1. The mate-free slack
formula sum rank = 2g + k - 1 - sum(k - k_c) - sum b_1 agrees: k_c = k at both
values by Suzuki, since sum lambda = 4 and each value has lambda >= 2. For a
Keller Kaliman direction the slack must equal n + s - 1 >= 1. Briancon attains
the minimal value 1. **No slack-based exclusion can separate a Keller
coordinate from Briancon.** A slack argument would have to exclude the
value n = s = 1, which Briancon realizes numerically without a mate.

(3) The C3 control (`docs/control-normalization.md`, a smooth finite free
normalization in dimension three) is not a test of these statements. Theorem T
is a statement about curve fibrations of a surface and uses chi(X) = 1 + s.
Its smoothness-independent parts (T0, T1) use nothing that C3 contradicts.

## 7. Non-claims and reproduction

Not claimed: any contradiction, any proof of JC2, novelty of (T4) (it is of
Stein/Lê-Weber type), or that a direction with kappa_c > 1 exists. The Kodaira
classification from (ord Delta, ord I, ord J) of a quartic model, and Scott's
inequality, are standard facts used from memory. Only the Briancon ranks
depend on the former. Reproduce with

    cd research/coord-20260922/coordinate-squeeze && sage check_tightness_controls.sage

Expected final line `ALL OK`. No PLAN, graph, ledger, frozen-check or
other agents' files were edited. Nothing was staged or committed.

# Valuative tree at infinity: the node-wise Keller identity, the row-8c twig, and why it cannot force o=1 (cr1)

- CLAIM. (V) For a Keller pair F=(P,Q), JF=1, every divisor D over infinity of the source with F_* ord_D = o_D ord_D' has
  a(D) = o_D a(D'), a := 1 + ord(dx^dy) (target form dP^dQ); if D' is an affine curve (a missing Z_i) then a(D)=e_i.
  (T) On the (N)-leaf twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N: a = (3, 2, -1, -4, -15). By (V) e_M = 3. This is the leaf's own e.
  (O) In the smallest AM-stuck slice (in_N P=alpha u^2, in_N Q=beta u^3, p_N=38, every z): o_N := e(v_N / F_* v_N) = 1, and the image
  divisor N' has a(N') = -15. N does not lie over any a=-5 divisor, including the (2,3)-monomial central node.
  (NG) No-go. On the leaf, (V) says no more than twig adjunction, e_M, and the graded Jacobian at N. A constant-Jacobian C x C* map has
  the same N-data and satisfies (V) everywhere. (V) holds in every dimension, so the 3D control satisfies it. This retires
  "node-wise log-discrepancy change of variables => exclusion of the leaf / o=1".
- STATUS: (V) QUOTED-CHECKED (Favre-Jonsson), with the d(F,nu)=0 case derived here (AUTHOR-PROOF). (T), (O): AUTHOR-PROOF plus
  EXACT-COMPUTATION-SCOPED cross-checks (check_node.py/.log: chart route vs adjunction route; norm values). (NG): AUTHOR-PROOF. No review.
- BASE: beb26c00 (untracked sibling dirs only; only this directory written). CELL: FA/08 row 8c, (N)/(1,9) leaf (o,k,c)=(3,7,4), AM-stuck (b).
- MECHANISM: thinness A on the valuative tree at infinity and its Jacobian formula; value-group index = ramification of divisorial valuations.
- DEPENDS-ON: NQ s.2(i) (v_N=(4,-19), v_E3 monomial; IPWS); bb4 AM1 s.1 twig and chart y'=c f^5u+beta(f) (AUTHOR-PROOF on IPWS inputs);
  bb5 s.3 fractional expansion (AUTHOR-PROOF). Standard: log canonical adjunction on a smooth projective surface; e = value-group index.
- CONTROLS (line where each fails). Vitushkin/Kulikov non-algebraic: no algebraic model, so no divisorial ord_D; fails at s.1 line 1.
  3D control: (V) holds verbatim (s.1 is dimension-free); fails only at s.2 (the adjunction chain is a surface identity).
  C*xC pairs: (V) holds; the source tree has extra boundary {x=0}. The graded control of s.4 is such a pair; fails Lemma P (u^-1 regular).
  Fold W=(z^3+wz,w): JF=3z^2+w, so nu(JF)!=0 at infinity; fails the Keller line of s.1 (nu(JF)=0). Danielewski A^2->Y_(l+1): (V) holds
  with the volume form of Y. The target has no P^2 tree and no (2,3)-monomial node, so it fails at s.3 (target thinness -5).
  Briancon: no mate, so no F; s.1 is void. RK maps: source not A^2; (V) holds, and (T) fails because there is no A^2 twig.
- FIRST GAP: (V) is satisfied by every realisation of the leaf. It excludes the smallest AM-stuck slice only if the leaf forces N itself
  to lie over the fibre-degree-3 central node (then o_N=3 would divide p_N=38). The leaf data do not assert this (reading): FA/12 keeps z
  free, and (T) puts the degree-3 datum at M. The global A^2-source input (Lemma P type) is not encoded by (V).

## 1. The formula (quote-check) and the Keller identity
Source quoted: Favre-Jonsson, "Dynamical compactifications of C^2", Ann. of Math. 173 (2011), arXiv:0711.2770v2. Text extracted by
helpy pdf in this session. p.4 s.1.3: "thinness function A : V0 -> [-2,+oo] such that A(nu_E) = a_E/b_E, where a_E = 1 + ord_E(dx^dy)
and b_E = -ord_E(L)". p.9, proof of Prop. 2.8: "The change of variables formula implies A(F_* nu) = A(nu) + nu(JF) for all nu in V1,
where JF is the Jacobian determinant of F, see [30, Lemma 7.6]" ([30] = Favre-Jonsson, Eigenvaluations, Ann. Sci. ENS 40 (2007)).
s.5.4, (5.2): "A(nu) + nu(JF) = d(F,nu) A(F_. nu)", with d(F,nu) = -nu(F^*L) > 0 and F_. nu = F_* nu / d(F,nu) (s.1.5).
The primary Lemma 7.6 of [30] was not opened; the quoted statement is the secondary one in [FJ11].
Unnormalised form and the missing case d(F,nu)=0 (derived here). Let D be a prime divisor on a model of the source and D' on a model
of the target, with D dominating D' (after blowing up, F lifts near a general point of D). If t' is a local equation of D' then
F^*t' = unit * t^o, with o = e(D/D'). Write omega' = g dt'^ds' near a general point of D', ord_D' g = a(D')-1. Since D -> D' is
dominant and separable (char 0), F^*(dt'/t' ^ ds') = o dt/t ^ F^*ds' + (regular) has order exactly -1 along D. Hence
ord_D F^*omega' = o(a(D')-1) + o - 1 = o a(D') - 1, while ord_D F^*omega' = ord_D(JF) + ord_D(dx^dy) = ord_D(JF) + a(D) - 1, i.e.
    a(D) + ord_D(JF) = o_D a(D').                                                                          (V)
If D' is a curve C in the affine target, then a(D') = 1 + ord_C(dP^dQ) = 1. If D' lies over an affine point, then a(D') >= 2.
For Keller, ord_D(JF)=0, so: (i) a(Z_i) = e_i for each missing curve (plain Riemann-Hurwitz along Z_i). (ii) Every source divisor with
a(D)<=0 lies over infinity, and its image has the same sign. (iii) o_D = a(D)/a(D') whenever a(D')!=0. Also o_D = [Gamma_D : Gamma_D'],
the index of the value groups (e = ramification index for discrete rank-one valuations). Hence o_D | gcd{ord_D h(P,Q)}.

## 2. (T) The twig thinness and e_M = 3
Chart (bb4 s.1): X=A^2_(f,u), x'=f, y'=c f^5 u + beta(f), so dx'^dy' = c f^5 df^du and a_src(D) = a_(x',y')(D) - 5 v_D(f).
Route A (charts). E1 = -(1,2)-weighted degree in (x',y'): -3+5 = 2. E2 = -deg_y' on C[x'^+-][y']: -1. E3 = ord_x' (weights (1,0),
v(f)=1): 1-5 = -4. N monomial (4,-19) in (f,u): 4-19 = -15 (equivalently weights (4,1) in (x',y'): 5-20 = -15).
Route B (adjunction). K = sum (a_i - 1) D_i on the smooth compactification, so for D_i = P^1 with D_i^2 = -k_i:
sum_{neighbours} a_j - #neighbours = k_i a_i - 2. Input a_N=-15 and a_E2=-1 only. E3 (-4) gives a_E3=-4, E2 (-2) gives a_E1=2, and
E1 (-1, neighbours Mbar, E2) gives a_Mbar = 3. The Mbar(-1) relation with its single neighbour E1 checks: 2-1 = 3-2.
Routes A and B agree (check_node.log). By (V)(i), e_M = a(Mbar) = 3: Y -> A^2 is ramified to order 3 along M. Reading: this is the
leaf's corner datum. k = e b + r + s - 1 = 3+2+3-1 = 7, with 3 not dividing 7 (the row-8c failure of e | k), and the chain determinant
det[1,2,4] = 3 = o. So (V) reproduces the leaf's defining data; it does not contradict them.

## 3. (O) The node N in the smallest AM-stuck slice
Hypotheses. A Keller realisation of the leaf in the marked chart with in_N P = alpha u^2 and in_N Q = beta u^3 (p_N=38, q_N=57;
bb5 s.2 with phi constant), arbitrary z, z' and deg_u P. v_N is the primitive monomial valuation (4,-19), so Gamma_N = Z and a(N) = -15.
Step 1 (the stuck remainder has value 23). Let sqrt P be the root in the v_N-completion with leading term alpha^(1/2) u, and
Phi(s) = sum_{k=-1..3} gamma_k s^k the fractional expansion of bb5 s.3, truncated at the terms of value < 23 (value of s^k is -19k).
Put R = Q - Phi(sqrt P). Then J(P,R) = J(P,Q) = k != 0. For a monomial valuation, v(J_(f,u)(A,B)) >= v(A)+v(B)-v(f)-v(u),
with equality iff J(in A, in B) != 0. So 0 >= -38 + v(R) + 15, i.e. v(R) <= 23. If v(R) < 23, then J(u^2, in R) = -2u d_f(in R) = 0,
so in R = gamma u^j, which the expansion absorbs. Hence v(R) = 23 and in R = -(k/2alpha) f/u.
Step 2 (the norm). Nm = (Q - Phi(sqrt P))(Q - Phi(-sqrt P)) = Q^2 - 2 Q Phi_ev(P) + Phi_ev(P)^2 - Phi_od(sqrt P)^2 lies in C[P,P^-1,Q],
because Phi_od(s)^2 = s^2 (odd/s)^2 is even in s. Its second factor is R + 2 Phi_od(sqrt P), whose value is that of gamma_3 P^(3/2) = beta u^3,
namely -57. So v_N(Nm) = 23 - 57 = -34.
Step 3. Gamma(F_* v_N) contains -38, -57, -34, and gcd(38,57,34) = 1. So o_N = [Z : Gamma(F_* v_N)] = 1 and F_* v_N = ord_N' is primitive.
By (V), a(N') = a(N) = -15. A divisor with a = -5, such as the (2,3)-monomial node in any target coordinates (thinness is intrinsic),
would need o_N = 3, and then 3 | 38. So N is not over it. Cross-check (check_node.log): for two explicit polynomial pairs
P = u^2 + 2f, Q = u^3 + 3fu + c u, the norm Q^2 - P(P+c)^2 has v_N = -34 by direct monomial minimisation, and gcd = 1.
Independent route for a(N') = -15: pull back along (s,Q) -> (s^2,Q) (Jacobian 2s). The lifted valuation is monomial in (s, Q - Phi(s)) with
weights (-19, 23), primitive, so a = 4. (V) for this cover gives 4 + (-19) = 1 * a(N'). This agrees.
Scope. This holds for all z, z' and every deg_u P (z never enters). It uses only in_N P = alpha u^2, in_N Q = beta u^3 and J = const.

## 4. (NG) Why the mechanism cannot exclude the leaf
(a) Equivalence. The family {(V) for all divisorial D} is equivalent to "JF is constant". If (V) holds with the term ord_D(J) for all D,
then J has no zeros or poles, as a divisor, on any model. It is therefore the hypothesis restated valuation by valuation, not a consequence.
(b) Twig nodes. For each boundary component of the source compactification, a(D) is fixed by adjunction on the source boundary graph
(s.2, route B). The target a(D') is fixed by the target boundary graph. So (V) at D is one equation linking o_D to two graph invariants.
At Mbar it returns e_M = 3, the leaf's datum. At a monomial node whose initial forms are independent, F_* v is monomial in (P,Q) with
weights (v(P), v(Q)). Then (V) reads v(P)+v(Q) = a(D): this is the graded Jacobian weight check that NQ and bb5 s.3 already use.
At an AM-stuck node, (V) holds automatically once v(R) is fixed by the Jacobian (s.3). It sees (a,c) only through value groups, which
is bb5's exponent blindness in valuative form.
(c) Graded control. P0 = u^2, Q0 = u^3 + lam f/u on C_f x C*_u has J = -2 lam (check_node.log). It is etale, of degree 2, with deck
involution (f,u) -> (-f - 2u^4/lam, -u). It has v_N(P0, Q0, Q0^2 - P0^3) = (-38, -57, -34): every N-datum of s.3, including o_N = 1
and a(N') = -15. (V) holds for it at every valuation (s.1 needs only a constant Jacobian on a smooth surface). It fails Lemma P
(u^-1 is regular with v_N(u^-1) = 19 > 0), so it is not an A^2 source.
(d) Dimension. The derivation of (V) in s.1 works for divisors on any smooth variety. The 3D control of docs/control-normalization.md
(Jacobian -2, degree 3, not invertible) therefore satisfies it at every divisorial valuation. By the control rule, (V) alone cannot carry a
universal argument. Its dimension-two content is only s.2 (adjunction on curves). That content is fixed by the boundary graph, which is
already the plumbing data the Neumann-cover counter-model (bb1 graph-manifold covers) realises with o=2.
Retired implication (exact): "the log-discrepancy change of variables at every node of the valuative tree at infinity (Keller at every node),
possibly combined with twig adjunction, forces o=1 or excludes the (N) leaf". Not retired: (V) combined with a global A^2-source statement
(Lemma P, or the position of N over the target central node). s.3 turns that statement into the one-line test 3 | p_N.

## 5. What would make it decisive (checkpoint for the coordinator)
If the leaf's topology forces N itself to cover the central (2,3) Seifert piece with fibre degree 3, then (V) and s.1(iii) give
3 | gcd(p_N, q_N). This contradicts p_N = 38, and more generally every p_N = 6 + 7z1 + 4z2 + z3 not divisible by 3 is excluded. By s.3,
though, any AM-stuck N with a coprime norm value would contradict that forcing. The question to settle is where in the bb2 structure
lemma N sits relative to F^-1(central node). I did not find that it is asserted, so this is not claimed.

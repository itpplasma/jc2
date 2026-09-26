# Unconventional mechanisms: triage (Opus strategist, 22 Sep 2026, base d68ae960)

This is strategy, not evidence. JC2 is still OPEN. The setup: F=(u,v) is a Keller pair, u is a Kaliman
direction, C_c={u=c} has compact genus g, and the drop values are c_i. Playbook tests T1-T5 are the ones in
`../unblock-lessons/playbook.md`. The controls are: Bri (Briancon, no mate); PP (punctured-plane
u=z^m+w^2+w^3, v=w on C*xC); C3 (docs/control-normalization.md); Hen (Henon automorphisms).
New control class RK (section 3): rational Jacobian-one etale maps from open subsets of C^2.

## 1. Triage table

| # | Mechanism, exact implication | New information | T1-T5 | Fails on | Verdict |
|---|---|---|---|---|---|
| 1 | (a) Hamiltonian C^2 action: X_u, X_v commute and span; a counterexample is an incomplete locally free action. "X_u semicomplete => mu=1" | Rebelo/Guillot/Brunella theory of semicomplete fields | T1+T5: semicomplete <=> complete <=> mu=1 <=> invertible (proof below); no source of a-priori semicompleteness | PP: the same incomplete commuting pair exists on C*xC | KILL |
| 2 | (a') Palais globalization of the local C^2 action | incomplete Lie group actions | T5: the globalization is C^2 with the developing map F; univalence <=> F injective | PP, RK | KILL |
| 3 | (b) Dynamics: Guedj/de Thelin exponent bound chi_i >= 1/2 log(lambda2/lambda1) together with \|Jac\|=1 forces lambda1(W) >= lambda2(W)=mu^k for every word W in <Aut C^2, F> | ergodic theory of the semigroup | T5: this already follows from MU (mu <= deg, IPWS) applied to W; T2: it holds for every constant-Jacobian rational map (RK, toric tau_k at lambda1=lambda2), so it cannot give a contradiction | RK; toric control at equality | KILL (a fact: a counterexample has small topological degree lambda1^2 > mu, so Favre-Jonsson eigenvaluations exist; PARK, trigger: a valuative computation of lambda1 below mu) |
| 4 | (b) Fibre product C^2 x_F C^2 minus the diagonal as a symplectic correspondence; the Galois closure | group structure of the deck correspondences | T1: the Galois case is Campbell 1973; in general this is the monodromy group of rho (covering route) | PP (cyclic Galois) | KILL |
| 5 | (b) Deformation space K_d of Keller maps: tangent space = {DF.X_h}; F(sx)/s joins F to DF(0) inside K_d | infinitesimal rigidity | T1: formal-inverse termination is Bass-Connell-Wright/Zhao; first-order rigidity is impossible (the path above) | Hen (tangents are Hamiltonian) | KILL |
| 6 | (c) Translation surfaces (C_c, dv) in a stratum; isoperiodic/SL2(R) rigidity | Teichmuller dynamics | T5: an exact differential has all absolute periods 0; the relative periods are the points S_F ∩ L_c; the family is the braid monodromy of S_F, i.e. rho restricted to lines (section 2) | PP drops genus inside the same Hurwitz leaf | KILL |
| 7 | (c') Actions I_gamma(c) = ∫_gamma x dy on H_1(C_c): constant in c, and by Leray they vanish | Gauss-Manin with the mate | T5: x dy + v du is closed on C^2, hence exact (identity) | PP carries the extra class dz/z | KILL |
| 8 | Arakelov/Parshin/Beauville count of singular fibres of the compactified family | VHS rigidity | T1: reduces to the compactification lane (R/global-inequality IPWS); an isotrivial genus drop (finite T_c, quotient fibre) is allowed | Bri (g=1, two drops) | KILL |
| 9 | Lagrangian lifts: for a compact Re(e^{i theta} omega)-Lagrangian L in C^2 \ S_F, F^{-1}(L) consists of compact Lagrangians in C^2. So: tori have minimal Maslov 2 (Viterbo, Cieliebak-Mohnke); no orientable lift of a nonorientable L (chi != 0); no Klein bottles | symplectic rigidity of C^2; DF in SL2(C) (simply connected), so Maslov classes pull back | T2: every RK map satisfies all of these (its domain lies in C^2). Example: PP embeds symplectically by (z,w)->(z, m z^{m-1} w). Weaker than filling tests T1-T3 | RK, PP | PARK (cheap sieve only; trigger: a residual rho with a Lagrangian torus whose sheet stabilizers lie in {Maslov = 0 mod 4}) |
| 10 | p-adic/F_q: Haar measure is preserved; the mean number of Z_p-preimages is 1 | arithmetic | T5: this is Burnside's lemma; T2: in char p, x+x^p has Jacobian 1 and is noninjective | char-p Keller maps | KILL |
| 11 | Euler-Jacobi/holomorphic Lefschetz: sum over Fix(F-a) of 1/(2 - tr DF) | residues | T2: Henon maps satisfy it; dependent leading forms add uncontrolled terms at infinity | Hen | KILL |
| 12 | Quantization: lift F to an endomorphism of A_1 and use Dixmier DC_1 | Poisson = Keller (Jac 1) | T1: needs DC_1 and quantization of Poisson endomorphisms, both open and at least as hard (Belov-Kanel-Kontsevich) | none | KILL |
| 13 | Control factory RK: rational symplectic etale maps Omega ⊂ C^2 -> C^2 (tau_k, shears, J) with nonabelian rho | a falsifier and search generator for items 1-12 and the covering route | T1: not the target; it separates exactly the one input the covering route consumes (polynomial extension over F^{-1}(S_F)) | by design these are the controls | KEEP (rank 1) |

Ranking of KEEP/PARK: 13 (KEEP) > 9 (PARK, sieve) > 3 (PARK, valuative). No proposed mechanism survives
as a proof route. Section 2 records why (a) and (c) die. Section 3 carries out the first checkpoint of 13.

## 2. Exact reasons behind the KILLs of (a) and (c)

**(a) Hamiltonian action.** Take X_h = Jac(h, .). Then [X_u, X_v] = X_{Jac(u,v)} = X_1 = 0 and
det(X_u, X_v) = Jac(u,v) = 1. Also F_*X_u = d/dv and F_*X_v = -d/du, so F is the developing map of the
local C^2 action. On C_c, X_u is the field with dv(X_u) = 1, and complex-time flow is analytic
continuation of v_c^{-1}(v(p)+t). The cover v_c: C_c -> C has degree mu (budget (C)). It is unramified
on C_c because dv|C_c has no zeros. Since C_c is connected, its monodromy over C minus the finite
asymptotic values is transitive. The flow is therefore single-valued (semicomplete) iff mu = 1, which
holds iff F is birational, iff F is invertible, iff the flow is complete. So the claim "semicomplete iff
Q|fibre injective iff mu = 1" holds, and it is the target restated (T1). PP gives the same incomplete
commuting pair on C*xC (T3). Rebelo/Guillot classify *semicomplete* singularities, and here
semicompleteness is the conclusion, not a hypothesis. Brunella classifies complete fields, which the
counterexample lacks by assumption.

**(c) Translation surfaces.** The mate gives (C_c, dv_c). The form dv_c has no zeros on C_c. It has poles
at the punctures where v -> infinity, and zeros of order e-1 at the punctures where v tends to a finite
asymptotic value a_j(c) with ramification e. The stratum is exact meromorphic differentials, i.e. the
Hurwitz space of degree-mu rational functions on the compactified C_c branched only over
{a_j(c)} ∪ {infinity}, where {a_j(c)} = S_F ∩ L_c.
- Absolute periods (all cycles, including puncture loops) are identically 0, since dv_c is exact. So the
  family lies in the zero-period isoperiodic leaf trivially, and this carries no information.
  Calsamiglia-Deroin-Francaviglia ergodicity concerns holomorphic differentials on compact curves with
  nonzero periods; it does not apply.
- The relative periods are the differences a_j(c) - a_i(c). The period map of the family is therefore
  c -> S_F ∩ L_c. SL2(R) acts by real-linear motion of the branch points with fixed monodromy.
- The flow of X_v preserves v and moves C_c -> C_{c-t}. Over compact D ⊂ C \ {a_j}, F is a finite
  covering of (disc x D), so the covers v_c are locally constant as covers of C minus the moving branch
  points. The family is exactly the Zariski-van Kampen braid monodromy of S_F with respect to u, followed
  by rho. A genus drop at c_0 is an admissible-cover degeneration in which the bubble components lie at
  infinity of C^2. This is the drop-site criterion (IPWS).
- The one period that is not identically 0 is the action ∫_gamma x dy. It is constant in c because its
  Gelfand-Leray derivative is [dv] = 0. It is zero because Leray gives H^1(U) -> H^0(B, R^1) onto, and
  H^1(C^2 \ ∪ C_{c_i}) = span dlog(u - c_i) restricts to 0 on each fibre. This is the identity
  d(x dy + v du) = 0, so x dy + v du = dh (T5). PP escapes only through H^1(C*xC) != 0.

Verdict for (c): translation-surface language is a faithful but information-free rewrite of rho on
lines. Any rigidity used here must already be a statement about (S_F, rho), and PP realizes the same
degenerations.

## 3. Top KEEP: control factory RK (first checkpoint executed)

**Implication.** No argument that uses only (i) local Keller data, (ii) the symplectic covering
F: Omega -> C^2 \ S_F with Omega ⊂ C^2 open, and (iii) rho, can exclude a pair (S, rho) realized by a
rational Jacobian-one etale map G: Omega -> C^2 with Omega ⊂ C^2 open affine. Conversely, a counterexample
is exactly an RK map that extends etale across C^2 \ Omega. That extension is the Ramanujam filling of
torsion note 19 (tests T1 to T3).

**Why it is new.** Our controls so far are abelian and local: PP has cyclic Z/m monodromy around a smooth
curve; Bri is mate-free. RK produces nonabelian rho carrying the full symplectic structure, so every
mechanism in items 1-12 is satisfied automatically on RK.

**Generators.** tau_k(x,y) = (x^k, y/(k x^{k-1})) (Jacobian 1 on {x != 0}, degree k), shears
(x, y+p(x)) and (x+q(y), y), and J(x,y) = (y,-x). By Jelonek, every etale G from an affine Omega is
finite etale over C^2 \ S_G with S_G a curve, so each word gives a pair (S_G, rho_G).

**Checkpoint results.** These are exact sympy computations run in the scratchpad, each under 2 s.
1. PP is RK after the symplectic embedding (z,w) -> (z, m z^{m-1} w): the pullback coefficient of
   dx∧dy is m z^{m-1} = Jac(u,v). So PP's rational Keller form on C*xC ⊂ C^2 is checked.
2. G = tau_2 ∘ S ∘ tau_2 with S = (x + y^2, y) has Jac G = 1 identically. A fibre over (3, 2/7) has 4
   points. Over (s,t), A = ±sqrt(s), B = 2At and x^2 = A - 4A^2 t^2. The radicand norm is
   s(16 s t^4 - 1), which is not a square in C(s,t). So the Galois closure has degree 8 and the
   monodromy is D_4, which is **nonabelian**. (By contrast tau_2 ∘ J ∘ (x, y+x^2) ∘ tau_2 is C_4.)
3. Consequence: the dynamical bound of item 3 (lambda1 >= lambda2), the Lagrangian constraints of item 9,
   the semicompleteness picture of item 1 and the translation-surface family of item 6 all hold for G.
   Any proposed obstruction that does not name the extension over C^2 \ Omega must pass on G.

**Next checkpoints (owner: covering lane).**
(a) Compute S_G and rho_G for G above and for tau_2 ∘ S ∘ tau_3. Take the S_4/S_6 image from
    tau-shear-tau-shear words. Record each as a positive control in the T123 residual list.
(b) Run torsion-note-19 tests T1 to T3 on the natural fillings of these RK covers. The prediction is
    that each fails at least one test. A pass would be a candidate counterexample and needs immediate
    independent review.
(c) Use RK as the T2 oracle for every new covering or Lagrangian claim: state the line where the
    polynomial extension over F^{-1}(S_F) enters.

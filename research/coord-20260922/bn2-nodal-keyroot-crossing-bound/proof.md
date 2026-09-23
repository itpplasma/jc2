# bn2: ramified crossings of the nodal line. Count bound, key-root tautology, concentrated-crossing no-go

| card | |
|---|---|
| claim | (R) #ramified crossings <= #{b in B : e_b>=2} <= deg H - sum_T r_T <= deg H - c(V(H)), where deg H = 8G-1, 6G-1, 4G-1 or r-1 by Prop D (D2: <= 6G-2). (R') If every ramified crossing has weight nu d_x - beta_x = 1 (as in M_d), then d <= deg H+1+lambda; in D2, d <= 6G. (T) For every target polynomial k, intersection numbers of V(H) with V(k o F) (V(K_lam), V(Q), V(P-c), tangent lines) are fixed by the t-data (n_T, t(b), e_b). They yield only the fibre bound sum_{t(b)=t0} e_b <= n_T. (NG-C) The model M'_d (one ramified crossing of weight d-2) meets every constraint of bn1 together with (R) and (T), for every d>=4 |
| status | R, R', T, NG-C: AUTHOR-PROOF, not reviewed. T and the h19-truncation facts are EXACT-COMPUTATION-SCOPED on two engines: sympy with Groebner standard-monomial counts (check.log, 39/39) and PARI/GP with sheared resultants (oracle.log, 29/29). The nodal exclusion is OPEN |
| base commit | 94a2552d (task base). Read at HEAD 7a64bc9b, which changes only docs/strategy-review-20260922-coordinator.md. check.py sha256 c6ad86f2cb383186..., oracle.gp 369a121b47cca009... |
| cell | FA/08 row 8c (b1), nodal normal form F\|L0=(u^2,u^3+eta u) with eta!=0, at every h_N. Consumer: NQ nodal contract |
| mechanism | Bezout of V(H) against the line at infinity (R). Bezout against pullback curves, including the key root K_lam=P^3-lam Q^2, reduces to deg div(k o gamma o t)=0 on the normalization of T (T) |
| removed hypothesis | none. R uses only E3 and the fact that V(H) is a plane curve. T uses no Keller hypothesis |
| depends-on | bn1-nodal-vh-global-geometry Props D and E, including E3 and E4 (AUTHOR-PROOF, unreviewed); bn1-nodal-identity-system-keyroot FU and H0 (h19 pair) |
| new input over the retired Euler count | the plane degree deg H of Prop D, used as a cap on the number of places at infinity. This is the only non-tautological intersection used |
| control M_d | (R) FAILS on M_d exactly when d-1 > deg H (D2: d >= 6G+1), line "sum rho_b = deg H" in s.2. For d <= 6G, M_d satisfies (R) |
| control M'_d (this note) | satisfies R, T, (B), Theorem A, N(i)-(iv), E1-E4 and D at every d >= 4 (s.4). It is not a Keller map |
| controls h19 / C x C* / Luna / 3D | h19 formal pair: fails at "H in C[f,u]" (no deg H). Its truncations have B empty and fail N(iv) at the fold (exact, s.5). C x C*: fails at eta!=0 and at "V(H) is a plane curve". Luna C* x A1: satisfies T, fails R at "source A^2". 3D: fails at "g(F)=fH". Danielewski, RK, Briancon, fold W: s.6 |
| retired | (NG-C) Excluding the nodal form by any bound on the NUMBER of ramified crossings that is >= 1, or by intersection numbers of V(H) with pullback curves V(k o F) (in particular the key root V(K_lam) at any lam, and V(Q)), combined with Prop D/E, (B) and Theorem A |
| first gap | no bound on the WEIGHT nu d_x - beta_x at a point x of Z over C. The local degree d_x can equal d-1 under (B), and one such crossing pays all of Prop E's requirement |
| non-claims | no h_N excluded, no row-8c exclusion, no JC2 statement. M'_d is a numerical model, not a Keller map. The directory is the harness-assigned bn2-..., while the task text says bo1-... |

## 1. Setting (bn1 notation)

F=(P,Q) is Keller on C[f,u] with J=kappa and generic degree d. After Prop U, F|L0 = gamma(t) = (t^2, t^3+eta t), C = F(L0) = V(g), and g o F = fH.
- V(H) has components T. On T there is the lift t: Tbar -> P^1, of degree n_T.
- r_T counts the places over t=inf. B_T is the set of missing places over finite t, with index e_b = ord_b(t - t(b)).
- X = C^2 u Z is the normalizer and pi: X -> C^2 has local degree d_x.
- A ramified crossing is a point x of Z with pi(x) in C and nu d_x > beta_x.
- E3: sum over the b at x of e_b = nu d_x. E4: sum_x (nu d_x - beta_x) = d-1-lambda + sum_T (r_T + 2g_T - 2).

## 2. Proposition R: a count bound (the first-checkpoint inequality)

**Prop R.** #ramified crossings <= #{b in union of the B_T : e_b >= 2} <= deg H - sum_T r_T <= deg H - c, where c is the number of components of V(H).

Proof.
- Let x be a ramified crossing. By E3, the sum of e_b over the places b at x is nu d_x, which exceeds beta_x, the number of such places. So some b at x has e_b >= 2. Distinct points x carry distinct places.
- Every b in B is a place at infinity of the closure of V(H) (E3: it is not in C^2). So is every place over t=inf. All of these places are distinct.
- Each place at infinity meets the line at infinity L_inf with multiplicity rho >= 1. L_inf is not a component of the closure of V(H), so Bezout gives sum of rho over all places = deg H.
- Hence #B + sum_T r_T <= deg H, and r_T >= 1 for each component gives the last inequality. QED.

By Prop D, deg H = 8G-1 (D1), 6G-1 (D2), 4G-1 or r-1 (D3, outside the tie r = 4G).

**Cor R' (unit weights).** Suppose every ramified crossing has weight nu d_x - beta_x = 1. This is the case, for example, at a transverse crossing at a general point of a component Z_i with m_i = 2, as in M_d. Then:
- the left side of E4 is N_ram, the number of ramified crossings;
- so d - 1 - lambda + sum_T (r_T + 2g_T - 2) <= deg H - sum_T r_T;
- so d <= deg H + 1 + lambda + 2c - 2 sum_T r_T - 2 sum_T g_T <= deg H + 1 + lambda.
In D2 with C not contained in S_F (lambda = 0), this gives d <= 6G.

Comparison with Prop E in D2. The task's reading, "E needs n_T - 1 crossings per non-birational T", is correct only under unit weights. Under unit weights R' turns it into d <= 6G. This contradicts nothing unless the actual carrier has d > 6G, which (D) does not decide: (D) fixes deg H, not d.

Under general weights, E4 needs only sum_x (nu d_x - beta_x) = d - 2 for an irreducible genus-0 V(H) with r = 1. A single crossing with d_x = d-1 supplies this (s.4). So R bounds the count but never the requirement.

## 3. Lemma T: the key root and every pullback curve are tautological against V(H)

**Lemma T.** Let F: A^2 -> A^2 be any polynomial map and T an irreducible curve in the source with F|T = gamma o t, where t: Tbar -> P^1 has degree n. Let k be in C[x,y] with k o gamma not identically 0, and put K = k o F. Then
  I_aff(T, V(K)) = n deg(k o gamma) - sum over b in B of e_b ord_{t(b)}(k o gamma).
The projective Bezout identity for the closures of T and V(K) is equivalent to this equation together with sum of rho = deg T.

Proof.
- At an affine point p, the intersection multiplicity is the sum over the branches of T at p of ord(K) = ord(k o gamma o t) = e_p ord_{t(p)}(k o gamma).
- Fix t0 in A^1. The places of Tbar over t0 are the affine places and the missing places, so the sum of e_p over the affine places over t0 is n minus the sum of e_b over the missing places over t0.
- Sum over the zeros t0 of k o gamma to get the formula.
- At infinity: ord_b(K^h) = deg K rho_b + ord_b(k o gamma o t). The sum of ord over all places of Tbar is 0, because it is the degree of a principal divisor. Therefore Bezout, deg K deg T = I_aff + sum_b ord_b(K^h), is equivalent to sum of rho = deg T. QED.

Consequences:
- **What pullback curves give.** Every intersection number of V(H) with V(K_lam), V(Q), V(P - c) or with a tangent-line pullback is a function of (n_T, t(b), e_b). Positivity then gives only the fibre bound: the sum of e_b over the b with t(b) = t0 is at most n_T. Prop E already contains that bound.
- **Choice of lam.** Choosing lam so that C meets or touches the cusp curve {x^3 = lam y^2} at pi(x) only moves which t0 enters the formula.
- **Smoothness of V(K_lam).** V(K_lam) is smooth off V(PQ) because J(K_lam, Q) = 3 kappa P^2. This is the F-pullback of the smoothness of the cusp curve away from 0, and it adds nothing.
- **Where information can come from.** The only non-tautological intersections of V(H) are with non-pullback curves:
  - L_inf, which gives Prop R;
  - L0, which gives N(ii) and the contact deg H - 2 at p_inf;
  - boundary divisors of a compactification (bn1 s.5).
- **K7 comparison.** K7's leverage at h_N = 7 came from a source monomial of R on L0, a non-pullback datum. Its key-root inequality alone is target-side (bl2 s.3). T explains why the key root must again be paired with a source datum.

## 4. No-go NG-C: the concentrated-crossing model M'_d

Take M_d (bn1 s.4) and move the excess point x* onto C.
- Z = Z_1 ≅ A^1 with m_1 = 2. There is one excess point x* on Z_1 with d_{x*} = d-1, and pi(x*) = s is a smooth point of C different from n0.
- pi(Z_1) meets C affinely only at s. Its other intersections with C lie at infinity, which is numerically allowed.
- V(H) = T is irreducible of genus 0 with n = d-1, r = 1 (index d-1) and B = {b}, where b sits at x* with e_b = d-1 and beta_{x*} = 1.
- Then Tbar -> P^1 is t = t_s + z^(d-1), T ≅ C*, and dt is nonzero on T, so N(iv) holds.

The checks, one per constraint:
- (B): d-1 = 2 + (d-3).
- chi(X) = d - [1 + (d-3)] = 2.
- E1: (d-1) + 1 - 2 = e_b - 1.
- E3 at x*: e_b = 1 * d_{x*}.
- Fibre over s: 1 (on L0) + 0 (on T) + d_{x*} = d.
- E4: (d-1) - 1 = d - 1 + (1 - 2).
- Node n0 and N(ii)-(iii): as in M_d. T passes through (0, u+/-) on the sheets t = u-/+, one of the n points over each.
- (D): both places at infinity may lie at p_inf, a zero of S, with contact deg H - 2 with the closure of L0.
- (R): 1 <= #B + r = 2 <= deg H.
- (T): the fibre bound holds, with e_b = n.

The checks C.d = 4..12 in both engines cover the arithmetic.

What NG-C retires: see the card. More precisely, no inequality whose inputs are (B), Theorem A (self-node rule), N(i)-(iv), E1-E4, D, R and intersection numbers with pullback curves can exclude the nodal form. M'_d passes every such inequality with a single ramified crossing. Unlike M_d, M'_d is not removed by R at large d.

Not claimed: M'_d is not realised by a Keller map, and no equivalence with JC2 is claimed.

## 5. Exact checks (two engines, each under 60 s with timeout 120)

A. Lemma T on an explicit curve with a missing place (n = 2, 3; eta = 1). The data:
- P = u^2 + f u (gamma_1(1+u^n) - u^2) and Q = u^3 + u + f u (gamma_2(1+u^n) - u^3 - u);
- F(0,u) = gamma(u), F|V(fu-1) = gamma(1+u^n), and f(fu-1) divides g(F);
- the place u -> 0 (f -> inf) is missing, with t -> 1 and e = n.
Results for I_aff(V(fu-1), V(k o F)):
- K_{3/7} (generic lam): 6n;
- K_{1/4}, whose k vanishes simply at t = 1: 5n;
- Q: 3n.
Groebner (sympy) and resultant (GP) agree with the prediction at n = 2, 3: 12/10/6 and 18/15/9.

B. h19 truncations F_N = (u^2 + a_N(f), u^3 + (eta + 3a_N/2)u), with a_N the degree-N truncation of the root of eta a + (3/4)a^2 = kappa f (N = 1, 2, 3).
- g(F_N) = f H_N exactly, and H_N = H0 mod f^N, where H0 is FU's -kappa(u^2 + eta + phi).
- n = 3N - 1, measured by a fibre count at t0 = 5/11. It splits as 2N sheets of the hyperbola (t-u)(t+u/2) = -1 in (t,u) plus the N-1 lines f = f_i where a_N(f_i) = 0 and f_i != 0.
- I_aff(V(H_N), V(K_{3/7} o F_N)) = 6n = 12, 30, 48.
- J(F_N) = (eta + 3a_N/2) a_N'(f), and V(H_N) meets the fold a_N = -2eta/3.
By hand, B is empty for F_N: t finite forces u finite on the hyperbola, hence a_N finite, hence f finite. So truncations pay E1 by ramification inside T at J = 0. That is the failing line N(iv).

C. Arithmetic of M_d and M'_d for d = 4..12 (s.4).

## 6. Hostile controls (first failing line)

| control | R | T | NG-C |
|---|---|---|---|
| M_d (bn1) | fails at "sum rho = deg H" iff d-1 > deg H (D2: d >= 6G+1) | passes (fibre bound, e_b = 2) | superseded by M'_d |
| formal h19 pair | fails at "H in C[f,u]": no closed plane curve, no deg H | truncations pass T exactly (s.5 B) | truncations fail N(iv) (J(F_N) = 0 on V(H_N)), so no ramified crossings are needed |
| C x C*, (u^2, u^3+lam f/u) | eta = 0 (cusp), and V(H) is not a plane curve (source not A^2) | g o F is not polynomial on A^2 | not applicable |
| Luna etale C* x A1 | fails at "source A^2" (no L_inf Bezout) | passes: it is a tautology on any curve factoring through gamma | its two e = 2 places are an instance of E1, like M'_d |
| Danielewski A^2 -> Y_(l+1) | the target is not A^2, so there is no nodal cubic g and no fH | there is no k in C[x,y] of the target A^2 | not applicable |
| fold cusp W = (z^3+wz, w) | not etale: V(H) ramifies inside T (N(iv)), as for the truncations | passes | not applicable |
| 3D control (docs/control-normalization.md) | the line image has codimension 2, so "g(F) = fH" fails; the plane Bezout with L_inf is a dimension-two step | not applicable | not applicable |
| RK maps, Briancon | RK: fails at (B) and Theorem A (quoted from bn1, registry l.217), which E3 needs; Briancon: no mate | not applicable | not applicable |

## 7. First gap and next step

- **Gap.** Bound the weight nu d_x - beta_x at points x of Z over C, rather than the number of crossings. M'_d uses d_{x*} = d-1 at a single point.
- **Next test.** On the NQ / E1-transport carrier, compute the dicritical divisors E_h, their degrees delta_h = deg(F|E_h), and the images pi(E_h). The weight is bounded by sum_h delta_h (C . pi(E_h))_aff. Test whether this is < d-1 in D2, or whether a single dicritical E_h over a smooth point of C can have local degree d-1.
- **Where R gains.** R excludes the M_d pattern (unit weights) whenever d > deg H + 1. A lower bound d > 6G on the actual carrier would turn R' into an exclusion of unit-weight configurations in D2.

Files: check.py and check.log (sympy, 39/39 PASS); oracle.gp and oracle.log (PARI/GP, 29/29 PASS).

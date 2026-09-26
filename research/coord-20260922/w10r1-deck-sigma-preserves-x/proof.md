# Central deck sigma and sigma(X)=X: Danielewski control vacuous, fibre-level reduction, and the log-CY quotient V (w10r1, checkpoint 1)

- CLAIM: (D) the Danielewski control A2 -> Y_(l+1) has trivial deck group for every l>=1, so it is vacuous for this route; substitutes: the w9r2 swap model
  (U=P1xP1\Diag -> P2\conic, E!=empty, anti-symplectic) and the cubic model (affine cubic surface -> P2\cubic, free, symplectic, kappa-bar=0). (H) If sigma preserves the generic
  Kaliman fibre {u=c}, then every component of E is a whole special fibre {u=c0}. That fibre is rational, and sigma permutes it cyclically with p-1 e=1 missing primes over L_c0. (N) Route (i) cannot give E∩Gamma_c = empty:
  every datum sigma preserves on the fibre is blind to which e=1 points over L_c∩C_i are missing. (V) V=U/<sigma> is smooth with kappa-bar(V)=-oo, a nowhere-zero 2-form, pi_1(V)=Z/p.
- STATUS: (D) AUTHOR-PROOF for all l, EXACT-COMPUTATION-SCOPED for l=1,2 (two oracles, ALL PASS, exit 0). (H), (N), (V): AUTHOR-PROOF (V uses Iitaka's etale invariance, RECALLED).
  Main claim sigma(X)=X: OPEN, not even in the w9r2 sole-active setting.
- BASE: ec75650418cc360be55d09f0b8af9a7978213618 (dirty shared tree; only task files read). Writes only this directory.
- DEPENDS-ON: w9r3 R.2-R.3, K.1-K.3, Prop. S (AP); Kaliman u (IPWS, l.203); Theorem A (IPWS, l.202); Iitaka etale/open-subset behaviour of kappa-bar (RECALLED); (B) only via chi(U)=1+u (s.4).
- CONTROLS (line where each fails): Danielewski: Aut(C(s,t)/C(P,V)) = 1 (s.1), vacuous; its substitute swap model fails K.3 (Jac phi=-1) and s.4 (K_V of order 2).
  Cubic model (s.1): free, symplectic, simply connected U, fails s.4 only at kappa-bar(U)=0 (U contains no A2). RK G1: E=empty, fails only Prop. S (S1). It has a fixed point, so V is singular (s.4).
  C*xC: U not simply connected (K.1); its free symplectic Z/p has pi_1(V) infinite (s.4). C3 control: no Kaliman pencil in dimension three, so s.2 fails at "u-fibre is a curve"; Aut=1 (w9r3).
  Henon: mu=1, no sigma. Briancon: no mate, no F, no sigma.
- FIRST GAP: exclude smooth V=U/<sigma>, kappa-bar(V)=-oo, K_V trivial, pi_1(V)=Z/p, V->C2 etale, cover ⊃ A2. (i) lacks the pole orders ord_{sigma^-1 M}(x), ord_{sigma^-1 M}(y) of inactive M (s.3);
  (ii) lacks W^2, g(W) over l_oo, equivariant singularities of S-bar over l_oo ∩ closure(S_F), and (closure M_j)^2 (s.4).

## 1. (D) Deck group of the Danielewski control; substitute controls

Setup (danielewski-general s.2-4): C(s,t) = C(P,k) and C(P,V) with V = f(k), f(k) = int_0^k (x(x-b))^l dx, deg f = 2l+1. A deck map fixes P, so it is a C(P)-automorphism
k -> g(k) of C(P)(k) with f(g) = f. Over the algebraic closure of C(P), f is a polynomial, so infinity is its only pole and is totally ramified; g fixes infinity and is affine, g = al k + be.
The equations f(al k+be) = f(k) have constant coefficients, so al and be are constants. Proof that g = id for every l>=1: g maps critical points to critical points with equal critical value.
The finite critical points are 0 and b, with values 0 and a != 0, so g fixes both, and an affine map with two fixed points is the identity.
Group form (independent): monodromy at infinity is a (2l+1)-cycle c, whose centralizer in S_(2l+1) is <c>. A nontrivial c^j is semiregular of order d | 2l+1. It must also preserve the
support (size l+1) and the fixed set (size l) of the local monodromy at 0. So d | gcd(l, l+1) = 1.
check_danielewski_deck.py (-> run_danielewski.txt, exit 0, ALL PASS). Oracle A solves f(al k+be) = f(k) exactly: the unique solution is (1,0) for l=1 (b=2/3) and l=2 (b=3/4+i sqrt15/20).
Oracle B is Riemann existence and does not use f: all 6 (resp. 120) pairs of (l+1)-cycles a,b in S_3 (S_5) with ab a full cycle have trivial centralizer of <a,b>.
Verdict: the Danielewski control is VACUOUS for the deck route (no sigma exists). Substitutes, each an etale map from A2 to a non-plane target:
 (S-swap) w9r2 s.2: U = P1xP1\Diag = {xz=y^2-1}, X = U\{p=oo} = A2 (w = 1/(q-p)), U -> V = P2\conic finite etale of degree 2. The swap moves X (E = {w=0} is retained, sent to M).
   It is anti-symplectic (w9r3 s.4) and K_V has order 2.
 (S-cubic) S = {w^3 = f3(x,y,z)} ⊂ P3, a smooth cubic surface; U = S\{w=0}, V = P2\{f3=0}. pi_1(V) = Z/3, since pi_1 of a smooth plane curve complement is Z/d, so U is simply connected.
   sigma: w -> zeta w is free on U and preserves the pull-back of the nowhere-zero form Omega/f3 on V. chi(U) = 9 = 3 chi(V). kappa-bar(U) = 0 because K_S + H = 0,
   so U contains no open A2: that would force kappa-bar(A2) >= kappa-bar(U), i.e. -oo >= 0. It meets every datum of Lemma K except the source.
 Danielewski diagonal actions (hand): on xz = y^n-1 the maps (zeta^a x, zeta^c y, zeta^-a z) are free iff c != 0 mod n. They send omega = dx∧dy/x to zeta^c omega, so every free one is non-symplectic.

## 2. (H) Generic Kaliman fibre: what E ∩ Gamma_c = empty would give

Let u be the Kaliman first coordinate: C[u,v] = C[P,Q], Jac = 1, and every affine u-fibre is smooth and irreducible. For generic c, Gamma_c := pi^-1(L_c) = {u=c} ∪ Z_c with Z_c = Z ∩ Gamma_c finite
(no missing image C_i is L_c). It is a smooth irreducible affine curve, and sigma preserves it (pi sigma = pi). Its completion C-bar has genus g >= 1 (genus 0/1 excluded, frontier tree).
Lemma H (AP). (a) sigma({u=c}) = {u=c} for generic c iff no component of E dominates the u-line.
(b) Every u-vertical component N of E equals a whole fibre {u=c0}. Its sigma-orbit consists of p distinct components of pi^-1(L_c0): N-bar and p-1 missing primes with e = 1.
Hence L_c0 is a missing image, and N-bar ≅ sigma(N-bar), a missing prime: unibranch with normalization A1 (Theorem A). So the smooth fibre {u=c0} is A1 minus the points over N-bar ∩ Z, a genus-zero special fibre.
Proof. (a) E ∩ Gamma_c = E ∩ {u=c}; it is empty for generic c iff no E-component is horizontal. (b) N lies in {u=c0}, which is irreducible, so N = {u=c0}. sigma(N) ⊂ Z, so sigma(N-bar) is a missing prime over L_c0.
If sigma^k fixed N-bar for some 0<k<p, then sigma would too (p prime), contradicting sigma(N-bar) ⊂ Z. The ramification index e is sigma-invariant and e(N) = 1. Finally sigma: N-bar -> sigma(N-bar) ≅ A1. QED.
Global consequence if (i) held: E has no horizontal part. Then the vertical case (b) remains, a genus-zero drop fibre over a missing line L_c0, and it is not excluded here.
Prop. S closes the route only when both are excluded.

## 3. (N) Why route (i) cannot decide on Gamma_c: every sigma-invariant datum is blind to Z_c

On C-bar the places at infinity of the plane curve {u=c} are Pl = oo_c ⊔ Z_c, where oo_c = v^-1(oo). At each point of Pl, x or y has a pole (w9r3 R.2).
The invariants sigma preserves on C-bar are these. (1) v, of degree mu, with sigma v = v, so C-bar -> C-bar/sigma -> P1. (2) The Gelfand-Leray form psi = dx∧dy/du|,
equal to dv|/J; it is sigma-invariant and nowhere zero on {u=c}. (3) div psi = sum_{oo_c}(-r_q-1)q + sum_{ramified}(e-1)z. (4) The ramification indices, with fixed points
only on oo_c or at ramified points (K.2), and p | r_q or p | e there. The holomorphic differentials are h psi with h in C[x,y]/(u-c), regular at the e=1 points of Z_c,
with poles of order <= e-1 at ramified points and zeros of order >= r_q+1 on oo_c. Every item treats a point of Z_c with e=1 like a point of {u=c}: psi has order 0 at both.
So RH for C-bar -> C-bar/sigma and the holomorphic Lefschetz formula on C-bar are the same for E ∩ Gamma_c = empty and != empty. They restate the Euler count (w9r3 s.5).
The only data that separate Z_c from {u=c} are the pole orders a_z = -ord_M(x), b_z = -ord_M(y) at z ∈ M ∩ Gamma_c (transversal for generic c, pi etale there).
These data are not sigma-invariant: sigma^*x has pole order a_{sigma(e)} at e ∈ E_c. deg P and deg Q fix only the total sum_{Pl} max(a,b), which equals the degree of {u=c} as a plane curve.
EXACT FIRST DATUM (i) lacks: the images sigma_*(ord_N) of the retained u-horizontal curve valuations, or equivalently the pole orders ord_{sigma^-1 M}(x), ord_{sigma^-1 M}(y)
of the inactive missing primes M pulled back. No fibre datum, target degree or ramification datum determines them.

## 4. (ii) and (V): the data at infinity, and the log Calabi-Yau quotient

(ii) Let S-bar be the normalization of P2 in C(x,y). sigma acts on it regularly (functoriality), and its boundary is pi-bar^-1(l_oo) = ∪ W with ramification e_W and sum e_W f_W = mu.
Since pi-bar^*(du∧dv) has order -3e_W + (e_W - 1), ord_W(omega) = -2e_W - 1 (this is where the target plane's line at infinity enters). A pointwise-fixed W has a normal eigenvalue with lambda^{e_W} = 1.
It is the local covering rotation, since the centralizer of the cyclic local monodromy on its orbit is cyclic. sigma^*omega = omega requires lambda^{1+ord_W omega} = lambda^{-2e_W} = 1, which holds automatically.
The same holds on the M_j (lambda^{e_j} = 1). So Keller invariance of omega gives NO constraint on fixed curves. It constrains only isolated fixed points and the exceptional curves of an equivariant resolution.
Those sit over the finitely many points l_oo ∩ closure(S_F) and over Sing Y. The holomorphic Lefschetz sum, which must equal chi(O_S) = 1, then needs W^2 and g(W), the equivariant resolution
graphs over l_oo ∩ closure(S_F) (fixed by rho restricted to the local fundamental groups at infinity and by the position of the central element), and (closure M_j)^2.
None of these is available from (B), Theorem A or the degree data.
(V) Lemma V (AP; Iitaka recalled). V := U/<sigma> is a smooth surface (K.2: free action). Its fundamental group is pi_1(V) = Z/p (K.1), and V -> C2 is etale.
The form omega descends to a nowhere-zero 2-form (K.3), so K_V is trivial. Also chi(V) = (1+u)/p (budget (B) through chi(U) = 1+u) and kappa-bar(V) = kappa-bar(U) = -oo: U is smooth and contains X = A2 as a dense open set.
Controls: S-swap has kappa-bar = -oo but K_V is 2-torsion, not trivial. S-cubic has trivial K_V but kappa-bar = 0. C*xC with (zeta y, x) is free and symplectic, but pi_1(V) = Z is infinite.
RK G1 has a fixed point, so V is singular. The C3 control has Aut = 1. No known surface meets all four conditions of Lemma V.
This is a sharper target than w9r3's first gap: the 2-dimensional input is kappa-bar = -oo together with an A1-fibration structure, which has no three-dimensional analogue with the same strength.

## 5. Verdict, non-claims, next test

sigma(X) = X is NOT proved, generally or in the sole-active setting. Route (i) provably reduces to the valuation datum of s.3. Route (ii) is blocked at the boundary data of s.4.
Checkpoint (a): Danielewski is vacuous (s.1); the substitutes are S-swap and S-cubic. (b): the exact first datum is in s.3 for (i) and s.4 for (ii).
Next decisive test (Astra Low, one theorem): assume V is affine; in the sole-active case, U = Y minus the ramified M_j. Take the A1-fibration V -> B given by Miyanishi-Sugie-Fujita for kappa-bar = -oo (RECALLED, must be QC'd).
Pull it back to U. The test is whether trivial K_V together with pi_1(V) = Z/p forces multiple fibres whose lift makes sigma preserve X. Its first checkpoint is the canonical-class formula for an A1-fibration with multiple fibres,
tested against S-swap (P2\conic ⊃ A1-fibration) and C*xC.
Non-claims: no R6/R7 cell is excluded, row 8c stays open, and JC2 stays OPEN. Novelty: registry and atlas greps for 'log Kodaira', 'Miyanishi' and 'Sugie' find only the T3 literature line (atlas l.249, UNREAD).
Files: check_danielewski_deck.py -> run_danielewski.txt.

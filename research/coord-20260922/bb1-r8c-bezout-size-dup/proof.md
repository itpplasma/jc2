# Row 8c via a Y-side A1-fibration: o=1 under trivial base action; a reflection model refutes the general step (bb1)

- CLAIM: (F) If an A1-fibration rho of Y satisfies rho.tau=rho and every ramified B-missing M_j is vertical, then o=1. (U) If rho is only tau-EQUIVARIANT (e.g. the unique fibration), then o=1 or tau acts on base A1 with order exactly o, fixing one b0, all M_j in rho^-1(b0), other components of rho^-1(b0) in free orbits of size o, gcd(m_j,o)=1. (N) If all missing curves are vertical, then in coordinates X=A2_(b,t) with rho|X=b, tau(b,t)=(zeta b, zeta^-1 t+beta(b)), with beta having a pole at b0. (M) An explicit smooth affine Y realizes (U)'s faithful case and (N) with o=e=2, hM=u_C=1, K_Y=(e-1)[M]. So the fibration route does not give o=1 by itself.
- STATUS: (F),(U),(N) AUTHOR-PROOF. (M) EXACT-COMPUTATION-SCOPED (check_model.py sha256 82f4e01c92ee9eab, run.txt: 18 checks ALL PASS, exit 0; Groebner oracle and a pointwise oracle). The fibration existence theorem is QUOTED-CHECKED from Miyanishi-Tsunoda 1984, Thm 0.1(2) (s.2). Row 8c stays OPEN.
- BASE: ecc349be (main; shared tree has untracked w11r2 dirs, not read). Writes only this directory.
- CELL: FA/08 s.4 R7 (separated sole-active sector of w9r2), also the row 8c blocker shared with R6 depth>=2. Method differs from v11 source-Bezout (no Bezout or size count is used).
- MECHANISM: the Y-side A1-fibration (Miyanishi-Tsunoda/Fujita). Test whether the deck transformation tau=rho(h_B) must preserve its fibres.
- DEPENDS-ON: w9r2-r7-sole-active-stein-trace Lemmas 1.2(iii), 1.3 and Theorem O(a) (AP); CAP row 6 / w7r2 s.2 row 6: div_Y(pi^*dP^dQ)=sum(e_j-1)M_j (IPWS); Theorem A (IPWS).
  QUOTED-UNCHECKED: fibre components of an A1-fibration on a smooth affine surface are disjoint A1's; a cylinder in an affine surface extends to an A1-fibration; a polynomial with general fibre A1 is a variable.
- CONTROLS (failing line): C*xC pairs: X is not A2, O(X)*!=C*, kbar(X)=0; fails s.1 (no Theorem A, no Step 1). Danielewski A2->Y_(l+1) (danielewski-general/review-luna): target not A2, deck group trivial; fails s.1 (no S3\K_B, no tau).
  Fold cusp W=(z^3+wz,w): Jacobian vanishes on the fold curve inside X, so F is not etale on U and 1.2(iii) fails (s.1). Briancon: no mate, so there is no Y (hypothesis). 3D control: Y is a 3-fold; Thm 0.1 is a surface theorem (s.2).
  RK maps: Omega!=C2, so X!=A2; fails Theorem A (s.1). Model M (s.4) passes every surface and canonical-class datum and fails only the existence of a tau-invariant Keller pair, which is JC2-hard.
- FIRST GAP: excluding faithful base action (U) needs target data: a tau-invariant Keller pair f(b,t)=f(zeta b, zeta^-1 t+beta(b)) on X, a coprime (r,s) branch curve B, and a separated C_i. Surface data do not suffice (model M).

## 1. Setting (w9r2 s.0-1, unchanged)

D = B u C_2..C_k. B is coprime (r,s) with one place, Y is smooth, the B-missing primes M_j are A1 with f_j=1, and every C_i is inactive. Then z=rho(h_B) is central
of order o, and tau is the deck transformation with pi.tau=pi. By 1.2(iii) <tau> acts freely on U=Y\(union of the ramified M_j), and by 1.3 tau fixes each M_j pointwise.
If some e_j=1 then o=1 (Theorem O(a)). So assume every e_j>=2. Then Fix(tau^k) = union of the M_j for 0<k<o, and near a general point of M_j, tau(v,w)=(v,zeta_j w)
with zeta_j a primitive o-th root of unity (reflection; freeness off M_j). omega_0 := extension of dx^dy from X. Since pi^*vol = c*omega_0 on X and pi.tau=pi,
**tau^*omega_0 = omega_0** and div_Y omega_0 = sum (e_j-1)M_j (CAP row 6). Hence K_Y = sum(e_j-1)[M_j] in Pic(Y) = (+)_M Z[M] (free on all u missing curves).

## 2. The fibration theorem (QUOTED-CHECKED)

Source: literature/miyanishi-tsunoda-1984-noncomplete-nonconnected.pdf, read with `helpy pdf read --mode text`, journal pages 195-196. Definition (s.1):
"we say that X is affine n-ruled if X contians [sic] a Zariski open set isomorphic to U x A^n ... If X is affine 1-ruled, we simply say that X is affine-ruled."
"THEOREM 0.1. Let X be a nonsingular algebraic surface defined over k with kbar(X) = -oo. Then X is affine-ruled in the following cases: (1) X is irrational; ...
(2) X is rational and connected at infinity, i.e., D is connected if (V, D, X) is a smooth completion of X; see Fujita [4], [8], [10], [14], Russell [18] and Sugie [20]."
The paper also says: "if X is rational and not connected at infinity, X is not always affine-ruled".
literature/fujita-1982-noncomplete.pdf returns `status: image_only`, so it is NOT quote-checked here.
Application: Y is smooth and rational (it contains A2). kbar(Y) <= kbar(A2) = -oo, because log plurigenera restrict along the open X in Y. Y is affine, so it is connected at infinity
(QUOTED-UNCHECKED standard). Thm 0.1(2) therefore gives a cylinder U_0 x A1 in Y. Extending the cylinder to an A1-fibration rho: Y -> A1 uses the standard affine extension
(QUOTED-UNCHECKED). The base is A1 because O(Y)*=C* and the base is rational (w7r2 s.1(b)).

## 3. What the fibration gives

**Lemma F (AP).** Suppose rho.tau = rho and every ramified M_j is vertical. Then o=1.
Proof. A general fibre l = rho^-1(b) is a closed A1. It is tau-stable, and it misses the finitely many vertical M_j, so l is contained in U. tau|l has finite order. If tau|l != id, it has a fixed
point (t -> zeta t + c), which lies in U; this contradicts 1.2(iii). So tau is the identity on a dense set, tau = id, and o=1. QED.
With a horizontal ramified M_j, tau|l has exactly one fixed point. Then exactly one M_j0 is horizontal, it meets l once, and all other M_j are vertical. This subcase is open and is not needed below.

**Lemma U (AP).** Let rho be tau-equivariant, rho.tau = g.rho with g in Aut(A1). This holds automatically when rho is the unique A1-fibration of Y over an affine base, i.e.
ML(Y)!=C. Assume the ramified M_j are vertical and o>1. Then:
(i) ord g = o. Otherwise tau^(ord g) != id acts trivially on the base and has the same fixed set, and Lemma F applied to it gives a contradiction.
(ii) g has one fixed point b0. M_j is fixed pointwise and vertical, so its fibre is g-fixed. Hence every M_j lies in rho^-1(b0).
(iii) Let C be a component of rho^-1(b0) other than the M_j with tau^k C = C for some 0<k<o. Then tau^k|C is not the identity (C is not in Fix), so it has a fixed point, which lies on some M_j.
Components are disjoint (QUOTED-UNCHECKED), so this is a contradiction. Hence the other components lie in free orbits of size o.
(iv) Near M_j, rho-b0 = unit*w^(m_j), and g = (b -> b0 + zeta'(b-b0)) with zeta' primitive. Then zeta_j^(m_j) = zeta', so gcd(m_j,o)=1.
Consequence (all missing curves vertical): rho|X is a variable (general fibre A1, QUOTED-UNCHECKED), so rho^-1(b0) has a unique retained component A_b0 of multiplicity 1.
By (iii), tau^k A_b0 (k=1..o-1) are INACTIVE curves. They lie over the same target curve pi(A_b0) = C_i. So C_i is the Keller image of a coordinate line, and u_C >= o-1 from this C_i alone.

**Lemma N (AP, Keller normal form).** In the situation of the Consequence, write X = A2_(b,t) with rho|X = b, b0=0, and g(b)=zeta b. tau maps the general X-fibre isomorphically
onto X-fibres, so on X it is the birational map (b,t) -> (zeta b, alpha(b) t + beta(b)). tau^*(db^dt) = zeta alpha(b) db^dt, and tau^*omega_0 = omega_0, so **alpha = zeta^-1**.
The condition tau^o = id reads sum_k zeta^(k+1) beta(zeta^k b) = 0. If beta were regular at 0, tau would map A_0 = {b=0} in X to itself by t -> zeta^-1 t + beta(0).
That map has a fixed point in X, which is excluded by 1.2(iii). Hence **beta has a pole at 0**. The polynomial part of beta is a coboundary: gamma=b^n kills b^n exactly
when n != -1 mod o, and these are exactly the cocycle-admissible monomials. So up to an automorphism of X, beta is a pure pole part (at 0 and at the special fibres).

**Why the target fibre does not help (the task's "h lifts as a fibre").** A fibration pulled back from the target, rho = phi.pi, always has rho.tau = rho.
For phi = f, the pencil of B, F_c = {f=c} (c!=0) misses B, so pi^-1(F_c) lies in U and is a finite etale mu-cover of F_c. The loop at infinity of F_c is h_B, and each place of the cover over it has index o.
Each component Gamma is tau-stable (z lies in the image of pi_1(F_c)) and carries a free Z/o action, so o | chi(Gamma) = d_Gamma(1-2g). This holds automatically and gives no constraint.
F_c has genus g>=1 for r,s>=2 (Abhyankar-Moh pencil; QUOTED-UNCHECKED), so Gamma is never an A1 fibre and Lemma F does not apply. The lift of h bounds Gamma, not an A1.

## 4. Model M: faithful base action with every surface and canonical datum (ECS)

Glue three copies of A2 over b != 0: X=(b,t), X_1=(b,s) with t = -s + b^-2, and X_M=(b,w) with t = 1/(2b^2) + b w. Set p=b^2 t,
q = t(p-1)(p-1/2), r = b t^2 (p-1)^2 (p-1/2). These are regular on all three charts (checked). Phi=(b,p,q,r) maps Y onto V(I) in A4, where I is the elimination ideal
(4 generators, degrees 3,3,3,5). Each chart is isomorphic to V(I)[1/h] with h = (p-1)(2p-1), p(2p-1), p(p-1) respectively (Groebner round trip), and these three opens cover V(I).
So **Y = V(I) is a smooth affine surface** with an A1-fibration b. Its fibre over 0 is A_0 (p=0), A_1 (p=1) and M (p=1/2), all reduced.
tau: (b,p,q,r) -> (-b, 1-p, -q, r) preserves I. On charts it is X -> X_1: (b,t) -> (-b, s=t), and X_M -> X_M: (b,w) -> (-b,w).
- X = Y \ (M u A_1) = A2. Missing: M (ramified, e=2) and A_1 (inactive). hM = u_C = 1, u=2, chi(Y)=3=1+u, and o=2 divides 1+u_C, e and chi(U).
- Fix(tau) = M pointwise (reflection, normal eigenvalue -1). tau is free elsewhere. tau(A_0) = A_1, so **tau(X) != X**: an inactive curve is swapped with a retained one, as in w9r2's Lefschetz form.
- omega_0 = db^dt: tau^*omega_0 = omega_0, omega_0 = b db^dw on X_M (order e-1=1 along M), and -db^ds on X_1. So K_Y = [M] = (e-1)[M], as s.1 requires.
- In X: tau(b,t) = (-b, -t + b^-2), which is Lemma N with zeta=-1 and beta=b^-2. Lefschetz check: tau^* on Pic = Z[M]+Z[A_1] sends A_1 -> A_0 = -M-A_1, so the trace is 0 = hM-1.
Model M differs from the w9r2 swap model and the w10r2 model: tau has a fixed A1 (hM>=1), and K_Y = (e-1)M is nonzero. Hypersurfaces in A3 have K=0, so they cannot satisfy this; the earlier models
did not meet it. What M lacks is a pair f,g in O(Y)^tau with {f,g}_omega0 = const, i.e. a Keller map on A2_(b,t) invariant under (b,t) -> (-b,-t+b^-2).
Such a map is non-injective (tau(X) meets X), so its existence is equivalent to a JC2 counterexample of this shape. M is a control for the method; it is not a counterexample candidate.

## 5. Checkpoint verdict

o=1 is proved when some A1-fibration is tau-invariant fibrewise with the ramified M_j vertical (Lemma F). The mechanism's decisive step fails at exactly one hypothesis:
**rho.tau = rho (trivial base action)**. Equivariance alone, which follows from uniqueness of the fibration, still allows the faithful case of Lemma U. Model M realizes that case
together with the Keller canonical constraint and Lemma N's normal form. No A1-fibration argument on Y alone can remove it.
Next decisive test: use Lemma U's consequence. C_i = pi(A_b0) is the Keller image of a coordinate line, and its o-1 inactive curves are the tau-images of that line.
Combine this with the separated-link condition of C_i (w9r1 s.2: K_c a cable of an exceptional fibre, Delta != 0). Check whether a coordinate line of X can map under the Keller map onto
a curve whose place at infinity links K_B as such a cable with o-1 further inactive sheets. Cheapest falsifier: search for tau-invariant Keller pairs of low degree in model M's normal form.
Non-claims: no graph status changes; Lemma F's horizontal subcase and the non-equivariant (ML(Y)=C, Gizatullin) case are open; JC2 remains OPEN.

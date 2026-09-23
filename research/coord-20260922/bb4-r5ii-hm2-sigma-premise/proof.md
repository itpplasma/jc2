# R5(ii) hM=2 (one singular corner): two-prime Sigma identity; the smooth-cap sphere decides mu=20

- CLAIM. (I) Two-prime Sigma: if C=S_F is irreducible and Y\X = M_1 u M_2 lies over C, then sum_z Delta_z = mu-M-1 with M = f_1e_1+f_2e_2 (= e1+e2 when f=1, Theorem R), and every z has mu = n_z+Delta_z+b_zM with Delta_z>=0. Y may be singular. (II) The mu=20 pair (0,5,4,4,9,7,2,4,5) and its mirror (0,7,2,4,9,5,4,4,5) are EXCLUDED. The corner-2 handle is attached along the unknot K_2 and caps to a sphere with S^2+|<c1,S>| >= -1 > -2. (III) Uniformly, with no window: every hM=2 class with corner 1 singular and corner 2 smooth dies on the same corner-2 surface. All 1587 enum_hm2 classes fail it (two routes agree, 0 failures).
- STATUS. (I) AUTHOR-PROOF: a line-by-line reading of Theorem Sigma, which never uses the number of Z-components. (II) and (III) AUTHOR-PROOF, CONDITIONAL on H2 (bb1 s.2, whose content is COND on row 8c and the simultaneous hM=2 cap interface) and on the Stein domain of ed46542e s.3. (II) is orientation-robust. (III) uses the P2/H2 sign n_2=(1-Da1)/a2 in the pattern (t,a1>1,a2=1)=(0,T,F); every other pattern is orientation-robust. The class check is EXACT-COMPUTATION-SCOPED. No reviewer.
- BASE. 1e5f3526dd90cd4f1ed56d4eee5c68669f526500 (clean). Files: smooth_cap_check.py (sha256 088fca6576f01c8b), smooth_cap_check.log.
- CELL. FA/08 R5 (Y singular on a missing prime), sub-cell R5(ii) hM>=2 (FA/11 s.3 RED; attack 4).
- MECHANISM. The one-prime proof (ed46542e) fails at "exactly one missing prime". Its s.3 Stein domain and s.5 unknot-sphere adjunction are prime-count free. Applied at the SMOOTH corner 2, whose handle runs along K_2 itself and not along a cable, they kill the class. Sigma is not needed.
- DEPENDS ON. gluing-two-branch s.1-2 (Sigma, AP; Theorem A with C/126 disjointness); Theorem R (f=1, IPWS). bb1-r5ii-multiprime-singular s.2 (H2: (4.2''), (4.4''), n_2, c_2=1-e_2; AP, COND). P2 = C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION s.3-6 (IPWS: cocores, signs, (6.1)). ed46542e s.3 (IPWS: the Stein W with the same c1). Forstneric 2003 App. Thm II (QC).
- CONTROL C*xC: Sigma reads sum Delta = d (chi=0) and fails at the -1 (I). No B4, and boundary S1xS2 is not S3: fails at s.3 step (a).
- CONTROL Danielewski A^2->Y_(l+1) (review-luna): the target is not A^2, with no T(r,s) end and no curve C in A^2. It fails at (4.4'') (s.3 (a)).
- CONTROL fold cusp W=(z^3+wz,w): finite, so no S_F and hM=0; (I)-(III) are vacuous. Jac is nonconstant, so it would fail at s.3 (c) (div omega).
- CONTROL Briancon: no mate, so no Y and no M_j; it fails at setup. CONTROL 3D (docs/control-normalization.md): no four-dimensional trace and no surface adjunction; it fails at s.3 (d). CONTROL RK: the source is not A^2 and has no S3 = boundary of B4; it fails at s.3 (a).
- CONTROL affine Y={xz=y(y^2-1)(y-2)} (P2 control 1): real B4 and handles, c1=0, Jac nonconstant. It fails at s.3 (c): n_2 is not the Keller cap slope.
- FIRST GAP. hM=2 with BOTH corners singular: both handles run along (g_j,q_j)-cables, so s.3 does not apply. hM>=3 singular. Separately, H2 itself (row 8c, cap interface) and a fresh review of s.3.

## 1. Two-prime Sigma identity (I)

The setting is gluing-two-branch s.1, with Z = M_1 u M_2 = Y\X over the irreducible C. Theorem A and C/126 give that the M_j are disjoint and unibranch and that each normalizes to A^1. Y is normal, possibly singular.
(1) Local identity. Fix z, a branch beta_j of C at z, and a generic y in beta_j near z. The n_z points of X over z each give one sheet over y. The remaining degree sits at the points x of Z over z. X is normal, so the germ is irreducible and the local degree d_x is defined. The Z-germ at x lies on ONE M_i (disjointness) and is unibranch, so it maps onto one branch beta_x with degree t_x. Hence d_x = t_x m_i + c_x, computed on beta_x. pi is proper, so over each branch the Z-points carry total multiplicity M = sum_i f_i m_i. Summing gives mu = n_z + b_z M + Delta_z, with Delta_z = sum_x c_x >= 0. Smoothness of Y is never used: at a quotient point, (1) only needs local irreducibility.
(2) Global sum. Steps (a)-(d) of Sigma use: F etale and C^2\A -> C^2\S_F finite etale of degree mu; chi(S_F)=1-beta (normalization A^1); Riemann-Hurwitz for Abar~ -> Gtilde of degree d = mu - M. None depends on the number of Z-components. So sum_z Delta_z = d-1 = mu - M - 1.
(3) Theorem R gives f_i = 1, so M = e1+e2, where e_j = m_j is the normal index (div omega = sum (e_j-1)M_j). If only f_i >= 1 is known, then M >= e1+e2 and every lower bound below is only stronger.
Consequences. A point with b_z >= 2 gives mu >= n_z + 2(e1+e2) from (1) ALONE, before the global sum. The global sum adds sum Delta = d-1. So the review-opus repair is proved, modulo NODE_FREE at singular Y, which is needed only to produce a b_z >= 2 point. At the mu=20 pair: M=9 and d=11, so sum Delta = 10. Every multibranch point has b_z=2 (3M=27>20) and Delta_z = 2-n_z. Every unibranch singular point has Delta_z = 11-n_z. Sigma alone does not decide the pair.

## 2. The mu=20 pair against the one-prime exclusion (II)

ed46542e requires "exactly one missing prime" (its hypothesis 2 and s.2 S3 = V_0 u P_M), so it does NOT apply verbatim at hM=2. Its two load-bearing tools transfer:
- s.3 (Stein domain). Resolve the singular point(s) of the core W_Y minimally. Apply BdO (2') and a differentiably trivial deformation. This gives a Stein W with the same boundary, the same c1, and every smooth submanifold of Y_reg preserved. Nothing uses the number of primes.
- s.5 (sphere adjunction). A nonzero sphere S in a Stein surface has S^2 + |<c1,S>| <= -2.
Data of the pair (H2): t=0, g=4 on M_1, e1=7, e2=2, a1=(gL0-1)/e1=35/7=5, a2=(L0-1)/e2=4, L0=9.
The source S3 is Seifert with exactly two exceptional fibres, K_1 (order 5) and K_2 (order 4), by (4.2''). It is the genus-one splitting with cores K_1 and K_2, so K_2 = core(P_2) is an UNKNOT.
Corner 2 is smooth (g_2=1). Its handle H_2 is the normal disk of M_2 at a smooth point, attached along K_2 with parallel m_2 (bb1 s.2, as in P2).
Framing, derived independently of the lattice algebra of bb1. On dN(K_2) take the Seifert basis (mu, lam). A regular fibre winds a2=4 times along K_2 and links it lk = 5 times: h = +-5 mu + 4 lam. The cap relation beta_2 = mu = a2 m_2 -+ h gives m_2 = ((1 +- 5)/4) mu +- lam. Integrality leaves only |n_2| = 1 (6/4 is not an integer).
Capping the Seifert disk of K_2 in the original B4 with the core of H_2 gives a sphere S in Y_reg (M_1 and z_s are avoided), with S^2 = n_2 = +-1 != 0, so its class is nonzero. Also <c1,S> = -(e2-1) = -1 (div omega = sum(e_j-1)M_j on Y_reg, S.M_2 = 1).
Hence S^2 + |<c1,S>| is in {0, 2}, which is > -2, contradicting Stein adjunction in W. Even without c1, a sphere of square >= -1 is impossible.
Mirror (0,7,2,4,9,5,4,4,5): a1=7, a2=2, e2=4. The integral framings are n_2 in {-3, 4}; the P2 sign gives -3. The left side is one of {0, 7}, or {-1, 6} under the orientation mirror. All are > -2, so the mirror is excluded.
Neither decision uses mu, (r,s), B3, NODE_FREE or Sigma.

## 3. Uniform corner-2 obstruction (III)

(a) Inputs from H2: (4.2'') t + [a1>1] + [a2>1] <= 2; (4.4'') L0 = D a1 a2 (t - sum 1/A_i) + D(a1+a2); e2 a2 = L0-1; the handle along K_2 = core(P_2) with n_2 = (1-lk)/a2 and lk = lk(h,K_2) = D a1; and c_2 = 1-e2.
(b) Value. V := n_2 + |c_2| = (L0-lk)/a2 - 1 = D a1 (t - sum 1/A_i) + D - 1 >= D - 1 >= 0.
(c) Keller-specific inputs, where the controls fail: c_2 = 1-e_2 needs a constant Jacobian (Jac=1), and the cap slope beta_2 = a2 m_2 - h is the Keller cap slope.
(d) Surface. Sigma_2 is a minimal Seifert surface of K_2 in B4, capped by the H_2 core, so its genus is g(K_2). Its class is nonzero: the proper disk M_2 n W pairs to 1 with it (P2 s.3 cocore). Adjunction (P2 (6.1)) requires V <= 2g(K_2) - 2.
(e) Patterns.
  - a2 > 1: K_2 is an exceptional axis, hence an unknot. 2g-2 = -2 < 0 <= V.
  - a2 = 1: K_2 is a regular fibre T(p,q) of the genuine orders.
    - (t,a1)=(0,>1): unknot, V=0 > -2.
    - (1,1): unknot, V=2A-2 > -2.
    - (1,>1): V - (2g-2) = 2A > 0.
    - (2,1): V - (2g-2) = 2AB > 0.
    - (0,1): L0=2, so this pattern is empty.
  So every pattern violates adjunction, with no bound on a_j, g, cones, L0 or mu.
(f) Check (smooth_cap_check.py, <1 s). Class list: the bb3 generator, 1587 classes in all 7 patterns. Route A computes the geometric lk, the integral framing and the torus-knot genus. Route B is the closed form (b).
  - 0 failures, and A = B on every class.
  - 1579 classes fail for every integral orientation choice.
  - The other 8 are all in pattern (0, a1>1, a2=1), e.g. (a1,g,L0,e1,e2) = (4,5,5,6,4). They need the P2/H2 sign, and adjunction fails there too with V = 0.
  - Log: smooth_cap_check.log.

## 4. What this retires and what it does not

It retires the whole one-singular-corner hM=2 survivor list (1587 classes, so also the 1519 of the repaired Sigma filter and the smallest mu=20 pair), CONDITIONAL on H2 and ed46542e s.3. The Sigma filter becomes redundant there.
It does NOT touch:
- hM=2 with both corners singular: H_j runs along a cable, and the cable tau/genus of K_cap,j is needed, as in ed46542e s.3 (3.2).
- hM>=3 with singular Y;
- the row-8c and cap-interface premises of H2.
bb1's remark that P2's exclusion "does not transfer" is correct for P2's annulus and integrality routes. It overlooked this single-component surface at the smooth corner. P2 (5.3) already records that surface as a "separate component check".

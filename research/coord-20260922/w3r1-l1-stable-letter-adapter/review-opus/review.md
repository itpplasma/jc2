# Independent review (Opus): w3r1 stable-letter adapter, one-cusp profile

Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (A) at all d and for the d=2,3 exclusion (C). One unstated step (R = Fix(m)) is repaired below.
- (A) passes. pi_1(dW) has exactly the C/same-tube presentation with framing m^(-2N). Reconstructed here from a graph-of-spaces van Kampen, independently of Lemma P.
- (C) passes, EXACT-COMPUTATION-SCOPED. A new oracle reproduces 36 (d=2) and 37896 (d=3) admissible actions, the (c, deviation) histogram and 0 PB passes.
- PB (b1(dW~) = 2c - chi(Sigma)) was re-derived here by Lefschetz duality in the plane source. The exclusion therefore does not rest on the author-level 98-handover text.
- Gap repaired: H1 infers R = Fix(rho(m)) without argument. Unramified removed components (docs/unramified-boundary-refinement.md) would give R strictly inside Fix(m). C126 gives n_node = 2|R| - mu >= 0, which forces u = 0 when d <= 3 (section 3).
- Scope: Gamma is a polynomial (d+1,d+2) curve with exactly one T(d,d+1) cusp, d nodes and T(d+1,d+2) at infinity, and S_F = Gamma; mu = d+2; rho(m) is a transposition; d in {2,3}. General d: OPEN. Existence of such curves is not asserted.
- Defect (non-decisive): classes_d23.log is not produced by any shipped script, and its d=3 counts total 21048, not 37896. The correct split is in review-opus/oracle.log.
- Controls: the decisive steps use the plane source twice, in PB (H_2(A^2)=0) and in C/284 (4.2) (chi(source)=1). This agrees with the packet's control table.
- Inputs reviewed at base fbceba9a; sha256 prefixes: proof 052c1afe84a36d01, check_adapter 24eb3aea8f4f05bc, run_d23.log fa8d0647f9666d75, gap_oracle.log 6d39aeb91362630b, reps_d2 cf05c27e8584bfb0, reps_d3 6c3d80cad88c548e.
- Files: review-opus/{oracle.py, sanity.py, symcheck.py, oracle.log, sanity.log, symcheck.log}.

## 1. Adapter (A): reconstruction
dW has the following pieces: P = S^1 x Nbar, where Nbar is Gamma° truncated, a planar surface with 2N+2 holes, and P is a trivial bundle; one T(d,d+1) exterior; one T(d+1,d+2) exterior; and N Hopf exteriors T^2 x I, each joining the two node holes. The graph of spaces has N+3 vertices and 2N+2 edges, so it has first Betti number N. This gives exactly N stable letters.
The section is {f=eps}. For eps small it meets every normal disc over compact Gamma° once. At each singular point and at infinity it bounds {f=eps} ∩ B, which is disjoint from Gamma, so its total linking with the local link is 0. The cusp and infinity circles are therefore the preferred longitudes L_c and L_inf. At a node, with f = xy, the push-off θ -> (e^{iθ}, eps e^{-iθ}) has lk -1 with its own branch and +1 with the other. So the circle at hole (j,1) is a_j m^-1, and similarly b_j m^-1 at hole (j,2).
The whiskers are chosen in Nbar with the node holes adjacent. The planar product relation then gives L_inf = L_c prod(a_j b_j) m^(-2N), because [m,a_j] = [m,b_j] = 1. Every loop of Nbar commutes with m because P is trivial. Lemma F is correct: H_2(W) → H^2(W) is the intersection form, which vanishes because W ⊂ C^2, and H^3(W) = 0. Hence H_1(dW) = Z^(N+1).
My oracle (sanity.log) confirms that the trivial cover has b1 = N+1 only for e = -2N, tested for d=2,3,4 and e in {-2N, -2N+2, 0, 2N}. The Tietze moves s -> m^i s m^j leave b1 unchanged; this was checked on all 7 representatives (symcheck.log).
Status: (A) is proved. It supplies the missing adapter named in C/306, for this profile. The packet's reference to Lemma P is not load-bearing.

## 2. PB re-derived (plane-specific step)
W~ = F^-1(W) is a compact mu-sheeted cover of W inside the source A^2, and it is connected because the source is connected. Lift the deformation retraction of C^2\Gamma onto W: then W~ ≃ C^2\Sigma, which is affine, so H^3 = 0, b1 = c = #irreducible components of Sigma, and chi = mu·N.
The intersection form on H_2(W~) is zero, because H_2(A^2) = 0. Combined with H_1(W~, dW~) = H^3(W~) = 0, this gives 0 -> H^2(W~) -> H_1(dW~) -> H_1(W~) -> 0. Hence b1(dW~) = (muN - 1 + c) + c = 2c - chi(Sigma). The derivation needs neither transitivity of the boundary image nor connectedness of dW~.
c = #orbits of <m, L_c, a_j, b_j> on R. The reason is that Sigma° -> Gamma° is the covering of retained sheets, transported along the section (C/284 section 3). Its components correspond to the irreducible components of Sigma, because Sigma° is Sigma minus a finite set and F is étale.

## 3. Necessity of the enumeration constraints (the superset property)
- rho(m) = (12): hypothesis, up to conjugation.
- Signs: rho factors through H_1(C^2\Gamma) = Z. lk U, V, X, Y are forced by the torus relations together with m -> 1.
- Node: supp a_j and supp b_j lie in R. This follows from C126 (L) and C/284 section 4 (n_node = 2|R| - mu), in the tube frame and via s_j.
- Cusp: |R ∩ Fix<U,V>| = 1. This is C/284 (4.2) with k=1 (reviewed in C/285, PASS scoped). The tube whisker used in (A) is exactly the τ_i of C/284.
- Transitivity: pi_1(dW) -> pi_1(W) is onto. The reason is that the Stein domain W is obtained from dW by attaching handles of index at least 2. The constraint only shrinks the set, and PB does not use it.
- UNSTATED STEP: R = Fix(12). Let u be the number of unramified Z sheets over Gamma. Then |R| = mu - 2 - u. Such a sheet lies over only one branch at a node, so the complements in C126 (L) stay disjoint. Then n_node = 2|R| - mu = d - 2 - 2u >= 0, which forces u = 0 for d = 2,3 (N = d >= 1 nodes exist). For d >= 4 this step must be redone. Required action: add this line to the packet.

## 4. Independent computation
oracle.py uses right actions and never uses the simplified permutation conditions: every relator word, including all m-powers, is evaluated literally. b1 comes from the cellular chain complex of the covering 2-complex, built by lifting each relator path sheet by sheet. Ranks are exact (fmpz_mat), and every 50th rank is re-checked mod 2147483629 and mod 2147483587 with my own elimination. No code is shared with check_adapter.py or gap_oracle.py.
Results (oracle.log):
- d=2: cusp 4, infinity 9, node classes 1; 36 actions. Deviations: (c,dev) = (1,+1) 16, (1,-1) 16, (1,-2) 4.
- d=3: cusp 12, infinity 13, node classes 9; 37896 actions. Deviations: (1,+1) 34560, (2,-1) 432, (1,-3) 2880, (2,-4) 24.
- PB passes: 0 at both d. This matches run_d23.log exactly. The same-tube model formula nN+1+[N=d] is reproduced for 6/6 (d,N), and all 7 author representatives are genuine homomorphisms with the stated deviations.
- Claim (B) is confirmed. The infinity images are not forced: at d=2, X is a 3-cycle with Y a 4-cycle; X is a 3-cycle with Y a transposition; or X = 1 with Y = (12). The +1 class contains actions with supp a != supp b (31104 of 34560 at d=3). classes_d23.log misstates these counts (see the card).
- Minor: the check_adapter.py docstring says "sympy/numpy two primes", but the code uses flint exact plus one prime.

## 5. Verdict and consumer
INDEPENDENT-PASS-WITH-SCOPE, as follows.
- (A) holds for every d.
- The corollary holds for d = 2,3: no Keller map has S_F = Gamma of this profile, mu = d+2 and rho(m) a transposition. This requires the one-line R = Fix(m) repair of section 3.
- Dependencies: C126 (IPWS), C/284 (4.2) (IPWS via C/285), and PB as re-derived in section 2. There are no unreviewed inputs beyond standard topology (Andreotti-Frankel, Lefschetz duality, torus-knot peripheral structure).
- Not established:
  - general d. The deviation is not uniformly +1, so the C/same-tube resonance argument alone does not cover it;
  - other cycle types of rho(m);
  - the B_4 profile;
  - any JC2 conclusion.

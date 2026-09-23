# Fresh independent review: Theorem SA8 (R7(v) sole-active, r=3, mu=8)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Theorem SA8, for every u>=0, and for the s.6 reductions: a 4-cycle r=3 datum needs mu in {8,9}, and (6b,6b) is excluded at mu=9 for all n.
- Reconstructed: MG forces s=4, c=1. SA7's (a)-(d) give two unibranch (2,n) cusps. (D) gives U>=5 and [SAT] gives Delta_+ + Delta_- <= 3-u, so min U=5. The U=5 local group is S_5 with n=5 mod 10. Its link has H_1=(Z/2)^2 for all n. MLAT says A_z is cyclic. Contradiction.
- No bad bridge. Minor points m1-m4 (s.4) are wording or registration issues and do not affect the result.
- Oracle (different code path): the census counts match (16/96 at U=5; 24+48 of 216 at U=6). H_1 comes from the other torus-knot presentation <x,y|x^2=y^n> with meridian a=y^-k x and PARI Smith forms. It gives (Z/2)^2 for n=5..95. The ranks mod 2 and mod 3 prove the all-n claim.
- Inputs: bm2 SA7 s.2/CB (Opus IPWS, review file only), bb7 Lemma MG (Opus IPWS, no graph node), [SAT] and MLAT (Luna IPWS, graph nodes), Theorem A (IPWS).
- Plane and mate enter at: MG (HS3), [SAT] chi(U)=1+u, and MLAT's unimodular A^2 boundary lattice. The abstract U=5 germ exists, so only the global lattice kills it.
- OPEN: mu=9 (6a,6a)/(6a,6b), r=3 at mu>=10, r>=4. The 6a H_1 formula is observed only.
- Base HEAD b852c277 (the proof was written at bbb7cbb4; its dependencies are unchanged). Input sha256/16: proof 54cb77159c0ba4cf, pairs_py 32482fc6ea45b0e7, links_py c0921ff8d055fab1, oracle2 cc1598f0338b7f6b, alln 98d3ec336d274486, alln6b 11d0a249e9d81ae2.
- Files in this directory: oracle.py/.log and calib.py/.log (timeout 120, exit 0). No git operations.

## 1. Reconstruction
- MG (s<=mu/2, 3(s-c)>=mu-1) at mu=8 gives s<=4 and s-c>=3, so sigma is a 4-cycle.
- SA7 s.2 applies verbatim (reviewed). Case (i), with k=3 at one place, costs Delta=mu-s=4>3-u. Smooth vertical tangency (a) and multibranch points (b) are impossible. So there are two unibranch (2,n_+-) cusps on different x-fibres, each transverse to the line pencil.
- Local pi_1 is the T(2,n) group on the two nearby-fibre meridians a,b, both conjugate to sigma. Inactive target curves have trivial meridians, so they change neither the image nor the link.
- One orbit: if a and b lay in different <a,b>-orbits, they would be disjoint, hence commuting, and R_n would force a=b. So <a,b> has one nontrivial orbit, of size U.
- (D): c merges at most s-c=3 of the mu-U+1 orbits, so U>=5.
- [SAT] (B) with e=s=4 gives sum Delta_y = 3-u, with Delta_(w+-)=U_+- - 4 >= 1. Both U>=6 would need Delta_+ + Delta_- >= 4. So min U=5.
- This step is valid for every u>=0; the bound u<=1 is not needed.
- S_5 (independent reason): a transitive group of degree 5 containing a 4-cycle is F_20 or S_5. F_20 is impossible, because an F_20 quotient needs Delta_T(2,n)(t)=(t^n+1)/(t+1) to vanish at t=2 or 3 mod 5, and 2^n+1, 3^n+1 are 3 or 4 mod 5 for odd n.
- The central element x^2=y^n dies in the centreless S_5, so ord(ab) | n. The census gives ord(ab)=5 on all 16 pairs, hence n=5 mod 10.
- L5: this is the Fox completion of the unbranched 5-sheet cover. One meridian disc per a-cycle suffices, because a-cycles on one boundary torus are parallel and their lifts are homologous.
- L5 all-n: I re-derived affinity in my presentation. The Fox sum of y^-n has n=5(1+2m) terms and becomes (1+2m)N_y under rho, and y^-k with k=2+5m gives -(y^-1+y^-2)-mN_y. The meridian word a^l does not depend on m.
- So M(m)=M_0+mE exactly, and M mod p depends only on m mod p. I checked second differences on m=0..3.
- rank_F3=6 (the maximum) at m=0,1,2 gives rank_Q=6, so H_1 is finite. rank_F2=4 at m=0,1 gives dim H_1(x)F_2=2. So H_1 is not cyclic for every n=5 mod 10.
- Theorem: z_+ lies over w_+ with local degree 5 and ramification, so z_+ is not in X (F is etale). It therefore lies on some Z_i.
- A_z is the torsion of H_1(link), and here H_1(link)=(Z/2)^2 (finite; MLAT review's plumbing identification). So z_+ is singular with A_z non-cyclic.
- MLAT (for any number of disjoint missing curves; Theorem A gives the disjointness) makes every A_z on each Z_i cyclic. Contradiction. QED.

## 2. Oracle and calibration (review-opus/oracle.py, calib.py)
- Own permutation code and BFS group orders. The census uses the alternating braid relation aba..=bab.. of length n.
- Results: U=5: 96 b, 16 with a relation, all key (ord 5, n=5 mod 10, |G|=120). U=6: 216 b; 24 with (3, n=3 mod 6, |G|=24) and 48 with (5, n=5 mod 10, |G|=120). This matches pairs_py.log and s.2.
- Link H_1 from x,y relator lifts plus a^l meridian discs. Every lifted row was checked to be a 1-cycle, and x^2=y^n and a=y^-k x were checked in the image. SNF by PARI (the author used sympy/GAP).
- U=5: (Z/2)^2 for n=5,...,95 on all 16 pairs. Mod-p ranks: F2 (4,4), F3 (6,6,6), F5 (6,6,6,6,6).
- 6a: Z/(n/3) for n=3..57. 6b: Z/(3n/5) for n=5..95, with rank_F3=6<7 at m=0,1,2, which confirms 3 | |H_1| for all n.
- I replayed alln.py and alln6b.py (identical output). I removed the __pycache__ my replay created in the author directory.
- Calibration: the fold S_3 over T(2,3) gives H_1=0 (link S^3). The reviewed SF A_6-PIN germs (3-cycles, 4 sheets) give Z/(2n/3) for n=3..39. A 4-cycle over a smooth branch gives 0.

## 3. Controls
- C* x C pairs and RK maps: chi(U)=1+u fails, so [SAT] (B) fails, and MLAT's unimodular A^2 basis is absent.
- Fold cusp: fails MG (s<=mu/2), and its germ is smooth, consistent with MLAT.
- Danielewski and Briancon: no W or no mate, so the first line of s.1 fails.
- 3D control: surface branch locus, no line pencil, no 3-manifold link lattice. I checked that the Jacobian replay in control3d.log is -2 and matches the control file.
- Abstract germ: the U=5 S_5 germ exists as a normal germ. Only the global lattice kills it, which uses the original plane. This is the right failure point, and the argument is not dimension-free.

## 4. Minor points (non-blocking)
- m1 (s.4 step 2): the [SAT] placement "non-etale points lie on the ramified Z" is unnecessary. z_+ is outside X because F is etale, and MLAT is componentwise. For the same reason, the u=1 case does not need z_+ on Z.
- m2 (s.1): "R_n makes a,b conjugate, so transitive" needs the one-line orbit argument in s.1 above. It is correct.
- m3 (s.1 parenthetical): the "Delta=s1+s2-8" remark for a 2-branch point is unclear. It is marked "not needed", and it is not needed.
- m4 (closure): SA7/CB and bb7 MG have Opus IPWS review files but no proof-graph nodes. The coordinator should register them before promoting SA8. The directory name: the author wrote to bm3-r7v-..., and this review sits at bm3-bm3-.../review-opus as assigned.
- Not replayed: the s.5 Hurwitz/F1 census, which is not load-bearing.

## 5. Scope of the pass
- SA8 holds for actual noninvertible plane Keller maps with a sole-active W, deg x|W=3 and mu=8 (all u), on the reviewed MG, SA7 s.2, [SAT], MLAT and Theorem A inputs.
- Also passed: the uniform restriction mu in {8,9} for r=3 4-cycles, and the all-n (6b,6b) exclusion at mu=9 (u=0 means Y\X=Z).
- The mu=9 survivor list is only an upper bound. mu=9 is OPEN, and there is no JC2 claim.

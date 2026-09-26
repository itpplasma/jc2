# Fresh review: Theorem R (central end fibre forces residue degree one)

## Card
- Target: Theorem R, `../central_fibre_residue.md` (sha256 3e726c3d...a9009b4, commit 2a4fd070), base HEAD e2358d0f.
- Verdict: **INDEPENDENT-PASS-WITH-SCOPE.** First bad bridge: none found.
- Scope: this is an actual plane Keller pair with mu>1. The complete reduced nonproper set C is irreducible, with a birational polynomial parametrization of coprime degrees 2<=r<s. Y is the normal finite normalizer. The conclusion is f_i=1 for every missing prime M_i. It uses neither smoothness of Y or M_i nor any bound on hM, I, b_y or I_out.
- It closes the coprime-irreducible part of R4, including cell I.MB2.cop.rigid.(f2) of FA/06 and the FA/08 smallest instance (I>=2, b_y=2, I_out>=2, f=2).
- It does NOT close the remainder of FA/08 R4. That remainder is special or non-primitive infinity (gcd>1, cabled ends, the SI-chain SP3) and reducible C. R5 and unrestricted JC2 are also not closed.
- New step is sec. 2 (unit longitude plus the residue cycle). Sec. 1 is the step of the reviewed two-prime proof (Luna, sec. 1), and I rebuilt it with no Y smoothness and no f=1.
- Load-bearing inputs are these. (a) Exterior surjectivity: reviewed, and rebuilt below by Zariski-van Kampen. (b) M_i^nu=A^1: genus-drop Theorem A (A3), IPWS, which holds for any normal Y containing dense C^2. (c) The coprime end is T(r,s): a standard single-characteristic-pair computation, rebuilt. (d) The Euler stratification: C/31 is AUTHOR, and I rebuilt it independently.
- Oracle: `independent_oracle.py` (sha256 c625fbb1...f451c). It computes numerical root-tracking monodromy, a different code path from the author's lattice checks, and passed for r=2,3.
- Controls: each fails where it lacks the plane (chi=0 at (1)), the mate (no cover rho) or dimension two (no central unit-longitude fibre).
- Status change: none. The coordinator decides the integration.

## 1. Step 1: rho(h)=id (rebuilt)
The cover F: F^{-1}(A^2\C) -> A^2\C is finite, étale and connected, so rho(G) is transitive. Fix a monic generic projection. For |c| large, the vertical line L_c avoids B_R, and pi_1(L_c\C) surjects onto G. For large R, C^2\(B_R u C) retracts onto S^3_R\K with K=T(r,s): the pair gcd(r,s)=1 gives one characteristic pair at the single place at infinity. So E -> A^2\C is onto on pi_1. The regular fibre h generates the centre of pi_1(E), so z=rho(h) is central in a transitive group. A central element fixing a point fixes every point, so every <z>-orbit has length o=ord(z).

Invariant sets:
- (i) Omega, which gives o|mu.
- (ii) R, the X-points over c in C^o, read as m_c-orbits. The retained/missing split is a local system over the end collar of C^o. Loops in the peripheral torus, h among them, therefore preserve R, which gives o|d. Every other identification of this set is rho(g)R, and centrality keeps it z-invariant.
- (iii) The X-points over an exceptional point p. Such a point is fixed by the local group H_p and is retained on every local branch of C at p. The converse also holds. A fixed sheet has local degree 1, so exactly one preimage lies near y. If y is in M_i, that preimage lies in M_i along a branch of pi(M_i), so the sheet is not retained there. This uses only normality. Both conditions are z-invariant, so o|n_p.

The identity 1=chi(C^2)=mu*chi(A^2\C)+d*chi(C^o)+sum n_p then gives o=1. The step never uses d=mu-sum e_i. Note that d=mu-sum e_i f_i.

## 2. Step 2: f_i=1 (new; rebuilt)
- Take a large circle in C^nu=A^1. It lies in the smooth end of C and avoids the finitely many singular points of Y and the branch values of psi_i: M_i^nu=A^1 -> A^1. The map psi_i is finite of degree f_i, so it is a polynomial with one place over infinity, and its monodromy on that circle is a single f_i-cycle.
- Over a point c on the circle, normality gives a bijection between the <m>-orbits and the points of pi^{-1}(c), because the germs are locally irreducible. The M_i-orbits are f_i cycles of length e_i. rho(l) commutes with rho(m), and it moves those points by the psi_i monodromy.
- K has trivial stabiliser in the T(r,s) circle action. Nearby regular fibres on the boundary torus of N(K) are therefore (1,rs)-curves: h=l_0*m^{rs}. The longitude coefficient is a unit, and it is framing-free.
- The torus T over the circle and the torus boundary of N(K) are isotopic in C^2\C through the end collar, because C is transverse to large spheres. Only conjugacy matters, since rho(h)=id.
- So rho(l)^{+-1}=rho(m)^{-kappa} preserves every <m>-orbit, and an f_i-cycle on the M_i-orbits forces f_i=1. Section 3 of the packet is the same argument by orbit counting.
- Singular points of Y or M_i lie at finite distance and are avoided. The claim "no smoothness" is correct.

## 3. Dependency closure
- C/201-202 (open immersion X in Y, finite pi, pure-codimension-1 complement): reviewed (C/202, Luna PASS).
- Exterior surjectivity: reviewed (two-prime Luna sec. 1). It is also rebuilt above from Zariski-van Kampen, a standard result.
- Theorem A (A3), M_i^nu=A^1: IPWS (`coord-20260922/genus-drop-attack/review-theoremA-sonnet`). Its density hypothesis holds for Y.
- C/31 and C/284-285 transport: C/31 is AUTHOR. The part used here is elementary and is rebuilt in sec. 1.
- T(r,s) link at infinity: standard, and rebuilt here. No external citation is needed.

## 4. Computation (independent oracle)
Control: U=ab, V=sum c_j a^j b^{l(r-j)}, l=2r-1. The oracle checks J=(a-b^l)^r symbolically. It finds the preimages as the 2r^2 roots in b of sum_j c_j U^j b^{2r(r-j)} - V b^r. It tracks them along the meridian and along the weighted orbit h, both through (1, C_r+delta).

| r | mu | rho(m) cycle type | rho(h) | [m,h] | h on the missing m-cycles |
|---|---|---|---|---|---|
| 2 | 8 | 1^2 3^2 | 2^4, fixed-point free | 1 | one 2-cycle |
| 3 | 18 | 1^6 4^3 | 3^6, fixed-point free | 1 | one 3-cycle |

The table confirms d=r(r-1), e=r+1 and f=r. The central fibre acts on the missing meridian cycles exactly as the residue f-cycle, so sec. 2 does not smuggle in f=1. The only thing that permits o=r is chi(A^1 x G_m)=0 in (1).

## 5. Controls
- All-r model and the punctured-plane pairs (C^* x C): these lack the plane. In both, (1) reads 0=0 and o is unconstrained. The model realises f=r>=2 at coprime (2,2r-1), and the failure is exactly at (1). The punctured-plane pairs have r=1 and f=1, so they are outside scope and not discriminating.
- Danielewski maps A^2 -> Y_n: the plane source satisfies chi=1, but the target is not A^2 and (P,V) has J=P^n. There is no Keller mate and no coprime plane-curve exterior, so step 1 has no central fibre.
- Briançon u: no mate, so there is no finite cover, no rho and no mu. The argument does not start.
- 3D control: the divisibility step (1) is dimension-free. The decisive 2D input is the Seifert-fibred T(r,s) exterior at infinity, with a central fibre of unit longitude that surjects onto G. It has no analogue for a surface in C^3.
- Cabled or iterated ends: the knot group has no centre, so step 1 fails. This matches the author's own scope limits.

## 6. Remarks (non-blocking)
- The sec. 1 sentence "preserves the set counted by n_p" is terse. The fixed-and-retained-on-all-branches characterisation in my sec. 1(iii) should be recorded when this is integrated.
- The FA/08 R4 entry should be split. Coprime irreducible C: CLOSED by Theorem R at this scope. Special infinity (SP3) and reducible C: still RED.

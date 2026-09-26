# Fresh independent review (Opus): bb5 row 8c AM-stuck, Lemma QK, Theorem (B), no-go (C)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (A), (B) and (C). No invalid bridge found.
- (A) Lemma QK holds unconditionally on the plane: any P=Au^2+Bu+C in C[f,u] (A!=0) with a Keller mate has A=a^2,
  1/a=(G(R))' with deg G>=1, and every root of a has odd multiplicity e=2N(e-b)+1>=3. So deg A in {2,4,8} has no mate.
- (B) Holds for any Keller pair on the marked bb2 plane whose component P has deg_u P=2, E1 pole order exactly 2 and is regular at M.
  Q's M-regularity, ord_0 A>=5 and B(0)!=0 are not used. The inherited marked-chart applicability gap stays OPEN.
- (C) J(m^a,m^(1-a)Y)=aJ(m,Y) is correct. The graded N/E3 data cannot force a|c, so that implication is retired.
- Scope note: the stuck slice is covered when its deg_u-2 component has v_E1=-2 (automatic at tau=id).
- Frozen: base 3a5be80d; proof.md sha256 670029139a68...; mate_search.py 004499b7...; nogo_check.py 0eda5470....
- Oracle: review-opus/oracle.py and .log (sympy Poly and DomainMatrix rref over GF(32003); a different code path). Author logs reproduced.
- AM-stuck deg_u P>=3, row 8c and JC2 remain OPEN.

## 1. Lemma QK, reconstructed
(i) The coefficient of u^(n+1) in J is nA'q_n-2Aq_n', so q_n^2=cA^n. For even n, Q-c0P^(n/2) lowers n. n=0 gives
J=-(2Au+B)q0', which is not a nonzero constant. So an odd n is reached, and A=a^2 after absorbing a scalar. Checked by hand.
(ii) With v=au+B/(2a), R=C-B^2/(4a^2) and t=P, we have v^2=t-R, and C(f)[u]=C(f)[t]+vC(f)[t] is free because t is
transcendental over C(f). Along t=const, dQ/df=(Q_fP_u-Q_uP_f)/P_u=-k/(2av). With dv/df=-R'/(2v), multiplying by v
gives vE_f+(t-R)S_f-R'S/2=-k/(2a), so E_f=0 and (5) holds in C(f)[t]. The signs agree with my derivation.
(iii) New step. The coefficients of (5) are: t^(n+1): s_n'=0. t^j (1<=j<=n): s_(j-1)'=Rs_j'+R's_j/2=(XPhi_j'+Phi_j/2)(R)R'.
t^0: (RPhi_0'+Phi_0/2)(R)R'=k/(2a). Integration in C(f) is exact up to constants, so s_j=Phi_j(R) by downward induction.
If deg Phi_0=d, then XPhi_0'+Phi_0/2 has leading coefficient (d+1/2)c!=0 (characteristic 0), so deg G=d+1>=1.
Phi_0=0 would give 1/a=0. The step is valid.
(iv) At a root r of a (multiplicity e) with b=ord_r B: if b>=e, then R is regular (C is a polynomial) and (G(R))' is regular,
but 1/a has a pole. So b<e, R has a pole of exact order 2(e-b), and (G(R))' has a pole of order 2N(e-b)+1=e. This gives e odd and e>=3.
Oracle (5) confirms the pole-order formula Nrho+1 on four (N,rho) cases.
(v) The degree bookkeeping is correct: deg a is a sum of odd parts >=3, so deg a is not in {1,2,4}. deg a=3 forces
a=d(f-r)^3, N=1 and b=2.
Plane-specific input: C, and hence R off the roots of a, is regular at every finite f. An explicit control on C* x C:
P=f^4u^2-1/f, Q=f^2u gives J=1 exactly (oracle (1)). Here a=f^2 has even multiplicity, and the proof fails exactly at
(iv), because C has a pole at the root r=0. The author's control sentence ("S may have poles at f=0") is imprecise.
The failing hypothesis is the regularity of C at r, and the mate here is even polynomial.
3D control: there is no one-variable fibre equation (5), so the lemma does not start. It is consistent.

## 2. Theorem (B)
The E1 chart is f=1/z, u=z^3lam-z^5beta(1/z). The lam^2 coefficient of P is exactly A(1/z)z^6: B u is linear in lam
and C has no lam (oracle (3), generic A of degree 10 and generic beta). Pole order exactly 2 gives deg A<=8.
The residue p(lam) is nonzero with deg p<=2. Regularity of P at generic M (reviewed E1-face s.3, Luna PASS) forces
ord_l p>=2, so p=c(lam-l)^2 with c!=0, and hence deg A=8, deg a=4 and there is no mate by (A).
The author's reading is confirmed: this step uses only deg_u P=2, p1=2 and P's M-regularity, not z=(0,3,1). It needs
neither the Keller square/cube structure nor Q's M-regularity. By NQ/E2 (IPWS), z1=deg_u P-2=0. So "all z" means
the whole z1=0 slice.
Stuck instance: z=(0,8,0) gives p3=10 and pN=38 (nogo_check.log), and z1=0 means deg_u P=2, which is covered.
Caveat: FA/12 (b) is stated for the minimising pair tau o F. The twig count with p1=2 presumes that the stuck
component has E1 pole order 2. That holds at tau=id (AM1 s.4 says the proper-power forms already occur there).
tau o F is again Keller and M-regular on the same plane, so (B) applies to any stuck pair whose deg_u-2 component
has v_E1=-2. A stuck pair with a different E1 order is not covered by this paragraph.
Dependencies: joint-mate s.1-2 and s.5 (Luna IPWS), E1-face s.3 (Luna PASS), NQ E2/twig (IPWS). The production of
the actual marked chart for residual sources stays OPEN, as the author states.

## 3. No-go (C)
J(m^a,m^(1-a)Y)=a m^(a-1)[m^(1-a)J(m,Y)+Y J(m,m^(1-a))]=aJ(m,Y), because J(m,m^(1-a))=0. Oracle (4) confirms this
for a=2, 3 and 5/2 on a non-monomial m.
The weights of m^a and m^(1-a)Y add to v(m)+v(Y), so every graded Jacobian condition (N shift 15, E3 shift 4, E2)
depends only on (m,Y).
The model m=u, Y=f satisfies all of the following: J(u,f)=-1, vN: -19+4+15=0, vE3: -5+1+4=0, (Q1)-(Q2) with d=2, d'=3,
the E3-form dependence u^6=u^6, and the twig numbers (10,38) and (15,57) for z1 in 0..4 (log reproduced).
Scope: this is leading-form data, not a polynomial pair. It retires only the named graded implication and does not
claim that any stuck pair is realisable.

## 4. Computations
The author's nogo_check.py and mate_search.py (seed 1) were rerun and match their logs byte for byte.
nogo_check (2) verifies the recursion but only displays the t^0 primitive; the hand derivation in s.1 above carries this step.
My oracle (deg_u Q<=3, deg_f Q<=22, GF(32003)) finds mates for u^2+f and (u+f^2)^2+f. It finds no mate for:
- u^2+f^3+f (no critical point, but 1 is not (G(f^3+f))');
- a=f^3, B=f^2, C=f;
- a=f^3, B=f^2, C=3;
- deg A=2, 4, 8 (three families).
These results agree with (A). They are bounded searches, so they count as evidence and not as proof.

## 5. Novelty and non-claims
The registry has only the special case (row 352, joint-mate). I did not check the literature: a statement of the form
"Keller with a component quadratic in one variable" may be classical, but it does not carry weight here.
No JC2 claim is made or implied.

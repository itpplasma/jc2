# Fresh review of Props U, N, S (bm1-r8c-b1-degree-two-line)

| card | |
|---|---|
| claim reviewed | (U) NQ/TD, noninvertible, 19<=h_N<=28: up to source translation/scaling of u and a target automorphism, F\|L0=(u^2,u^3+eta u), eta!=0. (N) g o F=f H, H in C[f,u], H(0,u)=-kappa(u^2+eta), branches B+- transverse, N(iv) lift of V(H)~ to A^1_t unramified. (S) P=u^2+a(f), Q=u^3+b(f)u+e(f) is never Keller |
| verdict | INDEPENDENT-PASS-WITH-SCOPE for U, N(i)-(iv), S and control (b). Two non-blocking precision notes (N1, N2 below); no bad bridge |
| evidence status | U, N, S: AUTHOR-PROOF, now independently reconstructed by hand; identities A, B, C, D, S EXACT-COMPUTATION-SCOPED on a third and fourth engine (Singular 23 PASS, PARI/GP 16 PASS) |
| base commit | befbc3aac6b6c1ccfa55e8e5772ade5ef53c0ab3 (HEAD after git fetch); proof.md git hash-object c9843d531802dde63929f72b783a71ebbcbb096b, identical at befbc3aa (sha256 prefix f8ff4f2ed42f189d) |
| cell | FA/08 row 8c, sub-cell (b1): NQ/TD contract on the original plane C[f,u] |
| mechanism | monomial v_N degree bound on L0, even/odd split of Q(0,u), line floor + Gwozdziewicz 93 Thm 1.1 for the injective case; plane-curve equation pulled back by an etale map |
| depends-on | NQ(i) monomial v_N and full coordinate line L0 (bb3, Opus IPWS); TD p_N=2h_N (bl1, Opus IPWS); C_20260923_ROW8C_NQ_LINE_INJECTIVITY_H19_FLOOR (Luna IPWS); C_20260923_ROW8C_NQ_H19_NODAL_LINE_CONTROL (Luna IPWS); bl3 Lemma W + h<=30 table (Opus IPWS, ECS) for h=20,23,27 |
| control C x C* (u^2,u^3+lam f/u) | fails at U's hypothesis Q in C[f,u] (full line L0); its restriction is the cusp (u^2,u^3), i.e. eta=0, so U step 4 has no u=0 to use. Checked (gp) |
| control formal h19 pair | passes U and N(i)-(iii); first fails at N(ii) "H in C[f,u]": formal H is not in C(f)[u] (hand proof s.4). Checked (Singular D, gp) |
| Morrow J=0 | fails at N(ii) (identity A gives H(0,u)=0); it already fails U step 4, since its restriction is (u^2,u^3), eta=0. Checked (gp) |
| fold cusp W | J=3z^2+w is not constant, so it fails the Keller hypothesis used in N(ii); control (b)=(-W2/3,-W1/2) o B with B an automorphism. Checked (Singular C) |
| Briancon | no mate Q; U steps 3-5 and N need Q. Agrees |
| 3D control | J=-2; its line x=y=0 maps injectively to (z,0,0), whose image has codimension 2, so no g with g o F=f H exists: fails at N(ii). Checked (Singular) |
| first gap | unchanged from the author: no theorem turns global V(H) data into a contradiction; h_N=19 remains OPEN |

## 1. Frozen inputs and what I read

- HEAD befbc3aa after `git fetch`. The target directory is committed at c797d2a9. I did not modify proof.md, check.py, check_sage.sage or their logs. check.py rerun is byte-identical to check.log.
- Read: frontier-index top block, FA/14 s.3-5, PLAN coordinator sections, registry rows 367-370, row8c-line-injectivity-floor-low/proof.md, row8c-h19-first-survivor-low/proof.md, bl2 keyroot descent card, bl3-r8c-b1-keyroot-hN8 s.3-4 with its review card and check_hn8.log.
- Registry grep: no prior entry states U, N or S. The two named IDs are the line floor and the h19 classification/control that U and N consume.

## 2. Prop U, reconstructed (first checkpoint h_N=19; then the band)

Hypotheses: F=(P,Q) in C[f,u]^2, J=kappa!=0, NQ monomiality of v_N=(4,-19), TD p_N=2h, q_N=3h, noninvertible.

1. If u^j occurs in P(0,u), then -19j>=v_N(P)=-2h, so j<=floor(2h/19)=2 for h<=28 (and 3 at h=29). Likewise j<=floor(3h/19)<=4 for Q. At h=19 the E3 bound i>=5j-p3, p3=10 (resp. 15), gives the same bounds 2 and 3. My gp run gives max deg P0 = 2 on all of 19..28, and max deg Q0 = 3 for h<=25 and 4 for h=26,27,28.
2. If deg P0<=1, the line-floor proof applies verbatim: it uses deg P0<=1 and not p_N<38. Either P0 is affine injective, or P0 is constant and then q' is a unit from J|L0. So F is injective on L0 and, by Gwozdziewicz, an automorphism. Hence deg P0=2.
3. A translation u->u+b and an affine x-change make P0=u^2 (gp U.2, generic coefficients). Write Q0=A(u^2)+uB(u^2) with deg A<=2 and deg B<=1, and subtract A(P).
4. J(0,0)!=0 forces the immersion (2u,(uB(u^2))') to be nonzero at u=0, which gives B(0)!=0 (Singular U4, gp U.2).
5. The off-diagonal collision locus of (u^2,uB(u^2)) is exactly {u2=-u1, B(u1^2)=0}. Singular saturates by (u1-u2) and gets U5 PASS, with b0 and b1 generic. With B(0)!=0 this locus is empty iff B is constant. The injective case goes to Gwozdziewicz again, as in step 2.
6. deg B=1: y->y/b1 gives u^3+(b0/b1)u, and eta=b0/b1!=0 (Singular U6). QED.

The triples at h=19: my gp enumeration of h=3+7m1+4m2+m3 with the W window (a single monomial with 4i-19j=-2h and i-5j=-p3) leaves exactly (0,4,0), (1,2,1) and (2,0,2), all with p3=10. U uses only p_N=38 and the complete line, so its conclusion is identical on all three triples. The checkpoint passes.

Which results remove h=20, 23, 27? The same W window kills every datum at these three h, and no other h in 19..28 (gp U.1). This is the bl3 Lemma W plus its h<=30 table, reviewed IPWS by Opus at bl3-r8c-b1-keyroot-hN8/review-opus/review.md; the scope is finite (ECS). My arithmetic agrees with lines 60, 63 and 67 of check_hn8.log. By hand: at h=20 the window needs p3>=11, i.e. 2m1+m2>=5, and this is incompatible with 7m1+4m2<=17. The analogous checks hold at 23 and 27.

## 3. Prop N, reconstructed

- (i) gamma(u)=gamma(u') with u!=u' holds iff u'=-u and u^2=-eta. This is immediate.
- (ii) g=y^2-x(x+eta)^2 vanishes on gamma, and gamma is finite, so C=V(g) is closed. By hand:
  - g_x=-(u^2+eta)(3u^2+eta) and g_y=2u(u^2+eta) on L0;
  - hence d/df(g o F)|_{f=0}=-(u^2+eta)[(3u^2+eta)P_f-2uQ_f]=-(u^2+eta)J(0,u).
  - Singular A1 confirms this with fully symbolic f- and f^2-jets.
  - H in C[f,u] is automatic, because f divides a polynomial that vanishes on f=0 (Singular A0').
  - Reducedness: C is reduced, F is etale, and so g o F=fH is squarefree.
  - This is the only place where the target being the plane A^2 with a global equation is used. It is the correct dimension-two step: in the 3D control the line image has codimension 2.
- (iii) H(0,u) has simple roots at u+-, so V(H) meets L0 transversally there. The Cramer tangent is (8 u_+ eta/kappa, -1-4eta P_f(0,u+)/kappa). I rederived it using Q_u(0,u+)=-2eta and the Keller relation 2 u_+ Q_f=-2eta P_f-kappa (Singular B0-B2). Transversality: the f-component 8 u_+ eta/kappa is nonzero.
- (iv) Every analytic branch of D maps isomorphically onto a branch of C, since F is etale and F^{-1}(C) is locally isomorphic to C. D~ is normal, so the map lifts to the normalization A^1_t, and it is a local isomorphism, hence unramified. D is closed, so D~->D is finite, and a missing finite place is a place at infinity of D with a finite limit. That limit lies in S_F.

## 4. Control (b) and Lemma S, reconstructed

Control (b):
- Checked: G=(-W2/3,-W1/2) o B, with B^{-1}(z,w)=(-w/3-z^2,z), and J_(c,u)=3c/2 (Singular C2, C2', C3). c=-(2/3)sqrt(1+3f) gives c^2=4/9+4f/3 and J_(f,u)=1 to O(f^24) (gp C0, C1). The coefficient ratios tend to 1/3.
- Singular factors g o G (eta=-1) as -(1/108)(3c+2)Z with Z=27cu^2+36c^2-18u^2-24c+4, both factors simple.
- Parametrised directly:
  - G(c,u)=gamma(t) iff c=t^2-2/3-u^2 and (u-t)((u-t)(u+2t)+2)=0 (D0);
  - the node preimages off the line are u=0, t=+-1, c=1/3 (D1);
  - t ramifies on the hyperbola exactly at two points, t^2=8/9, both with c=0 (D2, D2');
  - f(1/3)=-1/4 (D3); the formal H(0,u)=-(u^2-1)=-kappa(u^2+eta) (D4, D4').

Hand proof that the formal H is not in C(f)[u], which is stronger than the 15 nonzero coefficients found by gp:
- fH=g o G=-(1/108)(3c+2)Z(c,u) with c quadratic over C(f).
- If fH lay in C(f)[u], it would be invariant under c->-c.
- But (3c+2)Z(c,u)=81c^2u^2+108c^3-36u^2-36c+8 has odd-in-c part 36c(3c^2-1)!=0 (Singular, oracle_odd.sing/.log), so it is not invariant.

Lemma S: J=(3a'-2b')u^2-2e'u+a'b (Singular S, symbolic). The degree argument 2m!=1 and the a'=0 case are correct. The formal a=c, b=(3/2)c, e=0 gives J=1 (gp). Scope as stated: only skeletons with u-degrees exactly (2,3).

## 5. Verdict and exact scope

INDEPENDENT-PASS-WITH-SCOPE.

- Scope of U: an actual Keller pair in C[f,u] at the reviewed NQ/TD contract (original plane, complete coordinate line L0={f=0}, monomial v_N, p_N=2h_N) that is noninvertible with 19<=h_N<=28. Its line restriction equals (u^2,u^3+eta u), eta!=0, after an affine change of u and a target automorphism y->y-A(x), x->ax+b, with deg A<=2.
- Scope of N: every Keller map of C^2 whose restriction to a complete coordinate line has this normal form. N is NQ-free.
- Scope of S: as stated.
- The open h_N in 19..28 are exactly 19, 21, 22, 24, 25, 26 and 28, given bl3's reviewed finite table.
- Not reviewed: production of NQ from arbitrary row-8c data, h_N>=29, and section 7's candidates. The NG statement is accepted only as the precise implication "an argument valid for C[[f]][u] Keller pairs with the h19 supports cannot exclude h19". Control (b) realizes that.

## 6. Non-blocking notes

- N1 (consequence (a), supports). Step 3 subtracts A(P) with deg A<=2. When deg Q0=4, the normalized Q-A(P) contains P^2, with v_N=-4h<-3h, so it no longer has the NQ support of Q.
  - By v_N alone, deg Q0=4 is possible only at h=26, 27, 28.
  - h=27 is dead by W.
  - h=26 is excluded by the reviewed Lemma L0*: m is not a proper power, (d_P,d_Q)=(2,4), 19*8>26+15.
  - At h=28, m_N is a proper power (k=2,4). The PP bound 19D>(6-1/k)h fails for D=8 (152<154), so deg Q0=4 is not excluded there.
  - Exact repair of the wording of (a): "a nonexistence theorem for Keller maps on the original plane whose L0-restriction is (u^2,u^3+eta u) up to a target automorphism closes all seven h; for h<=26 the normalizing target change is affine and preserves the NQ supports, and at h=28 the supports are those of the unnormalized pair (P,Q)". The theorem as stated is unaffected.
- N2 (card wording). Danielewski/RK row: N(ii) is not etale-local. It needs a global equation of F(L0) in a target plane. For an etale map A^2->Y_(l+1), the image curve need not be principal, so N(ii) is where that control would first stop. I did not re-derive the Danielewski maps.
- N3. Morrow and C x C* fail already at U step 4 (eta=0) or at U's hypothesis, before N(ii). This is harmless.
- N4. The card's "base commit 6ec31595" differs from the commit that contains the file (c797d2a9). The content hash is frozen above.

## Files

- oracle.sing (Singular; A, B, U, C, D, S, 3D control) with oracle_sing.log: 23 PASS, 0 FAIL, exit 0, timeout 120. sha256 prefixes: script 4aa2f682a5b815fd, log e8fbff4eb97d0dd4.
- oracle.gp (PARI/GP; U arithmetic and normalization, control (b) series, S, Morrow, C x C*) with oracle_gp.log: 16 PASS, 0 FAIL, exit 0. sha256 prefixes: script 6e1c912c527c13a1, log 0c2540e49bdf9e34.
- oracle_odd.sing with oracle_odd.log: the odd-in-c part used in s.4.
- Neither script shares code with check.py or check_sage.sage.
- Two oracle-side mistakes were corrected before the final run: the U5 target ideal, and D2' computed in the wrong ring. They were errors in my oracle, not in the proof.
